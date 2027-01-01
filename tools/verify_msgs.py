import sys;sys.path.insert(0,'/home/claude/tools')
import romfs
from rompatch import get_dec,put_file
p=sys.argv[1]
rom=bytearray(open(p,'rb').read());o=open('/home/claude/work/orig.nds','rb').read()
def norm(t):
    out=[];q=False
    for i,c in enumerate(t):
        if c=='"': q=not q
        if c=='\n' and not q and (i==0 or t[i-1]!='\r'): out.append('\r\n')
        else: out.append(c)
    return ''.join(out)
def rows(t):
    out=[];cur=''
    for l in t.split('\r\n'):
        cur=l if not cur else cur+'\n'+l
        if cur.count('"')%2==0: out.append(cur);cur=''
    return out
fx=bad=0
for n in sorted(romfs.F):
    if not n.startswith('data/message/') or n.endswith('.bin.lz7'): continue
    try:A=get_dec(o,n).decode('utf-16le');B=get_dec(rom,n).decode('utf-16le')
    except: continue
    U=norm(B)
    if U.endswith('\r\n\r\n') and not A.endswith('\r\n\r\n'): U=U[:-2]
    if U!=B and len(rows(A))==len(rows(U)) and len(rows(A))!=len(rows(B)) or (U!=B and '\n\t' in B.replace('\r\n','')):
        put_file(rom,n,U.encode('utf-16le'));fx+=1;B=U
    if len(rows(A))!=len(rows(B)): print('LEN',n,len(rows(A)),len(rows(B)));bad+=1
print('fixed',fx,'bad',bad)
open(p,'wb').write(rom)
