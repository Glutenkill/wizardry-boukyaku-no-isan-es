"""Acentos y enie: reutiliza glifos de simbolos fullwidth sin uso en lcfonts12.
Codigos: a=ff3e e=ff40 i=ff5b o=ff5c u=ff5d n~=ff03 u:=ff04 ?=ff06(inv) !=ff0b(inv)"""
import sys,struct;sys.path.insert(0,'/home/claude/tools')
import rompatch
from tsv2bin import to_fullwidth
MAP={'á':0xff3e,'é':0xff40,'í':0xff5b,'ó':0xff5c,'ú':0xff5d,'ñ':0xff03,'ü':0xff04,'¿':0xff02,'¡':0xff07}
def acc(s): return ''.join(chr(MAP[c]) if c in MAP else c for c in s)
FN='data/font/lcfonts12.nftr.lz7';HW=26992;OFF=32588;CL=16
def build(rom):
    d=bytearray(rompatch.get_dec(rom,FN))
    c0,c1,t=struct.unpack_from('<HHH',d,OFF+8)
    gi=lambda c:struct.unpack_from('<H',d,OFF+20+2*(c-c0))[0]
    slots=iter(range(2,8))
    def gs(c):
        g=gi(c)
        if g==0xffff:
            g=next(slots);struct.pack_into('<H',d,OFF+20+2*(c-c0),g)
        return g
    def get(g):
        v=int.from_bytes(d[64+g*CL:64+(g+1)*CL],'big')
        return [[(v>>(127-(r*11+x)))&1 for x in range(11)] for r in range(11)]
    def put(g,b):
        v=0
        for r in range(11):
            for x in range(11): v=(v<<1)|b[r][x]
        v<<=7
        d[64+g*CL:64+(g+1)*CL]=v.to_bytes(CL,'big')
    def setpix(b,pts):
        for x,y in pts: b[y][x]=1
    def base(ch): return gi(ord(ch)+0xfee0)
    for ch,code,kind in (('a',0xff3e,'ac'),('e',0xff40,'ac'),('o',0xff5c,'ac'),('u',0xff5d,'ac'),('n',0xff03,'ti'),('u',0xff04,'di'),('i',0xff5b,'i')):
        gb=base(ch);b=get(gb)
        if kind=='ac': setpix(b,[(4,0),(3,1)])
        elif kind=='ti': setpix(b,[(2,0),(3,0),(1,1),(4,1)])
        elif kind=='di': setpix(b,[(2,1),(4,1)])
        else:
            b[1]=[0]*11; setpix(b,[(1,0),(0,1)])
        g=gs(code);put(g,b)
        L,W,A=d[HW+16+3*gb:HW+19+3*gb]
        if kind=='i': W=2
        d[HW+16+3*g:HW+19+3*g]=bytes((L,W,A))
    for ch,code,rows in (('?',0xff02,11),('!',0xff07,10)):
        gb=base(ch);b=get(gb);nb=[[0]*11 for _ in range(11)]
        Wd=d[HW+16+3*gb+1]
        for r in range(rows):
            for x in range(Wd): nb[r][x]=b[rows-1-r][Wd-1-x]
        g=gs(code);put(g,nb)
        d[HW+16+3*g:HW+19+3*g]=d[HW+16+3*gb:HW+19+3*gb]
    rompatch.put_file(rom,FN,bytes(d))
def build10(rom):
    FN='data/font/lcfonts10.nftr.lz7'
    d=bytearray(rompatch.get_dec(rom,FN));p=48;TW,TH,CL=10,9,45
    blk={}
    q=16
    while q<len(d):
        tag=bytes(d[q:q+4][::-1]);blk[tag]=q;q+=struct.unpack_from('<I',d,q+4)[0]
    HW10=blk[b'CWDH']
    O=[i for i in range(len(d)-4) if d[i:i+4]==b'PAMC' and struct.unpack_from('<H',d,i+8)[0]==0xff01][0]
    c0=0xff01
    def gi(c): return struct.unpack_from('<H',d,O+20+2*(c-c0))[0]
    slots=iter(range(2,8))
    def gs(c):
        g=gi(c)
        if g==0xffff:
            g=next(slots);struct.pack_into('<H',d,O+20+2*(c-c0),g)
        return g
    def get(g):
        b=d[p+16+g*CL:p+16+(g+1)*CL];px=[]
        for x in b: px+=[x>>4,x&15]
        return [[px[r*TW+x] for x in range(TW)] for r in range(TH)]
    def put(g,b):
        px=[b[r][x] for r in range(TH) for x in range(TW)]
        out=bytearray()
        for i in range(0,len(px),2): out.append((px[i]<<4)|px[i+1])
        d[p+16+g*CL:p+16+(g+1)*CL]=out
    def hw(g): return bytes(d[HW10+16+3*g:HW10+19+3*g])
    def base(ch): return gi(ord(ch)+0xfee0)
    for ch,code,kind in (('a',0xff3e,'ac'),('e',0xff40,'ac'),('o',0xff5c,'ac'),('u',0xff5d,'ac'),('n',0xff03,'ti'),('u',0xff04,'di'),('i',0xff5b,'i')):
        gb=base(ch);b=get(gb)
        pts={'ac':[(4,0),(3,1)],'ti':[(1,1),(2,0),(3,0),(4,1)],'di':[(2,0),(4,0)]}.get(kind)
        if kind=='i':
            b[0]=[0]*TW;b[1]=[0]*TW;pts=[(1,0),(0,1)]
        for x,y in pts: b[y][x]=1
        g=gs(code);put(g,b)
        h=bytearray(hw(gb))
        if kind=='i': h[1]=2
        d[HW10+16+3*g:HW10+19+3*g]=h
    for ch,code in (('?',0xff02),('!',0xff07)):
        gb=base(ch);b=get(gb);nb=[[0]*TW for _ in range(TH)]
        Wd=d[HW10+16+3*gb+1]
        for r in range(TH):
            for x in range(Wd): nb[r][x]=b[TH-1-r][Wd-1-x]
        g=gs(code);put(g,nb);d[HW10+16+3*g:HW10+19+3*g]=hw(gb)
    rompatch.put_file(rom,FN,bytes(d))
def rep(rom,name,pairs):
    t=rompatch.get_dec(rom,name).decode('utf-16le')
    for a,b in pairs:
        A=to_fullwidth(a);assert A in t,(name,a)
        t=t.replace(A,to_fullwidth(b) if False else ''.join(chr(ord(c)) for c in to_fullwidth(acc(b))))
    rompatch.put_file(rom,name,t.encode('utf-16le'))
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read())
    build(rom)
    rep(rom,'data/message/town_msg.txt.lz7',[('La mayoria ni roza\nese pasado y acaba\nsus dias sin mas.','La mayoría ni roza\nese pasado y acaba\nsus días sin más.')])
    rep(rom,'data/message/ev/town_0_1_3.txt.lz7',[('Ay! Te paras en\nmedio y chocas con\nla gente!','¡Ay! Te paras en\nmedio y chocas con\n¡la gente! ¿Qué, piñón? ü')])
    open(sys.argv[2],'wb').write(rom)
def build8(rom):
    """lcfonts8 (7x7): sin sitio para tildes; los codigos acentuados dibujan la letra base."""
    FN='data/font/lcfonts8.nftr.lz7'
    d=bytearray(rompatch.get_dec(rom,FN))
    O=[i for i in range(len(d)-4) if d[i:i+4]==b'PAMC' and struct.unpack_from('<H',d,i+8)[0]==0xff01][0]
    c0=0xff01
    gi=lambda c:struct.unpack_from('<H',d,O+20+2*(c-c0))[0]
    for ch,code in (('a',0xff3e),('e',0xff40),('i',0xff5b),('o',0xff5c),('u',0xff5d),('n',0xff03),('u',0xff04),('?',0xff02),('!',0xff07)):
        struct.pack_into('<H',d,O+20+2*(code-c0),gi(ord(ch)+0xfee0))
    rompatch.put_file(rom,FN,bytes(d))
