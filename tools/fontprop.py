import sys,struct;sys.path.insert(0,'/home/claude/tools')
from rompatch import *
HW=26992
def cmap_fw(d):
    cm={};off=32588
    c0,c1,typ=struct.unpack_from('<HHH',d,off+8)
    for i,c in enumerate(range(c0,c1+1)):
        v=struct.unpack_from('<H',d,off+20+2*i)[0]
        if v!=0xffff:cm[c]=v
    return cm
def make_prop(d,gap=1,minadv=3,space=4,punct_extra=1):
    d=bytearray(d);cm=cmap_fw(d)
    for c,g in cm.items():
        L,W,A=d[HW+16+3*g:HW+19+3*g]
        nw=max(W+gap,minadv)
        d[HW+16+3*g:HW+19+3*g]=bytes((0,W,nw))
    # space 0x3000 glyph
    off=32060;c0,c1,typ=struct.unpack_from('<HHH',d,off+8)
    g=struct.unpack_from('<H',d,off+20+0)[0]
    d[HW+16+3*g:HW+19+3*g]=bytes((0,0,space))
    return bytes(d)
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read())
    name='data/font/lcfonts12.nftr.lz7'
    d=get_dec(rom,name)
    put_file(rom,name,make_prop(d))
    open(sys.argv[2],'wb').write(rom)
