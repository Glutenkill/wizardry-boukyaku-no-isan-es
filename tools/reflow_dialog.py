# Herramientas de reajuste de diálogos (Wizardry Boukyaku no Isan ES)
# Regla vigente: 16 caracteres por línea, 2 líneas por pantalla (\p entre pantallas).
import re
TOK=re.compile(r'\\[A-Za-z]+\d*|@[A-Za-z]+')
def vis(s): return len(TOK.sub('',s))
def fw(s):
    out=''
    for c in s:
        if c==' ': out+='\u3000'
        elif '!'<=c<='~' and c!='"': out+=chr(ord(c)+0xFEE0)
        else: out+=c
    return out
def wrap_line(line,W=16):
    out=[];cur=''
    for w in line.split('\u3000'):
        cand=w if not cur else cur+'\u3000'+w
        if vis(cand)<=W or not cur: cur=cand
        else: out.append(cur); cur=w
    out.append(cur); return out
def fit(text,W=16,MAXL=2):
    """text: español sin fullwidth; \\p separa pantallas."""
    pages=text.split('\\p'); newp=[]
    for pg in pages:
        lines=wrap_line(fw(pg.replace('\n',' ')),W)
        for i in range(0,len(lines),MAXL): newp.append('\n'.join(lines[i:i+MAXL]))
    return '\\p'.join(newp)
