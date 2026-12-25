import re,sys
sys.path.insert(0,'/home/claude/tools')
from msgparse import load
from apply_tr import split_records
def orig_table(name):
    t={}
    for r in split_records(load(name).replace('\r\n','\n')):
        m=re.match(r'^(\d+)\t(.*)$',r,re.S)
        if not m: continue
        rest=m.group(2)
        if rest.startswith('"'):
            end=rest.index('"',1); msg=rest[1:end]
        else: msg=rest.split('\t',1)[0]
        t[int(m.group(1))]=msg
    return t
ABIL={
'両手':'A dos manos','追加毒':'+veneno','追加マヒ':'+paralisis','追加スタン':'+aturdido','追加睡眠':'+sueno','追加沈黙':'+silencio',
'呪い':'Maldito','対動物':'vs animales','対亜人':'vs demihumanos','対人':'vs humanos','対不死':'vs no muertos','対悪魔':'vs demonios',
'対巨人':'vs gigantes','対竜':'vs dragones','対幻獣':'vs seres fantasticos','対魔法生物':'vs seres magicos','対虫':'vs insectos',
'光属性':'Luz','闇属性':'Oscuridad','火属性':'Fuego','氷属性':'Hielo','雷属性':'Rayo','無属性':'Sin elemento',
'遠距離':'A distancia','クリティカル':'Critico','オートキル':'Autoeliminacion','リジェネマイナス':'Regen. negativa','リジェネ':'Regeneracion',
'行動順低下':'Menos orden de accion','行動順上昇':'Mas orden de accion','戦闘使用可':'Usable en combate','なし':'Ninguna',
'耐ドレイン':'Res. drenaje','耐呪文':'Res. hechizos','耐状態異常ＡＬＬ':'Res. estados (todos)','耐属性ＡＬＬ':'Res. elementos (todos)',
'耐火':'Res. fuego','耐氷':'Res. hielo','耐雷':'Res. rayo','耐ブレス':'Res. aliento','耐毒':'Res. veneno','耐マヒ':'Res. paralisis',
'耐石化':'Res. petrificacion','耐石':'Res. petrificacion','耐睡眠':'Res. sueno','ふいうち上昇':'Mas ataque sorpresa','攻撃回数上昇':'Mas ataques',
'呪文攻撃力上昇':'Mas poder magico','罠解除率上昇':'Mas exito en trampas','トレジャーハンター上昇':'Mas cazatesoros','連斬上昇':'Mas corte continuo',
'アピール上昇':'Mas atraccion','みだれうち上昇':'Mas rafaga','ディスペル上昇':'Mas disipar','リダクション上昇':'Mas reduccion',
'ＨＰ上昇':'Mas PV','歩行回復':'Recupera al caminar','キャンプ時使用可':'Usable en campamento','耐マヒ':'Res. paralisis',
}
STAT={'ＳＴＲ':'STR','ＩＮＴ':'INT','ＰＩＥ':'PIE','ＶＩＴ':'VIT','ＡＧＩ':'AGI','ＬＵＣ':'LUC'}
WEAP={'短剣':'Daga','剣':'Espada','大剣':'Espada grande','刀':'Katana','斧':'Hacha','槍':'Lanza','棒':'Porra','杖':'Baston','メイス':'Maza','弓':'Arco','投てき':'Arrojadizo'}
ARM={'鎧':'Armadura','盾':'Escudo','兜':'Yelmo','小手':'Guanteletes','靴':'Botas','指輪':'Anillo','装飾品':'Accesorio'}
def ab(s):
    s=s.strip().replace('\u3000',' ').strip()
    if not s: return 'Ninguna'
    out=[]
    for tok in re.split(r'[\u3000 ]+',s):
        if not tok: continue
        m=re.match(r'^ＳＰ「(.+)上昇」$',tok)
        if m:
            k=m.group(1); out.append('SP: '+STAT.get(k,k)+'+'); continue
        m=re.match(r'^(ＳＴＲ|ＩＮＴ|ＰＩＥ|ＶＩＴ|ＡＧＩ|ＬＵＣ)上昇$',tok)
        if m: out.append(STAT[m.group(1)]+'+'); continue
        if tok in ABIL: out.append(ABIL[tok]); continue
        out.append(tok)
    return ', '.join(out)
def cls(s):
    return s.strip().replace('ＡＬＬ','TODAS').replace('\u3000','')
def weapon(name,rest):
    m=re.match(r'^(\S+?)\s*ダメージ：\s*(\d+)～\s*(\d+)\s*回数：(\d+)\s*/ 能力：(.*?) / 装備(?:職業|)：(.*)$',rest)
    if not m: return None
    return f"{name}\nDano: {m.group(2)}~{m.group(3)}  Usos: {m.group(4)}\nHab.: {ab(m.group(5))}\nClases: {cls(m.group(6))}"
def weapon_b(name,rest):
    m=re.match(r'^(\S+?)\s*ダメージ：\s*(\d+)～\s*(\d+)\s*回数：(\d+)\s*/ 能力：(.*?) / 装備(?:職業|)：(.*)$',rest)
    return m
