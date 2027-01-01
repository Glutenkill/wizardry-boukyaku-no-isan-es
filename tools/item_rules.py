import re,json
from autoshort import wrap
R=[(' (se pierde al aprenderla)',' (se pierde)'),('Requisito: ','Req: '),('Puede aprender ','Aprende '),(' hechizos de alquimista',' alquimista'),(' hechizos de clerigo',' clerigo'),(' hechizos de mago',' mago'),
('Dano: ','Dan '),('Usos: ','Us '),('Hab.: ','Hab: '),('Clases: ','Cl: '),('A dos manos','2 manos'),('A distancia','Dist'),('Usable en combate','Uso en combate'),('vs seres fantasticos','c/fantasticos'),('vs seres magicos','c/magicos'),('vs demihumanos','c/demihumanos'),('vs no muertos','c/no muertos'),('vs ','c/'),('Autoeliminacion','Autoelim'),('Regeneracion','Regen'),('Recupera al caminar','Recup. al andar'),('Menos orden de accion','Menos orden'),('Mas orden de accion','Mas orden'),('Mas cazatesoros','Mas tesoros'),('Res. drenaje','Res drenaje'),('Espada grande','Espada gr.'),('Arrojadizo','Arroj.')]
def short(t):
    for a,b in R: t=t.replace(a,b)
    return t
if __name__=='__main__':
    c=json.load(open('/home/claude/work/cut2.json'));ok={};fail=[]
    for f,i,cc,ln,t in c:
        if not f.startswith('item_spec'):continue
        s=short(t);L=wrap(s,cc)
        if len(L)<=ln: ok[i]='/'.join(L)
        else: fail.append((i,cc,ln,s))
    json.dump(ok,open('/home/claude/work/item_ok.json','w'))
    print(len(ok),len(fail))
    for x in fail:print(x)
