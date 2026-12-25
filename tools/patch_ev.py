import sys,importlib
sys.path.insert(0,'/home/claude/tools')
import apply_tr as A
def clean(d):
    out={}
    for k,v in d.items():
        v=v.strip()
        if v.startswith('"') and v.endswith('"') and len(v)>1: v=v[1:-1]
        out[k]=v.replace('"',"'")
    return out
def run(mod, pairs):
    m=importlib.import_module(mod)
    for file,var in pairs:
        A.patch(file, clean(getattr(m,var)))
