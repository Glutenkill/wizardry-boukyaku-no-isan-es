import sys;sys.path.insert(0,'/home/claude/tools')
from name_gfx8 import *
NAMES={1:'Talisman recuerdo',2:'Pluma amarilla',3:'Retal protector',4:'Orbe exorcista'}
def build24(rom):
    for k,s in NAMES.items():
        t=Tx('data/eventbg/bg_item_%d.5tx.lz7'%k)
        W=t.near((255,255,255));D=t.near((10,10,10))
        for y in range(134,180):
            for x in range(60,200): t.s_(x,y,W)
        draw(t,66,146,194,166,s,W,D,smax=14,smin=8)
        t.save(rom)
if __name__=='__main__':
    import viewrom
    rom=bytearray(viewrom.use(sys.argv[1]));build24(rom);open(sys.argv[2],'wb').write(rom)
def build25(rom):
    t=Tx('data/achievement/a_mbg_002.5tx.lz7')
    bar=(10,180,40,189)
    inpaint(t,bar,lambda c:lum(c)>500,3)
    tiny(t,9,182,'AYUDA',t.near((255,255,255)))
    t.save(rom)
def build26(rom):
    t=Tx('data/battle/b_bas_u000.5tx.lz7')
    for y in range(103,115):
        for x in range(62,100): t.s_(x,y,0)
    draw(t,72,104,90,113,'Obj.',12,None,smax=9,smin=6,align='l')
    t.save(rom)
def build27(rom):
    from PIL import Image,ImageDraw,ImageFont
    F='/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf'
    for n,txt,W2,top,bot,ol in (('b_mi_u000','Mision fallida',64,(235,235,235),(140,140,150),(50,50,60)),('b_mi_u001','Mision cumplida',48,(255,240,140),(235,150,30),(150,70,10))):
        t=Tx('data/battle/m/%s.5tx.lz7'%n);SW=128+W2;H=24
        bg=[t.pal[max(set(t.g(x,y) for x in range(0,3)),key=lambda v:[t.g(x,y) for x in range(0,3)].count(v))] for y in range(80,104)]
        size=22
        while True:
            f=ImageFont.truetype(F,size);m=Image.new('L',(300,60),0);ImageDraw.Draw(m).text((0,0),txt,font=f,fill=255)
            bb=m.getbbox();w=bb[2]-bb[0]
            if w<=SW-6 or size<10: break
            size-=1
        m=m.crop(bb);h=m.height;x0=(SW-m.width)//2;y0=(H-h)//2
        A=m.point(lambda v:255 if v>100 else 0)
        def put(X,Y,rgb):
            if not(0<=X<SW and 0<=Y<H): return
            if Y<24 and X<128: t.s_(X,80+Y,t.near(rgb))
            elif X>=128 and X-128<W2: t.s_(X-128,104+Y,t.near(rgb))
        for y in range(H):
            for x in range(SW): put(x,y,tuple(bg[y][:3]) if 0 else tuple(bg[y][:3]))
        for yy in range(h):
            for xx in range(A.width):
                if A.getpixel((xx,yy)):
                    for dx in(-1,0,1):
                        for dy in(-1,0,1): put(x0+xx+dx,y0+yy+dy,ol)
        for yy in range(h):
            k=yy/max(1,h-1);c=tuple(int(top[i]+(bot[i]-top[i])*k) for i in range(3))
            for xx in range(A.width):
                if A.getpixel((xx,yy)): put(x0+xx,y0+yy,c)
        t.save(rom)
def _txt(o,x0,y0,x1,y1,txt,ci,smax=10,smin=5):
    from name_gfx4 import mask
    size=smax;m=mask(txt,size)
    while (m.width>x1-x0+1 or m.height>y1-y0+1) and size>smin: size-=1;m=mask(txt,size)
    xs=x0+(x1-x0+1-m.width)//2;ys=y0+(y1-y0+1-m.height)//2
    for yy in range(m.height):
        for xx in range(m.width):
            if m.getpixel((xx,yy)): o.sp(xs+xx,ys+yy,ci)
def build28(rom):
    import objd
    from collections import Counter
    S={'pn001':'Humano','pn002':'Elfo','pn003':'Enano','pn004':'Gnomo','pn005':'Porkul','pp001':'Puntos bonus',
       'pr001':'Guerrero','pr002':'Mago','pr003':'Clerigo','pr004':'Ladron','pr005':'Obispo','pr006':'Samurai','pr007':'Alquimista','pr008':'Ranger'}
    for k,s in S.items():
        o=objd.Obj('data/eventui/ulcd/m_cmu_%s.5bg.lz7'%k);o.layout();W=o.nw*o.dim[0]*8
        R=max(x for x in range(W) for y in range(16) if o.gp(x,y))+1
        a,b=27,R-27
        for y in range(16):
            c=Counter(o.gp(x,y) for x in range(a,b) if 3<=o.gp(x,y)<=8);bg=c.most_common(1)[0][0] if c else 3
            for x in range(a,b): o.sp(x,y,bg)
        _txt(o,a+1,2,b-2,13,s,15,smax=11,smin=6);o.save(rom)
    for k,s in (('pi001','INIC.'),('pi002','REQ.')):
        o=objd.Obj('data/eventui/ulcd/m_cmu_%s.5bg.lz7'%k);o.layout()
        for y in range(8):
            for x in range(32): o.sp(x,y,0)
        _txt(o,0,0,31,7,s,15,smax=8,smin=5);o.save(rom)
    o=objd.Obj('data/eventui/ulcd/m_cmu_u001.5bg.lz7');o.layout()
    for y in range(93,106):
        for x in range(41,101): o.sp(x,y,7)
    _txt(o,42,94,99,105,'PARAMETROS',15,smax=10,smin=6);o.save(rom)
def build29(rom):
    t=Tx('data/title/op/op_bas_u000.5tx.lz7')
    inpaint(t,(95,66,116,78),lambda c:lum(c)>500,3)
    tiny(t,97,69,'INFO',t.near((255,255,255)))
    t.save(rom)

F35={'I':['111','010','010','010','111'],'N':['110','101','101','101','101'],'F':['111','100','110','100','100'],'O':['010','101','101','101','010'],'A':['010','101','111','101','101'],'Y':['101','101','010','010','010'],'U':['101','101','101','101','111'],'D':['110','101','101','101','110']}
def tiny(t,x0,y0,txt,col):
    x=x0
    for ch in txt:
        for r,row in enumerate(F35[ch]):
            for c,v in enumerate(row):
                if v=='1': t.s_(x+c,y0+r,col)
        x+=4
