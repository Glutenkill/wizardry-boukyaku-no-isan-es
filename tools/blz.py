import struct
def blz_dec(data):
    # data = arm9 bytes (without trailing 0xDEC00621 marker block) ending with BLZ footer
    n=len(data)
    w1,w2=struct.unpack_from('<II',data,n-8)
    hdr=w1>>24; clen=w1&0xFFFFFF
    out=bytearray(data[n-clen:]) if False else None
    src=data; dlen=n+w2
    buf=bytearray(src)+bytearray(w2)
    # standard: compressed part = last clen bytes (incl footer); start before that is raw
    sp=n-hdr; dp=dlen; stop=n-clen
    while sp>stop:
        sp-=1; flags=buf[sp]
        for _ in range(8):
            if sp<=stop: break
            if flags&0x80:
                sp-=2
                v=buf[sp]|(buf[sp+1]<<8)
                ln=(v>>12)+3; disp=(v&0xFFF)+3
                for _ in range(ln):
                    dp-=1; buf[dp]=buf[dp+disp]
            else:
                sp-=1; dp-=1; buf[dp]=buf[sp]
            flags=(flags<<1)&0xFF
    return bytes(buf)
