import sys;sys.path.insert(0,'/home/claude/tools')
import romfs,nimg,objd
from PIL import Image,ImageDraw
def render(n):
    d=romfs.get(n)
    try:
        b=nimg.blocks(d)
        if 'IMGE' in b: r=nimg.render_tx(d)
        elif 'OBJD' in b: r=objd.Obj(n).render()
        elif 'BGDT' in b: r=nimg.render_bg(d)
        else: return None
        return r[0] if isinstance(r,tuple) else r
    except Exception as e: return None
def sheet(prefix,out,maxn=80,W=1200,sub=None):
    names=[n for n in sorted(romfs.F) if n.startswith(prefix) and (n.endswith('5tx.lz7') or n.endswith('5bg.lz7')) and (sub is None or sub in n)][:maxn]
    items=[];bad=[]
    for n in names:
        im=render(n)
        if im is None or im.width>W: bad.append(n);continue
        items.append((n,im))
    pos=[];x=y=rh=0
    for n,im in items:
        if x+im.width>W: x=0;y+=rh+12;rh=0
        pos.append((n,im,x,y));x+=im.width+6;rh=max(rh,im.height)
    s=Image.new('RGBA',(W,y+rh+12),(30,0,30,255));dr=ImageDraw.Draw(s)
    for n,im,x,y in pos:
        s.paste(im,(x,y+10),im);dr.text((x,y),n.split('/')[-1][:16],fill=(255,255,0,255))
    s.save(out);print(prefix,len(items),'bad',bad[:5],s.size)
