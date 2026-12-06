# ARGOS 166 — Archivo de fuentes (corte 2026-12-06)

## 1. Identidad y ventana

| Campo | Valor |
|---|---|
| Número | ARGOS 166 |
| Ventana | **sáb 5-dic 13:22 → dom 6-dic 09:32 CDMX** (20 h 10 min). Abre en el cierre de ARGOS 165; cierra en la hora real de inicio de la sesión |
| Calendario | sáb 5 (13:22–24:00, 10 h 38) · dom 6 (00:00–09:32, 9 h 32) · `WINDOW_DAYS = 2` (la plantilla de 165 ya traía 2; assert sin reemplazo) |
| Archivos | `argos-2026-12-06.html`, `-movil.html`, `.txt`, `-equipos.md`, `-encargo-comun.md`, `-lecturas.md`, generador `tools/datos-argos-166.py`, plantilla `tools/plantilla-equipos-166.md` |
| Base | Bloque 0 sin incidencias; «Procede» 2 min después del Bloque 0; última edición `argos-2026-12-05` |
| Ciclo | **C** (Occidente + Sureste encabezan el triaje judicial), tras la prioridad sobre el ciclo (sentencias `NO REVISADA` de 165: BC, Son, Chih, Nay, Tlax, Hgo, Camp) |
| Consulta | 6-dic-2026, **09:49 CDMX** en la primera vuelta (`ARGOS_CONSULTA`); se actualiza al cierre de procedencia-cifras R2. Pie del cartelón: 09:32, hora de corte; móvil generado con la hora de corte 09:32 |

## 2. Resultado del corte

- **18 hechos propios** · **5 🔴** · 11 🟡 · 2 🟢 · 7 entidades (Sin, Ver, Oax, BC, Mich, Chih, Gro) · densidad 0,89 hechos/h · 0,25 rojos/h (cálculo propio).
- Rojos: -001 Concordia, La Escondida (agresión a brigada federal de búsqueda; comunicado Marina–SSPC) · -002 Coatzacoalcos (dirigente o exdirigente de la CATEM y su chofer) · -003 Tehuantepec (mototaxi, 2 muertos) · -004 Mazatlán, Valles del Ejido (1 adolescente muerto, 3 heridos, dos menores) · -005 Mexicali, restos óseos en la Miguel Alemán.
- Reparto por fecha asignada: sáb 5: 17 · dom 6: 1 (Cañadas, publicado el 6).
- 14 muertos por agresión (sin los 8 agresores abatidos) · 6 heridos · 0 cuerpos (restos de Mexicali sin número de víctimas) · 3 detenidos en fichas verdes (Concordia 2, Ometepec 1).
- Marcas: **15 de apertura sin hora** (todas las del sábado salvo Coatzacoalcos, fijada «noche» por titular, y Gregorio «N», publicado a las 15:22); 1 de frontera de cierre (-016); 16 con cláusula de retiro (cálculo propio del generador). **La frontera afecta a la mayoría del corte**: se declara en la Valoración (línea 5).
- **Recuperaciones**: ninguna (ver §7).
- **Armamento**: 1 renglón integrado con cifra leída en portal (Concordia): 5 largas · 1 especial (lanzagranadas) · 2 detenidos; «más de 2 mil 300 cartuchos» y cargadores sin cifra → `CANTIDAD NO DETERMINADA`.
- **Sentencias**: 1 integrada, comunicado leído en el portal: Yucatán, Mérida (Montecarlo), 7 años 11 meses 29 días por robo calificado, procedimiento abreviado; publicada el día de apertura sin hora.

## 3. Fe de erratas a ARGOS 165 (solo sobre lo publicado; códigos solo aquí y en el índice)

- `ARG-166-FE-001` · **ARG-165-011 Fertimex (Coatzacoalcos)**: municipiosur 2026/12/05, encabezado: hallazgo «la mañana de este sábado 5» (también Diario del Istmo -0027 y El Diario de Minatitlán 2026/12/05) → la frontera de ventana se resuelve a favor de 165; se levanta la marca; total sin cambio.
- `ARG-166-FE-002` · **ARG-165-002 bar de Mazatlán**: nombre «El Famoso», por titular de Sinaloa Hoy (sin fecha en la ruta): «Ataque con explosivo casero deja un hombre sin vida en el bar El Famoso de Mazatlán» → se levanta la contradicción «El Famoso / El Famosos». La edad sigue contradicha (45 a 50 o 50 a 55, por resumen).
- `ARG-166-FE-003` · **ARG-165-007 Invasión Canaco**: deja de ser fuente única: Noroeste, «Asesinan a joven en la colonia Invasión Canaco, en Mazatlán» (sin fecha en la ruta); también Reporte18 y Viva la Noticia, sin fecha. «17:00» solo por resumen (posterior a las 08:00 del 4).
- Cláusulas de retiro de 165: ninguna hora publicada antes de las 08:00 del 4; **siguen vigentes** (-002 ~16:00 local por resumen; -005, -008, -013 sin hora; -006 «noche del viernes» por resumen; -007 17:00 por resumen; -009 «tarde» por resumen; -012 «mañana del viernes» por comunicado).
- No se publica como errata: -006 colonia (Libertad por Línea Directa y Quadratín por resumen; Luz Noticias sigue titulando Juan Carrasco: la contradicción entre titulares subsiste) · -009 edades del menor 17 (Línea Directa) o 15 (Reporte18), solo por resumen · -003 y -010 (frontera de cierre de 165): orden de publicación de Los Noticieristas anterior a Villa Bonita, pero **el orden no fija hora**: siguen.

## 4. Boletín federal (triple consulta)

- Listado `gob.mx/sspc/archivo/prensa` leído con `curl` (~09:40 y 09:49 del 6-dic): último agregado «acciones relevantes del 03 de diciembre» (4-dic 10:59). **No hay agregado del 4 ni del 5-dic**. Entradas en la ventana: 5-dic 13:24 (recomendaciones contra fraudes; no operativa) · 6-dic 09:34 Concordia (después del cierre; republicación del comunicado Semar de 09:13).
- Triple consulta (día suelto, rango y título sin dominio) en la búsqueda de control del coordinador → sin resultado. **Repetición antes de R2**: pendiente (§9).
- `gob.mx/semar`: 6-dic 09:13 Concordia → -001, -017, ARM-001 · 5-dic 12:12 laboratorios (ya en 165).
- Defensa y GN: último comunicado operativo del 3-dic.

## 5. Lectura directa de portales (coordinador, `curl`)

Fragmentos literales en `reports/argos-2026-12-06-lecturas.md`.

| Portal | Resultado |
|---|---|
| gob.mx/semar · gob.mx/sspc | Concordia (texto íntegro): «labores de búsqueda de personas desaparecidas… fueron agredidos»; 8 agresores abatidos; 2 detenidos (24 y 22 años); 5 largas, 1 lanzagranadas, «más de 2 mil 300 cartuchos». **Día y hora del hecho no publicados** |
| fiscaliaguerrero.gob.mx (API `posts`) | 5-dic 15:22 aprehensión de Gregorio «N» (Zacualpan, Ometepec) → -018; día de la captura no publicado; no figura en los agregados federales del 2 y 3-dic |
| portal.fgeo.gob.mx (API `noticias`) | 3044 (5-dic 11:06, localización en la Costa: antes de la ventana) · 3045 (5-dic 16:37, aprehensión por violencia familiar de 2025): sin armas, sin sentencias |
| fgjcdmx.gob.mx | CS2026-432 (aprehensión, tentativa de feminicidio) · CS2026-433 (vinculación de 3 por narcomenudeo): ninguna es sentencia ni hecho del corte con ficha |
| fge.yucatan.gob.mx | 5-dic «Condenado a casi 8 años de prisión por robo en Montecarlo» → **SEN-001**; Kanasín sin pena |
| ssp.zacatecas.gob.mx | nada operativo después del 5-dic 10:13 |
| ssp.michoacan.gob.mx · sitio.fgecoahuila.gob.mx | último del 1-dic · último del 31-ago |

Denegado por el proxy: `fgjtam.gob.mx`, `fgr.org.mx` (403, `connect_rejected`) → no se rodea. Medios (`losnoticieristas.com`, `lineadirectaportal.com`, `luznoticias.mx`): sin salida por `curl` (000) → solo búsqueda.

## 6. Resolución de encargos

0. **Ciclo C** tras la prioridad. Aporte: Sureste halló los dos hechos de Tehuantepec y descartó Concepción Carrizal como -REC-; Occidente cerró Uruapan con dos rutas. Sentencias: la única integrable (Yucatán) vino de la lectura directa del coordinador, no de la rotación. BC, Chih, Nay, Tlax, Hgo y Camp pasan a revisadas (SRIV); **Sonora sigue sin páginas indexadas del dominio de su fiscalía** → `NO REVISADA` por segunda edición.
1. **12 cláusulas de retiro de 165**: ninguna activada (§3). -014/-015 Bacatá y Bayosa: no buscadas (presupuesto); sin cambio.
2. **Reservas de 165**: -002 nombre resuelto; -006 colonia sigue contradicha entre titulares; -007 segunda fuente sin fecha; -009 edades por resumen.
3. **Cláusulas de 164** (Barrancos, Constitución u Olímpica): `NO REVISADAS` (presupuesto de Noroeste). Pasan a 167.
4. **Sentencias candidatas**: Durango, Gómez Palacio → al menos cinco casos con la misma pena (2024 y 2026) → `POSIBLE CASO HOMÓNIMO` · Tabasco, Zac. → sin comunicado FGR, `PENDIENTE` · Morelos 11716/11712 → sin cuerpo leído, `PENDIENTE` · D'Bar → `PENA COMPUESTA`, sin boletín FGET · Yucatán Kanasín → sin pena.
5. **Vistos con posible rojo**: Concepción Carrizal (agente municipal, noche del viernes 4 por resumen) → ventana de 165, no -REC- · Viesca (fosas, sin fecha) · Acapulco Vicente Guerrero (ya visto en 165; sin novedad, no se repite).
6. **Seguimientos**: Nayarit sin novedad · Enjambre 28 detenidos sin vinculación (Infobae 2026/12/06) · Chenalhó sin vinculación · Texhuacán: imputación y prisión preventiva, proceso 696/2026 · Irapuato: AM 2026/12/03, línea de investigación sin móvil · Juchitán/Ometepec: segundo detenido → -018.
7. **Boletines federales del 4 y 5-dic**: no existen en el listado ni indexados → no hay renglones EAP.
8. **Aprehensión estatal sin día** (Gregorio «N»): cotejada contra los agregados federales del 2 y 3-dic (los del 4 y 5 no existen) → no figura → ficha verde con RETP.

## 7. Decisiones de clasificación

- **Concordia (-001) 🔴 y no 🟡**: el comunicado acredita que el personal «se trasladó a la zona para realizar labores de búsqueda de personas desaparecidas» y «fueron agredidos»: el grupo inicia contra personal en traslado y búsqueda, no contra un cateo o una detención (lección (b) de 165: el comunicado fija el color aunque no dé día). Los 8 abatidos no mueven el color. **Día y hora no publicados**; los medios lo difundieron el 5-dic (rutas 2026/12/5; Info7 14:17 y MexNoticias 16:36, solo por resumen) → se integra con apertura sin hora y cláusula de retiro; no es -REC- (sin hora por titular ni comunicado). La detención va en ficha propia (-017), verde.
- **Coatzacoalcos (-002)**: «Noche de violencia…» por titular de Diario del Istmo → posterior a las 13:22 sin necesidad de la hora del resumen; sin marca de apertura.
- **Tehuantepec, mototaxi (-003) 🔴, no -REC-**: «mañana del sábado» solo por resumen; precedente de Carmen en 165: se integra aquí con apertura y cláusula.
- **Mazatlán, Valles del Ejido (-004) 🔴**: 1 muerto y 3 heridos, dos menores; práctica de la serie (Ostula, Cócorit): 1 + 3 con menores = víctimas múltiples. 1 + 1 (Uruapan, Cuauhtémoc) = 🟡.
- **Mexicali (-005) 🔴**: hallazgo de restos humanos en sitio de fosas previas (ARG-146-011); «mañana» por resumen → apertura y cláusula; fuente única.
- **Autobús de la Transístmica (-007) 🟡**: disparos sin heridos; no se sube a «terror contra población civil» sin más datos.
- **Villa Bonita (-010)**: ~13:00–13:30 CDMX por resumen, en la misma frontera de apertura; la detención por militares no tiene confirmación oficial → sin ficha verde.
- **Cañadas (-016)**: ruta del 6; «minutos antes de las 23:00» por resumen sin día → frontera de cierre (fecha asignada: publicación).
- **Cosoleacaque (-015)**: ruta del 5 sin hora → apertura; el número de nota (0024) no fija hora.
- **Iztacalco**: difundido antes del cierre de 165 (visto por sus equipos) → visto; cifras de armas solo por resumen → tabla de medios.
- **Concepción Carrizal**: 🔴 por ser autoridad, pero del viernes 4 sin hora por titular → visto, no -REC-.

## 8. Controles editoriales

**Ronda 1 (en paralelo).** Pendiente.

**Ronda 2 (en serie).** Pendiente.

## 9. Presupuesto de búsqueda

Control 2 · coordinador 7 de 18 hasta el borrador (3 de control inicial; 4 de desarrollo: Mexicali, Tehuantepec, madrugada del 6, Cuauhtémoc) · ola 150 (6 × 25) · procedencia-cifras R1 24 (en curso) + R2 6.

## 10. Hallazgos de método (no van al cartelón)

- **El comunicado federal puede ser la segunda publicación de un hecho ya difundido en redes**: Concordia salió en medios el 5-dic (Harfuch en redes, por resumen) y el comunicado el 6 a las 09:13. La hora del comunicado no fecha el hecho; buscar siempre la primera difusión en medios con ruta.
- **Cuando la ventana abre a mediodía, casi todo el primer día queda en apertura**: 15 de 18 hechos sin hora por titular. Los medios de Sinaloa no publican hora en el titular; las horas útiles están solo en el resumen.
- **Orden de publicación ≠ hora**: los números correlativos de Los Noticieristas y Línea Directa sugieren orden, no hora; no se usan para fijar frontera (El Rosario, Mesillas, Cosoleacaque).
- **Los medios regionales no responden a `curl`**: la lectura de cuerpo de nota sigue dependiendo del resumen.

## 11. Deslindes de duplicidad por ficha

- -001 La Escondida ≠ ARG-165-010 (Mesillas) y ARG-165-ARM-006 (Mesillas, 3-dic) — grep «Escondida»: sin coincidencia previa.
- -002 Rafael Hernández Ochoa ≠ ARG-165-011 (Fertimex) — grep CATEM/Hernández Ochoa/Nuño de Balboa: sin salida.
- -003 ≠ -007 (mismo titular agregado de Primera Línea; otro lugar y otro blanco).
- -004 Valles del Ejido: sin ficha previa; ≠ -011 a -014.
- -005 Miguel Alemán: mismo sitio que ARG-146-011; otro hallazgo.
- -010 Villa Bonita ≠ ARG-97-001, ARG-140-004.
- -014 Constitución ≠ cláusula de ARG-164-002.
- -017 = misma acción que -001 (agresión y detención, dos fichas por regla); ARM-001 cuenta los 2 detenidos una sola vez.
- -018 Gregorio «N» ≠ Eduardo «N» (2-dic, visto en 165).
