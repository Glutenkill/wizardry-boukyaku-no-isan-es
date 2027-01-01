import struct,sys
sys.path.insert(0,'/home/claude/tools')
from lz import lz77_dec
ORIG='/home/claude/wiz_rom/5143 - Wizardry - Boukyaku no Isan (J)(High Road).nds'
rom=open(ORIG,'rb').read()
fo=struct.unpack_from('<I',rom,0x48)[0]
F={}
for l in open('/home/claude/tools/filelist.txt'):
    p=l.split()
    try: F[p[-1]]=int(p[0])
    except: pass
def get(n,raw=False):
    fid=F[n];s,e=struct.unpack_from('<II',rom,fo+fid*8);d=rom[s:e]
    return d if raw else lz77_dec(d)
