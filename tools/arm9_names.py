import re,sys
sys.path.insert(0,'/home/claude/tools')
def fw(s): return ''.join(chr(ord(c)+0xFEE0) if 0x21<=ord(c)<=0x7e else ('\u3000' if c==' ' else c) for c in s)
SK={'アンデッドキラー':'Antimuerto','ヒューマンキラー':'Antihumano','ビーストキラー':'Antibestia','デーモンキラー':'Antidemon','ドラゴンキラー':'Antidragon',
'キリジュツ':'Kirijutsu','スウィフトスイング':'Golpe agil','氷呪文ブースト':'Pot. hielo','光呪文ブースト':'Pot. luz','火呪文ブースト':'Pot. fuego','雷呪文ブースト':'Pot. rayo','闇呪文ブースト':'Pot. oscur',
'シールドマスター':'M. escudo','エンチャントアイス':'Encant hielo','エンチャントファイア':'Encant fuego','エンチャントサンダー':'Encant rayo','エンチャントライト':'Encant luz','エンチャントダーク':'Encant sombr',
'薬学':'Farmacia','トレジャーハンター':'Cazatesor','素材収集':'Recolector','後の先':'Contragolp','先駆け':'Iniciativa','ゴールドハンター':'Cazaoro','ヒールブースト':'Pot. curar',
'沈黙無効':'Antisilenc','背水の構え':'Ultim. esf','かくれる':'Esconderse','識別':'Identific.','タックル':'Placaje','ディスペル':'Disipar','エイミング':'Punteria',
'ファストアタック':'Ataq. rap.','フリーマジック':'Mag. libre','リダクション':'Reduccion','一の太刀':'Tajo unico','ランページ':'Furia','パワーガード':'Guardia+','ぬすむ':'Robar',
'ＭＡＸ　ＨＰアップ':'PV max +','エターナルトーチ':'Antorcha','モンスター知識':'Bestiario','応急手当':'Auxilios','鎧通し':'Perforar','鉄壁':'Muralla','ポイズンブロウ':'Golpe tox',
'みね打ち':'De plano','レジストマジック':'Res. magia','レジスト眠＆石':'Res. sueno','レジスト毒＆マヒ':'Res.veneno','見切り':'Esquivar','バックアタック':'Ataq. espald','賢者の石':'Filosofal',
'中和':'Neutraliz.','連斬':'Doble tajo','なぎ払い':'Barrido','忍び足':'Sigilo','一文字斬り':'Corte recto','シールドバッシュ':'Embestida','ダブルキャスト':'Magia x2','調査':'Investigar',
'ふいうち':'Sorpresa','ウィークネス':'Debilidad','アピール':'Provocar','みだれうち':'Rafaga','ネックガード':'Prot. cuello','パラライズアタック':'Atq. paraliz','かすめとり':'Hurto',
'ボーンクラッシュ':'Quebrahues','警戒':'Alerta','行動順アップ':'Turno +','クイックキャスト':'Mag. veloz','退却':'Retirada','マイティスラッシュ':'Tajo potente','やみうち':'Sucio',
'スキルマスター':'Maest. habil','ソードマスター':'Maest. espad','信心':'Devocion','スキルチャージ':'Carga habil','野伏の知恵':'Sab. bosque','最後の祈り':'Rezo final','大地の守り':'Prot. tierra',
'ホークアイ':'Ojo halcon','仁王立ち':'Plantarse','説法':'Sermon','デッドリーストライク':'Golpe mortal','剣閃':'Destello','トリプルキャスト':'Magia x3','パワースイング':'Golpe fuerte','分身':'Clon'}
SK['レジストブレス']='Res.soplo'
SP={'ファイアボール':'Bola fuego','スリープ':'Dormir','セルフアーマー':'Auto-armad','アブソーバー':'Absorbedor','チリングタッチ':'Toque frio','ファイアウォール':'Muro fuego','スロウ':'Lentitud',
'アイデンティファイ':'Identific.','サンダーボルト':'Relampago','シャドウウォール':'Muro oscur','アイスストーム':'Torm.hielo','スタン':'Aturdir','シャドウアロー':'Fl. sombra','フレイムウォール':'Muro llama',
'アイスウォール':'Muro hielo','ヘビィ':'Pesadez','ファイアブラスト':'Llamarada','ブリザードウォール':'Muro nieve','セルフガード':'Auto-guard','リターン':'Retorno','ディープフリーズ':'Congelar',
'ボルカニックウォール':'Muro lava','サンダーストーム':'Torm.rayos','アスフィクシエイト':'Asfixia','ライトニングブラスト':'Rayo letal','ダークネスウォール':'Muro negro','ワープ':'Teletransp',
'スタンウォール':'Muro aturd','シャドウスマイト':'Castig.osc','サンダースパーク':'Chispa','ナルバースト':'Nulburst','ウィッシュ':'Deseo','ファイアアロー':'Fl. fuego','ヒール':'Curar','トーチ':'Antorcha',
'キュアスリープ':'Anti-sueno','アーマーシールド':'Coraza','ホーリーアロー':'Fl.sagrada','サイレンス':'Silencio','サーチ':'Buscar','キュアポイズン':'Antiveneno','ミドルヒール':'Curar med.',
'フルトーチ':'Antorcha+','キュアパラリシス':'Anti-paral','ホーリーウォール':'Muro sagra','ヒールオール':'Curar todo','ホーリーブラスト':'Explos.sag','ハイアーマーシールド':'Coraza+',
'ライフスティール':'Robar vida','パワーヒール':'Curar fuer','キュアストーン':'Antipiedra','リバイヴ':'Revivir','デス':'Muerte','ミドルヒールオール':'Med.todos','ホーリーストライク':'Gol.sagrad',
'エスケープ':'Escapar','リムーブカース':'Quitamald.','コンプリートヒール':'Cura total','モータルウーンズ':'Her.mortal','ソウルスティール':'Robar alma','アンチマジック':'Antimagia',
'エンジェルブレス':'Bendicion','コンプリートキュア':'Purificar','リザレクション':'Resurrecc.','スターライト':'Luz estela','ウィークヒール':'Curar leve','ポイズン':'Veneno','リカバー':'Recuperar',
'ブリンク':'Parpadeo','アーマーメルト':'Fund.armad','ファイアボム':'Bomba fueg'}
def rd(d,a,cap):
    s=d[a:a+cap*2];k=0
    while k<len(s) and s[k:k+2]!=b'\0\0':k+=2
    return s[:k].decode('utf-16le')
def put(d,a,cap,txt):
    b=fw(txt).encode('utf-16le');assert len(b)<=(cap-1)*2,(txt,len(b))
    d[a:a+cap*2]=b+b'\0'*(cap*2-len(b))
def apply(d):
    d=bytearray(d);miss=[]
    for i in range(153):
        a=0xc9bc6+i*40;n=rd(d,a,13)
        lv=''
        if n[-1:] in '１２３４': lv=' '+chr(ord(n[-1])-0xFF10+48);n=n[:-1]
        if n not in SK: miss.append(n);continue
        t=SK[n]+lv
        if len(t)>12: t=SK[n][:12-len(lv)]+lv
        put(d,a,13,t)
    a=0xcf280
    while True:
        n=rd(d,a,11)
        if not n or not ('\u30a0'<=n[0]<='\u30ff'): break
        if n not in SP: miss.append(n)
        else: put(d,a,11,SP[n])
        a+=0x22
    print('names missing',miss)
    return bytes(d)
SP.update({'レジストブレス':'Res.soplo','ヘイスト':'Prisa','エリアスロウ':'Lent.todos','ステルス':'Sigilo','デッドリーポイズン':'Veneno fte','リフレッシュ':'Refrescar','リカバー＋１':'Recup. +1',
'バーサーク':'Berserk','マルチボム':'Multibomba','アーマープレート':'Placa arm.','マジックスクリーン':'Pant.magic','シールドメルト':'Fund.escud','リジェネレイト':'Regenerar','ブリンク＋１':'Parpad. +1',
'アーマーメルト＋１':'Fund.ar +1','インスペクト':'Inspeccion','トキシックベイパーズ':'Gas toxico','リフレッシュ＋１':'Refre. +1','リカバー＋２':'Recup. +2','シャープネス':'Afilar','パープルボム':'Bomba lila',
'リストア':'Restaurar','アーマープレート＋１':'Placa +1','バーサーク＋１':'Berserk +1','グレネードボム':'Granada','デッドリーエア':'Aire letal','リカバー＋３':'Recup. +3','インスペクト＋１':'Inspecc +1'})
CB={'ツインフレイム':'Llama doble','ツインフリーズ':'Hielo doble','ツインスパーク':'Chispa doble','ラッシングビート':'Ritmo feroz','ポイズンカッター':'Corte veneno','ラピッドラッシュ':'Rafaga veloz',
'デスデュエット':'Duo mortal','インフェルノストーム':'Tormenta inf','クーゲルブリッツ':'Kugelblitz','ダウンバースト':'Reventon','レッドウィングス':'Alas rojas','パーフェクトフリーズ':'Hielo perfec',
'チェインライトニング':'Cadena rayos','セレスティアルレイ':'Rayo celeste','ヘルサイズ':'Hoz infernal','ホーンテッドメドレー':'Popurri','ニュークリアブラスト':'Nuclear','エターナルレイヴ':'Rave eterno','マイティースイング':'Golpe poder'}
_ap=apply
def apply(d):
    d=bytearray(_ap(d))
    for a in range(0xbaa00,0xbaf00,2):
        n=rd(d,a,13)
        if n in CB and (a==0xbaa9a or d[a-2:a]==b'\0\0' or True) and (a-0xbaa9a)%0x28==0 or (n in CB and a%2==0 and rd(d,a-2,1)==''):
            if n in CB: put(d,a,13,CB[n])
    return bytes(d)
_ap2=apply
def apply(d):
    d=bytearray(_ap2(d));j='おおっと！'.encode('utf-16le');p=d.find(j)
    if p>0: d[p:p+len(j)]=fw('Vaya!').encode('utf-16le')
    return bytes(d)
