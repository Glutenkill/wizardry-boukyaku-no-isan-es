import sys;sys.path.insert(0,'/home/claude/tools')
from name_gfx8 import *
TITLES={1:'Formacion',2:'Combate',3:'Trampas',4:'Hechizos',5:'Tecnicas',6:'Mision',7:'Combo',8:'Combo',9:'Taberna',10:'Taberna',11:'Clase',12:'Templo',13:'Posada',14:'Posada',15:'Tienda',16:'Equipo',17:'Equipo',18:'Objetos',19:'Objetos',20:'Escaleras',21:'Escaleras',22:'Zona especial',23:'Zona especial',24:'Combate',25:'Zona especial',26:'Puerta especial',27:'Puerta especial',28:'Trampa',29:'Trampa',30:'Trampa',31:'Trampa',32:'Roca rodante',33:'Muro fragil',34:'Interruptor',35:'Golem',36:'Ascensor',37:'Guardado'}
def build23(rom):
    for k,ti in TITLES.items():
        t=Tx('data/eventcha/tips/tips%02d.5tx.lz7'%k)
        R=(6,2,79,26)
        inpaint(t,R,lambda c:lum(c)<330 and lum(c)>=0 and (lum(c)<260 or lum(c)>640),4)
        inpaint(t,(80,2,106,23),lambda c:lum(c)>700 or lum(c)<40,3)
        draw(t,10,5,78,23,ti,t.near((255,255,255)),t.near((10,10,10)),smax=14,smin=8,align='l')
        if k==15:
            hd=pick(t,(90,5,150,15),lum);inpaint(t,(88,4,152,16),lambda c:lum(c)>300)
            draw(t,90,5,152,15,'Tienda Modamas',hd,None,smax=10,align='l')
            W=t.near((235,235,235))
            for (a,b),s_ in (((221,231),'Comprar'),((231,241),'Vender'),((241,251),'Desmald.')):
                inpaint(t,(14,a,54,b),lambda c:lum(c)>330);draw(t,14,a,54,b,s_,W,None,smax=9,align='l')
            inpaint(t,(66,246,108,255),lambda c:lum(c)>330);draw(t,68,246,108,255,'Salir',W,None,smax=9,align='l')
            inpaint(t,(80,198,150,208),lambda c:lum(c)>330);draw(t,82,198,150,208,'Identificar todo?',W,None,smax=9,align='l')
            for (a,b),s_ in (((88,121),'Si'),((148,181),'No')):
                inpaint(t,(a,225,b,236),lambda c:lum(c)>300);draw(t,a,225,b,236,s_,W,None,smax=9)
            for (a,b),s_ in (((198,208),'Aceptar'),((210,219),'Salir'),((222,232),'Campar')):
                inpaint(t,(224,a,255,b),lambda c:lum(c)>330);draw(t,226,a,255,b,s_,W,None,smax=8,align='l')
        t.save(rom)
if __name__=='__main__':
    import viewrom
    rom=bytearray(viewrom.use(sys.argv[1]));build23(rom);open(sys.argv[2],'wb').write(rom)
