import sys,struct,shutil,re
sys.path.insert(0,'/home/claude/tools');sys.path.insert(0,'/home/claude/work')
import apply_tr as A
from rompatch import *
import romfs
SRC='/home/claude/work/out/Wizardry_ES_prueba_v28.nds'
def quotes(rom):
    n=0
    fo=struct.unpack_from('<I',rom,0x48)[0]
    for name,fid in list(romfs.F.items()):
        if not name.startswith('data/message/') or name.endswith('.bin.lz7'): continue
        s,e=struct.unpack_from('<II',rom,fo+fid*8)
        try: t=lz77_dec(bytes(rom[s:e])).decode('utf-16le')
        except Exception: continue
        if '\uff07' not in t: continue
        recs=t.split('\r\n');out=[]
        for r in recs:
            k=0;o=[]
            for c in r:
                if c=='\uff07': o.append('\u300c' if k%2==0 else '\u300d');k+=1
                else: o.append(c)
            out.append(''.join(o))
        put_file(rom,name,'\r\n'.join(out).encode('utf-16le'));n+=1
    return n
def font8_blank(rom):
    name='data/font/lcfonts8.nftr.lz7'
    d=bytearray(get_dec(rom,name))
    p=16;B={}
    while p<len(d):
        tag=bytes(d[p:p+4]);sz=struct.unpack_from('<I',d,p+4)[0];B.setdefault(tag,[]).append(p);p+=sz
    pl=B[b'PLGC'][0];cl=struct.unpack_from('<H',d,pl+10)[0]
    d[pl+16:pl+16+cl]=b'\0'*cl      # glyph 0 blank
    hw=B[b'HDWC'][0]
    d[hw+16:hw+19]=bytes((0,0,4))   # glyph 0: width 0, advance 4
    put_file(rom,name,bytes(d))
