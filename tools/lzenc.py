import struct
def lz77_enc(data):
    n=len(data); out=bytearray([0x10, n&0xFF, (n>>8)&0xFF, (n>>16)&0xFF])
    pos=0
    head={}
    while pos<n:
        flag_idx=len(out); out.append(0); flags=0
        for bit in range(8):
            if pos>=n: break
            best_len=0; best_disp=0
            key=data[pos:pos+3]
            if len(key)==3 and key in head:
                for cand in reversed(head[key][-32:]):
                    disp=pos-cand
                    if disp<1 or disp>4096: continue
                    L=0
                    while L<18 and pos+L<n and data[cand+L]==data[pos+L]: L+=1
                    if L>best_len: best_len=L; best_disp=disp
                    if L==18: break
            if best_len>=3:
                flags|=0x80>>bit
                h=((best_len-3)<<12)|(best_disp-1)
                out+=bytes([h>>8,h&0xFF])
                step=best_len
            else:
                out.append(data[pos]); step=1
            for k in range(step):
                p=pos+k
                if p+3<=n:
                    head.setdefault(data[p:p+3],[]).append(p)
            pos+=step
        out[flag_idx]=flags
    while len(out)%4: out.append(0)
    return bytes(out)
