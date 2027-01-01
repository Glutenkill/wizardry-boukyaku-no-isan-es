# Memoria tecnica Wizardry DS
- Mensajes: data/message/*.txt.lz7 = UTF-16LE TSV, filas CRLF; builder tsv2bin; mantener numero de filas (verify_msgs.py).
- Texto de combate en ARM9 (BLZ): arm9patch.py + slots_es.txt; ARM9 parcheado sin comprimir al final de la ROM.
- Graficos: .5tx (NTTX, paleta+8bpp) editable con gfx.py/name_gfx.py; .5bg/OBJD (cabeceras de lugar, ficha) NO decodificados.
- Fuente: avance fijo 12px; lcfonts8 glifo 0 en blanco (espacios).
- Herramientas: /home/claude/tools (ui_fix_lib.put, autoshort, item_rules, short_manual*.py, verify_msgs.py).
- Pendiente: cabeceras de lugar, titulo/credito Glutenkill, ficha de personaje, banners de hechizos (b_co_tw*), verificar combate/posada en emulador.

## Actualizacion v39 (2027-01-01)
- OBJD (sprites .5bg de UI): decodificado en `tools/objd.py` (clase Obj: layout/render/gp/sp/save). Cabecera: byte body+1 = 0x80|forma<<2|tam (forma 0 cuadrada, 1 ancha, 2 alta); rejilla de objetos (nw,nh) en body+8; datos en body+0x18+4*nw*nh; 4bpp, tiles por filas (1D); paleta 16 colores, indice 0 transparente.
- Texto de botones/iconos: `data/menuicon/dlcd_icon0xx/1xx` (OBJD 64x16, circulo del boton a la izquierda; texto en x17..62, y3..12). Script `tools/name_gfx3.py` (build9 = etiquetas de clase/raza/sexo de la ficha; build10 = botones).
- Atlas 5tx (8bpp) con textos de UI: `tools/name_gfx4.py`: build11 = `eventui/c_bas_u000` (rotulos de ciudad, Tiene/Precio/Nombre, Cancelar...), build12 = `camp/t_bas_u000` (menu de campamento), build13 = `battle/b_bas_u000` (Atacar/Magia/Defender/Huir, RAPIDO, botones), build14 = Si/No en los 3 atlas, build15 = menu del titulo (NUEVA PARTIDA...), build16 = credito "Traduccion: Glutenkill" en fondo inferior del titulo, build17 = `achievement/t_bas_u000`.
- Helpers: `draw()` (texto fitted con fuente Liberation Sans Narrow Bold), `wipe()`, `grad()` (texto con gradiente del original), `tools/atl.py`/`atl2.py` (render de atlas con regla de coordenadas), `tools/bgedit.py` (editor de BG con copia de tiles; sin usar aun: el render de status_u_bg03 parece desordenado, pendiente verificar).
- NOTA: `romfs.get` lee la ROM ORIGINAL; las build* reescriben el archivo completo desde el original, asi que se pueden aplicar en cualquier orden sobre cualquier ROM base (salvo que otro script edite el mismo archivo).
- Nombres de monstruos: `data/tbl/wizMonster.bin` (id FAT 5219, SIN comprimir), registros de 108 bytes, nombre UTF-16 fullwidth en offset 0 (max 14 caracteres, stats desde offset 30). Script `tools/tr_monsters.py` (diccionario JP->ES, 233 nombres). 
- Menus: shop_msg 14/15 = Hechizos/Tecnicas; inn_msg 2 = Nivel; town 13/63 = Reposar.
- Pendiente: etiquetas del BG de ficha (status02 bg03: ATK/AC/STR..., Magician/Priest/Alchemist/Skill, HP/Lv/EXP, HELP), subtitulo del logo (top screen), banners de hechizos `battle/c/b_co_tw*`, cajas de nombres de clase en tavern, texto del soldado.

## Actualizacion v40
- Banners de hechizos/combos de combate `data/battle/c/b_co_tw001-011.5tx.lz7`: IMGE 256x64 4bpp lineal (nibble bajo primero), paleta 16 colores, indice 0 transparente. Decodificador: `tools/tw.py`. Traduccion: `tools/name_gfx5.py` (build19, rellena cada grupo de texto con fuente Liberation Sans Narrow Bold Italic conservando el color de cada fila). Uso: `python3 name_gfx5.py SRC DST`.
- Pendiente: en tw001 quedan kanji de sub-rotulos (双牙 火 氷 雷, 円陣) y en tw005/tw008 la tercera fila sobrante; no se sabe como el juego corta las celdas.
- v40 = v39 + build19.

## Actualizacion v41
- Mensajes camp_msg/temple_msg acortados (ui_fix_lib.put sobre v40).
- `bgedit.py` corregido para el BG de status02 (mapa en offset 18, tiles tras 2 bytes extra, 4bpp). `name_gfx6.build20` traduce las etiquetas de la ficha (Mago/Clerigo/Alquim./Habil.) y AYUDA en `status02/BG/status_u_bg03.5bg.lz7` (recolor por celda a la mejor paleta de 16 colores).
- Logo del titulo: `data/title/t_bg_u_000.5bg.lz7` son 12 sprites OBJD 64x64 a 8bpp (4x3). `name_gfx7.build21` sustituye el subtitulo por "Legado del Olvido" (fondo copiado 30px mas abajo).
- Pantallas de ayuda/tutorial `data/eventbg/bg_help01-07.5tx` y banner `data/battle/c/b_new_coc_001.5tx` ("Combo activado!", "Listo?"): `name_gfx8.build22`, con inpaint de OpenCV (Telea) sobre el texto y texto nuevo encima.
- `name_gfx5.build19` ampliado: subrotulos de tw001 (Colmillo/Fuego/Hielo/Rayo/Circulo) y limpieza de filas basura de tw005/tw008.
- Pendiente: nombres de clase en cajas, nombre del monje guerrero, texto del soldado (no localizado), pruebas en juego.

## Actualizacion v42
- CAUSA de los menus/lugares/botones en japones (v39-v41): `name_gfx4.build14` releia el atlas ORIGINAL y pisaba build11-13. Regla: toda build grafica debe leer de la ROM que se esta construyendo (`viewrom.use(rom)` = romfs.get sobre la ROM parcheada) y el orden es build11->12->13->14. Las builds que parten del original (name_gfx8.build22) se ejecutan SIN viewrom.
- `@2d/@3d/@8d` se convertian a ancho completo por `fwtext` (TOK no casaba digitos): ya corregido en cha_make_msg/inn_msg.
- ARM9 (`arm9/packed_es.txt`): '/' se convierte en salto de linea; usar '-' (Arr-Abj, Izq-Der). Pantalla de controles: max ~13 car/linea. Confirmacion de combate: 'Empezar?/Seguro?'.
- `build_v42_msgs.py`: prologo OP (town_msg 41-50), sysmsg 40, avisos "Ya puedes..." (common_msg), descripciones Elfo/Porkul, 'Monje G.', menus taberna (<=7 car), templo (<=6), tienda.
- `name_gfx9.py`: titulos de los 37 tips (data/eventcha/tips) + ventana de tienda del tutorial. Nombres de habilidades/hechizos del tutorial de tienda (bg_help04/05) salen de la tabla real (Matamuertos, Kirijutsu, Golpe veloz, Potenciar hielo, Maestro escudo; Bola de fuego, Dormir, Armadura propia, Absorbedor, Toque glacial, Muro de fuego).
- Porkle -> Porkul (mensajes, banner pn005, st2_ra_005).

- v43: intro (town_msg 41-50) rehecha: una letra ASCII pegada a un codigo (\bold+Que) se leia como codigo desconocido y colgaba; poner primera letra en ancho completo, lineas <=18 car, usar el punto suspensivo original.

- v44: CAUSA real de @2d literal: tsv2bin.TOK (y aplicar_cortos.TOK) no casaba digitos y apply_tr.patch->build() pasaba @2d a ancho completo en CADA patch. Corregido TOK=@[A-Za-z0-9_]+. Menus tienda/taberna abreviados (Regist., Armad., Acces., Hechiz., Tecnic., Objet.), Objet. en menu de combate, clases de objetos con espacios (Gu Sa Lo Ni).

## v48
- ARM9 0xf9310.. : "装備不可/装備済み/習得不可/習得可/習得済み" -> No equip./Equipado/No apto/Apto/Aprendido (packed_es.txt).
- bg_item_1..4 (objetos clave): rotulo + "DUMMY DATA" sustituidos (tools/name_gfx10.py build24).
- Cajas de descripcion: limite real 14-15 chars/linea; TOK debe incluir digitos (@2d).

## v49-v50
- Nombres de hechizos (tabla ARM9 0xcf280, registro 0x22, max 10 car.) y habilidades (0xc9bc6, registro 0x28, max 12 car.) traducidos: tools/arm9_names.py (apply(d) sobre build_arm9). Los nombres japoneses NO estan en los mensajes (la columna Comment es solo referencia).
- Rotulo "HELP" de la pantalla superior = data/achievement/a_mbg_002.5tx (255x256 fondo) -> AYUDA (name_gfx10.build25).
- Etiqueta de objetos del menu de combate acortada a "Obj." (build26).

## v51
- Combos (ARM9 0xbaa9a.., reg. 0x28, 12 car.), clases Cleri/Mago/Alquimista (0xd0f98), "＜なし＞"->"<Nada>", "おおっと！"->"Vaya!" (arm9_names.py / packed_es.txt).
- Banners "Mission Failed/Clear" (data/battle/m/b_mi_u000/u001) -> Mision fallida/cumplida (name_gfx10.build27).
- Escaneo grafico: resto de 5tx son retratos/sprites (sin texto visible) salvo dev: "Slide - P TEST", etiquetas 笑/怒 en sprites de eventcha (internas).

## v52
- data/eventui/ulcd/*.5bg (version verde de la creacion de personaje, seguia en japones): razas, clases, Puntos bonus, INIC./REQ., PARAMETROS (name_gfx10.build28). Revisados todos los 5bg restantes: ya estaban en espanol.

## v53
- Escaneo total de archivos: unicos restos reales = ev/dan2_10_3 (dialogo de Aban sin traducir; OJO: su fila 2 no cierra comillas, estructura original; se sustituyo por reemplazo directo, no con put()), tablas data/tbl: wizItemUncertName (tipos de objeto sin identificar), wizMonsterUncert (nombres de monstruo sin identificar, reg. 32 bytes: flag+nombre 14 car.), wizItemList 'Clave N' (tools/name_tbl.py).
- Resto de filas japonesas en mensajes = 'ダミー' (relleno sin uso), archivos chatest* (depuracion), nombres propios y creditos del staff (se dejan).
