import struct
def parse(d):
    p=16;blocks={}
    while p<len(d):
        tag=d[p:p+4].decode();sz=struct.unpack_from('<I',d,p+4)[0]
        blocks.setdefault(tag,[]).append(p);p+=sz
    info=dict(zip(('height','nullidx','defL','defW','defA','enc','ptrGLGC'),struct.unpack_from('<BHBBBBI',d,16+8+1) if False else ()))
    return blocks
def load(d):
    bl=parse(d)
    fp=bl['FNIF'][0]
    fh=struct.unpack_from('<BHbbbBIII',d,fp+9)  # unknown,nullidx... guess
    pl=bl['PLGC'][0]
    tw,th,cl,sz,bd,dep,rot=struct.unpack_from('<BBHHBBB',d,pl+8)  # TW,TH,cellLen(H),... 
    return bl
