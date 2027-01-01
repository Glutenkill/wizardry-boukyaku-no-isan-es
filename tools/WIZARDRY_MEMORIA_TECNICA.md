
## v61-v62: tildes en cadenas del ARM9, fuente de 8 px y rotulos
- `acc_arm9.py`: aplica `accentize` in situ a `arm9/slots_es.txt` y `packed_es.txt` (textos de combate). Solo escribe si cabe (slot <=62 caracteres o misma longitud); ~9 cadenas con signos de apertura no caben y quedan sin ellos.
- `name_font.build8`: lcfonts8 (7x7) no tiene sitio para tildes: los codigos acentuados apuntan al glifo de la letra base (nunca sale la "Phi").
- `bgtop.py` + `name_gfx11.build30`: HELP -> INFO en los 5bg de pantalla superior `status01/BG/status_u_bg01_00..06` y `bg04` (mapa 32x24 u16 + tiles 4bpp; cabecera 20 bytes; no crecer el fichero, los tiles sin usar pueden ser de otros mapas).
- `name_gfx11.build31`: etiquetas Hab/Obj del menu de combate en `b_bas_u000` con letras 3x5 de 1 px de trazo (el atlas se recorta en ventanas de ~20 px; texto mas ancho o desplazado queda cortado).
