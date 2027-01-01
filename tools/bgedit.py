import sys,struct;sys.path.insert(0,'/home/claude/tools')
import romfs,nimg
class BG:
    def __init__(s,name):
        s.name=name;s.d=bytearray(romfs.get(name));b=nimg.blocks(s.d);s.pal=nimg.pal_list(s.d,b)
        p,sz=b['BGDT'][0];s.p=p;body=s.d[p+8:p+sz]
        s.mlen=struct.unpack_from('<I',body,4)[0];s.tw,s.th=struct.unpack_from('<HH',body,8)
        s.off=16;s.hl=16
        s.map=[struct.unpack_from('<H',body,16+2*i)[0] for i in range(s.mlen//2)]
        if max(e&0x3ff for e in s.map)*32+32>len(body)-16-s.mlen:
            s.off=18;s.map=[struct.unpack_from('<H',body,18+2*i)[0] for i in range(s.mlen//2)]
            s.hl=20
        t=bytes(body[s.hl+s.mlen:]);s.trail=t[len(t)//32*32:];s.tiles=[bytearray(t[i:i+32]) for i in range(0,len(t)-len(t)%32,32)]
        s.own=set()
    def cell(s,cx,cy):
        i=cy*s.tw+cx;e=s.map[i]
        if i in s.own: return i,e
        ti=e&0x3ff;hf=(e>>10)&1;vf=(e>>11)&1;pl=e>>12
        nt=bytearray(32)
        for y in range(8):
            for x in range(8):
                sx=7-x if hf else x;sy=7-y if vf else y
                v=s.tiles[ti][sy*4+sx//2];v=(v>>4) if sx&1 else v&15
                nt[y*4+x//2]|=(v<<4) if x&1 else v
        s.tiles.append(nt);s.map[i]=(pl<<12)|(len(s.tiles)-1);s.own.add(i);return i,s.map[i]
    def gp(s,x,y):
        i=(y//8)*s.tw+x//8;e=s.map[i];ti=e&0x3ff;hf=(e>>10)&1;vf=(e>>11)&1;pl=e>>12
        px=x%8;py=y%8;sx=7-px if hf else px;sy=7-py if vf else py
        v=s.tiles[ti][sy*4+sx//2];v=(v>>4) if sx&1 else v&15;return pl,v
    def sp(s,x,y,v):
        i,e=s.cell(x//8,y//8);t=s.tiles[e&0x3ff];px=x%8;py=y%8;o=py*4+px//2
        t[o]=(t[o]&0x0f)|(v<<4) if px&1 else (t[o]&0xf0)|v
    def rgb(s,x,y):
        pl,v=s.gp(x,y);return s.pal[pl*16+v]
    def near(s,pl,rgb,skip0=False):
        return min(range(16),key=lambda v:(1e9 if (skip0 and v==0) else sum((a-b)**2 for a,b in zip(s.pal[pl*16+v],rgb))))
    def save(s,rom):
        from rompatch import put_file
        body=bytearray(s.d[s.p+8:s.p+8+12308+0]) if False else None
        old_sz=struct.unpack_from('<I',s.d,s.p+4)[0]
        hdr=bytes(s.d[s.p+8:s.p+8+s.off]);mp=b''.join(struct.pack('<H',e) for e in s.map)+bytes(s.d[s.p+8+s.off+s.mlen:s.p+8+s.hl+s.mlen][:s.hl-s.off])
        nb=hdr+mp+b''.join(bytes(t) for t in s.tiles)+s.trail
        nsz=8+len(nb);pad=(-nsz)%4;nb+=b'\0'*pad;nsz+=pad
        out=bytearray(s.d[:s.p])+s.d[s.p:s.p+4]+struct.pack('<I',nsz)+nb+s.d[s.p+old_sz:]
        struct.pack_into('<I',out,8,len(out))
        put_file(rom,s.name,bytes(out))
def view(bg,out,box,sc=6):
    from PIL import Image,ImageDraw
    x0,y0,x1,y1=box;im=Image.new('RGBA',(x1-x0,y1-y0),(60,0,60,255))
    for y in range(y0,y1):
        for x in range(x0,x1):
            pl,v=bg.gp(x,y)
            if v: im.putpixel((x-x0,y-y0),bg.pal[pl*16+v]+(255,))
    im=im.resize((im.width*sc,im.height*sc),0);d=ImageDraw.Draw(im)
    for x in range((x0//8+1)*8,x1,8): d.line([(x-x0)*sc,0,(x-x0)*sc,5],fill=(255,255,0));d.text(((x-x0)*sc+2,5),str(x),fill=(255,255,0))
    for y in range((y0//8+1)*8,y1,8): d.line([0,(y-y0)*sc,5,(y-y0)*sc],fill=(255,255,0));d.text((7,(y-y0)*sc-5),str(y),fill=(255,255,0))
    im.save(out)
