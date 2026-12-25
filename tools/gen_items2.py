import re,sys
sys.path.insert(0,'/home/claude/tools')
import gen_items as G
F2A=str.maketrans('０１２３４５６７８９－＋','0123456789-+')
def n(s): return s.translate(F2A)
NAME={
'かくれる':'Esconderse','なぎ払い':'Barrido','ぬすむ':'Robar','ふいうち':'Ataque sorpresa','みだれうち':'Rafaga','みね打ち':'Golpe de plano',
'やみうち':'Golpe oscuro','アピール':'Atraccion','アーマーシールド':'Escudo armadura','ハイアーマーシールド':'Escudo armadura alto',
'アーマープレート':'Placa de armadura','アーマーメルト':'Derretir armadura','シールドメルト':'Derretir escudo','アイスウォール':'Muro de hielo',
'アイスストーム':'Tormenta de hielo','アイデンティファイ':'Identificar','アスフィクシエイト':'Asfixia','アブソーバー':'Absorbedor',
'アンチマジック':'Antimagia','アンデッドキラー':'Matamuertos','インスペクト':'Inspeccionar','ウィッシュ':'Deseo','ウィークネス':'Debilidad',
'エイミング':'Punteria','エスケープ':'Escape','エリアスロウ':'Lentitud de area','エンジェルブレス':'Bendicion angelical','キュアストーン':'Curar piedra',
'キュアスリープ':'Curar sueno','キュアパラリシス':'Curar paralisis','キュアポイズン':'Curar veneno','キリジュツ':'Kirijutsu','クイックキャスト':'Lanzamiento rapido',
'グレネードボム':'Granada','コンプリートキュア':'Cura total','コンプリートヒール':'Curacion total','サイレンス':'Silencio','サンダーストーム':'Tormenta de rayos',
'サンダースパーク':'Chispa de rayo','サンダーボルト':'Rayo','サーチ':'Buscar','シャドウアロー':'Flecha de sombra','シャドウウォール':'Muro de sombra',
'シャドウスマイト':'Golpe de sombra','シャープネス':'Afilar','シールドバッシュ':'Golpe de escudo','シールドマスター':'Maestro escudo','シールドメルト':'Derretir escudo',
'スウィフトスイング':'Golpe veloz','スタン':'Aturdir','スタンウォール':'Muro aturdidor','スターライト':'Luz estelar','ステルス':'Sigilo','スリープ':'Dormir',
'スロウ':'Lentitud','セルフアーマー':'Armadura propia','セルフガード':'Guardia propia','ソウルスティール':'Robar alma','タックル':'Embestida',
'ダブルキャスト':'Doble lanzamiento','ダークネスウォール':'Muro de oscuridad','チリングタッチ':'Toque glacial','ディスペル':'Disipar',
'ディープフリーズ':'Congelacion profunda','デス':'Muerte','デッドリーエア':'Aire letal','デッドリーポイズン':'Veneno letal','デーモンキラー':'Matademonios',
'トキシックベイパーズ':'Vapores toxicos','トレジャーハンター':'Cazatesoros','トーチ':'Antorcha','ドラゴンキラー':'Matadragones','ナルバースト':'Explosion de Nal',
'ハイアーマーシールド':'Escudo armadura alto','バーサーク':'Furia','パワーガード':'Guardia poderosa','パワーヒール':'Curacion potente','パープルボム':'Bomba purpura',
'ヒューマンキラー':'Matahumanos','ヒール':'Curacion','ヒールオール':'Curar a todos','ヒールブースト':'Potenciar curacion','ビーストキラー':'Matabestias',
'ファイアウォール':'Muro de fuego','ファイアブラスト':'Explosion de fuego','ファイアボム':'Bomba de fuego','ファイアボール':'Bola de fuego',
'ファストアタック':'Ataque rapido','フリーマジック':'Magia libre','フルトーチ':'Antorcha total','フレイムウォール':'Muro de llamas',
'ブリザードウォール':'Muro de ventisca','ブリンク':'Parpadeo','ヘイスト':'Prisa','ヘビィ':'Pesado','ホーリーアロー':'Flecha sagrada',
'ホーリーウォール':'Muro sagrado','ホーリーストライク':'Golpe sagrado','ホーリーブラスト':'Explosion sagrada','ボルカニックウォール':'Muro volcanico',
'ボーンクラッシュ':'Rompehuesos','ポイズン':'Veneno','ポイズンブロウ':'Golpe venenoso','マジックスクリーン':'Pantalla magica','マルチボム':'Bomba multiple',
'ミドルヒール':'Curacion media','ミドルヒールオール':'Curacion media total','モータルウーンズ':'Heridas mortales','ライトニングブラスト':'Explosion de rayo',
'ライフスティール':'Robar vida','ランページ':'Rampage','リカバー':'Recuperar','リザレクション':'Resurreccion','リジェネレイト':'Regeneracion',
'リストア':'Restaurar','リターン':'Retorno','リダクション':'Reduccion','リバイヴ':'Revivir','リフレッシュ':'Refrescar','リムーブカース':'Quitar maldicion',
'レジストブレス':'Res. aliento','レジストマジック':'Res. magia','レジスト毒＆マヒ':'Res. veneno y paralisis','レジスト眠＆石':'Res. sueno y petrificacion',
'ワープ':'Teletransporte','一の太刀':'Primer tajo','中和':'Neutralizar','先駆け':'Iniciativa','光呪文ブースト':'Potenciar luz','後の先':'Contraataque',
'忍者へ転職':'Cambio a ninja','応急手当':'Primeros auxilios','氷呪文ブースト':'Potenciar hielo','沈黙無効':'Inmune silencio','火呪文ブースト':'Potenciar fuego',
'素材収集':'Recoleccion','背水の構え':'Postura desesperada','薬学':'Farmacia','見切り':'Ojo clinico','識別':'Identificar','警戒':'Vigilancia',
'賢者の石':'Piedra filosofal','連斬':'Corte continuo','鉄壁':'Muro de hierro','鎧通し':'Perforar armadura','闇呪文ブースト':'Potenciar oscuridad',
'雷呪文ブースト':'Potenciar rayo','MAX HPアップ':'PV max +','ＭＡＸ　ＨＰアップ':'PV max +','みね打ち':'Golpe de plano',
}
CLS={'魔法使い系呪文':'hechizos de mago','僧侶系呪文':'hechizos de clerigo','錬金術師系呪文':'hechizos de alquimista'}
def fixname(name):
    m=re.match(r'^(.*?)([０-９]+|\+[０-９]+)?$',name)
    base=name; num=''
    mm=re.match(r'^(.*?)([０-９]+)$',name)
    if mm: base,num=mm.group(1),n(mm.group(2))
    plus=''
    if base.endswith('＋'): base=base[:-1]; plus=' +'+num if False else ''
    return base,num
def sp(name):
    name=name.strip()
    m=re.match(r'^(.*?)＋([０-９]+)$',name)
    if m: return NAME.get(m.group(1),m.group(1))+'+'+n(m.group(2))
    m=re.match(r'^(.*?)([０-９]+)$',name)
    if m and m.group(1) in NAME: return NAME[m.group(1)]+' '+n(m.group(2))
    return NAME.get(name,name)
def cls(s): return re.sub(r'\s+',' ',s.replace('ＡＬＬ','TODAS')).strip()
def tr_norm(msg):
    return msg.replace('\n',' / ').replace('\u3000',' ').strip()
def translate_item(msg):
    s=tr_norm(msg)
    m=re.match(r'^(\S+?)\s*ダメージ：\s*([０-９]+)～\s*([０-９]+)\s*回数：\s*([０-９]+)\s*/\s*能力：(.*?)\s*/\s*装備(?:職業)?：\s*(.*?)\s*$',s)
    if m:
        w=G.WEAP.get(m.group(1),m.group(1))
        return f"{w}\nDano: {n(m.group(2))}~{n(m.group(3))}  Usos: {n(m.group(4))}\nHab.: {G.ab(m.group(5))}\nClases: {cls(m.group(6))}"
    m=re.match(r'^(\S+?)\s*ＡＣ：\s*([－＋]?[０-９]+)\s*/\s*能力：(.*?)\s*/\s*装備(?:職業)?：\s*(.*?)\s*$',s)
    if m:
        w=G.ARM.get(m.group(1),G.WEAP.get(m.group(1),m.group(1)))
        return f"{w}\nCA: {n(m.group(2))}\nHab.: {G.ab(m.group(3))}\nClases: {cls(m.group(4))}"
    m=re.match(r'^Ｌｖ([０-９]+)(魔法使い系呪文|僧侶系呪文|錬金術師系呪文)\s*/\s*「(.+?)」を習得できる。\s*/\s*(.*)$',s)
    if m:
        return f"Nv{n(m.group(1))} {CLS[m.group(2)]}\nPuede aprender \"{sp(m.group(3))}\".\n{cls(m.group(4))}"
    m=re.match(r'^Ｌｖ([０-９]+)(パッシブ|アクティブ)\s*(.*?)\s*/\s*必須スキル：(.*?)(?:\s*/\s*(.*))?$',s)
    if m:
        kind='Pasiva' if m.group(2)=='パッシブ' else 'Activa'
        req=m.group(4).strip()
        if req=='なし': req='Ninguno'
        else:
            req=re.sub(r'「(.+?)」',lambda x:'"'+sp(x.group(1))+'"',req)
        tail=' (se pierde al aprenderla)' if '習得後' in (m.group(5) or '') else ''
        return f"Nv{n(m.group(1))} {kind}\n{cls(m.group(3))}\nRequisito: {req}{tail}"
    return None
