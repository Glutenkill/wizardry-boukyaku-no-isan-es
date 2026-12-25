import re,sys
sys.path.insert(0,'/home/claude/tools')
from lz import lz77_dec
from apply_tr import split_records
N={'ファイアアロー':'Flecha de fuego','スリープ':'Sueno','ガード':'Guardia','ストーンスキン':'Piel de piedra','アイスアロー':'Flecha de hielo','ファイアフィールド':'Campo de fuego','スロー':'Lentitud','ライブラリー':'Biblioteca','サンダーアロー':'Flecha de rayo','ダークフィールド':'Campo oscuro','アイスバースト':'Rafaga de hielo','スタン':'Aturdir','ダークアロー':'Flecha oscura','フレイムフィールド':'Campo de llamas','アイスフィールド':'Campo de hielo','ヘビースロー':'Lentitud pesada','フレイムアロー':'Flecha llameante','ブリザードフィールド':'Campo de ventisca','ハードガード':'Guardia dura','リターン':'Retorno','ブリザードアロー':'Flecha de ventisca','ボルケーノフィールド':'Campo volcanico','サンダーバースト':'Rafaga de rayo','デスフィールド':'Campo de muerte','ライトニングアロー':'Flecha relampago','ホープレスフィールド':'Campo desesperado','フリーワープ':'Teletransporte libre','スタンフィールド':'Campo aturdidor','ホープレスアロー':'Flecha desesperada','サンダーフィールド':'Campo de rayo','ナルバースト':'Rafaga Nal','ウィッシュ':'Deseo','ウィークヒール':'Curacion debil','トーチ':'Antorcha','キュアスリープ':'Cura sueno','シールド':'Escudo','ライトアロー':'Flecha de luz','サイレント':'Silencio','トラップリサーチ':'Busca trampas','キュアポイズン':'Cura veneno','コモンヒール':'Curacion comun','フルトーチ':'Antorcha completa','キュアパラライズ':'Cura paralisis','ライトフィールド':'Campo de luz','エリアヒール':'Curacion de area','シャイニングアロー':'Flecha brillante','ハードシールド':'Escudo duro','ドレインライフ':'Drenar vida','パワーヒール':'Curacion poderosa','キュアストーン':'Cura petrificacion','キュアデス':'Cura muerte','デス':'Muerte','エリアコモンヒール':'Curacion comun de area','シャイニングフィールド':'Campo brillante','エスケープ':'Escape','キュアカース':'Cura maldicion','パーフェクトヒール':'Curacion perfecta','シックネス':'Enfermedad','スティールライフ':'Robar vida','ミラーシールド':'Escudo espejo','コンプリートヒール':'Curacion completa','コンプリートキュア':'Cura completa','キュアアッシュ':'Cura ceniza','スターフィールド':'Campo estelar',
'毒薬':'Veneno','回復薬':'Pocion curativa','硬直剤':'Paralizante','柔軟剤':'Ablandador','爆薬':'Explosivo','快足薬':'Pocion de prisa','鈍足薬':'Pocion de lentitud','警戒薬':'Pocion de alerta','治療薬':'Remedio','暴力薬':'Pocion de furia','硬直風呂':'Bano paralizante','煙幕':'Humo','バルサン':'Insecticida','点滴':'Gotero','洗浄剤':'Limpiador','興奮薬':'Estimulante','蘇生薬':'Revivir','発奮薬':'Estimulo'}
K=sorted(N,key=len,reverse=True)
def build():
    rom=open("/home/claude/wiz_rom/5143 - Wizardry - Boukyaku no Isan (J)(High Road).nds",'rb').read()
    tab={}
    for line in open('/home/claude/tools/filelist.txt'):
        p=line.split()
        if len(p)>=4 and p[3]=='data/message/equip.txt.lz7':
            raw=lz77_dec(rom[int(p[2],16):int(p[2],16)+int(p[1])])
            t=raw[:len(raw)//2*2].decode('utf-16le',errors='replace').replace('\r\n','\n').lstrip('\ufeff')
            for r in split_records(t)[1:]:
                m=re.match(r'^(\d+)\t(.*)$',r,re.S)
                if not m: continue
                rid=int(m.group(1)); txt=m.group(2).split('\t')[0]
                if 1<=rid<=120 and txt.endswith('を発射します'):
                    name=txt[:-len('を発射します')]
                    if name in N: tab[rid]=f"{N[name]} lanzada."
                elif 201<=rid<=209 and txt.startswith('レベル'):
                    tab[rid]=f"Nivel {txt[3:].translate(str.maketrans('１２３４５６７８９','123456789'))}"
                elif rid==210: tab[rid]='Mago'
                elif rid==211: tab[rid]='Clerigo'
                elif rid==212: tab[rid]='Alquimista'
    return tab
