import sys,re
sys.path.insert(0,'/home/claude/tools')
import apply_tr as A, state
from apply_tr import split_records
ACC=re.compile('[áéíóúÁÉÍÓÚñÑüÜ¿¡]')
TBL=str.maketrans('áéíóúÁÉÍÓÚñÑüÜ','aeiouAEIOUnNuU')
def table_of(text):
    t={}
    text=text.replace('\r\n','\n')
    for r in split_records(text):
        m=re.match(r'^(\d+)\t(.*)$',r,re.S)
        if not m: continue
        rid=int(m.group(1)); rest=m.group(2)
        if rest.startswith('"'):
            end=rest.index('"',1); msg=rest[1:end]
        else:
            msg=rest.split('\t',1)[0]
        t[rid]=msg
    return t
names=[]
for line in open('/home/claude/tools/filelist.txt'):
    p=line.split()
    if len(p)>=4 and p[3].startswith('data/message/'):
        names.append(p[3][len('data/message/'):])
todo=[]
for n in names:
    try: cur=state.cur_text(n)
    except Exception: continue
    if ACC.search(cur): todo.append(n)
print('files with accents:',len(todo))
if '--apply' in sys.argv:
    for n in todo:
        cur=state.cur_text(n)
        tb=table_of(cur)
        tb={k:v.translate(TBL).replace('¿','').replace('¡','') for k,v in tb.items()}
        A.patch(n,tb)
        print('fixed',n,len(tb))
