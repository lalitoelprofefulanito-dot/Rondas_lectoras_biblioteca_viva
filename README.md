# Rondas Lectoras · Biblioteca Viva

App instalable (funciona sin internet) de la Biblioteca Viva de la Esc. Prim. Molino de Rosas para organizar las rondas lectoras con **selección autónoma de lectura**: cada grupo elige sus libros en un tendedero, y los libros **no regresan al anaquel hasta que se cierra la ronda**.

NIP de ingreso (4 dígitos): **0000** de fábrica. Se cambia en la pestaña «Respaldo»; si se olvida, en la pantalla de entrada «¿Olvidó su NIP?» lo regresa a 0000 sin borrar datos.

Para instalarla en el celular: abra la dirección de GitHub Pages en Chrome (Android) o Safari (iPhone) y toque «📲 Instalar».

## Pasos de cada ronda

1. **Armar ronda.** La app propone el lote de cada grupo: subserie del grado, libros que el grupo no ha leído, que están en el anaquel, sin repetir títulos entre grupos y ordenados por los gustos del Semáforo Lector. Se elige si va en 1 o 2 hojas de opciones.
2. **Recoger.** Lista por anaquel, entrepaño y N.º de acomodo. Al dictar o escribir el folio, la app dice a qué caja de grupo va el libro.
3. **Tendedero.** Por grupo: sorteo de turnos, el alumno toca su nombre y la portada que eligió, y escribe por qué lo eligió (opcional).
4. **Devolver.** Al dictar el folio, la app dice quién lo tenía y adónde va: a su anaquel (con N.º de acomodo) o a la «Colección de rondas».
5. **Reacomodar.** Lista ordenada de lo que regresa a los anaqueles. «Cerrar la ronda» agrega los libros que nadie eligió.

**Respaldo:** descarga un .json con todo y un .csv de préstamos para Excel.

## Actualizar los datos del acervo

```
pip install openpyxl pillow
python generar_datos.py Registro_Acervo_BibliotecaViva_AAAA-MM-DD.xlsx
```

Regenera `datos.js` (libros, ubicaciones, grupos, alumnos, libros leídos y gustos), las portadas de `portadas/` y la versión de caché de `sw.js`. Los libros de **Al sol solito** van en su anaquel original del Registro, igual que en Tandas de acomodo (`UBICACION_POR_SUBSERIE` vacío desde el 01/12/2026).

`lotes_iniciales.json` trae los lotes de la Ronda 3 (tendederos del 30/11/2026), que la app carga la primera vez que se abre.

## Publicar

GitHub → Settings → Pages → Deploy from a branch → `main` / raíz. La app queda en `https://lalitoelprofefulanito-dot.github.io/Rondas_lectoras_biblioteca_viva/`.
