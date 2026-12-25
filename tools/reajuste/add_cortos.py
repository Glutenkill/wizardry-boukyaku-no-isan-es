import sys,json
p='/home/claude/work/cortos/cortos.json'; d=json.load(open(p))
for line in sys.stdin:
    line=line.rstrip('\n')
    if line.count('|')<2: continue
    f,k,t=line.split('|',2); d[f'{f}.txt.lz7|{k}']=t
json.dump(d,open(p,'w'),ensure_ascii=False,indent=0); print(len(d))
