import sys,struct,re,json
sys.path.insert(0,'/home/claude/tools')
from rompatch import *
W='/home/claude/work/'
TOK=re.compile(r'@[A-Za-z0-9_]+')
def fw(s):
    s=s.replace('/','\n').replace('\\n','\n')
    out=[];i=0
    while i<len(s):
        m=TOK.match(s,i)
        if m: out.append(m.group());i=m.end();continue
        c=s[i]
        if c==' ': out.append('\u3000')
        elif '!'<=c<='~': out.append(chr(ord(c)+0xFEE0))
        else: out.append(c)
        i+=1
    return ''.join(out)
def find_refs(d,a):
    v=struct.pack('<I',0x2000000+a);out=[];i=0
    while True:
        i=d.find(v,i)
        if i<0:break
        out.append(i);i+=4 if False else 1
    return out
def build_arm9(report=True):
    d=bytearray(open(W+'arm9_dec.bin','rb').read())
    L=[l.rstrip('\n').split('\t',1) for l in open(W+'arm9_strings.txt')]
    byaddr={int(a,16):s.replace('\\n','\n') for a,s in L}
    slots={}
    for a,s in byaddr.items():
        if a%0x80==0x1c and 0xd0000<=a<0xe9000: slots.setdefault(s,[]).append(a)
    bad=[];tails=[]
    def wr(a,txt,oldlen_chars):
        b=txt.encode('utf-16le')+b'\0\0'
        d[a:a+2*oldlen_chars+2]=b'\0'*(2*oldlen_chars+2)
        d[a:a+len(b)]=b
    for l in open(W+'arm9/slots_es.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if not l: continue
        ad,es=l.split('|',1);a=int(ad,16)
        jp=byaddr[a];t=fw(es)
        if len(t)>62: bad.append(('slot too long',ad,len(t)))
        for x in slots[jp]:
            wr(x,t,len(jp))
            tails.append([x+2*len(t)+2+(2*len(t)+2)%4,x+0x80])
    # packed
    P={a:(s,c) for a,s,c in json.load(open(W+'packed.json'))}
    tails.append([0x107664,0x107664+2470]);tails.sort(key=lambda t:t[1]-t[0])
    tails=[t for t in tails if t[1]-t[0]>=16]
    reloc=0
    for l in open(W+'arm9/packed_es.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if not l: continue
        ad,es=l.split('|',1);a=int(ad,16)
        if a not in P: bad.append(('noaddr',ad));continue
        jp,cap=P[a];t=fw(es)
        if len(t)<=cap:
            wr(a,t,len(jp))
            continue
        refs=find_refs(d,a)
        if not refs: bad.append(('no refs & too long',ad,len(t),cap,es));continue
        b=t.encode('utf-16le')+b'\0\0'
        cand=[t for t in tails if t[1]-t[0]>=len(b)]
        if not cand: bad.append(('pool full',ad));continue
        tl=cand[0];ptr=tl[0]
        d[a:a+2*len(jp)+2]=b'\0'*(2*len(jp)+2)
        d[ptr:ptr+len(b)]=b
        for r in refs: struct.pack_into('<I',d,r,0x2000000+ptr)
        tl[0]+=len(b);tl[0]+=tl[0]%4;tails.sort(key=lambda t:t[1]-t[0]);reloc+=1
    if report: print('relocated',reloc,'bad',len(bad))
    for x in bad: print(x)
    struct.pack_into('<I',d,0xb9c,0)   # compressed_static_end = 0 (uncompressed arm9)
    return bytes(d)
def put_arm9(rom,d):
    used=struct.unpack_from('<I',rom,0x80)[0]
    start=(used+0x1FF)&~0x1FF
    if len(rom)<start: rom.extend(b'\xff'*(start-len(rom)))
    tail=bytes.fromhex('2106c0de880b000000000000')
    rom[start:start+len(d)+len(tail)]=d+tail
    struct.pack_into('<I',rom,0x20,start)
    struct.pack_into('<I',rom,0x2C,len(d))
    end=start+len(d)+len(tail)
    struct.pack_into('<I',rom,0x80,(end+0x1FF)&~0x1FF)
    fixhdr(rom)
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read())
    put_arm9(rom,build_arm9())
    open(sys.argv[2],'wb').write(rom)
