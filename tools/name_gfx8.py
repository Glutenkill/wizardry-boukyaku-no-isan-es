import sys;sys.path.insert(0,'/home/claude/tools')
import numpy as np,cv2,collections
from gfx import Tx
from name_gfx4 import draw,mask
def rgbimg(t):
    a=np.zeros((t.h,t.w,3),np.uint8)
    pal=np.array([c[:3] for c in t.pal],np.uint8);arr=np.frombuffer(bytes(t.d[t.off:t.off+t.w*t.h]),np.uint8).reshape(t.h,t.w)
    return pal[arr],pal
def inpaint(t,rect,pred=None,rad=4):
    x0,y0,x1,y1=rect  # inclusive
    im,pal=rgbimg(t);m=np.zeros((t.h,t.w),np.uint8)
    if pred is None: m[y0:y1+1,x0:x1+1]=255
    else:
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if pred(t.pal[t.g(x,y)]): m[y,x]=255
        m=cv2.dilate(m,np.ones((3,3),np.uint8))
    out=cv2.inpaint(im,m,rad,cv2.INPAINT_TELEA)
    for y in range(y0-1,y1+2):
        for x in range(x0-1,x1+2):
            if 0<=y<t.h and 0<=x<t.w and m[y,x]:
                c=out[y,x].astype(int);k=min(range(1,len(pal)),key=lambda i:((pal[i].astype(int)-c)**2).sum());t.s_(x,y,k)
def rowerase(t,rect,th=70,ref=None):
    x0,y0,x1,y1=rect
    for y in range(y0,y1+1):
        c=collections.Counter(t.g(x,y) for x in (range(ref[0],ref[1]+1) if ref else range(x0,x1+1)));m=c.most_common(1)[0][0];mc=t.pal[m]
        for x in range(x0,x1+1):
            v=t.g(x,y)
            if sum(abs(a-b) for a,b in zip(t.pal[v][:3],mc[:3]))>th: t.s_(x,y,m)
def pick(t,rect,f):
    x0,y0,x1,y1=rect
    return max((t.g(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1)),key=lambda v:f(t.pal[v]) if v else -1e9)
lum=lambda c:sum(c[:3])
def build22(rom):
    # 01 camp
    t=Tx('data/eventbg/bg_help01.5tx.lz7')
    col=pick(t,(10,3,53,15),lum);inpaint(t,(10,2,53,15),lambda c:lum(c)>300);draw(t,10,3,54,15,'Campar',col,None,smax=11)
    pink=pick(t,(92,50,126,69),lambda c:c[0]-c[1]);inpaint(t,(90,48,127,71),lambda c:(c[0]-c[1]>100 or lum(c)<90));draw(t,91,51,127,69,'Frente',pink,t.near((10,10,10)),smax=12)
    blue=pick(t,(92,98,126,117),lambda c:c[2]-c[0]);inpaint(t,(90,96,127,119),lambda c:(c[2]-c[0]>60 or lum(c)<90));draw(t,91,99,127,117,'Atras',blue,t.near((10,10,10)),smax=12)
    t.save(rom)
    # 02 battle
    t=Tx('data/eventbg/bg_help02.5tx.lz7')
    w=pick(t,(66,2,150,12),lum)
    inpaint(t,(63,1,157,13),lambda c:lum(c)>400);draw(t,64,2,157,12,'Humanoide',w,None,smax=11,align='l')
    inpaint(t,(63,15,110,26),lambda c:lum(c)>400);draw(t,64,16,110,25,'Kobold',w,None,smax=11,align='l')
    k=t.near((10,10,10));inpaint(t,(25,52,65,65),lambda c:lum(c)<120);draw(t,26,53,64,64,'Atacar',k,None,smax=11,align='l')
    t.save(rom)
    # 03 cofre
    t=Tx('data/eventbg/bg_help03.5tx.lz7')
    W=t.near((250,250,250))
    inpaint(t,(8,8,128,19),lambda c:lum(c)>120);draw(t,8,8,128,19,'Un cofre! Que hacemos?',W,None,smax=10,align='l')
    for (a,b),s_ in (((83,98),'Buscar'),((99,114),'Desarmar'),((115,130),'Abrir'),((131,148),'Salir')):
        inpaint(t,(8,a,70,b),lambda c:lum(c)>100);draw(t,8,a+1,62,b-1,s_,W,None,smax=10,align='l')
    rowerase(t,(8,67,60,82),90,(48,56));draw(t,8,68,62,81,'Examinar',W,None,smax=10,align='l')
    t.save(rom)
    # combo banner real
    t=Tx('data/battle/c/b_new_coc_001.5tx.lz7')
    Wh=t.near((255,255,255));pu=t.near((110,50,160))
    inpaint(t,(52,60,208,86),lambda c:lum(c)>330,4);draw(t,54,62,206,84,'Combo activado!',Wh,pu,smax=20,smin=9)
    inpaint(t,(4,114,152,143),lambda c:lum(c)>330,4);draw(t,6,116,150,141,'Combo activado!',Wh,pu,smax=20,smin=9)
    li=t.near((190,150,220));rowerase(t,(68,93,112,104),60,(113,116));draw(t,70,94,111,104,'Listo?',li,None,smax=10,align='l')
    t.save(rom)
    # 06 combo banner
    t=Tx('data/eventbg/bg_help06.5tx.lz7')
    bl=t.near((41,180,230));ye=t.near((255,240,0));bk=t.near((8,8,8))
    def txtpx(c):
        r,g,b=c[:3]
        return (b>180 and r<120) or (r>235 and g>235 and b>200) or (r>230 and g>220 and b<90) or (r+g+b<70)
    inpaint(t,(40,70,214,100),txtpx,5);inpaint(t,(94,100,156,124),txtpx,5)
    draw(t,42,72,212,97,'Ataque combinado',bl,bk,smax=22,smin=10)
    draw(t,96,100,154,123,'activado!',ye,bk,smax=22,smin=10)
    t.save(rom)
    # 07 espera
    t=Tx('data/eventbg/bg_help07.5tx.lz7')
    wh=t.g(5,5);br=pick(t,(10,85,120,170),lambda c:-lum(c))
    for y in range(40,182):
        for x in range(5,131):
            if t.g(x,y)!=wh: t.s_(x,y,wh)
    for (a,b),s in (((80,100),'Un momento,'),((102,124),'por favor'),((126,148),'Tutorial 7'),((150,178),'en espera')):
        draw(t,6,a,124,b,s,br,None,smax=22,smin=8)
    draw(t,84,42,145,62,'...Bien!!',br,None,smax=16)
    t.save(rom)
    # 04/05 tienda
    for i,(rows,desc,req) in ((4,(['Matamuertos 1','Kirijutsu 1','Golpe veloz 1','Potenciar hielo 1','Maestro escudo 1','Encantar hielo'],'Nv1 Pasiva  Aum.7  Lo3','Req: ninguna')),
                              (5,(['Bola de fuego','Dormir','Armadura propia','Absorbedor','Toque glacial','Muro de fuego'],'Nv1 Hechizo de mago','Aprendes 「Bola de Fuego」.'))):
        t=Tx('data/eventbg/bg_help%02d.5tx.lz7'%i)
        hd=pick(t,(34,7,122,18),lambda c:c[1]+c[2]-c[0]);inpaint(t,(32,5,123,19),lambda c:lum(c)>200)
        draw(t,34,6,122,19,'Tienda Modamas',hd,t.near((0,20,20)),smax=12)
        for (a,b,c_,d),s in (((16,32,42,45),'Nombre'),((158,32,184,45),'Precio'),((214,32,240,45),'Tiene')):
            cc=pick(t,(a,b,c_,d),lum);inpaint(t,(a,b,c_,d),lambda c:lum(c)>250);draw(t,a,b,c_+2,d,s,cc,None,smax=10,align='l')
        for r,nm in enumerate(rows):
            y=48+r*15;cc=pick(t,(32,y,125,y+12),lum);rowerase(t,(32,y,125,y+12),45,(128,150));draw(t,32,y+1,125,y+12,nm,cc,None,smax=11,align='l')
        L=[((20,146,180,156),'Nv1 Pasiva   +7   Ro3'),((20,161,180,170),'Requisito: ninguno')] if i==4 else [((20,146,250,156),'Nv1 Hechizo de mago'),((20,161,250,170),'Puedes aprender Bola de fuego.'),((20,176,196,186),'Mago 1   Cleri 1   Guer 1')]
        for rc,txt in L:
            cc=pick(t,rc,lum);rowerase(t,rc,60,(rc[2]-12,rc[2]));draw(t,rc[0],rc[1],rc[2],rc[3],txt,cc,None,smax=10,align='l')
        t.save(rom)
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read());build22(rom);open(sys.argv[2],'wb').write(rom)
