"""HELP -> AYUDA en las pantallas superiores (status01/status02 BG, 5bg de 32x24 tiles)."""
import sys,struct;sys.path.insert(0,'/home/claude/tools')
import bgtop
from name_gfx10 import F35
NAMES=['data/status01/BG/status_u_bg01_%02d.5bg.lz7'%i for i in range(7)]+['data/status01/BG/status_u_bg04.5bg.lz7','data/status02/BG/status_u_bg03.5bg.lz7']
def clone_setpix(b):
    cache={}
    def count(t): return sum(1 for y in range(b.mh) for x in range(b.mw) if b.ent(x,y)&0x3ff==t)
    def nearest(pl,rgb):
        best=min(range(16),key=lambda i:sum((a-c)**2 for a,c in zip(b.pal[pl*16+i][:3],rgb)));return best
    def sp(X,Y,rgb):
        tx,ty=X//8,Y//8;e=b.ent(tx,ty);t=e&0x3ff;pl=e>>12
        if (tx,ty) not in cache and count(t)>1:
            raise RuntimeError('tile compartido %d %d'%(tx,ty))
        if False:
            n=b.ntile;b.ntile+=1
            tile=bytes(b.d[b.tp+t*32:b.tp+t*32+32])
            b.d[b.tp+n*32:b.tp+n*32]=tile
            tsz=struct.unpack_from('<I',b.d,b.body+16)[0]+32
            struct.pack_into('<I',b.d,b.body+16,tsz)
            struct.pack_into('<I',b.d,544,struct.unpack_from('<I',b.d,544)[0]+32)
            struct.pack_into('<I',b.d,8,len(b.d))
            struct.pack_into('<H',b.d,b.mp+2*(ty*b.mw+tx),(e&~0x3ff)|n);e=b.ent(tx,ty);t=n
        cache[(tx,ty)]=1
        x=X%8;y=Y%8
        if e&0x400:x=7-x
        if e&0x800:y=7-y
        i=nearest(pl,rgb)
        if sum((a-c)**2 for a,c in zip(b.pal[pl*16+i][:3],rgb))>2000 and tx>0:
            pl2=b.ent(tx-1,ty)>>12
            if pl2!=pl:
                for yy in range(8):
                    for xx in range(8):
                        o2=b.tp+t*32+yy*4+xx//2
                        v=(b.d[o2]>>(4*(xx&1)))&15;k=nearest(pl2,tuple(b.pal[pl*16+v][:3]))
                        b.d[o2]=(b.d[o2]&(0x0f if xx&1 else 0xf0))|(k<<(4*(xx&1)))
                e=(b.ent(tx,ty)&0x0fff)|(pl2<<12);struct.pack_into('<H',b.d,b.mp+2*(ty*b.mw+tx),e);pl=pl2;i=nearest(pl,rgb)
        o=b.tp+t*32+y*4+x//2
        if x&1: b.d[o]=(b.d[o]&0x0f)|(i<<4)
        else: b.d[o]=(b.d[o]&0xf0)|i
    return sp
def do(b):
    if sum(b.rgb(11,y) for y in range(181,188))[0] if False else not all(sum(b.rgb(11,y))==765 for y in range(181,188)): return False
    sp=clone_setpix(b)
    glyph=[(x,y) for y in range(181,188) for x in range(11,24) if sum(b.rgb(x,y))>=740]
    G=set(glyph);plan={}
    for (x,y) in glyph:
        c=None
        for dx in (1,2,3,4,-1,-2,-3):
            if (x+dx,y) not in G and 8<=x+dx<=31: c=b.rgb(x+dx,y);break
        plan[(x,y)]=c
    for (x,y),c in plan.items(): sp(x,y,c)
    x=9
    for ch in 'INFO':
        for r,row in enumerate(F35[ch]):
            for c,v in enumerate(row):
                if v=='1': sp(x+c,182+r,(255,255,255))
        x+=4
    return True
def build30(rom):
    n=0
    for nm in NAMES:
        b=bgtop.Bg(nm,rom)
        if do(b): b.save(rom);n+=1
    return n
if __name__=='__main__':
    import viewrom
    rom=bytearray(viewrom.use(sys.argv[1]));print(build30(rom));open(sys.argv[2],'wb').write(rom)

F35B={'O':['010','101','101','101','010'],'B':['110','101','110','101','110'],'J':['011','001','001','101','010'],'.':['000','000','000','000','010'],
'H':['101','101','111','101','101'],'A':['010','101','111','101','101'],'b':['100','100','110','101','110']}
def build31(rom):
    """Etiquetas Hab/Obj del menu de combate: letras 3x5 nitidas (1 px de trazo como el original)."""
    from gfx import Tx
    import romfs
    t0=Tx('data/battle/b_bas_u000.5tx.lz7')   # original: color de trazo
    dark=min({t0.g(x,y) for y in range(104,121) for x in range(46,96) if t0.g(x,y)},key=lambda i:sum(t0.pal[i][:3]))
    import viewrom
    t=Tx('data/battle/b_bas_u000.5tx.lz7')
    for y in range(103,122):
        for x in range(48,100): t.s_(x,y,0)
    def tiny(x0,y0,txt):
        x=x0
        for ch in txt:
            for r,row in enumerate(F35B[ch]):
                for c,v in enumerate(row):
                    if v=='1': t.s_(x+c,y0+r,dark)
            x+=4
    tiny(50,105,'HAB.');tiny(77,105,'OBJ.')
    t.save(rom)
