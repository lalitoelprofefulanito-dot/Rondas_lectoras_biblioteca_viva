# Casos de prueba · Rondas Lectoras
> Esta tabla es de Eduardo. La IA puede LEERLA y convertirla en pruebas automáticas, pero NO cambiarla.
> Para cambiarla, el commit debe llevar la marca `[pruebas-aprobadas]`.
> Casos aprobados por Eduardo el 01/12/2026.

| # | Situación | Datos de entrada | Resultado esperado | ✔ |
|---|---|---|---|---|
| 1 | Guardar y recargar | Prestar BV-0452 a un alumno de prueba; recargar la página | El préstamo sigue en «Ya eligieron» | ✔ |
| 2 | Deshacer préstamo | Prestar y luego «Deshacer» | El libro vuelve a «En la caja del grupo» y queda libre | ✔ |
| 3 | Respaldo que combina | Aparato con 10 préstamos; cargar un respaldo con 5 préstamos distintos | Quedan 15 préstamos | ✔ |
| 4 | Respaldo repetido | Cargar dos veces el mismo respaldo | No se duplican préstamos | ✔ |
| 5 | Ronda 30 | Crear una ronda llamada «Ronda 30» | No recibe los ajustes de la Ronda 3 | ✔ |
| 6 | Folio inexistente | Dictar o escribir BV-9999 en Recoger | Mensaje claro de que no está pendiente; nada cambia | ✔ |
| 7 | Mismo libro dos veces | Marcar recogido el mismo folio dos veces | La segunda vez avisa; no cuenta doble | ✔ |
| 8 | Cerrar ronda con prestados | Cerrar con 3 libros aún prestados | Pide confirmación y los 3 siguen como prestados | ✔ |
| 9 | NIP olvidado | «¿Olvidó su NIP?» → RESTABLECER | Entra con 0000 y las rondas siguen | ✔ |
| 10 | Sin internet | Modo avión, abrir la app instalada | Abre y muestra la ronda activa | ✔ |
| 11 | Congruencia con el Excel | Comparar 5 folios al azar | Anaquel, entrepaño y N.º de acomodo iguales al Registro del acervo | ✔ |
| 12 | Total del acervo | Pestaña Respaldo | El número de libros coincide con el Excel vigente | ✔ |
| 13 | Al sol solito | BV-0001 | Su anaquel original (A1 · E1), igual que en Tandas | ✔ |
