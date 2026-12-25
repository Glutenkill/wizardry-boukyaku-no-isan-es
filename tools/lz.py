import struct
def lz77_dec(d):
    assert d[0]==0x10, hex(d[0])
    size = d[1] | d[2]<<8 | d[3]<<16
    out = bytearray(); i = 4
    while len(out) < size:
        flags = d[i]; i += 1
        for bit in range(8):
            if len(out) >= size: break
            if flags & (0x80 >> bit):
                h = (d[i]<<8) | d[i+1]; i += 2
                n = (h >> 12) + 3
                disp = (h & 0xFFF) + 1
                for _ in range(n):
                    out.append(out[-disp])
            else:
                out.append(d[i]); i += 1
    return bytes(out)
