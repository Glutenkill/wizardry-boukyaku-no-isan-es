"""5bg de pantalla superior (status_u_bg*): mapa 32x24 u16 + tiles 4bpp. Cabecera 20 bytes."""
import sys,struct;sys.path.insert(0,'/home/claude/tools')
import romfs,nimg
from PIL import Image
class Bg:
    def __init__(s,name,rom=None):
        s.name=name
        import rompatch
        s.d=bytearray(rompatch.get_dec(rom,name) if rom is not None else romfs.get(name))
        b=nimg.blocks(s.d);s.pal=nimg.pal_list(s.d,b);p,sz=b['BGDT'][0]
        s.body=p+8;h=struct.unpack_from('<HHHHHHI',s.d,s.body+4)
        s.mw,s.mh=h[2],h[3];s.msz=struct.unpack_from('<I',s.d,s.body+4)[0] if False else s.mw*s.mh*2
        s.mp=s.body+20;s.tp=s.mp+s.msz;s.ntile=(sz-8-20-s.msz)//32
    def ent(s,tx,ty): return struct.unpack_from('<H',s.d,s.mp+2*(ty*s.mw+tx))[0]
    def tilepx(s,t,x,y):
        return (s.d[s.tp+t*32+y*4+x//2]>>(4*(x&1)))&15
    def px(s,X,Y):
        e=s.ent(X//8,Y//8);t=e&0x3ff;pl=e>>12;x=X%8;y=Y%8
        if e&0x400:x=7-x
        if e&0x800:y=7-y
        return s.tilepx(t,x,y),pl
    def rgb(s,X,Y):
        v,pl=s.px(X,Y);return tuple(s.pal[pl*16+v][:3])
    def render(s):
        im=Image.new('RGB',(s.mw*8,s.mh*8))
        for Y in range(s.mh*8):
            for X in range(s.mw*8): im.putpixel((X,Y),s.rgb(X,Y))
        return im
    def save(s,rom):
        import rompatch;rompatch.put_file(rom,s.name,bytes(s.d))
