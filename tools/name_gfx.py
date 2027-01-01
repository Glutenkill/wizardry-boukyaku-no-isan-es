import sys;sys.path.insert(0,'/home/claude/tools')
from gfx import *
def build(rom):
    t=Tx('data/eventui/m_chu_000.5tx.lz7')
    L=t.pal and 0x6b
    def lab(rect,x,y,s):
        t.erase(*rect,(1,0x6b,0x62))
        t.text(x+1,y+1,s,1);t.text(x,y,s,0x6b)
    lab((48,117,76,130),54,120,'HIRA')
    lab((94,117,122,130),100,120,'KATA')
    lab((134,117,166,130),144,120,'ABC')
    t.erase(176,117,192,130,(1,0x6b,0x62))
    t.text(188,121,'a',1);t.text(187,120,'a',0x6b)
    lab((28,103,56,115),32,104,'bc')
    lab((74,103,100,115),80,104,'SIM')
    # header
    t.fill(104,56,168,73,0)
    t.big(106,58,'NOMBRE',226,6,12)
    # bottom buttons
    for (x0,x1,txt) in [(118,142,'Entra'),(158,182,'Atras'),(217,241,'OK')]:
        t.clean2(x0,236,x1,254,143)
        t.text(x0+3,242,txt,255)
    # experiment: selected-tab labels
    t.fill(52,14,90,56,0)
    for i,(s_,x_) in enumerate([('HIRA',64),('KATA',64),('ABC',62),('abc',62),('SIM',56)]): t.text(x_,16+8*i,s_,255)
    t.save(rom)
if __name__=='__main__':
    import shutil
    from rompatch import *
    rom=bytearray(open('/home/claude/work/out/Wizardry_ES_prueba_v29.nds','rb').read());build(rom)
    open('/home/claude/work/out/T_g1.nds','wb').write(rom)
    t=Tx('data/eventui/m_chu_000.5tx.lz7')

def build2(rom):
    t=Tx('data/eventui/m_chu_001.5tx.lz7')
    F=t.near((205,230,245));O=t.near((16,24,32));W=255
    def hdr(rect,x,y,s,size=11):
        t.fill(*rect,0);t.big(x,y,s,F,O,size)
    hdr((57,65,121,80),60,67,'RAZA')
    hdr((127,65,195,80),134,67,'CLASE')
    hdr((40,81,170,97),44,83,'SEXO Y ASPECTO',10)
    hdr((30,98,160,113),38,100,'PUNTOS BONUS',10)
    t.fill(62,14,149,28,0);t.text(64,17,'PUNTOS BONUS',1);t.text(63,16,'PUNTOS BONUS',W)
    t.fill(230,14,254,27,0);t.text(232,17,'RESTO',1);t.text(231,16,'RESTO',W)
    for (r,s_,c) in [((218,30,252,45),'SI',130),((218,47,252,62),'SI',97),((216,62,254,75),'NO',130),((216,75,254,92),'NO',97)]:
        t.fill(*r,0);x_=r[0]+(r[2]-r[0]-7)//2;t.text(x_+1,r[1]+5,s_,5);t.text(x_,r[1]+4,s_,c)
    for (r,s_,sx) in [((20,128,52,143),'Aceptar',52),((74,128,109,143),'Volver',110),((22,146,75,159),'Aspecto',20)]:
        t.clean3(*r);t.text(r[0]+3,r[1]+5,s_,W)
    t.save(rom)
if __name__=='__main__':
    rom=bytearray(open('/home/claude/work/out/Wizardry_ES_prueba_v29.nds','rb').read());build(rom);build2(rom)
    open('/home/claude/work/out/T_g1.nds','wb').write(rom)
    t=Tx('data/eventui/m_chu_001.5tx.lz7')

def build3(rom):
    t=Tx('data/battle/b_bas_u000.5tx.lz7');W=255
    for (r,s_,c) in [((218,30,252,45),'SI',130),((218,47,252,62),'SI',97),((216,62,254,75),'NO',130),((216,75,254,92),'NO',97)]:
        t.fill(*r,0);x_=r[0]+(r[2]-r[0]-7)//2;t.text(x_+1,r[1]+5,s_,5);t.text(x_,r[1]+4,s_,c)
    for (r,s_,dx) in [((126,46,178,57),'OBJ. POSEIDOS',0),((126,57,147,66),'LUCHA',0),((166,57,196,66),'MAGIA',0),((126,72,166,82),'DEFENDER',0),((166,72,196,84),'HUIR',0)]:
        t.fill(*r,0);t.text(r[0]+dx+1,r[1]+2,s_,1);t.text(r[0]+dx,r[1]+1,s_,W)
    for (r,s_,sx) in [((20,128,52,143),'Aceptar',52),((74,128,109,143),'Volver',110),((127,128,173,143),'Auto',169),((189,128,239,143),'Texto',239)]:
        t.clean3(*r);t.text(r[0]+3,r[1]+5,s_,W)
    t.clean3(30,146,52,158);t.text(33,149,'OK',W)
    t.clean3(63,146,79,158);t.text(66,149,'ESC',W)
    t.save(rom)

def build4(rom):
    t=Tx('data/camp/t_bas_u000.5tx.lz7');W=255
    def tr(r,s,dx=1,dy=2):   # transparent bg small white text
        t.fill(*r,0);t.text(r[0]+dx+1,r[1]+dy+1,s,1);t.text(r[0]+dx,r[1]+dy,s,W)
    def bar(r,s,big=False,size=9,dx=2,sx=None):
        if sx: t.clean2(*r,sx)
        else: t.clean3(*r)
        if big:
            t.big(r[0]+dx,r[1]+1,s,W,None,size)
        else: t.text(r[0]+dx,r[1]+(r[3]-r[1]-5)//2,s,W)
    for r,s in [((79,79,121,90),'MAGO'),((32,95,77,107),'CAMBIAR'),((80,95,120,107),'ALQUIM.'),((80,112,119,124),'CLERIGO'),((80,127,104,139),'QUITAR'),
                ((79,142,104,154),'OK'),((151,160,174,170),'COGER'),((175,160,197,170),'FIN'),((175,175,197,187),'CAMBIO'),((175,191,197,203),'VOLVER'),
                ((16,168,74,180),'SET TIPO'),((16,183,75,195),'REACTIVOS')]: tr(r,s)
    t.fill(168,143,221,160,0)
    for i,s in enumerate(['OBJ.OBTEN.','POSEIDOS']): t.text(169,145+i*7+1,s,1);t.text(168,145+i*7,s,W)
    bar((106,142,163,155),'ORDENAR')
    bar((19,201,52,211),'HABIL.');bar((58,201,86,211),'SET')
    bar((74,217,100,228),'MAGIA');bar((106,217,134,228),'EQUIPO');bar((139,217,192,228),'ESTADO')
    # campamento label (cyan)
    F=t.near((170,210,235));O=t.near((16,40,60))
    t.fill(18,215,67,229,0);t.big(20,217,'CAMPAM.',F,O,9)
    # big headers
    bar((190,284,240,299),'MAGIA',True,10,6,sx=188)
    bar((7,309,96,324),'ESTADO',True,10,sx=98);bar((100,309,172,324),'OBJETOS',True,10,sx=98);bar((176,309,222,324),'EQUIPO',True,10,sx=98)
    bar((6,333,62,348),'HABILIDAD',True,9,sx=108);bar((64,333,106,348),'FORMAC.',True,9,sx=108)
    for (r,s_) in [((20,257,53,270),'Aceptar'),((72,257,110,270),'Volver')]:
        t.clean3(*r);t.text(r[0]+3,r[1]+4,s_,W)
    for (r,s_,c) in [((218,30,252,45),'SI',130),((218,47,252,62),'SI',97),((216,62,254,75),'NO',130),((216,75,254,92),'NO',97)]:
        t.fill(*r,0);x_=r[0]+(r[2]-r[0]-7)//2;t.text(x_+1,r[1]+5,s_,5);t.text(x_,r[1]+4,s_,c)
    t.save(rom)

def build5(rom):
    W=255
    t=Tx('data/title/op/op_bas_u000.5tx.lz7')
    def tr(r,s,col=W,dx=0,dy=2,sh=1):
        t.fill(*r,0);
        if sh:t.text(r[0]+dx+1,r[1]+dy+1,s,sh)
        t.text(r[0]+dx,r[1]+dy,s,col)
    lt=t.near((240,240,240));
    # small white labels on transparent
    for r,s in [((105,1,149,14),'SONIDO'),((152,1,197,14),'CONTROLES'),((201,1,246,14),'RESTAURAR'),((105,16,199,29),'VEL. DE MENSAJES'),((200,16,248,29),'MUSICA'),((105,31,190,44),'MOSTRAR PERSONAJE'),((200,36,237,49),'EFECTOS')]:
        tr(r,s,lt,sh=5)
    # OPTION big + headers
    F=t.near((200,240,200));O=t.near((16,70,30))
    t.fill(150,64,230,82,0);t.big(154,66,'OPCIONES',F,O,12)
    t.fill(86,81,155,99,0);t.big(90,83,'SONIDO',F,O,12)
    t.fill(158,81,230,99,0);t.big(162,83,'CONTROLES',F,O,11)
    t.fill(118,99,165,107,0);t.text(120,101,'lento',W);t.text(146,101,'alto',W)
    # hyouji button
    Y=t.near((255,200,40));t.fill(102,50,152,61,0);t.big(110,51,'VER',Y,t.near((60,40,0)),10)
    for (r,s_) in [((15,130,45,141),'OK'),((45,130,63,141),'ESC'),((83,129,118,142),'Volver')]:
        t.clean3(*r);t.text(r[0]+2,r[1]+4,s_,W)
    t.save(rom)
    t=Tx('data/achievement/t_bas_u000.5tx.lz7')
    brown=t.near((80,55,30))
    def pr(r,s):
        t.dark(*r);t.text(r[0]+2,r[1]+(r[3]-r[1]-5)//2,s,brown)
    for r,s in [((140,27,232,39),'TIEMPO DE EXPLORACION'),((58,56,140,67),'MAZMORRAS COMPLETADAS'),((170,59,214,70),'COMBATES'),((90,90,184,102),'MONSTRUOS DERROTADOS'),((216,94,248,105),'OBJETOS'),((64,105,77,117),'X'),((188,106,201,117),'UD'),((56,144,70,154),'TIP')]:
        pr(r,s)
    for (r,s_) in [((98,26,135,37),'Aceptar'),((98,42,135,53),'Volver')]:
        t.clean3(*r);t.text(r[0]+3,r[1]+3,s_,W)
    t.save(rom)

def build6(rom):
    W=255;t=Tx('data/achievement/t_bas_u000.5tx.lz7')
    lav=t.near((225,215,240))
    def spaced(x,y,s,size,gap):
        for ch in s:
            w,h=t.big(x,y,ch,lav,None,size);x+=w+gap
    t.outl(82,125,207,142);spaced(92,127,'LOGROS',12,10)
    t.outl(84,146,172,167);spaced(90,148,'REGISTRO',11,2)
    Y=t.near((210,170,60))
    for r,s in [((96,168,138,180),'Efectos'),((96,181,138,195),'Acciones')]:
        t.fill(*r,0);t.text(r[0]+1,r[1]+3,s,Y)
    t.clean3(146,168,198,184,400);t.text(150,173,'Llamar aliado',lav)
    #発見数 fragment
    t.dark(0,126,34,139);t.text(1,130,'TOTAL',t.near((80,55,30)))
    t.save(rom)

TW={1:['Llama Doble  Hielo Doble','Chispa Doble  Colmillo Gemelo'],2:['Hielo Llameante','Fuego Chispeante'],3:['Trueno Gelido','Golpe Arrollador'],4:['Cortador Venenoso','Asalto Rapido'],
5:['Duelo Mortal','Mil Flores  Aroma de Nieve'],6:['Alas Rojas','Hielo Perfecto'],7:['Rayo Encadenado','Rayo Celestial'],8:['Guadana Infernal  Rio de Sangre','Popurri Encantado'],
9:['Explosion Nuclear','Rayo Eterno'],10:['Golpe Poderoso','Tormenta Infernal'],11:['Relampago Esferico','Reventon']}
def build7(rom):
    for i,(l1,l2) in TW.items():
        t=Tx(f'data/battle/c/b_co_tw{i:03d}.5tx.lz7')
        F=t.near((205,240,250));O=t.near((14,60,75))
        t.fill(0,0,t.w,t.h,0)
        for k,l in enumerate((l1,l2)):
            size=13
            while t.bigw(l,size,'DejaVuSans-BoldOblique')>248 and size>8: size-=1
            w=t.bigw(l,size,'DejaVuSans-BoldOblique')
            t.big((t.w-w)//2,2+k*13,l,F,O,size,'DejaVuSans-BoldOblique')
        t.save(rom)
