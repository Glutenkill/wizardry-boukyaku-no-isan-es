import struct,sys
sys.path.insert(0,'/home/claude/tools')
from PIL import Image
def blocks(d):
    hl=struct.unpack_from('<H',d,12)[0]; n=struct.unpack_from('<H',d,14)[0]
    p=hl;out={}
    for i in range(n):
        tag=d[p:p+4].decode('latin1');sz=struct.unpack_from('<I',d,p+4)[0]
        out.setdefault(tag,[]).append((p,sz));p+=sz
    return out
def palette(d,b):
    p,sz=b['PALT'][0]
    body=d[p+8:p+sz]
    cnt=struct.unpack_from('<H',body,0)[0]
    # find colours: after 4-byte header? 
    return body
def rgb555(v):
    r=(v&31)*255//31;g=((v>>5)&31)*255//31;bb=((v>>10)&31)*255//31;return (r,g,bb)

def pal_list(d,b,off=12):
    p,sz=b['PALT'][0]
    n=(sz-off)//2
    return [rgb555(struct.unpack_from('<H',d,p+off+2*i)[0]) for i in range(n)]
def render_tx(d):
    b=blocks(d);pal=pal_list(d,b)
    p,sz=b['IMGE'][0]
    fmt=d[p+8:p+12];w,h=struct.unpack_from('<HH',d,p+12);ln=struct.unpack_from('<I',d,p+16)[0]
    px=d[p+20:p+20+ln]
    im=Image.new('RGBA',(w,h))
    bpp=8 if ln==w*h else 4
    pix=[]
    for i in range(w*h):
        if bpp==8: v=px[i]
        else: v=(px[i//2]>>(4*(i&1)))&15
        c=pal[v] if v<len(pal) else (255,0,255)
        pix.append(c+((0,) if v==0 else (255,)))
    im.putdata(pix);return im,(fmt.hex(),w,h,ln,len(pal))

def render_bg(d):
    b=blocks(d);pal=pal_list(d,b)
    p,sz=b['BGDT'][0]
    body=d[p+8:p+sz]
    mlen=struct.unpack_from('<I',body,4)[0]
    tw,th=struct.unpack_from('<HH',body,8)
    mapd=body[16:16+mlen];tiles=body[16+mlen:]
    bpp8=(len(tiles)//64)>=(len(tiles)//32)*0.99 and True
    # decide bpp: map entries max tile idx
    n=mlen//2;mx=0
    for i in range(n):
        mx=max(mx,struct.unpack_from('<H',mapd,2*i)[0]&0x3ff)
    bpp=8 if (mx+1)*64<=len(tiles)+64 else 4
    im=Image.new('RGBA',(tw*8,th*8))
    px=im.load()
    for ty in range(th):
        for tx in range(tw):
            e=struct.unpack_from('<H',mapd,2*(ty*tw+tx))[0] if 2*(ty*tw+tx)<mlen else 0
            ti=e&0x3ff;hf=(e>>10)&1;vf=(e>>11)&1;pl=e>>12
            for y in range(8):
                for x in range(8):
                    sx=7-x if hf else x;sy=7-y if vf else y
                    if bpp==8:
                        o=ti*64+sy*8+sx;v=tiles[o] if o<len(tiles) else 0;idx=v
                    else:
                        o=ti*32+sy*4+sx//2;v=tiles[o] if o<len(tiles) else 0
                        v=(v>>4) if sx&1 else v&15;idx=pl*16+v
                    c=pal[idx] if idx<len(pal) else (255,0,255)
                    px[tx*8+x,ty*8+y]=c+((0,) if v==0 else (255,))
    return im,(tw,th,bpp,len(tiles))

def render_obj(d,wt=None,palidx=0):
    b=blocks(d);pal=pal_list(d,b,12) if 'PALT' in b else []
    p,sz=b['OBJD'][0];body=d[p+8:p+sz]
    w,h=struct.unpack_from('<HH',body,0x10) if len(body)>0x14 else (0,0)
    dlen=struct.unpack_from('<I',body,0x14)[0] if False else None
    return body

def obj_sheet(d):
    b=blocks(d);pal=pal_list(d,b,12)
    p,sz=b['OBJD'][0];body=d[p+8:p+sz]
    w,h=struct.unpack_from('<HH',body,8)
    dl=struct.unpack_from('<I',body,0x14)[0]
    data=body[len(body)-dl:]
    nt=dl//32
    W=max(w,1)
    rows=(nt+W-1)//W
    im=Image.new('RGBA',(W*8,rows*8));px=im.load()
    for t in range(nt):
        tx,ty=t%W,t//W
        for y in range(8):
            for x in range(4):
                v=data[t*32+y*4+x]
                for k,c in enumerate((v&15,v>>4)):
                    col=pal[c] if c<len(pal) else (255,0,255)
                    px[tx*8+x*2+k,ty*8+y]=col+((0,) if c==0 else (255,))
    return im,(w,h,dl,nt)

def tiles_of(d):
    b=blocks(d);pal=pal_list(d,b,12)
    p,sz=b['OBJD'][0];body=d[p+8:p+sz]
    dl=struct.unpack_from('<I',body,0x14)[0]
    data=body[len(body)-dl:]
    T=[]
    for t in range(dl//32):
        T.append([[ ( (data[t*32+y*4+x//2]>>(4*(x&1)))&15) for x in range(8)] for y in range(8)])
    return T,pal
def draw_sprites(T,pal,sw,sh,per_row,bgc=(40,40,40,255)):
    ns=len(T)//(sw*sh)
    rows=(ns+per_row-1)//per_row
    im=Image.new('RGBA',(per_row*sw*8+ (per_row)*2,rows*(sh*8+2)),bgc);px=im.load()
    for s in range(ns):
        ox=(s%per_row)*(sw*8+2);oy=(s//per_row)*(sh*8+2)
        for t in range(sw*sh):
            tile=T[s*sw*sh+t];tx,ty=t%sw,t//sw
            for y in range(8):
                for x in range(8):
                    c=tile[y][x]
                    if c: px[ox+tx*8+x,oy+ty*8+y]=pal[c]+(255,)
    return im
