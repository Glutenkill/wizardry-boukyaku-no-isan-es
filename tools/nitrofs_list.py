import sys, struct
rom = open(sys.argv[1],'rb').read()
fnt_off, fnt_size = struct.unpack_from('<II', rom, 0x40)
fat_off, fat_size = struct.unpack_from('<II', rom, 0x48)
def fat(i):
    return struct.unpack_from('<II', rom, fat_off + i*8)
files = []
def walk(dir_id, path):
    entry = fnt_off + (dir_id & 0xFFF) * 8
    sub_off, first_id = struct.unpack_from('<IH', rom, entry)
    p = fnt_off + sub_off
    fid = first_id
    while True:
        b = rom[p]; p += 1
        if b == 0: break
        isdir = b & 0x80; n = b & 0x7F
        name = rom[p:p+n].decode('shift_jis', 'replace'); p += n
        if isdir:
            did = struct.unpack_from('<H', rom, p)[0]; p += 2
            walk(did, path + name + '/')
        else:
            s, e = fat(fid)
            files.append((fid, path + name, s, e - s))
            fid += 1
walk(0xF000, '')
for fid, name, s, size in files:
    print(f"{fid:5d} {size:10d} {hex(s):>10} {name}")
print(len(files), 'files')
