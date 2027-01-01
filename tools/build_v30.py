import sys,shutil;sys.path.insert(0,'/home/claude/tools');sys.path.insert(0,'/home/claude/work')
import name_gfx as N
DST=sys.argv[1]
shutil.copy('/home/claude/work/out/Wizardry_ES_prueba_v29.nds',DST)
rom=bytearray(open(DST,'rb').read())
for f in (N.build,N.build2,N.build3,N.build4,N.build5,N.build6): f(rom)
open(DST,'wb').write(rom);print('ok',DST)
