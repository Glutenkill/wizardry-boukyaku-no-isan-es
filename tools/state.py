import sys,struct
sys.path.insert(0,'/home/claude/tools')
import apply_tr as A
from lz import lz77_dec
from tsv2bin import build
def cur_text(name):
    rom=open(A.DST,'rb').read()
    fat_off=struct.unpack_from('<I',rom,0x48)[0]
    fid=A.fat_id_of(name); s,e=struct.unpack_from('<II',rom,fat_off+fid*8)
    return lz77_dec(rom[s:e]).decode('utf-16le',errors='replace').lstrip('\ufeff')
def is_translated(name):
    return cur_text(name)!=build(A.translate_file(name,{}))
if __name__=='__main__':
    for n in sys.argv[1:]: print(n, is_translated(n))
