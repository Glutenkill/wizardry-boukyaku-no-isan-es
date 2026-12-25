import sys,struct,re
sys.path.insert(0,'/home/claude/tools')
from lzenc import lz77_enc
from tsv2bin import to_fullwidth
raw=bytearray(open('/home/claude/work/wizItemList.raw','rb').read())
base=0x8a; stride=132
entries=[l.split('|',1) for l in open('/home/claude/tools/tr_names.txt',encoding='utf-8').read().splitlines() if l.strip()]
bad=[]; n=0
for k,name in entries:
    k=int(k); fw=to_fullwidth(name)
    if len(fw)>10: bad.append((k,name,len(fw))); continue
    b=base+stride*(k-1)
    enc=fw.encode('utf-16le')+b'\x00\x00'
    # clear old name region up to 22 bytes, then write
    raw[b:b+22]=b'\x00'*22
    raw[b:b+len(enc)]=enc
    n+=1
print('written',n,'too long',bad)
rom=bytearray(open("/home/claude/work/out/Wizardry_Boukyaku_no_Isan_ES_prueba.nds",'rb').read())
fat_off=struct.unpack_from('<I',rom,0x48)[0]
comp=lz77_enc(bytes(raw))
used=struct.unpack_from('<I',rom,0x80)[0]
start=(used+0x1FF)&~0x1FF
rom[start:start+len(comp)]=comp
end=start+len(comp)
fid=5217
struct.pack_into('<II',rom,fat_off+fid*8,start,end)
struct.pack_into('<I',rom,0x80,(end+0x1FF)&~0x1FF)
crc=0xFFFF
for x in rom[0:0x15E]:
    crc^=x
    for _ in range(8): crc=(crc>>1)^0xA001 if crc&1 else crc>>1
struct.pack_into('<H',rom,0x15E,crc)
open('/home/claude/work/out/Wizardry_Boukyaku_no_Isan_ES_prueba.nds','wb').write(rom)
print('comp',len(comp),'at',hex(start))
