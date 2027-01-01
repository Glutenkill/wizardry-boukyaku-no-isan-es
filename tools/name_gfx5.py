import sys,struct,collections;sys.path.insert(0,'/home/claude/tools')
from tw import load
from PIL import Image,ImageDraw,ImageFont
FONT='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-BoldItalic.ttf'
def mask(t,size):
    f=ImageFont.truetype(FONT,size);im=Image.new('L',(400,60),0);ImageDraw.Draw(im).text((0,0),t,font=f,fill=255)
    a=im.point(lambda v:255 if v>90 else 0);return a.crop(a.getbbox())
_C={}
class T4:
    def __new__(c,n):
        if n in _C: return _C[n]
        o=object.__new__(c);o.n=n;o.d,o.o,o.pal,o.w,o.h=load(n);_C[n]=o;return o
    def __init__(s,n): pass
    def gp(s,x,y):
        v=s.d[s.o+(y*s.w+x)//2];return (v>>4) if x&1 else v&15
    def sp(s,x,y,c):
        if not(0<=x<s.w and 0<=y<s.h):return
        i=s.o+(y*s.w+x)//2;v=s.d[i]
        s.d[i]=((v&0x0f)|(c<<4)) if x&1 else ((v&0xf0)|c)
    def save(s,rom):
        from rompatch import put_file
        put_file(rom,s.n,bytes(s.d))
def row_cols(t,y0,y1,gap=4):
    cols=[any(t.gp(x,y) for y in range(y0,min(y1+1,t.h))) for x in range(t.w)]
    x=0;out=[]
    while x<t.w:
        if cols[x]:
            a=x;last=x
            while x<t.w and (cols[x] or x-last<gap):
                if cols[x]: last=x
                x+=1
            out.append((a,last))
        else: x+=1
    return out
def replace(t,y0,y1,x0,x1,txt,maxw=None):
    lum=lambda i:sum(t.pal[i])
    rows=[]
    for y in range(y0,y1+1):
        c=[t.gp(x,y) for x in range(x0,x1+1) if t.gp(x,y)>=8]
        rows.append(max(c,key=lum) if c else None)
    last=None
    for i,r in enumerate(rows):
        if r is None: rows[i]=last
        else: last=r
    for i in range(len(rows)-1,-1,-1):
        if rows[i] is None: rows[i]=rows[i+1] if i+1<len(rows) and rows[i+1] is not None else 15
    for y in range(y0,y1+1):
        for x in range(x0,x1+1): t.sp(x,y,0)
    cx=(x0+x1)//2;W=maxw or min(x1-x0+30,2*min(cx,t.w-cx)-2);H=y1-y0-2
    size=22;m=mask(txt,size)
    while (m.width>W or m.height>H) and size>6: size-=1;m=mask(txt,size)
    xs=cx-m.width//2;ys=y0+(y1-y0+1-m.height)//2-1
    for yy in range(m.height):
        for xx in range(m.width):
            if m.getpixel((xx,yy)):
                for dx,dy in((1,1),(1,0),(0,1)):
                    if t.gp(xs+xx+dx,ys+yy+dy)==0: t.sp(xs+xx+dx,ys+yy+dy,1)
    for yy in range(m.height):
        for xx in range(m.width):
            if m.getpixel((xx,yy)):
                r=min(len(rows)-1,max(0,ys+yy-y0));t.sp(xs+xx,ys+yy,rows[r])
R={2:['Hielo Flamigero','Fuego Chispeante'],3:['Trueno Helado','Golpe Furioso'],4:['Corte Venenoso','Embestida Veloz'],
   5:['Duelo Mortal'],6:['Alas Rojas','Hielo Perfecto'],7:['Rayo Cadena','Rayo Celestial'],8:None,9:['Explosion Nuclear','Rave Eterno'],
   10:['Golpe Poderoso','Tormenta Infierno'],11:['Rayo Globular','Reventon']}
def build19(rom):
    import romfs
    for k,rows in R.items():
        n='data/battle/c/b_co_tw%03d.5tx.lz7'%k;t=T4(n)
        if rows:
            for j,txt in enumerate(rows):
                y0,y1=(0,23) if j==0 else (24,47);cl=row_cols(t,y0,y1);replace(t,y0,y1,cl[0][0],cl[-1][1],txt)
        pass
    t=T4('data/battle/c/b_co_tw005.5tx.lz7')
    cl=row_cols(t,24,47);replace(t,24,47,cl[0][0],cl[0][1],'Mil Flores',110);replace(t,24,47,cl[1][0],cl[1][1],'Aroma Nevado',110)
    cl=row_cols(t,48,63);replace(t,48,63,cl[0][0],cl[0][1],'Rayo Veloz',110)
    t=T4('data/battle/c/b_co_tw008.5tx.lz7')
    cl=row_cols(t,0,23);replace(t,0,23,cl[0][0],cl[0][1],'Guadana Infernal',110);replace(t,0,23,cl[1][0],cl[1][1],'Rio de Sangre',110)
    cl=row_cols(t,24,47);replace(t,24,47,cl[0][0],cl[-1][1],'Popurri Maldito')
    cl=row_cols(t,48,63);replace(t,48,63,cl[0][0],cl[0][1],'Plaga Extendida',110)
    t=T4('data/battle/c/b_co_tw001.5tx.lz7')
    cl=row_cols(t,0,23)
    for (a,b),s in zip(cl,['Doble','Llama','Hielo']): replace(t,0,23,a,b,s,b-a+6)
    cl=row_cols(t,24,47);replace(t,24,47,cl[0][0],cl[0][1],'Chispa',cl[0][1]-cl[0][0]+6)
    for (a,b),s_ in (((108,159),'Colmillo'),((162,189),'Fuego'),((194,222),'Hielo'),((227,252),'Rayo')):
        replace(t,24,47,a,b,s_,b-a+5)
    replace(t,48,63,0,50,'Circulo',54)
    def clr(t,y0,y1,x0,x1):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): t.sp(x,y,0)
    clr(t,48,63,52,110)
    for n,(y0,y1) in (('005',(48,63)),('008',(48,63))):
        u=T4('data/battle/c/b_co_tw%s.5tx.lz7'%n);cl=row_cols(u,y0,y1,4)
        clr(u,y0,y1,cl[1][0]-2,cl[1][1]+2)
    for k in R: T4('data/battle/c/b_co_tw%03d.5tx.lz7'%k).save(rom)
    T4('data/battle/c/b_co_tw001.5tx.lz7').save(rom)
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read());build19(rom);open(sys.argv[2],'wb').write(rom)
