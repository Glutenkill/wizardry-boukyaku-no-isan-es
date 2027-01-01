# Wizardry: Boukyaku no Isan (DS) - Traduccion al castellano

Traduccion al castellano (de Espana) de Wizardry: Boukyaku no Isan (Nintendo DS), realizada a partir de la ROM japonesa.

Traducido por Glutenkill.

## Contenido
- `tools/`: herramientas de descompresion LZ77, lectura de NitroFS, parcheo de mensajes y de la tabla de nombres.
- `traduccion/`: diccionarios de traduccion por archivo (`tr_*.py`), la tabla de nombres (`tr_names.txt`) y las cadenas del ejecutable (`packed_es.txt`, `slots_es.txt`).
- `tools/`: incluye tambien los scripts de graficos (`name_gfx*.py`) y de tablas/nombres (`arm9_names.py`, `name_tbl.py`).

## Capturas

![Titulo](docs/img/1_titulo.png)
![Intro](docs/img/2_intro.png)
![Dialogo](docs/img/3_dialogo.png)
![Menu](docs/img/4_menu.png)

## Estado
Traduccion completa: mensajes, objetos, hechizos, habilidades, combos, clases y razas, tablas de nombres (monstruos y objetos sin identificar), cadenas del ejecutable y graficos (menus, rotulos, tutoriales, creacion de personaje, banners). Los nombres de los personajes se mantienen en japones. Ultima prueba: v53.

## Documentacion
- `docs/WIZARDRY_MEMORIA_TECNICA.md`: formatos, herramientas y limites medidos de las cajas de texto.
- `docs/Wizardry_GLOSARIO.md`: glosario de terminos.

## Notas
- La fuente del juego no tiene acentos ni enye: el texto se escribe sin tildes ni n con tilde.
- Los codigos de control, variables y las abreviaturas de clase se mantienen sin cambios.
- No se incluye la ROM original ni la ROM traducida.

## Uso
Hace falta una copia legal de la ROM japonesa. Las herramientas leen la ROM original y escriben una nueva.
