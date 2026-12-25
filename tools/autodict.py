import re, sys
sys.path.insert(0,'/home/claude/tools')
from msgparse import load
from apply_tr import split_records
SPK={'サラ':'Sara','コバン':'Coban','アバン':'Aban','クエイド':'Quade','ハンプティ':'Humpty','スキップ':'Skip',
 'ルカ':'Luca','フォレスト卿':'Lord Forest','魔術師':'Mago','僧兵':'Monje guerrero','笑うカギ':'Llave que Rie',
 '怒れるカギ':'Llave Furiosa','？？？':'???','オーバン':'Oban','シュバン':'Shuban','ゼバン':'Zeban','ブルバン':'Burban',
 'ミュウ':'Miu','キッシュ':'Kish','アリシャ':'Arisha','クエイド隊長':'Quade'}
PHR={
 '欠番\\p / ':'Hueco libre\\p ',
 '欠番\\p':'Hueco libre\\p',
 '扉は不思議な力によって / 封印されているようだ。\\p':'La puerta parece sellada por una fuerza misteriosa.\\p',
 '扉の封印が解かれた。\\p / ':'El sello de la puerta se ha roto.\\p ',
 '扉の封印が解かれた。\\p':'El sello de la puerta se ha roto.\\p',
 '強い魔力によって / 封印されているようだ。\\p':'Parece sellada por una fuerte magia.\\p',
 '扉は施錠されているようだ。\\p / ':'La puerta parece estar cerrada con llave.\\p ',
}
def recs(name):
    orig=load(name)
    out={}
    for r in split_records(orig.replace('\r\n','\n')):
        m=re.match(r'^(\d+)\t(.*)$',r,re.S)
        if not m: continue
        rid=int(m.group(1)); rest=m.group(2)
        out[rid]=rest
    return out
def norm(s):
    return re.sub(r'\s*\n\s*',' / ',s).strip()
PHRN={norm(k):v for k,v in PHR.items()}
def auto(name):
    d={}
    for rid,rest in recs(name).items():
        if rest.strip() in SPK: d[rid]=SPK[rest.strip()]; continue
        inner=rest[1:] if rest.startswith('"') else rest
        inner=inner.rstrip('"')
        n=norm(inner)
        if n in PHRN: d[rid]=PHRN[n]
    return d
if __name__=='__main__':
    for n in sys.argv[1:]: print(n, auto(n))
