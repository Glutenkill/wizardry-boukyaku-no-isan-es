import sys;sys.path.insert(0,'/home/claude/tools')
import gfx
from PIL import Image,ImageDraw
def atlas(name,out,box,sc=4):
    t=gfx.Tx(name);x0,y0,x1,y1=box
    im=Image.new('RGBA',(x1-x0,y1-y0),(60,0,60,255))
    for y in range(y0,y1):
        for x in range(x0,x1):
            if x<t.w and y<t.h:
                v=t.g(x,y)
                if v: im.putpixel((x-x0,y-y0),t.pal[v]+(255,))
    im=im.resize((im.width*sc,im.height*sc),0);d=ImageDraw.Draw(im)
    for x in range((x0//16+1)*16,x1,16): d.line([(x-x0)*sc,0,(x-x0)*sc,6],fill=(255,255,0));d.text(((x-x0)*sc+2,6),str(x),fill=(255,255,0))
    for y in range((y0//16+1)*16,y1,16): d.line([0,(y-y0)*sc,6,(y-y0)*sc],fill=(255,255,0));d.text((8,(y-y0)*sc-5),str(y),fill=(255,255,0))
    im.save(out)
if __name__=='__main__':
    a=sys.argv;atlas(a[1],a[2],tuple(map(int,a[3:7])),int(a[7]) if len(a)>7 else 4)
