import struct,sys
sys.path.insert(0,'/home/claude/tools')
from lzenc import lz77_enc
from lz import lz77_dec
import romfs
def crc16(b):
    crc=0xFFFF
    for x in b:
        crc^=x
        for _ in range(8): crc=(crc>>1)^0xA001 if crc&1 else crc>>1
    return crc
def fixhdr(rom):
    struct.pack_into('<H',rom,0x15E,crc16(rom[0:0x15E]))
def get_dec(rom,name):
    fo=struct.unpack_from('<I',rom,0x48)[0];fid=romfs.F[name]
    s,e=struct.unpack_from('<II',rom,fo+fid*8);return lz77_dec(bytes(rom[s:e]))
def put_file(rom,name,data,compress=True):
    fo=struct.unpack_from('<I',rom,0x48)[0];fid=romfs.F[name]
    comp=lz77_enc(data) if compress else data
    used=struct.unpack_from('<I',rom,0x80)[0]
    start=(used+0x1FF)&~0x1FF
    if len(rom)<start: rom.extend(b'\xff'*(start-len(rom)))
    rom[start:start+len(comp)]=comp
    end=start+len(comp)
    struct.pack_into('<II',rom,fo+fid*8,start,end)
    struct.pack_into('<I',rom,0x80,(end+0x1FF)&~0x1FF)
    fixhdr(rom)
    return start,end
