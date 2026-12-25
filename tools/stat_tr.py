import re,sys
sys.path.insert(0,'/home/claude/tools')
from lz import lz77_dec
from apply_tr import split_records
from tr_item1 import T as T1
rom=open("/home/claude/wiz_rom/5143 - Wizardry - Boukyaku no Isan (J)(High Road).nds",'rb').read()
HEAD={'短剣':'Daga','剣':'Espada','大剣':'Espadon','刀':'Katana','斧':'Hacha','槍':'Lanza','棒':'Vara','杖':'Baston','メイス':'Maza','弓':'Arco','投てき':'Arrojadiza','鎧':'Armadura','盾':'Escudo','兜':'Casco','小手':'Guantelete','靴':'Botas'}
TOK={
'ＳＰ「ＡＧＩ上昇」':'SP AGI arriba','ＳＰ「ＳＴＲ上昇」':'SP FUE arriba','ＳＰ「ＶＩＴ上昇」':'SP VIT arriba','ＳＰ「ＩＮＴ上昇」':'SP INT arriba','ＳＰ「ＰＩＥ上昇」':'SP PIE arriba',
'耐状態異常ＡＬＬ':'resiste estados alterados','耐属性ＡＬＬ':'resiste todos los elementos',
'追加毒':'veneno adicional','追加マヒ':'paralisis adicional','追加スタン':'aturdimiento adicional','追加沈黙':'silencio adicional','追加睡眠':'sueno adicional',
'呪文攻撃力上昇':'ataque magico arriba','トレジャーハンター上昇':'cazatesoros arriba','行動順上昇':'iniciativa arriba','行動順低下':'iniciativa abajo',
'アピール上昇':'atractivo arriba','連斬上昇':'golpes seguidos arriba','攻撃回数上昇':'ataques extra','ふいうち上昇':'sorpresa arriba','歩行回復':'recuperacion al andar',
'忍者へ転職':'cambio a ninja','呪い':'maldicion','ＳＰ「忍者へ転職」':'SP cambio a ninja','リジェネマイナス':'regeneracion negativa','リジェネ':'regeneracion','オートキル':'muerte automatica',
'対不死':'contra no muertos','対悪魔':'contra demonios','対亜人':'contra demihumanos','対人':'contra humanos','対動物':'contra animales',
'対幻獣':'contra fabulosos','対巨人':'contra gigantes','対竜':'contra dragones','対魔法生物':'contra seres magicos','対虫':'contra insectos',
'光属性':'elemento luz','闇属性':'elemento oscuridad','火属性':'elemento fuego','氷属性':'elemento hielo','雷属性':'elemento rayo',
'耐ドレイン':'resiste drenaje','耐呪文':'resiste hechizos','耐毒':'resiste veneno','耐マヒ':'resiste paralisis','耐石化':'resiste petrificacion','耐石':'resiste petrificacion',
'耐睡眠':'resiste sueno','耐火':'resiste fuego','耐氷':'resiste hielo','耐雷':'resiste rayo','耐ブレス':'resiste aliento',
'戦闘使用可':'usable en combate','遠距離':'a distancia','クリティカル':'critico','両手':'a dos manos',
'ＡＬＬ':'TODOS','なし':'ninguna','ダメージ：':'Dano: ','回数：':'Usos: ','能力：':'Efecto: ','装備職業：':'Clases: ','装備：':'Clases: ','ＡＣ：':'CA: ',
}
KEYS=sorted(TOK,key=len,reverse=True)
def tr_line(line):
    for k in KEYS: line=line.replace(k,TOK[k])
    return line
def tr_block(block):
    lines=block.split('\n')
    out=[]
    for i,l in enumerate(lines):
        if i==0:
            m=re.match(r'^(\S+?)[\u3000 ]+(.*)$',l)
            head=l
            for h in sorted(HEAD,key=len,reverse=True):
                if l.startswith(h): head=HEAD[h]+tr_line(l[len(h):]); break
            else: head=tr_line(l)
            out.append(head.replace('\u3000',' ').replace('　',' '))
        else:
            out.append(tr_line(l).replace('\u3000',' ').replace('　',' '))
    return '\n'.join(out)
def build_table():
    tab={}
    for line in open('/home/claude/tools/filelist.txt'):
        p=line.split()
        if len(p)>=4 and p[3]=='data/message/item_spec_msg.txt.lz7':
            raw=lz77_dec(rom[int(p[2],16):int(p[2],16)+int(p[1])])
            t=raw[:len(raw)//2*2].decode('utf-16le',errors='replace').replace('\r\n','\n').lstrip('\ufeff')
            for r in split_records(t)[1:]:
                m=re.match(r'^(\d+)\t(.*)$',r,re.S)
                if not m: continue
                rid=int(m.group(1)); rest=m.group(2)
                if rid<81 or rid in T1: continue
                if not any(x in rest for x in ['ダメージ','ＡＣ：']): continue
                body=rest[1:rest.index('"',1)] if rest.startswith('"') else rest.split('\t')[0]
                tab[rid]=tr_block(body.replace('\\n','\n'))
    return tab
if __name__=='__main__':
    tab=build_table()
    print(len(tab))
    for k in list(tab)[:6]: print(k, repr(tab[k]))
    print(tab.get(265)); print(tab.get(333))
