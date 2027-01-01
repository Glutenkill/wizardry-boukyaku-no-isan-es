# Wizardry: Boukyaku no Isan (DS) - Traduccion al castellano

Traduccion al castellano (de Espana) de Wizardry: Boukyaku no Isan (Nintendo DS), realizada a partir de la ROM japonesa.

Traducido por Glutenkill.

## Descarga del parche
El parche esta en la seccion **Releases** de este repositorio (tambien en `parche/Wizardry_Boukyaku_no_Isan_ES.xdelta`). Es un parche **xdelta** que se aplica sobre la ROM japonesa original (con xdelta UI, DeltaPatcher o `xdelta3 -d -s original.nds parche.xdelta salida.nds`).

ROM original (japonesa, High Road) - tamano 67108864 bytes:
- CRC32: 75F9FF0A
- MD5: d1eae75017e4a4c2f336e558eade50a2
- SHA-1: 9a65a599871dce5cf0c07f7e545c592ed41109a9

ROM parcheada (v1.1) - tamano 67108864 bytes:
- CRC32: 0AD5E256
- MD5: 9b16526880974309cb60a94d0f6c3eef
- SHA-1: d26e7322bec06478bd7730f4e8f55a87cca58f0e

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
Traduccion completa: mensajes, objetos, hechizos, habilidades, combos, clases y razas, tablas de nombres (monstruos y objetos sin identificar), cadenas del ejecutable y graficos (menus, rotulos, tutoriales, creacion de personaje, banners). Los nombres de los personajes se mantienen en japones. Version actual: v1.1 (con tildes y enye tambien en los textos de combate).

## Documentacion
- `docs/WIZARDRY_MEMORIA_TECNICA.md`: formatos, herramientas y limites medidos de las cajas de texto.
- `docs/Wizardry_GLOSARIO.md`: glosario de terminos.

## Notas
- La fuente original no traia tildes ni enye: se han dibujado los glifos a, e, i, o, u con tilde, n con tilde, u con dieresis y los signos de apertura (¿ ¡) en las fuentes de 12 y 10 px (`tools/name_font.py`). Las mayusculas con tilde no caben en la casilla y se escriben sin ella.
- Algunos rotulos de imagenes y cadenas del ejecutable siguen sin tilde.
- Los codigos de control, variables y las abreviaturas de clase se mantienen sin cambios.
- No se incluye la ROM original ni la ROM traducida: solo el parche.

## Uso
Hace falta una copia legal de la ROM japonesa. Para jugar basta con aplicar el parche. Las herramientas de `tools/` leen la ROM original y escriben una nueva (para quien quiera reconstruirla o adaptarla).
