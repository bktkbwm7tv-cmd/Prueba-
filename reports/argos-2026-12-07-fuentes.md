# ARGOS 167 — Archivo de fuentes (corte 2026-12-07)

## 1. Identidad y ventana

| Campo | Valor |
|---|---|
| Número | ARGOS 167 |
| Ventana | **dom 6-dic 09:32 → lun 7-dic 03:10 CDMX** (17 h 38 min). Abre en el cierre de ARGOS 166; cierra en la hora real de inicio de la sesión |
| Calendario | dom 6 (09:32–24:00, 14 h 28) · lun 7 (00:00–03:10, 3 h 10) · `WINDOW_DAYS = 2` (la plantilla de 166 ya traía 2; assert sin reemplazo) |
| Archivos | `argos-2026-12-07.html`, `-movil.html`, `.txt`, `-equipos.md`, `-encargo-comun.md`, `-lecturas.md`, generador `tools/datos-argos-167.py`, plantilla `tools/plantilla-equipos-167.md` |
| Base | Bloque 0 sin incidencias (30 fusiones *fast-forward*; 417 archivos); «Procede» a las 03:12, 2 min después del Bloque 0; última edición `argos-2026-12-06` |
| Ciclo | **A** (Noroeste + Centro encabezan el triaje judicial), tras la prioridad sobre el ciclo (sentencias `NO REVISADA` de 166: Son, Sin, BCS, Qro) |
| Consulta | 7-dic-2026, 03:22 CDMX en la primera vuelta (`ARGOS_CONSULTA`); hora final, tras procedencia-cifras R2, en §8. Pie del cartelón: 03:10, hora de corte; móvil generado con la hora de corte 03:10 |

## 2. Resultado del corte

- **9 hechos propios** · **2 🔴** · 5 🟡 · 2 🟢 · 5 entidades (Zac, Tamps, Sin, Gto, Edomex) · densidad 0,51 hechos/h · 0,11 rojos/h (cálculo propio).
- Rojos: -001 Villanueva, Tuxtuac (restos de tres personas en camionetas baleadas e incendiadas; por titular) · -002 Reynosa, Esfuerzo Nacional (pareja asesinada en su domicilio; día solo por resumen).
- Reparto por fecha asignada: dom 6: 9 · lun 7: 0. **Ningún hecho propio de la madrugada del lunes 7** con ruta o titular.
- 5 muertos por agresión · 3 heridos (uno militar) · 3 cuerpos (Villanueva, por titular) · 2 detenidos en fichas verdes (Mazatlán 1, Valle de Bravo 1).
- Marcas: 6 de apertura sin hora (-001, -003 a -007); 0 de frontera; 9 con cláusula de retiro (6 `RET`, 1 `DÍA SOLO POR RESUMEN` en -002, 2 `RETP` en los verdes) (cálculo propio del generador).
- **Recuperaciones**: ninguna.
- **Armamento**: 2 renglones con cifra leída en portal: ARM-001 Mazatlán (1 arma sin tipo, 1 detenido) · ARM-002 Valle de Bravo (1 arma sin tipo, 1 cargador, 7 cartuchos, 1 detenido). Total: 2 armas sin categoría, 7 cartuchos, 1 cargador, 2 detenidos.
- **Sentencias**: ninguna integrada. Navolato (FGR) en la tabla de medios: `PENDIENTE DE CONFIRMACIÓN OFICIAL`.

## 3. Fe de erratas a ARGOS 166 (solo sobre lo publicado; códigos solo aquí y en el índice)

- `ARG-167-FE-001` · **ARG-166-014 Cosoleacaque**: deja de ser fuente única: N+, «Hombre es Asesinado a Disparos Cerca de Autopista del Sur de Veracruz» (sin fecha en la ruta). Diario del Istmo 20261205-0024 es la primera publicación. «Mañana del sábado» solo por resumen: la cláusula sigue. Total sin cambio.
- `ARG-167-FE-002` · **ARG-166-002 Coatzacoalcos**: otra versión de la víctima, Animal Político: «Matan a dos miembros de asociación de transportistas en Veracruz; uno era su secretario general» (CNOP, volteos). El cargo sigue contradicho (La Jornada titula «ex dirigente» con *slug* «dirigente»; Proceso 2026/12/6 «dirigente»; Sin Embargo «exdirigente»; Imagen del Golfo 20261206-0002 «Habrían ejecutado a líder de Catem»). Total sin cambio.
- -015 Cañadas: «alrededor de las 23:00» del sábado, hora de Sinaloa (Noroeste KI27858211, solo por resumen) = ~00:00 CDMX del 6 → sigue en 166.
- Cláusulas de retiro de 166: ninguna hora fijada por titular ni comunicado; **siguen vigentes** (-001 La Escondida: día 5 por rutas, hora no publicada; -005 Mexicali «mañana» por resumen; -006 Uruapan «poco antes de las 17:00» por resumen; -009 Cuauhtémoc «primeros minutos de este sábado» por resumen; -003 y -007 Istmo, hora por resumen).
- No se publica como errata: -017 Ometepec, «5-dic» como día de la captura de Gregorio «N», solo por resumen (el comunicado del 4-dic 17:13 es el de Eduardo «N»).

## 4. Boletín federal (triple consulta)

- Listado `gob.mx/sspc/archivo/prensa` leído con `curl` (~03:15 del 7-dic): último agregado «acciones relevantes del 03 de diciembre» (4-dic 10:59). **No hay agregado del 4, 5 ni 6-dic.** Entradas en la ventana: 6-dic 12:30 Mazatlán · 6-dic 16:24 Valle de Bravo (republicaciones de Semar). 6-dic 09:34 Concordia: dentro de la ventana, pero es la republicación del comunicado Semar de 09:13, ya publicado en 166 (-001, -016, ARM-001): no se ficha de nuevo.
- Triple consulta (día suelto, rango y título sin dominio) en la búsqueda de control → `SIN RESULTADO INDEXADO EN VENTANA`. Repetición antes de R2: §8.
- `gob.mx/semar`: 6-dic 12:13 Mazatlán → -008, ARM-001 · 6-dic 16:20 Valle de Bravo → -009, ARM-002 · 6-dic 09:13 Concordia (166).
- Defensa: último 3-dic 20:56 (adiestramiento). GN: último 2-dic 11:17. Sin comunicado operativo en la ventana.

## 5. Lectura directa de portales (coordinador, `curl`)

| Portal | Resultado |
|---|---|
| gob.mx/sspc, gob.mx/semar | 200 · listados y cuerpos leídos (ver `-lecturas.md`) |
| fiscaliaguerrero.gob.mx (API `posts`) | 200 · 6-dic 12:29 violencia familiar; 09:56 cédulas · sin sentencia ni armas |
| portal.fgeo.gob.mx (API `noticias`) | 200 · 3047 (6-dic 16:56) detención por equiparado a la violación · sin sentencia ni armas |
| fge.yucatan.gob.mx | 200 · último listado del 5-dic (ya en 166) → `SIN ACTUALIZACIÓN CONSTATADA` |
| fgjcdmx.gob.mx | 200 · último CS2026-433 (ya en 166) → `SIN ACTUALIZACIÓN CONSTATADA` |
| sitio.fgecoahuila.gob.mx | 200 · último del 31-ago → `SIN ACTUALIZACIÓN CONSTATADA` |
| ssp.zacatecas.gob.mx | 200 · siete entradas del 6-dic sin contenido operativo |
| ssp.michoacan.gob.mx | 200 · último del 1-dic |
| fgenay.gob.mx, fiscaliasinaloa.mx | 403 del proxy → `PORTAL NO DISPONIBLE` |
| fiscalia.durango.gob.mx, fgr.org.mx, veracruz.gob.mx, spsc.campeche.gob.mx | fallo TLS → `PORTAL NO DISPONIBLE` |
| comunicacion.fiscaliamichoacan.gob.mx | conexión reiniciada → `PORTAL NO DISPONIBLE` |
| fiscaliamorelos.gob.mx, fgjtam.gob.mx | sin respuesta → `PORTAL NO DISPONIBLE` |

## 6. Resolución de encargos

- La Escondida (166-001): día 5 por rutas; ninguna hora publicada. Cláusula sigue.
- Navolato, FGR: 9 años 9 meses 10 días por acopio de armas (resumen); Línea Directa 2026-12-06__1748989 (titular), Argonmexico 2026/12/06, Noroeste sin fecha. `fgr.org.mx` con fallo TLS → `PENDIENTE DE CONFIRMACIÓN OFICIAL`. No se copian nombres.
- Morelos 11716 y 11712: tercera edición sin cuerpo leído (`fiscaliamorelos.gob.mx` sin respuesta).
- Tabasco, Zac. (FGR): sin comunicado; no homónimo del caso de agosto (Villa García, penas distintas).
- Gómez Palacio: `POSIBLE CASO HOMÓNIMO`, sin ruta fechada.
- D'Bar: 121 años 6 meses (pena compuesta), fallo 28-nov solo por resumen; sin boletín FGET.
- Kanasín: sin pena. BC boletín 14993: sin fecha.
- Sonora (sentencias): tercera edición con solo una convocatoria indexada → `NO REVISADA`.
- Tuxpan (164): «noche del jueves» por titular (Meganoticias; Noticias Veracruz 2026/12/04); posible segunda víctima en la glorieta Boca del Monte no fichada en 164 → pendientes, sin errata (no hay renglón publicado que corregir).

## 7. Decisiones de clasificación

- -001 Villanueva 🔴: hallazgo de restos humanos («restos de tres personas», titular de UnoTV, sin fecha en la ruta; NTR 2026/12 «…restos de tres personas calcinados…», ruta de mes). Publicado el domingo 6 por ruta (Proceso 2026/12/6); «sábado 5» solo por resumen → apertura sin hora + cláusula: si es anterior a las 09:32 del 6, pertenece a 166, que no lo publicó. `cu = 3` por titular.
- -002 Reynosa 🔴: homicidio múltiple. **Ninguna ruta con día**; «domingo por la tarde» solo por resumen; voxpopulinoticias con ruta de mes (2026/12). Se integra con `DÍA SOLO POR RESUMEN` y cláusula de retiro (precedente: rojos con día solo por resumen integrados con cláusula). El equipo Noreste lo propuso como no fichable; el coordinador lo integra porque dejarlo fuera borra un homicidio múltiple del semáforo, y la cláusula lo retira si el día no se sostiene.
- -003 Culiacán, Revolución 🟡: persecución y enfrentamiento; quién inició no publicado → `QUIÉN INICIÓ NO DETERMINADO` (regla: amarillo con reserva). Militar herido, no muerto: no sube a rojo.
- -005 y -006 Mazatlán: dos puntos de la misma nota de Los Noticieristas, dos fichas, fuente única cada una.
- -007 Celaya: AM (ruta 2026/12/06) + N+ (sin fecha) → dos medios, ★★★☆☆ (criterio coherente con la errata de -166-014).
- -008 y -009 🟢: comunicados leídos; día de la acción no publicado → `RETP`.
- Vistos: Huauchinango (sin ruta con día) · Tehuacán (sin fecha) · Mesillas, Concordia (~07:30 local del 6, ventana de 166) · Irapuato, El Carrizalito y Ecatepec, La Vieja Habana (~01:30 del 6, ventana de 166) · Irapuato, col. 12 de Diciembre (sin fecha) · río Tehuantepec (sin fecha) · Cancún, Región 96 (sin fecha) · Viesca (continuo) · Quilá y El Salado (sin comunicado ni cifras; a la tabla de medios).
- Descartados: taller de Tehuantepec con 3 muertos (19-sep, señuelo) · Iztacalco (rutas del 5) · Acatzingo (sin hora → no -REC-) · drones contra el padre Filiberto (29-nov) · Mazatepec, Catemaco, Uruapan El Saúco, Morelia Chapultepec Sur, Zamora (sáb 5, ventana de 166, amarillos sin hora → no -REC-) · Acapulco, bar Loreta (sáb 5 ~05:00, ventana de 165, resumen).

## 8. Controles editoriales

(Se completa tras R1 y R2.)

## 9. Presupuesto de búsqueda

Control 2 · coordinador (ver §8) · ola 150 (6 × 25) · procedencia-cifras R1 24 + R2 6.

## 10. Hallazgos de método (no van al cartelón)

- **Domingo noche en Sinaloa**: los cinco hechos de Sinaloa tienen hora solo por resumen; los titulares de Línea Directa, Luz Noticias y Los Noticieristas fijan el día por ruta, nunca la hora.
- **El rojo sin ruta con día es el caso límite del método**: Reynosa sólo tiene ruta de mes. Integrarlo con cláusula preserva el semáforo; la procedencia debe intentar fijarlo.
- **Las notas de Semar del domingo publican la acción sin día**: las dos capturas federales del corte llevan `RETP`.

## 11. Deslindes de duplicidad por ficha

- -001 Tuxtuac: grep «Tuxtuac» y «Villanueva» en 165-166 sin salida; ≠ ARG-163-REC-001 (auto bomba del 1-dic).
- -002 Esfuerzo Nacional: sin ficha previa.
- -003 Revolución: sin ficha previa.
- -004 Azteca, -005 Salvador Allende, -006 Lázaro Cárdenas: tres puntos distintos de Mazatlán el mismo domingo.
- -007 Las Flores, Celaya: sin ficha previa.
- -008 = ARM-001; -009 = ARM-002 (los detenidos se cuentan una sola vez).
