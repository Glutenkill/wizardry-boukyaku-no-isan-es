import sys,re,unicodedata as U;sys.path.insert(0,'/home/claude/tools')
import apply_tr as A,fix_accents as F,state,romfs
from ui_fix_lib import put
from aplicar_cortos import fwtext
from msgparse import load
A.DST=sys.argv[1]
put('town_msg.txt.lz7',{
41:'\\bold/Quien, cuando y para que...',
42:'\\dy6\\boldQue quisieron dejar atras/quienes dominaron el mundo?',
43:'\\dy6\\boldLa leyenda se deforma,/se narra con elocuencia/y su verdad se olvida.',
44:'\\boldLa mayoria de la gente/ni roza ese pasado/y acaba sus dias sin mas.',
45:'\\dy6\\boldPero hay quien se atreve/a tocar ese pasado.',
46:'\\dy6\\boldComo abejas atraidas por/el aroma de una flor.',
47:'\\dy6\\boldBuscan algo y desafian/el laberinto de tinieblas.',
48:'\\boldRiquezas, honores,/destreza, saber/y virtud acumulada.',
49:'\\dy6\\boldLa epoca en que todos/podian perseguir sus suenos.',
50:'\\bold/A ellos los llaman "aventureros".'})
put('sysmsg.txt.lz7',{40:'Guardar/partida?'})
put('common_msg.txt.lz7',{186:'Ya puedes comprar/y vender armas,/objetos y libros.',
192:'Ya puedes revivir/a caidos y curar/paralisis y piedra.',
240:'/Ya puedes entrar en/「Cueva Aguamarga」.',
244:'Al activar el/ascensor ya puedes/usar el 「atajo」.',
248:'Ya puedes usar el/「atajo」 a 「Cueva/Aguamarga B10F」.',
252:'/Ya puedes entrar en/「Cuna del dragon」.',
256:'Ya puedes usar el/「atajo」 a 「Cuna del/dragon B5F」.',
260:'Ya puedes usar el/「atajo」 a 「Cuna del/dragon B10F」.',
264:'/Ya puedes entrar en/「Santuario del mar」',
268:'Ya puedes usar el/「atajo」 a 「Santuario/del mar B5F」.'})
put('cha_make_msg.txt.lz7',{2:'Listo y devoto./Mago o clerigo./Mal guerrero.',
5:'Agil y suertudo./Ideal ladron.',105:'Porkul',
31:'Fuerza: ataque./Guerrero, samurai.',32:'Inteligencia: hechizos./Mago, obispo,/alquimista.',
33:'Fe: curacion./Clerigo, obispo.'})
# monje guerrero + porkle + veneno en todos los ev
for n in list(romfs.F):
    if '/message/' in n or n.startswith('data/message/'):
        k=n.split('message/')[1]
        try: t=F.table_of(state.cur_text(k))
        except Exception: continue
        ch={}
        for i,v in t.items():
            s=U.normalize('NFKC',v)
            if 'Monje guerrero' in s and len(s.strip())<=16: ch[i]=s.replace('Monje guerrero','Monje G.')
            elif 'Porkle' in s: ch[i]=s.replace('Porkle','Porkul')
            elif '毒付加' in s: ch[i]=s.replace('毒付加','Veneno')
        if ch:
            print(k,list(ch));
            for i,s in ch.items(): t[i]=fwtext(s)
            A.patch(k,t)
put('pub_msg.txt.lz7',{1:'Alta',2:'Ver',3:'Borrar',4:'Nombre',5:'Clase',6:'Grupo',7:'Salir'})
put('temple_msg.txt.lz7',{1:'Resuc.',2:'Curar',3:'Salir'})
put('shop_msg.txt.lz7',{3:'Purif.',4:'Ident.',12:'Armad.',13:'Accesor.',15:'Tecnic.'})
put('town.txt.lz7',{6:'Alta',8:'Borrar',9:'Nombre',10:'Clase',17:'Purif.',18:'Ident.',19:'Resuc.'})
