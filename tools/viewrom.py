import sys;sys.path.insert(0,'/home/claude/tools')
import romfs
from rompatch import get_dec
def use(path):
    rom=open(path,'rb').read()
    romfs.get=lambda n,raw=False:get_dec(rom,n)
    return rom
def render(n,out,sc=3,box=None,bg=(60,0,60,255)):
    import gfx
    from PIL import Image
    t=gfx.Tx(n);x0,y0,x1,y1=box or (0,0,t.w,t.h)
    im=Image.new('RGBA',(x1-x0,y1-y0),bg)
    for y in range(y0,y1):
        for x in range(x0,x1):
            i=t.g(x,y)
            if i: im.putpixel((x-x0,y-y0),tuple(t.pal[i][:3])+(255,))
    im.resize(((x1-x0)*sc,(y1-y0)*sc),0).save(out)
