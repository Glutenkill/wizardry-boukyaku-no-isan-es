import sys;sys.path.insert(0,'/home/claude/tools')
from gfx import Tx
from PIL import Image,ImageDraw,ImageFont
SANS='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'
def mask(t,size,font=SANS):
    f=ImageFont.truetype(font,size);im=Image.new('L',(400,40),0);ImageDraw.Draw(im).text((0,0),t,font=f,fill=255)
    a=im.point(lambda v:255 if v>75 else 0);return a.crop(a.getbbox())
def draw(t,x0,y0,x1,y1,txt,fill,out=None,smax=10,smin=5,align='c',clear=None):
    """draw txt fitted in box [x0,x1]x[y0,y1] inclusive; clear: index to fill box first (None = set 0)"""
    if clear is not None:
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): t.s_(x,y,clear)
    pad=1 if out is not None else 0
    size=smax;m=mask(txt,size)
    while (m.width>x1-x0+1 or m.height>y1-y0+1-2*pad) and size>smin: size-=1;m=mask(txt,size)
    w,h=m.size
    xs=x0+(0 if align=='l' else (x1-x0+1-w)//2);ys=y0+pad+(y1-y0+1-2*pad-h)//2
    if out is not None:
        for yy in range(h):
            for xx in range(w):
                if m.getpixel((xx,yy)):
                    for dx in(-1,0,1):
                        for dy in(-1,0,1): t.s_(xs+xx+dx,ys+yy+dy,out)
    for yy in range(h):
        for xx in range(w):
            if m.getpixel((xx,yy)): t.s_(xs+xx,ys+yy,fill)
    return size
def zero(t,x0,y0,x1,y1): t.fill(x0,y0,x1+1,y1+1,0)
def build11(rom):
    t=Tx('data/eventui/c_bas_u000.5tx.lz7')
    # location name banners: transparent bg, light teal ink, dark outline
    L=[((0,160,104,176),'Taberna de Ishtar'),((0,177,90,192),'Tienda Modamas'),((2,193,66,205),'Posada'),((0,208,85,221),'Templo Kobati'),
       ((88,208,154,221),'Plaza Fertil'),((93,193,159,205),'Ascensor'),((97,225,173,238),'Entrada Laberinto')]
    for (a,b,c,d),s in L:
        zero(t,a,b,c,d);draw(t,a,b,c,d,s,137,49,smax=12)
    W=[((62,64,90,77),'Tiene'),((62,78,90,89),'Precio'),((62,93,89,104),'Nom.'),((96,79,144,89),'Identif.'),((55,110,108,123),'Cancelar'),
       ((216,96,238,106),'Ok')]
    for (a,b,c,d),s in W:
        zero(t,a,b,c,d);draw(t,a,b,c,d,s,254,5,smax=10)
    W2=[((168,143,222,152),'Obtenido'),((175,152,198,158),'Tiene'),((152,158,172,168),'Coger'),((176,160,198,171),'Salir'),((176,175,198,188),'Canje'),((176,191,199,204),'Volver')]
    for (a,b,c,d),s in W2:
        zero(t,a,b,c,d);draw(t,a,b,c,d,s,254,5,smax=10)
    # item-management plate
    t.clean2(106,146,169,157,170)
    draw(t,106,145,169,157,'Gestion objetos',t.near((235,240,255)),t.near((16,32,48)),smax=10)
    B=[((21,284,53,293),'Aceptar',54),((75,284,109,293),'Volver',110),((130,284,173,293),'Salir',174),((198,284,231,293),'Campar',230),((110,300,142,309),'Elegir',143)]
    for (a,b,c,d),s_,sx in B:
        t.clean2(a,b-1,c+1,d+2,sx)
        draw(t,a,b,c,d,s_,254,5,smax=10)
    zero(t,144,295,222,304);draw(t,144,295,222,304,'Sin espacio',254,5,smax=10)
    t.save(rom)
def wipe(t,x0,y0,x1,y1,hi=520,lo=230):
    ink={i for i,c in enumerate(t.pal) if i and (sum(c)>hi or sum(c)<lo)}
    t.erase(x0,y0,x1+1,y1+1,ink)
def build12(rom):
    t=Tx('data/camp/t_bas_u000.5tx.lz7')
    LT=t.near((200,232,250));DK=t.near((16,32,48))
    # big plates
    t.clean2(5,307,224,324,95)
    draw(t,7,308,88,323,'Estado',LT,DK,smax=14);draw(t,100,308,168,323,'Objetos',LT,DK,smax=14);draw(t,176,308,222,323,'Equipo',LT,DK,smax=14)
    t.clean2(6,331,110,349,62)
    draw(t,8,332,56,348,'Habilid.',LT,DK,smax=14);draw(t,64,332,108,348,'Formac.',LT,DK,smax=14)
    t.clean2(190,283,238,300,188)
    draw(t,192,284,236,299,'Hechizos',LT,DK,smax=14)
    # transparent labels (white ink, black outline)
    Z=[((81,80,123,91),'Mago'),((32,96,76,107),'Cambiar'),((80,96,123,107),'Alquimista'),((80,111,123,122),'Clerigo'),((80,127,104,139),'Quitar'),((80,144,104,154),'Ok'),
       ((16,168,72,178),'Fijar tipo'),((16,184,73,194),'Reactivos'),((17,216,65,228),'Campar')]
    for (a,b,c,d),s_ in Z:
        zero(t,a,b,c,d);draw(t,a,b,c,d,s_,254,5,smax=11)
    P=[((19,201,52,210),'Hab.'),((58,201,86,210),'Fijar'),((74,217,100,226),'Hech.'),((106,217,133,226),'Equipo'),((138,217,192,226),'Estado')]
    for (a,b,c,d),s_ in P:
        wipe(t,a,b,c,d);draw(t,a,b,c,d,s_,t.near((230,230,230)),t.near((16,24,16)),smax=9)
    W2=[((168,143,222,152),'Obtenido'),((175,152,198,158),'Tiene'),((152,158,172,168),'Coger'),((176,160,198,171),'Salir'),((176,175,198,188),'Canje'),((176,191,199,204),'Volver')]
    for (a,b,c,d),s_ in W2:
        zero(t,a,b,c,d);draw(t,a,b,c,d,s_,254,5,smax=10)
    t.clean2(106,146,169,157,170);draw(t,106,145,169,157,'Gestion objetos',t.near((235,240,255)),t.near((16,32,48)),smax=10)
    for (a,b,c,d),s_,sx in [((21,259,53,268),'Aceptar',54),((75,259,109,268),'Volver',110)]:
        t.clean2(a,b-1,c+1,d+2,sx);draw(t,a,b,c,d,s_,254,5,smax=10)
    t.save(rom)
def build13(rom):
    t=Tx('data/battle/b_bas_u000.5tx.lz7')
    for (a,b,c,d),s_ in [((128,55,166,66),'Atacar'),((168,55,191,67),'Magia'),((128,71,166,83),'Defender'),((168,71,191,83),'Huir')]:
        zero(t,a,b,c,d);draw(t,a,b,c,d,s_,12,None,smax=10,align='l')
    zero(t,48,104,96,121)
    draw(t,48,105,68,113,'Habil.',12,None,smax=9,align='l');draw(t,70,105,96,113,'Objetos',12,None,smax=9,align='l')
    zero(t,128,47,176,57);draw(t,128,47,176,57,'Reactivos',254,None,smax=9,align='l')
    for (a,b,c,d),s_,sx in [((21,131,53,141),'Aceptar',54),((76,131,109,141),'Volver',110),((128,131,172,141),'Auto',174),((192,131,236,141),'Sig. msj',238),
                            ]:
        t.clean2(a,b-1,c+1,d+2,sx);draw(t,a,b,c,d,s_,254,5,smax=10)
    for (a,b,c,d),s_ in [((32,148,48,158),'Ok'),((62,148,79,158),'Atr.')]:
        wipe(t,a,b,c,d);draw(t,a,b,c,d,s_,254,5,smax=9)
    for (a,b,c,d) in [(88,46,120,61),(130,116,158,125),(97,148,126,158),(153,148,182,158)]:
        wipe(t,a,b,c,d);draw(t,a,b,c,d,'RAPIDO',254,5,smax=9)
    t.save(rom)
def build14(rom):
    P={'data/eventui/c_bas_u000.5tx.lz7':(254,88,161,72),'data/camp/t_bas_u000.5tx.lz7':(255,77,169,50),'data/battle/b_bas_u000.5tx.lz7':(255,101,168,63)}
    for f,(W,O,G,DO) in P.items():
        t=Tx(f)
        for (a,b,c,d),txt,fl,ol in [((220,32,241,42),'Si',W,O),((220,49,241,59),'Si',G,DO),((220,63,250,77),'No',W,O),((220,80,250,94),'No',G,DO)]:
            zero(t,a,b,c,d);draw(t,a,b,c,d,txt,fl,None,smax=12,align='l')
        t.save(rom)
def bbox(t,r):
    a,b,c,d=r;px=[(x,y) for y in range(b,d+1) for x in range(a,c+1) if t.g(x,y)]
    xs=[p[0] for p in px];ys=[p[1] for p in px];return min(xs),min(ys),max(xs),max(ys)
def grad(t,r,txt,smax=16,noout=False):
    """replace glyphs in rect r by txt keeping per-row fill gradient + outline of original"""
    import collections
    x0,y0,x1,y1=bbox(t,r)
    lum=lambda i:sum(t.pal[i])
    rows=[]
    allc=collections.Counter(t.g(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1) if t.g(x,y))
    out=min(allc,key=lambda i:lum(i))
    for y in range(y0,y1+1):
        c=collections.Counter(t.g(x,y) for x in range(x0,x1+1) if t.g(x,y) and lum(t.g(x,y))>lum(out)+60)
        rows.append(max(c,key=lum) if c else (rows[-1] if rows else max(allc,key=lum)))
    zero(t,x0,y0,x1,y1) if noout else zero(t,x0-1,y0-1,x1+1,y1+1)
    H=y1-y0+1;W=x1-x0+1
    size=smax;m=mask(txt,size)
    while (m.width>W-2 or m.height>H-2) and size>5: size-=1;m=mask(txt,size)
    mw,mh=m.size;xs=x0+1+(W-2-mw)//2;ys=y0+1+(H-2-mh)//2
    for yy in range(mh):
        for xx in range(mw):
            if m.getpixel((xx,yy)) and not noout:
                for dx in(-1,0,1):
                    for dy in(-1,0,1): t.s_(xs+xx+dx,ys+yy+dy,out)
    for yy in range(mh):
        for xx in range(mw):
            if m.getpixel((xx,yy)):
                r_=min(H-1,max(0,(ys+yy-y0)));t.s_(xs+xx,ys+yy,rows[r_])
def build15(rom):
    t=Tx('data/title/ti_bas_u000.5tx.lz7')
    L=[((0,26,104,46),'NUEVA PARTIDA',0),((112,26,190,46),'OPCIONES',0),((3,70,100,90),'CONTINUAR',0),
       ((102,46,204,62),'NUEVA PARTIDA',0),((102,64,204,78),'CONTINUAR',0),((102,80,204,94),'OPCIONES',0),
       ((0,96,98,108),'NUEVA PARTIDA',1),((100,96,198,108),'CONTINUAR',1),((0,112,72,125),'OPCIONES',1),((0,128,132,146),'LOGROS',1),
       ((112,176,245,192),'LOGROS',0),((112,192,245,208),'LOGROS',0)]
    for r,s_,n in L: grad(t,r,s_,noout=bool(n))
    t.save(rom)
def build16(rom):
  for nm in ('data/title/t_bg_d_000.5tx.lz7','data/eventbg/t_bg_d_000.5tx.lz7','data/eventbg/t_bg_op_000.5tx.lz7','data/title/ti_bas_u000.5tx.lz7x'):
    if nm.endswith('x'): continue
def bbox(t,r):
    a,b,c,d=r;px=[(x,y) for y in range(b,d+1) for x in range(a,c+1) if t.g(x,y)]
    xs=[p[0] for p in px];ys=[p[1] for p in px];return min(xs),min(ys),max(xs),max(ys)
def grad(t,r,txt,smax=16,noout=False):
    """replace glyphs in rect r by txt keeping per-row fill gradient + outline of original"""
    import collections
    x0,y0,x1,y1=bbox(t,r)
    lum=lambda i:sum(t.pal[i])
    rows=[]
    allc=collections.Counter(t.g(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1) if t.g(x,y))
    out=min(allc,key=lambda i:lum(i))
    for y in range(y0,y1+1):
        c=collections.Counter(t.g(x,y) for x in range(x0,x1+1) if t.g(x,y) and lum(t.g(x,y))>lum(out)+60)
        rows.append(max(c,key=lum) if c else (rows[-1] if rows else max(allc,key=lum)))
    zero(t,x0,y0,x1,y1) if noout else zero(t,x0-1,y0-1,x1+1,y1+1)
    H=y1-y0+1;W=x1-x0+1
    size=smax;m=mask(txt,size)
    while (m.width>W-2 or m.height>H-2) and size>5: size-=1;m=mask(txt,size)
    mw,mh=m.size;xs=x0+1+(W-2-mw)//2;ys=y0+1+(H-2-mh)//2
    for yy in range(mh):
        for xx in range(mw):
            if m.getpixel((xx,yy)) and not noout:
                for dx in(-1,0,1):
                    for dy in(-1,0,1): t.s_(xs+xx+dx,ys+yy+dy,out)
    for yy in range(mh):
        for xx in range(mw):
            if m.getpixel((xx,yy)):
                r_=min(H-1,max(0,(ys+yy-y0)));t.s_(xs+xx,ys+yy,rows[r_])
def build15(rom):
    t=Tx('data/title/ti_bas_u000.5tx.lz7')
    L=[((0,26,104,46),'NUEVA PARTIDA',0),((112,26,190,46),'OPCIONES',0),((3,70,100,90),'CONTINUAR',0),
       ((102,46,204,62),'NUEVA PARTIDA',0),((102,64,204,78),'CONTINUAR',0),((102,80,204,94),'OPCIONES',0),
       ((0,96,98,108),'NUEVA PARTIDA',1),((100,96,198,108),'CONTINUAR',1),((0,112,72,125),'OPCIONES',1),((0,128,132,146),'LOGROS',1),
       ((112,176,245,192),'LOGROS',0),((112,192,245,208),'LOGROS',0)]
    for r,s_,n in L: grad(t,r,s_,noout=bool(n))
    t.save(rom)
def build16(rom):
  for nm in ('data/title/t_bg_d_000.5tx.lz7','data/eventbg/t_bg_d_000.5tx.lz7','data/eventbg/t_bg_op_000.5tx.lz7','data/title/ti_bas_u000.5tx.lz7x'):
    if nm.endswith('x'): continue
    t=Tx(nm)
    draw(t,120,177,253,188,'Traducción: Glutenkill',t.near((250,240,210)),t.near((30,15,5)),smax=9,align='r') if False else None
    size=9;m=mask('Traducción: Glutenkill',size)
    W=m.width;x0=254-W-1;y0=178
    for yy in range(m.height):
        for xx in range(W):
            if m.getpixel((xx,yy)):
                for dx in(-1,0,1):
                    for dy in(-1,0,1): t.s_(x0+xx+dx,y0+yy+dy,t.near((30,15,5)))
    for yy in range(m.height):
        for xx in range(W):
            if m.getpixel((xx,yy)): t.s_(x0+xx,y0+yy,t.near((250,240,210)))
    t.save(rom)
def brightest(t,r):
    a,b,c,d=r;return max({t.g(x,y) for y in range(b,d+1) for x in range(a,c+1) if t.g(x,y)},key=lambda i:sum(t.pal[i]))
def build17(rom):
    t=Tx('data/achievement/t_bas_u000.5tx.lz7')
    BR=94
    for (a,b,c,d),s_ in [((138,27,234,36),'Tiempo en mazmorra'),((59,56,139,66),'Mazmorra explorada'),((172,60,211,70),'Combates'),((92,91,181,102),'Monstruos derrotados'),
                         ((221,96,255,106),'Objetos'),((2,127,36,139),'Hallados'),((62,107,81,117),'veces'),((184,107,201,117),'uds.'),((58,143,69,153),'tip.')]:
        t.dark(a,b,c+1,d+1,400);draw(t,a,b,c,d,s_,BR,None,smax=10,align='l')
    for (a,b,c,d),s_ in [((100,27,134,37),'Aceptar'),((100,43,134,53),'Volver')]:
        wipe(t,a,b,c,d,600,0);draw(t,a,b,c,d,s_,255,53,smax=11)
    for (a,b,c,d),s_ in [((96,169,137,179),'Efecto extra'),((96,184,137,194),'Accion esp.')]:
        zero(t,a,b,c,d);draw(t,a,b,c,d,s_,147,None,smax=10,align='l')
    wipe(t,141,170,204,180,520,0);draw(t,141,170,204,180,'Llamar aliado',214,None,smax=10)
    for (a,b,c,d),s_,sx in [((82,127,208,139),'LOGROS',81),((86,150,168,163),'REGISTRO',231),((170,150,230,163),'CONSEJOS',231)]:
        F=brightest(t,(a,b,c,d));t.clean2(a-1,b-2,c+2,d+2,sx);draw(t,a,b,c,d,s_,F,None,smax=14)
    t.save(rom)
def gold_gp(t,r):
    a,b,c,d=r;G=brightest(t,r)
    ink={i for i,cc in enumerate(t.pal) if i and sum(cc)>200 and i!=0}
    t.erase(a,b,c+1,d+1,ink)
    for dx,dy in((1,1),):
        pass
    draw(t,a,b,c,d,'MO',G,None,smax=14)
def build18(rom):
    t=Tx('data/eventui/c_bas_u000.5tx.lz7')
    grad(t,(108,18,126,30),'Nv',smax=12)
    wipe(t,65,50,92,59,500,0);draw(t,65,50,92,59,'Sig.',254,None,smax=10)
    zero(t,80,31,93,39);draw(t,80,32,93,38,'MO',254,None,smax=8,align='l')
    gold_gp(t,(216,262,238,277))
    t.save(rom)
    t=Tx('data/camp/t_bas_u000.5tx.lz7')
    gold_gp(t,(216,240,238,254))
    t.save(rom)
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read());build11(rom);build12(rom);build13(rom);build14(rom);build15(rom);build16(rom);build17(rom);open(sys.argv[2],'wb').write(rom)
