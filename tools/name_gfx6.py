import sys,collections;sys.path.insert(0,'/home/claude/tools')
from PIL import Image,ImageDraw,ImageFont
import bgedit
FB='/usr/share/fonts/truetype/dejavu/DejaVuSerifCondensed-Bold.ttf'
def mask(t,size,font=FB):
    f=ImageFont.truetype(font,size);im=Image.new('L',(300,40),0);ImageDraw.Draw(im).text((0,0),t,font=f,fill=255)
    a=im.point(lambda v:255 if v>110 else 0);return a.crop(a.getbbox())
def d2(a,b): return sum((x-y)**2 for x,y in zip(a,b))
def retext(b,box,txt,maxw,align='left',tcol=None,scol=None,font=FB,maxh=10):
    x0,y0,x1,y1=box  # inclusive-exclusive pixel box where original text lives
    W,H=b.tw*8,b.th*8
    px={(x,y):b.rgb(x,y) for y in range(H) for x in range(W)} if not hasattr(b,'_px') else b._px
    b._px=px
    lum=lambda c:sum(c)
    rowbg={}
    for y in range(y0,y1):
        c=collections.Counter(px[(x,y)] for x in range(x0,x1))
        rowbg[y]=c.most_common(1)[0][0]
    tc=tcol or max((px[(x,y)] for y in range(y0,y1) for x in range(x0,x1)),key=lum)
    sc=scol or min((px[(x,y)] for y in range(y0,y1) for x in range(x0,x1)),key=lum)
    for y in range(y0,y1):
        for x in range(x0,x1): px[(x,y)]=rowbg[y]
    size=14;m=mask(txt,size,font)
    while (m.width>maxw or m.height>maxh) and size>6: size-=1;m=mask(txt,size,font)
    xs=x0+1 if align=='left' else x0+(x1-x0-m.width)//2
    ys=y0+(y1-y0-m.height)//2
    for yy in range(m.height):
        for xx in range(m.width):
            if m.getpixel((xx,yy)):
                for dx,dy in((1,1),):
                    p=(xs+xx+dx,ys+yy+dy)
                    if x0<=p[0]<x1 and y0<=p[1]<y1: px[p]=sc
    for yy in range(m.height):
        for xx in range(m.width):
            if m.getpixel((xx,yy)): px[(xs+xx,ys+yy)]=tc
    return
def flush(b):
    px=b._px
    for cy in range(b.th):
        for cx in range(b.tw):
            i=cy*b.tw+cx;e=b.map[i];changed=False
            for y in range(8):
                for x in range(8):
                    if px[(cx*8+x,cy*8+y)]!=b.rgb(cx*8+x,cy*8+y): changed=True
            if not changed: continue
            cols=[px[(cx*8+x,cy*8+y)] for y in range(8) for x in range(8)]
            best=None
            for pl in range(16):
                pal=[b.pal[pl*16+v] for v in range(16)]
                err=0;idx=[]
                for c in cols:
                    k=min(range(1,16),key=lambda v:d2(pal[v],c));idx.append(k);err+=d2(pal[k],c)
                if best is None or err<best[0]: best=(err,pl,idx)
            _,pl,idx=best;t=bytearray(32)
            for n,v in enumerate(idx):
                y,x=divmod(n,8);t[y*4+x//2]|=(v<<4) if x&1 else v
            b.tiles.append(t);b.map[i]=(pl<<12)|(len(b.tiles)-1)
def build20(rom):
    b=bgedit.BG('data/status02/BG/status_u_bg03.5bg.lz7')
    for (y0,y1),t in (((127,137),'Mago'),((139,148),'Clerigo'),((150,159),'Alquim.'),((161,170),'Habil.')):
        retext(b,(64,y0,108,y1),t,42)
    retext(b,(17,180,60,190),'AYUDA',36)
    flush(b);b.save(rom)
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read());build20(rom);open(sys.argv[2],'wb').write(rom)
