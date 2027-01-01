import sys,re;sys.path.insert(0,'/home/claude/tools')
import fix_accents as F,state,apply_tr as A
from msgparse import load
from aplicar_cortos import fwtext
TAIL=re.compile(r'((?:\\p)?\n*)$')
def put(n,d,raw=()):
    c=F.table_of(state.cur_text(n));o=F.table_of(load(n))
    for k,t in d.items():
        c[k]=fwtext(t.replace('/','\n'))+TAIL.search(o[k]).group(1)
    A.patch(n,c)
def run_all():
    put('shop_msg.txt.lz7',{3:'Purificar',4:'Identif.',21:'Puedes comprar.',22:'Puedes vender.',23:'Quitar maldicion.',24:'Identifica objeto',25:'Sal de la tienda.',31:'Tipo a comprar.',38:'Elige aventurero.',39:'Elige que tasar.'})
    put('inn_msg.txt.lz7',{1:'Dormir',11:'Descansa y cura.',12:'Exp. para subir',13:'Guarda la partida',14:'Sale de la posada',
        31:'Subida de nivel!/@action es ahora/de nivel @d.',
        17:'El grupo recupera/PV, hechizos y/habilidades.',
        51:'Guardar partida?/Seguro?'})
    put('town.txt.lz7',{24:'\\dx2Aguamarga',25:'\\dx2Cuna Draco',26:'\\dx2Santuario'})
