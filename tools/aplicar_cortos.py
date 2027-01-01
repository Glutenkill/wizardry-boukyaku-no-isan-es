# Wizardry DS ES: aplica cortos.json ({"archivo|id": texto}) a mensajes ev, caja 20x3.
import sys,re,json;sys.path.insert(0,'/home/claude/tools')
TOK=re.compile(r'\\[A-Za-z]+\d*|@[A-Za-z0-9_]+')
vis=lambda s:len(TOK.sub('',s))
def fw(s): return ''.join('\u3000' if c==' ' else chr(ord(c)+0xFEE0) if '!'<=c<='~' and c!='"' else c for c in s)
def fwtext(s):
    out='';i=0
    for m in TOK.finditer(s): out+=fw(s[i:m.start()])+m.group(0); i=m.end()
    return out+fw(s[i:])
def wrap(t,W):
    out=[];cur=''
    for w in t.split('\u3000'):
        if not w: continue
        c=w if not cur else cur+'\u3000'+w
        if vis(c)<=W or not cur: cur=c
        else: out.append(cur);cur=w
    if cur: out.append(cur)
    return out
def plain(s): return ''.join(chr(ord(c)-0xFEE0) if '\uff01'<=c<='\uff5e' else (' ' if c=='\u3000' else c) for c in s)
if __name__=='__main__':
    import fix_accents as F, state, apply_tr as A
    keyed=json.load(open('/home/claude/work/cortos/cortos.json'))
    by={}
    for key,t in keyed.items():
        n,k=key.rsplit('|',1); by.setdefault(n,[]).append((int(k),t))
    bad=[]
    for n,items in by.items():
        c=F.table_of(state.cur_text(n))
        for k,t in items:
            v=c[k]; body=v.rstrip('\n'); end='\\p' if body.endswith('\\p') else ''
            if end: body=body[:-2]
            pre=re.match(r'^((?:\\[A-Za-z]+\d*)*)',body).group(1)
            ls=wrap(fwtext(t),20)
            if len(ls)>3: bad.append(f'{n}|{k}|{t}')
            c[k]=pre+'\n'.join(ls)+end
        A.patch(n,c)
    print('aplicados',len(keyed),'aun largos',len(bad))
    open('/home/claude/work/cortos/largos.txt','w').write('\n'.join(bad))
