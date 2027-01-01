import sys,struct;sys.path.insert(0,'/home/claude/tools')
import romfs,nimg
from PIL import Image
SZ={4:(2,2),8:(4,2),16:(4,4),64:(8,8),32:(8,4)}
DIM={(0,0):(1,1),(0,1):(2,2),(0,2):(4,4),(0,3):(8,8),(1,0):(2,1),(1,1):(4,1),(1,2):(4,2),(1,3):(8,4),(2,0):(1,2),(2,1):(1,4),(2,2):(2,4),(2,3):(4,8)}
class Obj:
    def __init__(s,name):
        s.name=name;s.d=bytearray(romfs.get(name));b=nimg.blocks(s.d);s.pal=nimg.pal_list(s.d,b)
        p,sz=b['OBJD'][0];s.p=p;s.body=p+8
        s.nw,s.nh=struct.unpack_from('<HH',s.d,s.body+8)
        s.dlen=struct.unpack_from('<I',s.d,s.body+0x14-8+0)[0] if False else None
        # find data length: header u32 at body+0x14? use total
        s.tile0=None;a=s.d[s.body+1];s.dim=DIM.get(((a>>2)&3,a&3),(2,2))
    def layout(s):
        # data starts after header: 0x18 + 4*n offsets? find first offset table
        n=s.nw*s.nh
        hdr=0x18+4*n
        s.data=s.body+hdr
        end=s.p+struct.unpack_from('<I',s.d,s.p+4)[0]
        s.tiles=(end-s.data)//32
        s.per=s.tiles//n
        return s
    def render(s,cols=None):
        s.layout();n=s.nw*s.nh
        tw,th=s.dim
        cols=cols or s.nw
        rows=(n+cols-1)//cols
        im=Image.new('RGBA',(cols*tw*8,rows*th*8),(60,0,60,255));px=im.load()
        for o in range(n):
            ox=(o%cols)*tw*8;oy=(o//cols)*th*8
            for t in range(s.per):
                tx=t%tw;ty=t//tw
                for y in range(8):
                    for x in range(8):
                        v=(s.d[s.data+(o*s.per+t)*32+y*4+x//2]>>(4*(x&1)))&15
                        if v: px[ox+tx*8+x,oy+ty*8+y]=s.pal[v]+(255,)
        return im

def _loc(s,x,y,cols=None):
    s.layout();n=s.nw*s.nh;tw,th=s.dim;cols=cols or s.nw
    o=(y//(th*8))*cols+x//(tw*8);lx=x%(tw*8);ly=y%(th*8)
    t=(ly//8)*tw+lx//8
    return s.data+(o*s.per+t)*32+(ly%8)*4+(lx%8)//2,(lx%8)&1
def gp(s,x,y):
    a,h=_loc(s,x,y);return (s.d[a]>>(4*h))&15
def sp(s,x,y,v):
    a,h=_loc(s,x,y)
    if h: s.d[a]=(s.d[a]&0x0f)|(v<<4)
    else: s.d[a]=(s.d[a]&0xf0)|v
def save(s,rom):
    from rompatch import put_file
    put_file(rom,s.name,bytes(s.d))
Obj.gp=gp;Obj.sp=sp;Obj.save=save;Obj.loc=_loc
