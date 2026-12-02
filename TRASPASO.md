# TRASPASO · en qué se quedó el trabajo (máximo 40 líneas)
> Lo actualiza la IA al terminar cada sesión. La siguiente IA lo lee junto con AGENTS.md antes de empezar.

- Fecha y quién trabajó: 01/12/2026 · Claude
- Qué se pidió: que «Al sol solito» vaya en su anaquel original, como en Tandas; oficializar AGENTS.md y tests/casos.md.
- Qué se cambió: UBICACION_POR_SUBSERIE vacío en generar_datos.py; en datos.js los 59 libros de Al sol solito toman la ubicación del Registro (la misma de Tandas); ubicacionEspecial vacío; caché de sw.js renovada.
- Decisiones: Al sol solito en su anaquel original (Eduardo, 01/12/2026). datos.js se ajustó sin el Excel; la próxima vez que se regenere con generar_datos.py dará el mismo resultado.
- Pendiente: decidir la regla R2 (repetir títulos entre grupos); arreglos de persistencia, respaldo que combina y «Ronda 30».
- Qué NO tocar: datos.js a mano (salvo este ajuste documentado).
- Pruebas: Rondas y Tandas idénticas en 1,893 libros (ubicación, ejemplares, títulos) · prueba de humo sin errores JS.
