import re
R=[('Sin elemento','Neutro'),('Oscuridad:','Osc:'),(' de todo el grupo',' al grupo'),(' a todo el grupo',' al grupo'),(' del grupo',' grupo'),
('a un grupo enemigo','a grupo'),('de un grupo enemigo','de grupo'),('un grupo enemigo','grupo'),('a todos los enemigos','a todos'),('todos los enemigos','todos'),
('a 1 enemigo','a 1'),('de 1 enemigo','de 1'),('a 1 aliado','a 1'),('de 1 aliado','de 1'),('de un aliado','de 1'),('a un aliado','a 1'),
('dano fuerte','dano+'),('dano mayor','dano+'),('Luz: ',''),('Teletransporta','Lleva'),('Identifica','Ident.'),('probabilidad','prob.'),('resistencia','resist.'),
('velocidad','veloc.'),('paralisis','paralis.'),('petrificacion','petrif.'),('habilidades','hab.'),('habilidad','hab.'),('enemigos','enem.'),('enemigo','enem.'),(' de hechizos',' hech.'),('Reduce','Baja'),('Sube ','Sube '),('mucho','mucho'),(' mas',' +'),(' un rato',''),('objetos','obj.'),('objeto','obj.')]
def shorten(t,w):
    t=t.strip()
    for a,b in R:
        if len(t)<=w: break
        t=t.replace(a,b)
    return t
