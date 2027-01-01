import sys,re,itertools,collections;sys.path.insert(0,'/home/claude/tools')
from spellchecker import SpellChecker
SP=SpellChecker(language='es');WF=SP.word_frequency
CODE={'á':0xff3e,'é':0xff40,'í':0xff5b,'ó':0xff5c,'ú':0xff5d,'ñ':0xff03,'ü':0xff04}
def enc(w): return ''.join(chr(CODE[c]) if c in CODE else chr(ord(c)+0xfee0) for c in w)
VOW={'a':'á','e':'é','i':'í','o':'ó','u':'ú'}
def variants(w):
    pos=[(i,VOW[c]) for i,c in enumerate(w) if c in VOW]+[(i,'ñ') for i,c in enumerate(w) if c=='n']
    out=set()
    for k in (1,2):
        for comb in itertools.combinations(pos,k):
            idx=[i for i,_ in comb]
            if len(set(idx))<k: continue
            if sum(1 for _,c in comb if c!='ñ')>1: continue
            if sum(1 for _,c in comb if c=='ñ')>1: continue
            l=list(w)
            for i,c in comb: l[i]=c
            out.add(''.join(l))
    return out
MANUAL={'aqui':'aquí','ahi':'ahí','alli':'allí','asi':'así','tambien':'también','despues':'después','ademas':'además','todavia':'todavía','adios':'adiós','mas':'más','mascara':'máscara','primera':'primera','ojala':'ojalá','quiza':'quizá','quizas':'quizás','tal vez':'tal vez','jamas':'jamás','detras':'detrás','atras':'atrás','ademas':'además','tampoco':'tampoco','veras':'verás','sera':'será','seran':'serán','estara':'estará','estaran':'estarán','habra':'habrá','tendra':'tendrá','tendras':'tendrás','podra':'podrá','podras':'podrás','vendra':'vendrá','vendras':'vendrás','sabras':'sabrás','seras':'serás','haras':'harás','diras':'dirás','veras':'verás','estaras':'estarás','habras':'habrás','iras':'irás','querras':'querrás','saldras':'saldrás','pondras':'pondrás','hara':'hará','haran':'harán','dira':'dirá','vera':'verá','tambien':'también','aca':'acá','senor':'señor','anade':'añade','anaden':'añaden','anadir':'añadir','anadido':'añadido','senora':'señora','ano':'año','anos':'años','nino':'niño','nina':'niña','ninos':'niños','ninas':'niñas','manana':'mañana','espanol':'español','sueno':'sueño','suenos':'sueños','pequeno':'pequeño','pequena':'pequeña','dueno':'dueño','compania':'compañía','companero':'compañero','companeros':'compañeros','companera':'compañera','montana':'montaña','cabana':'cabaña','extrano':'extraño','extrana':'extraña','enganar':'engañar','banar':'bañar','danar':'dañar','dano':'daño','danos':'daños','diseno':'diseño','pais':'país','paises':'países','cafe':'café','mama':'mamá','papa':'papá','camion':'camión','corazon':'corazón','razon':'razón','cancion':'canción','nacion':'nación','poder':'poder','energia':'energía','magia':'magia','sabiduria':'sabiduría','valentia':'valentía','tia':'tía','tio':'tío','dia':'día','dias':'días','maldicion':'maldición','bendicion':'bendición','leyenda':'leyenda','heroe':'héroe','heroes':'héroes','heroina':'heroína','espiritu':'espíritu','espiritus':'espíritus','angel':'ángel','arbol':'árbol','arboles':'árboles','dificil':'difícil','facil':'fácil','util':'útil','inutil':'inútil','debil':'débil','rapido':'rápido','rapida':'rápida','lento':'lento','unico':'único','unica':'única','ultimo':'último','ultima':'última','ultimos':'últimos','ultimas':'últimas','proximo':'próximo','proxima':'próxima','magico':'mágico','magica':'mágica','magicos':'mágicos','magicas':'mágicas','sagrado':'sagrado','misterio':'misterio','mision':'misión','misiones':'misiones','accion':'acción','reaccion':'reacción','ilusion':'ilusión','vision':'visión','decision':'decisión','version':'versión','posicion':'posición','habitacion':'habitación','direccion':'dirección','informacion':'información','situacion':'situación','condicion':'condición','proteccion':'protección','recuperacion':'recuperación','seleccion':'selección','opcion':'opción','opciones':'opciones','historia':'historia','peligro':'peligro','telefono':'teléfono','musica':'música','ultimamente':'últimamente','practica':'práctica','tecnica':'técnica','tecnicas':'técnicas','basico':'básico','basica':'básica','basicas':'básicas','basicos':'básicos','fisico':'físico','fisica':'física','fisicos':'físicos','fisicas':'físicas','explosion':'explosión','oscuridad':'oscuridad','veneno':'veneno','paralisis':'parálisis','baculo':'báculo','arbol':'árbol','escudo':'escudo','armadura':'armadura','baston':'bastón','espada':'espada','pocion':'poción','pociones':'pociones','talisman':'talismán','camara':'cámara','catedral':'catedral','subterraneo':'subterráneo','subterranea':'subterránea','laberinto':'laberinto','mazmorra':'mazmorra','aventurero':'aventurero','aventureros':'aventureros','clerigo':'clérigo','clerigos':'clérigos','alquimista':'alquimista','mago':'mago','ladron':'ladrón','ladrones':'ladrones','guerrero':'guerrero','samurai':'samurái','ninja':'ninja','bishop':'bishop','pie':'pie','unico':'único'}
MANUAL={k:v for k,v in MANUAL.items() if k!=v}
# palabras que nunca se acentuan (ambiguas o nombres)
MAN2={'estan':'están','dare':'daré','habre':'habré','debi':'debí','senala':'señala','senalan':'señalan','venis':'venís','esperareis':'esperaréis','tendreis':'tendréis','vendreis':'vendréis','sabreis':'sabréis','podreis':'podréis','hareis':'haréis','direis':'diréis','sereis':'seréis','estareis':'estaréis','habreis':'habréis','ireis':'iréis','habeis':'habéis','sabeis':'sabéis','quereis':'queréis','podeis':'podéis','teneis':'tenéis','estais':'estáis','estes':'estés','preparate':'prepárate','callate':'cállate','levantate':'levántate','dejalo':'déjalo','miralo':'míralo','dimelo':'dímelo','escuchame':'escúchame','ayudame':'ayúdame','ayudanos':'ayúdanos','perdoname':'perdóname','esperame':'espérame','sigueme':'sígueme','acompananos':'acompáñanos','acompaname':'acompáñame','tomalo':'tómalo','usalo':'úsalo','abrelo':'ábrelo','dejame':'déjame','dejanos':'déjanos','ayudalo':'ayúdalo','ayudala':'ayúdala','escuchalo':'escúchalo','mirame':'mírame','miranos':'míranos','creeme':'créeme','dame':'dame','sientate':'siéntate','vistete':'vístete','cuidate':'cuídate','tranquilizate':'tranquilízate','animate':'ánimate','date':'date','ponte':'ponte','fijate':'fíjate','atrevete':'atrévete','quedate':'quédate','acercate':'acércate','apartate':'apártate','alejate':'aléjate','vuelvete':'vuélvete','muevete':'muévete','despidete':'despídete','rindete':'ríndete','escondete':'escóndete','apurate':'apúrate','rapido':'rápido'}
MAN2.update({'apunala':'apuñala','critico':'crítico','escalofrio':'escalofrío','toxico':'tóxico','duo':'dúo','guadana':'guadaña','burlon':'burlón','guardian':'guardián','extrana':'extraña','timido':'tímido','apunalar':'apuñalar','item':'ítem'})
KEEP=set('quiere quieres quiera quieras sofi fufu dagon domino ya no si se te de el la lo le les me mi tu su un una es son ser era fue ha he han hay hoy ahora solo sola solos solas este esta estos estas ese esa esos esas aun que quien cual como donde cuando cuanto por para con sin sobre entre hasta desde tan muy pero sino cuando mientras fin final parte forma modo nivel lado lugar cosa vez veces tiempo gente vida muerte mundo nombre grupo tipo poder fuerza agua fuego tierra aire luz sombra tesoro camino puerta llave hierro oro plata cuerda mapa rey reina dios diablo oso'.split())
INT={'que','quien','quienes','cual','cuales','como','donde','cuando','cuanto','cuanta','cuantos','cuantas','adonde'}
INTACC={'que':'qué','quien':'quién','quienes':'quiénes','cual':'cuál','cuales':'cuáles','como':'cómo','donde':'dónde','cuando':'cuándo','cuanto':'cuánto','cuanta':'cuánta','cuantos':'cuántos','cuantas':'cuántas','adonde':'adónde'}
PREP={'a','de','en','por','para','con','hasta','desde','y','o'}
def restore(w):
    if w in MAN2: return MAN2[w]
    if w in KEEP or len(w)<3 and w not in MANUAL: return w
    if w in MAN2: return MAN2[w]
    if w in MANUAL: return MANUAL[w]
    if re.search(r'(cion|sion)$',w) and len(w)>5: return w[:-4]+('ción' if w.endswith('cion') else 'sión')
    if w.endswith('mente') and len(w)>8:
        b=w[:-5];r=restore(b)
        if r!=b: return r+'mente'
        return w
    INF=lambda x:len(x)>=5 and WF[x]>300 and x[-2:] in ('ar','er','ir')
    if len(w)>4 and WF[w]<3000 and w not in ('primera','tercera','barrera','mentira','media','mascara'):
        if re.search(r'(ar|er|ir)[aá]$',w) and w[-1]=='a' and w[-3:-1] in('ar','er','ir') and INF(w[:-1]+'') is False and INF(w[:-1]+'r') and w[:-1]+'r' not in ('cara',): pass
        if w[-1]=='a' and INF(w[:-1]): return w[:-1]+'á'
        if w.endswith('ras') and INF(w[:-2]+'r') is False and INF(w[:-2]) : return w[:-2]+'ás'
        if w.endswith('an') and len(w)>5 and w[-3]=='r' and INF(w[:-2]): return w[:-2]+'án'
        if w.endswith('re') and INF(w[:-1]) and w[-3] in 'aei': return w[:-1]+'é'
        if w.endswith('io') and w not in ('dio','vio') and (INF(w[:-2]+'er') or INF(w[:-2]+'ir')) and WF[w]==0: return w[:-2]+'ió'
    if len(w)>5 and w[-3:] in ('ias','ian') and w not in ('historias','sabias') and (INF(w[:-3]+'er') or INF(w[:-3]+'ir')): return w[:-3]+'í'+w[-2:]
    if len(w)>5 and w[-3:]=='ais' and INF(w[:-3]+'ar'): return w[:-3]+'áis'
    if len(w)>6 and w[-3:]=='eis' and INF(w[:-3]): return w[:-3]+'éis'
    if len(w)>5 and w[-3:]=='eis' and (INF(w[:-3]+'er') or INF(w[:-3]+'ir')): return w[:-3]+'éis'
    if len(w)>4 and w.endswith('ia') and w not in ('hacia','guia','sabia','valia','tunia','media','comedia','tragedia') and (INF(w[:-2]+'er') or INF(w[:-2]+'ir')): return w[:-2]+'ía'
    f0=WF[w]
    vs=[(WF[v],v) for v in variants(w) if WF[v]>0]
    if not vs: return w
    f1,v=max(vs)
    if (f0==0 and f1>=10000) or (f0>0 and f1>3*f0): return v
    return w

FW=re.compile(r'[Ａ-Ｚａ-ｚ]+')
FW2=re.compile('[Ａ-Ｚａ-ｚ\uff3e\uff40\uff5b\uff5c\uff5d\uff03\uff04]+')
REV={v:k for k,v in CODE.items()}
TERM='．！？'
def asc(s): return ''.join(REV.get(ord(c)) or chr(ord(c)-0xfee0) for c in s)
QI,EX=chr(0xff02),chr(0xff07)
END_OK=set('．，！？')
def process(msg,maxlen,stats=None,maxlines=3):
    global MAXL
    MAXL=maxlines
    toks=[(m.start(),m.end(),asc(m.group())) for m in FW.finditer(msg)]
    if not toks: return msg
    # sentencias
    sent=[];cur=0
    bounds=[i for i,c in enumerate(msg) if c in TERM and not (c=='．' and ((i>0 and msg[i-1]=='．') or msg[i+1:i+2]=='．'))]
    # asignar sentencia a cada token
    def sid(pos):
        n=0
        for b in bounds:
            if b<pos: n+=1
        return n
    info=[]
    for k,(s,e,w) in enumerate(toks):
        si=sid(s)
        term=None
        nb=[b for b in bounds if b>=s]
        if nb: term=msg[nb[0]] if sid(nb[0])==si else None
        # clause-first: no hay otro token entre la ultima coma/inicio sentencia y este
        first=True
        if k>0 and sid(toks[k-1][0])==si:
            gap=msg[toks[k-1][1]:s]
            first=('，' in gap) or ('、' in gap) or ('\\p' in gap)
        info.append((si,term,first))
    out=list(msg);newtok={}
    def prevw(k): return toks[k-1][2].lower() if k>0 and info[k-1][0]==info[k][0] else ''
    def nextw(k): return toks[k+1][2].lower() if k+1<len(toks) and info[k+1][0]==info[k][0] else ''
    for k,(s,e,w) in enumerate(toks):
        si,term,first=info[k]
        lw=w.lower();cap=w[0].isupper();allcap=len(w)>1 and w.isupper()
        if allcap: continue
        if cap and not first: continue
        nw=None
        pw=prevw(k);nx=nextw(k)
        gapafter=msg[e:e+1]
        atend=(nx=='' and (gapafter in ('',)+tuple(END_OK)+('\n','\\') or True) and nx=='')
        if term in ('？','！') and lw in INT and (first or (pw in PREP and not (pw=='de' and lw=='que'))):
            nw=INTACC[lw]
        elif lw=='mas': nw='más'
        elif lw=='si' and gapafter in ('，','．','！','？',''): nw='sí'
        elif lw=='el' and gapafter in ('，','．','！','？') : nw='él'
        elif lw=='mi' and gapafter in ('，','．','！','？'): nw='mí'
        elif lw=='tu' and gapafter in ('，','．','！','？'): nw='tú'
        elif lw=='tu' and (nx in {'eres','estas','tienes','puedes','has','vas','sabes','quieres','mismo','lo','me','no','tambien'} and first or (nx=='' and pw in PREP)): nw='tú'
        elif lw=='se' and pw=='no' and nx in {'que','si','nada','quien','como','donde','cuando','cuanto','cual','por',''}: nw='sé'
        elif lw=='se' and pw=='yo': nw='sé'
        elif lw=='esta' and nx in {'muy','bien','mal','en','lleno','llena','casi','sin','a','cerrado','cerrada','abierto','abierta','vacio','vacia','listo','lista','aqui','ahi','alli','solo','sola','ocupado','ocupada','herido','herida'} and pw not in PREP: nw='está'
        elif lw=='esta' and pw in {'donde','como','que','quien','cuando','ya','ahora'} and term!=None: nw='está'
        elif lw=='esta' and (re.search(r'(ado|ido|ada|ida|ando|iendo)$',nx) or nx in {'loco','loca','vivo','viva','muerto','muerta','enfermo','enferma','cerca','lejos','seguro','segura','feliz','triste','furioso','furiosa','aqui','ahi','alli','ocupado','tranquilo','tranquila','despierto','despierta','dormido','dormida','herido','herida','atrapado','atrapada'}) and pw not in PREP: nw='está'
        elif lw=='estas' and (pw in {'que','si','tu','como','donde'} or nx in {'muy','bien','mal','seguro','segura','listo','lista','en','aqui'}): nw='estás'
        elif lw=='de' and nx in {'nada','nadie'} and False: nw=None
        if nw is None and pw=='se' and lw.endswith('o') and len(lw)>4 and WF[lw[:-1]+'ar']>300 and WF[lw]<2000000 and lw[-2]!='i': nw=lw[:-1]+'ó'
        if nw is None:
            r=restore(lw)
            if r!=lw:
                if cap and r[0]!=lw[0]: r=None
                nw=r
        if nw and nw!=lw:
            res=(nw[0].upper()+nw[1:]) if cap else nw
            newtok[k]=res
            if stats is not None: stats[(w,res)]+=1
    # reconstruir
    res=[];last=0
    for k,(s,e,w) in enumerate(toks):
        res.append(msg[last:s]);res.append(enc(newtok[k]) if k in newtok else msg[s:e]);last=e
    res.append(msg[last:]);msg=''.join(res)
    # signos de apertura
    toks=[(m.start(),m.end(),asc(m.group())) for m in FW2.finditer(msg)]
    bounds=[i for i,c in enumerate(msg) if c in TERM and not (c=='．' and ((i>0 and msg[i-1]=='．') or msg[i+1:i+2]=='．'))]
    ins=[]
    prev=-1
    TAG={'no','verdad','cierto','eh','vale','correcto','cierta','ok'}
    def back(pos):
        # retrocede sobre variables @xxx y espacios inmediatamente anteriores
        while True:
            m=re.search(r'(@\w+)(?:[\u3000 ]*)$',msg[:pos])
            if m and pos-m.start(1)<30: pos=m.start(1)
            else: return pos
    bi=0
    while bi<len(bounds):
        b=bounds[bi]
        if msg[b] in '？！':
            ts=[t for t in toks if prev<t[0]<b]
            combo=False
            if bi+1<len(bounds) and bounds[bi+1]==b+1 and msg[b+1] in '？！' and msg[b]!=msg[b+1]: combo=True
            if ts:
                st=ts[0]
                if msg[b]=='？' or combo:
                    for t in ts:
                        txt=msg[t[0]:t[1]]
                        if any(txt.lower()==enc(x) for x in INTACC.values()):
                            seg=msg[prev+1:t[0]];c=seg.rfind('，')
                            if c>=0: st=[u for u in ts if u[0]>prev+1+c][0]
                            break
                    else:
                        # coletilla ", no?"
                        seg=msg[prev+1:b];c=seg.rfind('，')
                        if c>=0:
                            tail_=[u for u in ts if u[0]>prev+1+c]
                            if tail_ and len(tail_)<=2 and tail_[0][2].lower() in TAG: st=tail_[0]
                pos=back(st[0])
                if combo: ins.append((pos,EX+QI))
                else: ins.append((pos,QI if msg[b]=='？' else EX))
            if combo: bi+=1;prev=bounds[bi];bi+=1;continue
        prev=b;bi+=1
    for pos,ch in sorted(ins,reverse=True):
        r=place(msg,pos,ch,maxlen)
        if r is None:
            if stats is not None: stats[('SKIP-'+ch,'')]+=1
        else: msg=r
    return msg
def vis(l): return len(re.sub(r'\\[a-z]+\d*|@\w+','',l))
def place(msg,pos,ch,maxlen):
    n=len(ch)
    ls=msg.rfind('\n',0,pos)+1;le=msg.find('\n',pos)
    if le<0: le=len(msg)
    if vis(msg[ls:le])+n<=maxlen: return msg[:pos]+ch+msg[pos:]
    ps=msg.rfind('\\p',0,pos);ps=0 if ps<0 else ps+2
    pe=msg.find('\\p',pos);pe=len(msg) if pe<0 else pe
    seg=msg[ps:pe];rp=pos-ps;seg=seg[:rp]+ch+seg[rp:]
    lines=seg.split('\n')
    off=0;li=0
    for k,l in enumerate(lines):
        if rp+n<=off+len(l): li=k;break
        off+=len(l)+1
    words=' '.join(lines[li:]).split('\u3000')
    words=[w for w in ' '.join(lines[li:]).replace('\u3000',' ').split(' ') if w!='']
    out=[];cur=''
    for w in words:
        if cur=='' : cur=w
        elif vis(cur)+1+vis(w)<=maxlen: cur+='\u3000'+w
        else: out.append(cur);cur=w
    out.append(cur)
    if li+len(out)>max(len(lines),MAXL): return None
    if any(vis(x)>maxlen for x in out): return None
    new=lines[:li]+out
    # conserva lineas sobrantes vacias
    new+= ['']*max(0,len(lines)-li-len(out))
    return msg[:ps]+'\n'.join(new)+msg[pe:]
