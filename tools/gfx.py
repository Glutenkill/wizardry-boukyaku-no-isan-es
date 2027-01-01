import sys,struct,collections;sys.path.insert(0,'/home/claude/tools')
import romfs,nimg
from PIL import Image,ImageDraw,ImageFont
# 3x5 pixel font (row strings, # = on)
G={
'A':'.#.|#.#|###|#.#|#.#','B':'##.|#.#|##.|#.#|##.','C':'.##|#..|#..|#..|.##','D':'##.|#.#|#.#|#.#|##.',
'E':'###|#..|##.|#..|###','F':'###|#..|##.|#..|#..','G':'.##|#..|#.#|#.#|.##','H':'#.#|#.#|###|#.#|#.#',
'I':'###|.#.|.#.|.#.|###','J':'..#|..#|..#|#.#|.#.','K':'#.#|#.#|##.|#.#|#.#','L':'#..|#..|#..|#..|###',
'M':'#.#|###|###|#.#|#.#','N':'##.|#.#|#.#|#.#|#.#','O':'.#.|#.#|#.#|#.#|.#.','P':'##.|#.#|##.|#..|#..',
'Q':'.#.|#.#|#.#|##.|.##','R':'##.|#.#|##.|#.#|#.#','S':'.##|#..|.#.|..#|##.','T':'###|.#.|.#.|.#.|.#.',
'U':'#.#|#.#|#.#|#.#|###','V':'#.#|#.#|#.#|#.#|.#.','W':'#.#|#.#|###|###|#.#','X':'#.#|#.#|.#.|#.#|#.#',
'Y':'#.#|#.#|.#.|.#.|.#.','Z':'###|..#|.#.|#..|###',
'a':'.##|#.#|#.#|.##|...','b':'#..|##.|#.#|#.#|##.','c':'.##|#..|#..|.##|...',
' ':'...|...|...|...|...','!':'.#.|.#.|.#.|...|.#.','?':'##.|..#|.#.|...|.#.','.':'...|...|...|...|.#.',
'#':'#.#|###|#.#|###|#.#','0':'###|#.#|#.#|#.#|###','1':'.#.|##.|.#.|.#.|###',':':'...|.#.|...|.#.|...','-':'...|...|###|...|...',
}
def glyph(c):
    g=G.get(c) or G.get(c.upper())
    return [r for r in g.split('|')]
def text_w(s): return sum(4 for _ in s)-1
class Tx:
    def __init__(s,name):
        s.name=name;s.d=bytearray(romfs.get(name));b=nimg.blocks(s.d)
        p,_=b['IMGE'][0];s.off=p+20
        s.w,s.h=struct.unpack_from('<HH',s.d,p+12);s.h=struct.unpack_from('<I',s.d,p+16)[0]//s.w;s.pal=nimg.pal_list(s.d,b)
    def g(s,x,y): return s.d[s.off+y*s.w+x]
    def s_(s,x,y,v):
        if 0<=x<s.w and 0<=y<s.h: s.d[s.off+y*s.w+x]=v
    def near(s,rgb):
        return min(range(len(s.pal)),key=lambda i:sum((a-b)**2 for a,b in zip(s.pal[i],rgb)) if i else 1e9)
    def erase(s,x0,y0,x1,y1,ink):
        """replace pixels with value ink by row mode of remaining pixels in rect"""
        for y in range(y0,y1):
            ink_=ink if isinstance(ink,(set,tuple,list)) else (ink,)
            c=collections.Counter(s.g(x,y) for x in range(x0,x1) if s.g(x,y) not in ink_)
            m=c.most_common(1)[0][0] if c else 0
            for x in range(x0,x1):
                if s.g(x,y) in ink_: s.s_(x,y,m)
    def clean(s,x0,y0,x1,y1):
        for y in range(y0,y1):
            c=collections.Counter(s.g(x,y) for x in range(x0,x1));m=c.most_common(1)[0][0]
            for x in range(x0,x1): s.s_(x,y,m)
    def clean2(s,x0,y0,x1,y1,sx):
        for y in range(y0,y1):
            v=s.g(sx,y)
            for x in range(x0,x1): s.s_(x,y,v)
    def clean3(s,x0,y0,x1,y1,thr=330):
        ink={i for i,c in enumerate(s.pal) if i and sum(c)>thr}
        s.erase(x0,y0,x1,y1,ink)
    def dark(s,x0,y0,x1,y1,thr=330):
        ink={i for i,c in enumerate(s.pal) if i and sum(c)<thr}
        s.erase(x0,y0,x1,y1,ink)
    def outl(s,x0,y0,x1,y1,thr=18):
        for y in range(y0,y1):
            px_=sorted((s.g(x,y) for x in range(x0,x1)),key=lambda v:sum(s.pal[v]))
            px_=px_[:max(3,len(px_)*2//5)]
            c=collections.Counter(px_);m=c.most_common(1)[0][0];mc=s.pal[m]
            for x in range(x0,x1):
                v=s.g(x,y)
                if sum(abs(a-b) for a,b in zip(s.pal[v],mc))>thr: s.s_(x,y,m)
    def fill(s,x0,y0,x1,y1,v):
        for y in range(y0,y1):
            for x in range(x0,x1): s.s_(x,y,v)
    def text(s,x,y,t,col):
        for ch in t:
            for r,row in enumerate(glyph(ch)):
                for c,v in enumerate(row):
                    if v=='#': s.s_(x+c,y+r,col)
            x+=4
    def bigw(s,t,size=11,font='DejaVuSans-Bold'):
        f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/%s.ttf'%font,size)
        im=Image.new('L',(300,40),0);ImageDraw.Draw(im).text((1,1),t,font=f,fill=255)
        return im.point(lambda v:255 if v>110 else 0).getbbox()[2]-im.point(lambda v:255 if v>110 else 0).getbbox()[0]+2
    def big(s,x,y,t,fill,out,size=11,font='DejaVuSans-Bold'):
        f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/%s.ttf'%font,size)
        im=Image.new('L',(200,30),0);dr=ImageDraw.Draw(im);dr.text((1,1),t,font=f,fill=255)
        a=im.point(lambda v:255 if v>110 else 0);bb=a.getbbox();a=a.crop(bb)
        w,h=a.size
        for yy in range(h if out is not None else 0):
            for xx in range(w):
                if a.getpixel((xx,yy)):
                    for dx in(-1,0,1):
                        for dy in(-1,0,1): 
                            if not(0<=xx+dx<w and 0<=yy+dy<h and a.getpixel((xx+dx,yy+dy))): s.s_(x+xx+dx,y+yy+dy,out)
        for yy in range(h):
            for xx in range(w):
                if a.getpixel((xx,yy)): s.s_(x+xx,y+yy,fill)
        return w,h
    def save(s,rom):
        from rompatch import put_file
        put_file(rom,s.name,bytes(s.d))
