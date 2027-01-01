import sys;sys.path.insert(0,'/home/claude/tools')
import gfx
from PIL import Image
def atlas(name,out,sc=3,crop=None):
    t=gfx.Tx(name);im=Image.new('RGBA',(t.w,t.h));px=im.load()
    for y in range(t.h):
        for x in range(t.w):
            v=t.g(x,y);px[x,y]=t.pal[v]+((0,) if v==0 else (255,))
    bg=Image.new('RGBA',im.size,(60,0,60,255));bg.alpha_composite(im)
    if crop: bg=bg.crop(crop)
    bg.resize((bg.width*sc,bg.height*sc),0).save(out);print(out,t.w,t.h)
if __name__=='__main__':
    atlas(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 3)
