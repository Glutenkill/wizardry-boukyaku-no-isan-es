import re
TOK=re.compile(r'(\\[A-Za-z]+\d*|@[A-Za-z0-9_]+)')
def to_fullwidth(text):
    out=[]; pos=0
    for m in TOK.finditer(text):
        out.append(_conv(text[pos:m.start()])); out.append(m.group(0)); pos=m.end()
    out.append(_conv(text[pos:]))
    return ''.join(out)
def _conv(s):
    r=[]
    for ch in s:
        o=ord(ch)
        if 0x21<=o<=0x7E and ch!="\"": r.append(chr(o+0xFEE0))
        elif ch==' ': r.append('\u3000')
        else: r.append(ch)
    return ''.join(r)
def build(tsv_text):
    # keep columns; convert only the MSG_Data column (2nd field) of each record
    recs=tsv_text.split('\r\n')
    out=[]
    for i,r in enumerate(recs):
        if i==0 or r=='' : out.append(r); continue
        parts=r.split('\t',2)
        if len(parts)>=2 and parts[0].isdigit():
            parts[1]=to_fullwidth(parts[1]) if parts[1] else parts[1]
        out.append('\t'.join(parts))
    return '\r\n'.join(out)
