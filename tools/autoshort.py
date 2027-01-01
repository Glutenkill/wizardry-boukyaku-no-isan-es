import sys,re,json;sys.path.insert(0,'/home/claude/tools');sys.path.insert(0,'/home/claude/work')
from rompatch import get_dec
def plain(s):
    s=s.strip('"')
    o=[]
    for ch in s:
        c=ord(ch)
        if 0xff01<=c<=0xff5e: o.append(chr(c-0xfee0))
        elif ch=='\u3000': o.append(' ')
        else: o.append(ch)
    t=''.join(o)
    tail=re.search(r'((?:\\p)?)$',t).group(1);t=t[:len(t)-len(tail)]
    t=re.sub(r'\s*\n\s*',' ',t).replace('/',' o ')
    return re.sub(r' +',' ',t).strip()
def wrap(t,w):
    L=[];cur=''
    for word in t.split(' '):
        # variables count as 7 chars
        if len(cur)+1+len(word)<=w or not cur:
            cur=(cur+' '+word) if cur else word
        else: L.append(cur);cur=word
    L.append(cur);return L
def fit(t,w,n):
    L=wrap(t,w)
    if len(L)<=n: return L
    sent=re.split(r'(?<=[.!?])\s+',t);best=None;acc=''
    for s in sent:
        cand=(acc+' '+s).strip()
        if len(wrap(cand,w))<=n: acc=cand;best=cand
        else: break
    if best: return wrap(best,w)
    # cut words
    words=t.split(' ');acc=''
    for wd in words:
        cand=(acc+' '+wd).strip()
        if len(wrap(cand+'.',w))<=n: acc=cand
        else: break
    acc=acc.rstrip(',;:')+'.'
    return wrap(acc,w)
