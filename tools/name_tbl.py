import sys;sys.path.insert(0,'/home/claude/tools')
import rompatch,re
from tsv2bin import to_fullwidth as fw
UN={'短刀':'Daga','剣':'Espada','刀':'Katana','金属の武器':'Arma metal','棒状の武器':'Arma vara','鈍器':'Arma roma','弓':'Arco','ローブ':'Tunica','鎧':'Armadura','盾':'Escudo','兜':'Yelmo','小手':'Guantes','靴':'Botas','指輪':'Anillo','本':'Libro','装飾品':'Adorno'}
MU={'あくま':'Demonio','あやしいひとかげ':'Sombra rara','いのちをふきこまれたもの':'Ser animado','おたけびをあげるおとこ':'Hombre aullon','がいこつのようなすがた':'Esqueletico','かたなをもつおとこ':'Hombre katana',
'かわのよろいをきたおとこ':'Hombre cuero','きみょうなしょくぶつ':'Planta rara','きみょうなどうぶつ':'Animal raro','きょじん':'Gigante','きょだいなとり':'Ave gigante','くろしょうぞくのおとこ':'Vestido negro',
'けもののようなひとかげ':'Bestia humana','こんちゅう':'Insecto','しにがみ':'Segador','しょうたいふめいのそんざい':'Ser incognito','ちいさなかげ':'Sombra pequena','ちいさなけもの':'Bestia pequena',
'でんせつのあくま':'Demonio mitico','ドラゴン':'Dragon','どろどろしたもの':'Cosa viscosa','はいずるもの':'Reptante','はいまわるいきもの':'Bicho rastrero','はばたくいきもの':'Ser alado',
'ひとがたのいきもの':'Ser humanoide','ふわふわしたもの':'Cosa flotante','ほういをきたひとかげ':'Figura vestida','やつれたすがた':'Aspecto flaco','よろいをきたおとこ':'Hombre armado','ローブをきたひとかげ':'Figura tunica'}
def sub(rom,name,M,cap):
    d=bytearray(rompatch.get_dec(rom,name));t=bytes(d);n=0
    for jp,es in M.items():
        b=jp.encode('utf-16le');p=t.find(b)
        while p>=0:
            e=fw(es).encode('utf-16le');assert len(e)<=cap*2,(es)
            d[p:p+cap*2]=e+b'\0'*(cap*2-len(e));n+=1;p=t.find(b,p+2)
    rompatch.put_file(rom,name,bytes(d));return n
def apply(rom):
    print(sub(rom,'data/tbl/wizItemUncertName.bin.lz7',UN,10),sub(rom,'data/tbl/wizMonsterUncert.bin.lz7',MU,14))
    d=bytearray(rompatch.get_dec(rom,'data/tbl/wizItemList.bin.lz7'))
    for k in (20,22,23,24,25,26,27,28,29,30):
        b=0x8a+132*(k-1);e=fw('Clave %d'%k).encode('utf-16le');d[b:b+22]=e+b'\0'*(22-len(e))
    rompatch.put_file(rom,'data/tbl/wizItemList.bin.lz7',bytes(d))
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read());apply(rom);open(sys.argv[1],'wb').write(rom)
