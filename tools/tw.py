import sys,struct;sys.path.insert(0,'/home/claude/tools')
import romfs,nimg
from PIL import Image
def load(n):
    d=bytearray(romfs.get(n));b=nimg.blocks(d);p=b['IMGE'][0][0];pal=nimg.pal_list(d,b)
    w,h=struct.unpack_from('<HH',d,p+12);return d,p+20,pal,w,h
def render(n):
    d,o,pal,w,h=load(n);im=Image.new('RGBA',(w,h))
    for y in range(h):
        for x in range(w):
            v=d[o+(y*w+x)//2];v=(v>>4) if x&1 else v&15
            im.putpixel((x,y),pal[v]+((0,) if v==0 else (255,)))
    return im
if __name__=='__main__':
    ns=sorted(n for n in romfs.F if 'b_co_tw' in n);ims=[render(n) for n in ns]
    S=Image.new('RGBA',(256*2+10,sum(i.height+4 for i in ims[::2])+10),(60,0,60,255))
    y=0
    for k in range(0,len(ims),2):
        S.alpha_composite(ims[k],(0,y))
        if k+1<len(ims): S.alpha_composite(ims[k+1],(266,y))
        y+=max(i.height for i in ims[k:k+2])+4
    S.resize((S.width*2,S.height*2),0).save('/home/claude/tw_all.png');print(S.size,[i.size for i in ims])
