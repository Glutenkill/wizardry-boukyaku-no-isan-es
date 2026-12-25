import sys,importlib
sys.path.insert(0,'/home/claude/tools')
import apply_tr as A
from patch_ev import clean
from autodict import auto
def run2(pairs):
    """pairs: list of (file, manual_dict_or_None). Merges auto (speakers/known phrases) with manual."""
    for f,man in pairs:
        d=auto(f)
        if man: d.update(clean(man))
        if d: A.patch(f,d)
        print(f, len(d))
def done_add(names):
    with open('/home/claude/tools/done_dan.txt','a') as fh:
        for n in names: fh.write('\n'+n)
