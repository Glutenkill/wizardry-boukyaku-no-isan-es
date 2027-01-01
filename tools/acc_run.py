import sys,re,collections;sys.path.insert(0,'/home/claude/tools')
import romfs,rompatch,accentize as A
def rows(t):
    out=[];cur=''
    for l in t.split('\r\n'):
        cur=l if not cur else cur+'\n'+l
        if cur.count('"')%2==0: out.append(cur);cur=''
    if cur: out.append(cur)
    return out
def split(row):
    m=re.match(r'^(\d+)\t',row)
    if not m: return None
    rest=row[m.end():];pre=row[:m.end()]
    if rest.startswith('"'):
        j=1
        while True:
            k=rest.find('"',j)
            if k<0: return None
            if rest[k+1:k+2]=='"': j=k+2;continue
            break
        return pre+'"',rest[1:k],rest[k:]
    k=rest.find('\t')
    if k<0: k=len(rest)
    return pre,rest[:k],rest[k:]
VIS=lambda l:len(re.sub(r'\\[a-z]+\d*|@\w+','',l))
def do_file(t,stats=None):
    rs=rows(t);parts=[]
    mx=0
    for r in rs:
        p=split(r)
        if p:
            for l in p[1].split('\n'): mx=max(mx,VIS(l))
    if mx>=16: mx=max(mx,20)
    ML=1
    for r in rs:
        p=split(r)
        if p:
            for pg in p[1].split('\\p'): ML=max(ML,pg.strip('\n').count('\n')+1)
    out=[]
    for r in rs:
        p=split(r)
        if p and A.FW.search(p[1]):
            out.append(p[0]+A.process(p[1],mx,stats,ML)+p[2])
        else: out.append(r)
    res='\r\n'.join(out)
    return res
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read())
    apply=len(sys.argv)>2
    st=collections.Counter();changed=0
    for n in sorted(romfs.F):
        if not n.startswith('data/message/') or n.endswith('.bin.lz7'): continue
        try:t=rompatch.get_dec(rom,n).decode('utf-16le')
        except Exception: continue
        if not A.FW.search(t): continue
        r=do_file(t,st)
        if r!=t:
            changed+=1
            if apply: rompatch.put_file(rom,n,r.encode('utf-16le'))
    print('files changed',changed)
    import json
    json.dump([[a,b,c] for (a,b),c in st.most_common()],open('/home/claude/work/acc/report.json','w'),ensure_ascii=False)
    if apply: open(sys.argv[2],'wb').write(rom)
