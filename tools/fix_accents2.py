import sys,struct,os
sys.path.insert(0,'/home/claude/tools')
import apply_tr as A, state, fix_accents as F
from lzenc import lz77_enc
from tsv2bin import build
TBL=str.maketrans('áéíóúÁÉÍÓÚñÑüÜ','aeiouAEIOUnNuU')
def fixed(cur):
    return cur.translate(TBL).replace('¿','').replace('¡','')
def patch_raw(name,text):
    fid=A.fat_id_of(name)
    rom=bytearray(open(A.DST,'rb').read())
    fat_off=struct.unpack_from('<I',rom,0x48)[0]
    data=b'\xff\xfe'+text.encode('utf-16le')
    comp=lz77_enc(data)
    used=struct.unpack_from('<I',rom,0x80)[0]
    start=(used+0x1FF)&~0x1FF
    rom[start:start+len(comp)]=comp
    end=start+len(comp)
    struct.pack_into('<II',rom,fat_off+fid*8,start,end)
    struct.pack_into('<I',rom,0x80,(end+0x1FF)&~0x1FF)
    crc=0xFFFF
    for x in rom[0:0x15E]:
        crc^=x
        for _ in range(8): crc=(crc>>1)^0xA001 if crc&1 else crc>>1
    struct.pack_into('<H',rom,0x15E,crc)
    open(A.DST,'wb').write(rom)
if __name__=='__main__':
    apply='--apply' in sys.argv
    bad=[]
    for n in F.todo:
        cur=state.cur_text(n)
        if build(cur)!=cur: bad.append(n); continue
        new=fixed(cur)
        if apply:
            patch_raw(n,new); print('fixed',n)
    print('idempotence failures',len(bad), bad[:5])
