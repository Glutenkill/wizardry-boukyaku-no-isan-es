import sys;sys.path.insert(0,'/home/claude/tools')
import objd
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FB='/usr/share/fonts/truetype/dejavu/DejaVuSerifCondensed-Bold.ttf'
def d2(a,b): return sum((x-y)**2 for x,y in zip(a,b))
class O8:
    def __init__(s,n):
        s.o=objd.Obj(n).layout();s.n=n
    def off(s,x,y):
        ob=(y//64)*4+x//64;lx=x%64;ly=y%64
        return s.o.data+ob*4096+((ly//8)*8+lx//8)*64+(ly%8)*8+lx%8
    def g(s,x,y): return s.o.d[s.off(x,y)]
    def p(s,x,y,v): s.o.d[s.off(x,y)]=v
    def near(s,c): return min(range(1,256),key=lambda i:d2(s.o.pal[i],c))
def build21(rom):
    t=O8('data/title/t_bg_u_000.5bg.lz7')
    x0,x1,y0,y1=86,170,109,131
    for y in range(y0,y1):
        for x in range(x0,x1): t.p(x,y,t.g(x,y+30))
    W=t.near((250,248,240));K=t.near((15,12,10))
    txt='Legado del Olvido'
    size=14
    while True:
        f=ImageFont.truetype(FB,size);m=Image.new('L',(200,40),0);ImageDraw.Draw(m).text((0,0),txt,font=f,fill=255)
        m=m.point(lambda v:255 if v>100 else 0);bb=m.getbbox();m=m.crop(bb)
        if m.width<=x1-x0-4 or size<8:break
        size-=1
    ox=x0+(x1-x0-m.width)//2;oy=y0+(128-y0-m.height)//2
    big=Image.new('L',(m.width+6,m.height+6),0);big.paste(m,(3,3))
    out=big.filter(ImageFilter.MaxFilter(3)).point(lambda v:255 if v>0 else 0)
    for yy in range(out.height):
        for xx in range(out.width):
            if out.getpixel((xx,yy)):
                for dx,dy in((0,0),(1,1)):
                    X=ox-3+xx+dx;Y=oy-3+yy+dy
                    if x0<=X<x1 and y0<=Y<y1: t.p(X,Y,K)
    for yy in range(m.height):
        for xx in range(m.width):
            if m.getpixel((xx,yy)): t.p(ox+xx,oy+yy,W)
    from rompatch import put_file
    put_file(rom,t.n,bytes(t.o.d))
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read());build21(rom);open(sys.argv[2],'wb').write(rom)
