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
- Pendiente: decidir la regla R2; anotar este cambio en la pestaña «Actualizaciones» del Registro vigente (se le pidió el Excel a Eduardo).
- Qué NO tocar: datos.js a mano.
- Pruebas: ESLint 0 errores; aparato con la ronda guardada recibe el cambio (BV-0088 en caja → aviso para regresarlo; BV-0066 prestado → se conserva); «Ronda 30» intacta.
