import sys;sys.path.insert(0,'/home/claude/tools')
from objd import *
from PIL import Image,ImageDraw,ImageFont
SER='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
def mk(t,size,font):
    f=ImageFont.truetype(font,size);im=Image.new('L',(200,30),0);ImageDraw.Draw(im).text((0,0),t,font=f,fill=255)
    a=im.point(lambda v:255 if v>100 else 0);return a.crop(a.getbbox())
def put(o,t,fill,shadow=None,font=SER,size=8,w=None,h=8,x0=0):
    w=w or o.nw*o.dim[0]*8
    for y in range(h):
        for x in range(w): o.sp(x,y,0)
    m=mk(t,size,font)
    while m.width>w-(1 if shadow is not None else 0) and size>5: size-=1;m=mk(t,size,font)
    mh=m.height;top=max(0,(h-mh-(1 if shadow is not None else 0))//2)
    if 'p' in t or 'g' in t or 'q' in t: top=0
    for yy in range(m.height):
        for xx in range(m.width):
            if m.getpixel((xx,yy)):
                if shadow is not None and 0<=top+yy+1<h and xx+1+x0<w: o.sp(x0+xx+1,top+yy+1,shadow)
    for yy in range(m.height):
        for xx in range(m.width):
            if m.getpixel((xx,yy)) and top+yy<h: o.sp(x0+xx,top+yy,fill)
def build9(rom):
    CL=['Gue','Mag','Cle','Lad','Obi','Sam','Lor','Nin','Alq','Ran']
    for i,t in enumerate(CL,1):
        o=Obj('data/status01/MISC/s_oc_%03d.5bg.lz7'%i).layout();put(o,t,1,None,MONO,8,h=7);o.save(rom)
        o=Obj('data/status02/MISC/st2_oc_%03d.5bg.lz7'%i).layout();put(o,t,15,4);o.save(rom)
    for i,t in enumerate(['Humano','Elfo','Enano','Gnomo','Porkle','Felpurr'],1):
        o=Obj('data/status02/MISC/st2_ra_%03d.5bg.lz7'%i).layout();put(o,t,15,4);o.save(rom)
    for i,t in enumerate(['Hombre','Mujer'],1):
        o=Obj('data/status02/MISC/st2_di_%03d.5bg.lz7'%i).layout();put(o,t,15,4);o.save(rom)
def _m():
    rom=bytearray(open(sys.argv[1],'rb').read());build9(rom);open(sys.argv[2],'wb').write(rom)

SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def mask(t,size):
    f=ImageFont.truetype(SANS,size);im=Image.new('L',(300,30),0);ImageDraw.Draw(im).text((0,0),t,font=f,fill=255)
    a=im.point(lambda v:255 if v>110 else 0);return a.crop(a.getbbox())
def btn(o,t,x0,x1,y0=3,y1=12,fill=15,sh=7):
    bg=o.gp(x1,y0-1) or 1
    for y in range(y0,y1+1):
        for x in range(x0,x1+1): o.sp(x,y,bg)
    size=9;m=mask(t,size)
    while m.width>x1-x0 and size>5: size-=1;m=mask(t,size)
    asc=mask('H',size).height
    xs=x0+(x1-x0+1-m.width)//2
    top=y0+(y1-y0+1-asc)//2-0
    # mask bbox top aligns with glyph top; caps start at row 0 of bbox for letters with ascender
    for yy in range(m.height):
        for xx in range(m.width):
            if m.getpixel((xx,yy)):
                X=xs+xx+1;Y=top+yy+1
                if x0<=X<=x1 and y0<=Y<=y1 and o.gp(X,Y)==bg: o.sp(X,Y,sh)
    for yy in range(m.height):
        for xx in range(m.width):
            if m.getpixel((xx,yy)):
                X=xs+xx;Y=top+yy
                if x0<=X<=x1 and y0<=Y<=y1: o.sp(X,Y,fill)
def build10(rom):
    T={'000':('Aceptar',29,62),'002':('Sig. msj',17,62),'003':('Auto',17,62),'004':('Volver',29,62),
       '010':('Subir',29,62),'011':('Bajar',29,62),'012':('Abrir',29,62),'013':('Mirar',29,62),'014':('Pulsar',29,62),
       '015':('Veloz',17,62),'016':('Pant. sup',17,62),'017':('Campar',29,62)}
    for base in ('0','1'):
        for k,(t,a,b) in T.items():
            n=base+k[1:]
            if base=='1' and k=='017': continue
            o=Obj('data/menuicon/dlcd_icon%s.5bg.lz7'%n).layout();btn(o,t,a,b);o.save(rom)
        o=Obj('data/menuicon/dlcd_icon%s01.5bg.lz7'%base).layout();btn(o,'Ok',17,33);btn(o,'Atr.',43,62);o.save(rom)
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read());build9(rom);build10(rom);open(sys.argv[2],'wb').write(rom)
