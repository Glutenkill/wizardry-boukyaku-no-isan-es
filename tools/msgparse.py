import sys,re
sys.path.insert(0,'/home/claude/tools')
from lz import lz77_dec
rom=open("/home/claude/wiz_rom/5143 - Wizardry - Boukyaku no Isan (J)(High Road).nds",'rb').read()
def load(name):
    for line in open('/home/claude/tools/filelist.txt'):
        p=line.split()
        if len(p)>=4 and p[3]=='data/message/'+name:
            raw=lz77_dec(rom[int(p[2],16):int(p[2],16)+int(p[1])])
            if len(raw)%2: raw=raw[:-1]
            return raw.decode('utf-16le',errors='replace').lstrip('\ufeff')
def entries(text):
    lines=text.split('\n')
    return lines
