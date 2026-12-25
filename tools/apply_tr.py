import re,sys,struct,os
sys.path.insert(0,'/home/claude/tools')
from msgparse import load
from lzenc import lz77_enc
from tsv2bin import build
SRC="/home/claude/wiz_rom/5143 - Wizardry - Boukyaku no Isan (J)(High Road).nds"
DST="/home/claude/work/out/Wizardry_Boukyaku_no_Isan_ES_prueba.nds"
def fat_id_of(name):
    for line in open('/home/claude/tools/filelist.txt'):
        p=line.split()
        if len(p)>=4 and p[3]=='data/message/'+name: return int(p[0])
def split_records(text):
    recs=[]; cur=None
    for ln in text.split('\n'):
        if cur is None: cur=ln; continue
        if cur.count('"')%2==0 and (re.match(r'^\d+\t',ln) or re.match(r'^\d+$',ln)):
            recs.append(cur); cur=ln
        else: cur=cur+'\n'+ln
    if cur is not None: recs.append(cur)
    return recs
def render(s):
    if '\n' in s and not s.startswith('"'):
        return '"'+s.replace('"',"'")+'"'
    return s
def translate_file(name, table):
    orig=load(name)
    lines=split_records(orig.replace('\r\n','\n'))
    out=[]
    for r in lines:
        m=re.match(r'^(\d+)\t(.*)$',r,re.S)
        if m and int(m.group(1)) in table:
            rid=int(m.group(1))
            rest=m.group(2)
            # keep comment column (after the closing quote or first tab after text)
            if rest.startswith('"'):
                end=rest.index('"',1)
                comment=rest[end+1:]
            else:
                parts=rest.split('\t',1)
                comment='\t'+parts[1] if len(parts)>1 else ''
            if table[rid].startswith('!RAW'):
                out.append(table[rid][4:].replace('\n','\r\n') if False else table[rid][4:])
            else:
                out.append(f'{rid}\t{render(table[rid])}{comment}')
        else: out.append(r)
    return '\r\n'.join(out)+'\r\n'
def patch(name, table):
    fid=fat_id_of(name)
    src=DST if os.path.exists(DST) else SRC
    rom=bytearray(open(src,'rb').read())
    fat_off=struct.unpack_from('<I',rom,0x48)[0]
    text=translate_file(name,table)
    data=b'\xff\xfe'+build(text).encode('utf-16le')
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
    open(DST,'wb').write(rom)
    print(name,'fid',fid,'comp',len(comp),'at',hex(start))
