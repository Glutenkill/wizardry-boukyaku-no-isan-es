import sys,shutil;sys.path.insert(0,'/home/claude/tools');sys.path.insert(0,'/home/claude/work')
import post_fixes as P, apply_tr as A
DST=sys.argv[1] if len(sys.argv)>1 else '/home/claude/work/out/Wizardry_ES_prueba_v29.nds'
shutil.copy(P.SRC,DST);A.DST=DST
import ui_fix_lib as U
U.run_all()      # text fixes via A.patch
from rompatch import *
import arm9patch
rom=bytearray(open(DST,'rb').read())
print('quotes files',P.quotes(rom))
P.font8_blank(rom)
arm9patch.put_arm9(rom,arm9patch.build_arm9())
open(DST,'wb').write(rom);print('ok',DST)
