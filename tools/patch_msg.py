import struct, sys
sys.path.insert(0,'/home/claude/tools')
from lzenc import lz77_enc
from tsv2bin import build
SRC="/home/claude/wiz_rom/5143 - Wizardry - Boukyaku no Isan (J)(High Road).nds"
DST="/home/claude/work/out/Wizardry_Boukyaku_no_Isan_ES_prueba.nds"
def crc16(b):
    crc=0xFFFF
    for x in b:
        crc ^= x
        for _ in range(8):
            crc = (crc>>1) ^ 0xA001 if crc & 1 else crc>>1
    return crc
def patch(fat_id, tsv_path):
    rom=bytearray(open(SRC,'rb').read())
    fat_off=struct.unpack_from('<I',rom,0x48)[0]
    text=open(tsv_path,encoding='utf-8',newline='').read()
    data=b'\xff\xfe'+build(text).encode('utf-16le')
    comp=lz77_enc(data)
    used=struct.unpack_from('<I',rom,0x80)[0]
    start=(used+0x1FF)&~0x1FF
    rom[start:start+len(comp)]=comp
    end=start+len(comp)
    struct.pack_into('<II',rom,fat_off+fat_id*8,start,end)
    newused=(end+0x1FF)&~0x1FF
    struct.pack_into('<I',rom,0x80,newused)
    struct.pack_into('<H',rom,0x15E,crc16(rom[0:0x15E]))
    open(DST,'wb').write(rom)
    print('written',DST,'comp',len(comp),'at',hex(start))
if __name__=='__main__':
    patch(int(sys.argv[1]), sys.argv[2])
