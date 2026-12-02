# Rondas Lectoras · Biblioteca Viva — ficha para cualquier IA
> Ficha oficial, aprobada por Eduardo el 01/12/2026. Solo Eduardo autoriza cambiar sus reglas.

Propósito: organizar las rondas lectoras con selección autónoma en tendedero (armar lotes, recoger, tendedero, devolver, reacomodar).
Usuario: el Promotor de Lectura, en su celular (Chrome Android). Archivos: `index.html` (app), `datos.js` (generado), `sw.js`.

## Reglas de la app (no cambiar sin permiso de Eduardo)
R1. Los libros no regresan al anaquel hasta que se cierra la ronda.
R2. Un título no se repite entre grupos salvo que haya ejemplares para todos.
    PENDIENTE: hoy el código reparte mientras quede cualquier ejemplar; Eduardo decidirá si se ajusta el código o el texto.
R3. Los ajustes del plan se aplican solo a la ronda con su código de plan (p. ej. `r3-2026-11-30`), nunca por el nombre («Ronda 3» ≠ «Ronda 30»).
R4. Cargar un respaldo COMBINA con lo que hay en el aparato; nunca borra préstamos sin avisar.
R5. NIP de entrada: 0000 de fábrica; «¿Olvidó su NIP?» lo regresa a 0000 sin borrar datos.
R6. `datos.js` solo se genera con `generar_datos.py` desde el Excel «Registro del acervo»; no se edita a mano. App y Excel siempre congruentes.
R7. Los libros de «Al sol solito» van en su anaquel original, igual que en Tandas (decisión de Eduardo, 01/12/2026).
R8. Letra grande y legible, sin colores pastel ni gris claro.

## Cómo verificar un cambio
- El Guardián 4D de GitHub debe quedar en verde.
- Correr los casos de `tests/casos.md` y pegar el resultado real.
- Probar en el celular: registrar un préstamo, recargar y confirmar que sigue ahí.

## Nunca
- Editar `tests/casos.md` ni borrar pruebas (solo Eduardo, con la marca `[pruebas-aprobadas]`).
- Dejar `catch` vacíos en operaciones que guardan datos: si no se guardó, la app lo dice.
- Datos de alumnos reales en el repositorio (es público).
- Cambios de más de 400 líneas en un solo paso; un cambio por petición. Excepción: Eduardo puede aprobar un cambio grande (p. ej. una actualización del motor de voz) con la marca `[cambio-grande-aprobado]` en el título al integrarlo; la IA nunca escribe esa marca.

## Trabajo con varias IA
Antes de empezar, leer esta ficha y `TRASPASO.md`. Al terminar, actualizar `TRASPASO.md`.
