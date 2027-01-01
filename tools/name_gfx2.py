import sys;sys.path.insert(0,'/home/claude/tools')
from objd import *
from PIL import Image,ImageDraw,ImageFont
FP='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def mask(t,size):
    f=ImageFont.truetype(FP,size);im=Image.new('L',(400,40),0);ImageDraw.Draw(im).text((2,2),t,font=f,fill=255)
    a=im.point(lambda v:255 if v>110 else 0);return a.crop(a.getbbox())
def draw(o,t,x0,x1,y0,y1,fill,out,maxs=11,mins=7,clear=0,clearrect=None):
    """clear rect then draw text centered in [x0,x1)x[y0,y1)"""
    cx0,cy0,cx1,cy1=clearrect or (x0,y0,x1,y1)
    for y in range(cy0,cy1):
        for x in range(cx0,cx1): o.sp(x,y,clear)
    for s in range(maxs,mins-1,-1):
        m=mask(t,s)
        if m.width+2<=x1-x0: break
    w,h=m.size
    ox=x0+(x1-x0-w)//2;oy=y0+(y1-y0-h)//2
    if out is not None:
        for yy in range(h):
            for xx in range(w):
                if m.getpixel((xx,yy)):
                    for dx in(-1,0,1):
                        for dy in(-1,0,1):
                            X,Y=ox+xx+dx,oy+yy+dy
                            if not(0<=xx+dx<w and 0<=yy+dy<h and m.getpixel((xx+dx,yy+dy))) and x0<=X<x1 and y0<=Y<y1: o.sp(X,Y,out)
    for yy in range(h):
        for xx in range(w):
            if m.getpixel((xx,yy)): o.sp(ox+xx,oy+yy,fill)
def banner(rom,name,text):
    o=Obj('data/charmake/m_cmu_%s.5bg.lz7'%name).layout();w=o.nw*o.dim[0]*8
    draw(o,text,42,w-42,2,14,15,2,clearrect=(42,0,w-42,16));o.save(rom)
def build8(rom):
    for n,t in zip(('pn001','pn002','pn003','pn004','pn005'),('HUMANO','ELFO','ENANO','GNOMO','PORKLE')): banner(rom,n,t)
    for i,t in enumerate(('GUERRERO','MAGO','CLERIGO','LADRON','OBISPO','SAMURAI','ALQUIMISTA','RANGER','NINJA','LORD'),1): banner(rom,'pr%03d'%i,t)
    banner(rom,'pp001','PUNTOS BONUS')
    for n,t in (('pi001','INIC.'),('pi002','REQ.')):
        o=Obj('data/charmake/m_cmu_%s.5bg.lz7'%n).layout()
        draw(o,t,1,31,4,19,1,None,maxs=9,mins=6,clear=15,clearrect=(0,4,32,20));o.save(rom)
    o=Obj('data/charmake/m_cmu_u001.5bg.lz7').layout()
    # header row of panel: 3x3 of 64x64; panel 2nd row
    draw(o,'PARAMETROS',68,142,84,96,1,None,maxs=9,mins=6,clear=15,clearrect=(66,83,148,97));o.save(rom)
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read());build8(rom);open(sys.argv[2],'wb').write(rom)
