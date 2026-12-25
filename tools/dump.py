import sys
sys.path.insert(0,'/home/claude/tools')
import msgparse, apply_tr as A
for n in sys.argv[1:]:
    t=msgparse.load(n)
    print('=====',n)
    if t is None: continue
    for r in A.split_records(t.replace('\r\n','\n')):
        p=r.split('\t')
        if len(p)>1 and p[1].strip() and p[1].strip()!='ダミー':
            print(p[0], p[1].replace('\n',' / ')[:260])
