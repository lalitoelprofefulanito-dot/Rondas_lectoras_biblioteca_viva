# TRASPASO · en qué se quedó el trabajo (máximo 40 líneas)
> Lo actualiza la IA al terminar cada sesión. La siguiente IA lo lee junto con AGENTS.md antes de empezar.

- Fecha y quién trabajó: 03/12/2026 · Claude
- Qué se pidió: cambiar BV-0088 y BV-0066 de la Ronda 3 por otros Libros del Rincón ya acomodados, en la app y en el plan.
- Qué se cambió:
  - 3.° A, hoja 1: sale BV-0088 «Matemática mente», entra BV-0849 «El diablo de los números» (Astrolabio, A4·E2).
  - 2.° A, hoja 2: sale BV-0066 «Juguemos a contar», entra BV-1447 «De cómo Fabián acabó con la guerra» (Pasos de luna, A6·E3).
  - lotes_iniciales.json: lotes actualizados + ajustes «rincon-3A-h1-2026-12-03» y «rincon-2A-h2-2026-12-03».
  - datos.js: solo se reemplazó rondaInicial por lotes_iniciales.json (lo mismo que hace generar_datos.py). Los libros no cambiaron.
  - aplicarAjustes(): ya no alcanza a «Ronda 30» (antes bastaba con que el nombre empezara con «Ronda 3»; caso 5 de tests/casos.md). Si un libro que sale ya estaba en una caja, la app avisa para regresarlo a su anaquel.
- Lotes vigentes de la Ronda 3: 251 libros (lotes + 17 ajustes). Antes y después, solo cambian esos 2 libros.
- 2.º paso (03/12): Eduardo seguía viendo los libros. Los ajustes «rincon-…» llevan «siempre»: se revisan en cada apertura y al cargar un respaldo (no solo una vez). Se reconocen también nombres como «Ronda 3 (…)» o «Ronda 3-…», nunca «Ronda 30». Respaldo muestra «Versión de la app» (VERSION_APP).
- 3.er paso (03/12): 1.° A, hoja 2: salen BV-1563 «Adivinanzas en mixteco» y BV-0271 «La Tierra»; entran BV-0146 «Las señales del cuerpo» (Eduardo: hay 2 ejemplares, uno en la Biblioteca de Aula de 1.° A) y BV-0773 «No sólo las alas sirven para volar» (Eduardo: ya devuelto de la ronda 1). Ajuste «1A-h2-2026-12-03» con «siempre». Lotes vigentes: 251.
- 4.º paso (03/12, 09:30, otra sesión): 2.° A, hoja 2: sale BV-0069 «El metal» (seguía en el lote); entra BV-1567 «¡A jugar! Lírica popular» (Pasos de luna, A7·E1; gusto juegos; no leído por 2.° A en R1-R2, no está en otro lote, en BA ni en rutas). Ajuste «2A-h2-metal-2026-12-03» con «siempre». VERSION_APP actualizada. Pendiente: reflejarlo en la hoja «Ronda 3 · Tendedero» del Registro junto con los cambios del 03/12.
- 5.º paso (03/12, 09:35): Eduardo eligió BV-0794 «Mi papá es un héroe» (Pasos de luna, A4·E1) en lugar de BV-1567; el ajuste «2A-h2-metal-2026-12-03» ahora saca BV-0069 y BV-1567 y mete BV-0794.
- 6.º paso (03/12, 09:35, Claude): HECHO en el Registro_Acervo_BibliotecaViva_2026-12-03.xlsx: hoja «Ronda 3 · Tendedero» igual a lotes_iniciales.json (257 libros; salidas del 03/12 en «Libros que salieron del tendedero», incluida BV-1567); BV-0146 cantidad 2; BV-0773 devuelto (Rutas R1 y «Dónde está hoy»); BV-0953 cantidad 2 (uno en el aula de 5.° A y otro en la biblioteca); todo anotado en «Actualizaciones». datos.js regenerado con generar_datos.py.
- Pendiente: decidir la regla R2. BV-0953 trae en el Registro la portada de BV-0946 (falta foto). Confirmar en qué Biblioteca de Aula está el otro ejemplar de BV-1575.
- 7.º paso (03/12, 09:45, Claude): Eduardo tachó 12 libros en capturas de la app. Ajustes «tachados-…-2026-12-03» con «siempre»: 2.° A h2 BV-1139→BV-0557, BV-1228→BV-2315, BV-1395→BV-0028; 3.° A h2 BV-2285→BV-0887; 4.° A h1 BV-1330→BV-0846; 5.° A h1 BV-0953→BV-0868; 5.° A h2 BV-1399→BV-0896; 6.° A h2 BV-1428→BV-0610, BV-1435→BV-0375, BV-1450→BV-0860, BV-1575→BV-1580, BV-1602→BV-0943. BV-1575 queda solo en 5.° A (Eduardo: uno de sus 2 ejemplares estaría en una Biblioteca de Aula; falta confirmar cuál). Registro _b actualizado (hoja Ronda 3 = lotes, 257) y «Actualizaciones». Simulación: un libro en caja que sale genera aviso; uno prestado se conserva.
- Qué NO tocar: datos.js a mano.
- Pruebas: ESLint 0 errores; aparato con la ronda guardada recibe el cambio (BV-0088 en caja → aviso para regresarlo; BV-0066 prestado → se conserva); «Ronda 30» intacta.
