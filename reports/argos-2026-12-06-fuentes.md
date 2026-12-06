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
| Consulta | 6-dic-2026, 09:49 CDMX en la primera vuelta; **10:07 CDMX** en la versión final, tras procedencia-cifras R2 (`ARGOS_CONSULTA`). Pie del cartelón: 09:32, hora de corte; móvil generado con la hora de corte 09:32 |

## 2. Resultado del corte

- **17 hechos propios** · **5 🔴** · 10 🟡 · 2 🟢 · 7 entidades (Sin, Ver, Oax, BC, Mich, Chih, Gro) · densidad 0,84 hechos/h · 0,25 rojos/h (cálculo propio).
- Rojos: -001 Concordia, La Escondida (agresión a brigada federal de búsqueda; comunicado Marina–SSPC) · -002 Coatzacoalcos (dirigente o exdirigente de la CATEM y su chofer) · -003 Tehuantepec (mototaxi, 2 muertos) · -004 Mazatlán, Valles del Ejido (1 adolescente muerto, 3 heridos, dos menores) · -005 Mexicali, restos óseos en la Miguel Alemán.
- Reparto por fecha asignada: sáb 5: 16 · dom 6: 1 (Cañadas, ~00:00 CDMX del 6 por resumen).
- 13 muertos por agresión (sin los 8 agresores abatidos) · 6 heridos (5 o 6: Valles del Ejido 3 o 2) · 0 cuerpos (restos de Mexicali sin número de víctimas) · 3 detenidos en fichas verdes (Concordia 2, Ometepec 1).
- Marcas: **14 de apertura sin hora** (todas las del sábado salvo Coatzacoalcos, fijada «noche» por titular, y Gregorio «N», publicado a las 15:22); 1 de frontera de cierre (-015); 15 con cláusula de retiro (cálculo propio del generador). **La frontera afecta a la mayoría del corte**: se declara en la Valoración (línea 5).
- **Recuperaciones**: ninguna (ver §7).
- **Armamento**: 1 renglón integrado con cifra leída en portal (Concordia): 5 largas · 1 especial (lanzagranadas) · 2 detenidos; «más de 2 mil 300 cartuchos» y cargadores sin cifra → `CANTIDAD NO DETERMINADA`.
- **Sentencias**: 1 integrada, comunicado leído en el portal: Yucatán, Mérida (Montecarlo), 7 años 11 meses 29 días por robo calificado, procedimiento abreviado; publicada el día de apertura sin hora.

## 3. Fe de erratas a ARGOS 165 (solo sobre lo publicado; códigos solo aquí y en el índice)

- `ARG-166-FE-001` · **ARG-165-011 Fertimex (Coatzacoalcos)**: municipiosur 2026/12/05, encabezado: hallazgo «la mañana de este sábado 5» (también Diario del Istmo -0027 y El Diario de Minatitlán 2026/12/05) → la frontera de ventana se resuelve a favor de 165; se levanta la marca; total sin cambio.
- (Retirado del cartelón tras editor-duplicidad R1: 165 no publicó el nombre del bar en el cartelón; queda solo como dato aquí) · **ARG-165-002 bar de Mazatlán**: nombre «El Famoso», por titular de Sinaloa Hoy (sin fecha en la ruta): «Ataque con explosivo casero deja un hombre sin vida en el bar El Famoso de Mazatlán» → se levanta la contradicción «El Famoso / El Famosos». La edad sigue contradicha (45 a 50 o 50 a 55, por resumen).
- `ARG-166-FE-002` · **ARG-165-007 Invasión Canaco**: deja de ser fuente única: Noroeste, «Asesinan a joven en la colonia Invasión Canaco, en Mazatlán» (sin fecha en la ruta); también Reporte18 y Viva la Noticia, sin fecha. «17:00» solo por resumen (posterior a las 08:00 del 4). Los Noticieristas 2026/12/4 titula «…un hombre sin vida y un herido»; ninguna otra da herido: no corroborado, total de 165 sin cambio.
- Cláusulas de retiro de 165: ninguna hora publicada antes de las 08:00 del 4; **siguen vigentes** (-002 ~16:00 local por resumen; -005, -008, -013 sin hora; -006 «noche del viernes» por resumen; -007 17:00 por resumen; -009 «tarde» por resumen; -012 «mañana del viernes» por comunicado).
- No se publica como errata: -006 colonia (Libertad por Línea Directa y Quadratín por resumen; Luz Noticias sigue titulando Juan Carrasco: la contradicción entre titulares subsiste) · -009 edades del menor 17 (Línea Directa) o 15 (Reporte18), solo por resumen · -003 y -010 (frontera de cierre de 165): orden de publicación de Los Noticieristas anterior a Villa Bonita, pero **el orden no fija hora**: siguen.

## 4. Boletín federal (triple consulta)

- Listado `gob.mx/sspc/archivo/prensa` leído con `curl` (~09:40 y 09:49 del 6-dic): último agregado «acciones relevantes del 03 de diciembre» (4-dic 10:59). **No hay agregado del 4 ni del 5-dic**. Entradas en la ventana: 5-dic 13:24 (recomendaciones contra fraudes; no operativa) · 6-dic 09:34 Concordia (después del cierre; republicación del comunicado Semar de 09:13).
- Triple consulta (día suelto, rango y título sin dominio) en la búsqueda de control del coordinador → sin resultado. **Repetida antes de R2** (2 búsquedas reservadas, ~09:55): «acciones relevantes» 4 o 5 de diciembre, y título «del 04 y 05 de diciembre» → solo aparecen los del 1, 2 y 3-dic y sus republicadores → `SIN RESULTADO INDEXADO EN VENTANA`.
- `gob.mx/semar`: 6-dic 09:13 Concordia → -001, -016, ARM-001 · 5-dic 12:12 laboratorios (ya en 165).
- Defensa y GN: último comunicado operativo del 3-dic.

## 5. Lectura directa de portales (coordinador, `curl`)

Fragmentos literales en `reports/argos-2026-12-06-lecturas.md`.

| Portal | Resultado |
|---|---|
| gob.mx/semar · gob.mx/sspc | Concordia (texto íntegro): «labores de búsqueda de personas desaparecidas… fueron agredidos»; 8 agresores abatidos; 2 detenidos (24 y 22 años); 5 largas, 1 lanzagranadas, «más de 2 mil 300 cartuchos». **Día y hora del hecho no publicados** |
| fiscaliaguerrero.gob.mx (API `posts`) | 5-dic 15:22 aprehensión de Gregorio «N» (Zacualpan, Ometepec) → -017; día de la captura no publicado; no figura en los agregados federales del 2 y 3-dic |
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
6. **Seguimientos**: Nayarit sin novedad · Enjambre 28 detenidos sin vinculación (Infobae 2026/12/06) · Chenalhó sin vinculación · Texhuacán: imputación y prisión preventiva, proceso 696/2026 · Irapuato: AM 2026/12/03, línea de investigación sin móvil · Juchitán/Ometepec: segundo detenido → -017.
7. **Boletines federales del 4 y 5-dic**: no existen en el listado ni indexados → no hay renglones EAP.
8. **Aprehensión estatal sin día** (Gregorio «N»): cotejada contra los agregados federales del 2 y 3-dic (los del 4 y 5 no existen) → no figura → ficha verde con RETP.

## 7. Decisiones de clasificación

- **Concordia (-001) 🔴 y no 🟡**: el comunicado acredita que el personal «se trasladó a la zona para realizar labores de búsqueda de personas desaparecidas» y «fueron agredidos»: el grupo inicia contra personal en traslado y búsqueda, no contra un cateo o una detención (lección (b) de 165: el comunicado fija el color aunque no dé día). Los 8 abatidos no mueven el color. **Día y hora no publicados**; los medios lo difundieron el 5-dic (rutas 2026/12/5; Info7 14:17 y MexNoticias 16:36, solo por resumen) → se integra con apertura sin hora y cláusula de retiro; no es -REC- (sin hora por titular ni comunicado). La detención va en ficha propia (-016), verde.
- **Coatzacoalcos (-002)**: «Noche de violencia…» por titular de Diario del Istmo → posterior a las 13:22 sin necesidad de la hora del resumen; sin marca de apertura.
- **Tehuantepec, mototaxi (-003) 🔴, no -REC-**: «mañana del sábado» solo por resumen; precedente de Carmen en 165: se integra aquí con apertura y cláusula.
- **Mazatlán, Valles del Ejido (-004) 🔴**: 1 muerto y 3 heridos, dos menores; práctica de la serie (Ostula, Cócorit): 1 + 3 con menores = víctimas múltiples. 1 + 1 (Uruapan, Cuauhtémoc) = 🟡.
- **Mexicali (-005) 🔴**: hallazgo de restos humanos en sitio de fosas previas (ARG-146-011); «mañana» por resumen → apertura y cláusula; fuente única.
- **Autobús de la Transístmica (-007) 🟡**: disparos sin heridos; no se sube a «terror contra población civil» sin más datos.
- **Villa Bonita (-010)**: ~13:00–13:30 CDMX por resumen, en la misma frontera de apertura; la detención por militares no tiene confirmación oficial → sin ficha verde.
- **Cañadas (-015)**: ruta del 6 (Línea Directa y Los Noticieristas); «23:00 del sábado» hora de Sinaloa = ~00:00 CDMX del 6, solo por resumen → frontera de cierre.
- **Cosoleacaque (-014)**: ruta del 5; «mañana» solo por resumen (procedencia R1) → apertura y cláusula; el número de nota (0024) no fija hora.
- **Villa Galaxia / Constitución (-013)**: fusionadas tras editor-duplicidad R1: mismo día, misma víctima, Línea Directa da una colonia y Los Noticieristas y Luz Noticias la otra, y ningún medio publica las dos; «entre Villa Galaxia y la col. Olímpica» por resumen → un solo hecho con colonia contradicha (lección de 165).
- **Cuauhtémoc, Chih. (-009)**: «00:20 de la madrugada del sábado» solo por resumen (procedencia R1) → probable ventana de 165; se mantiene con apertura y cláusula (mismo criterio que Tehuantepec, Mexicali y Carmen de 165), no -REC-.
- **Concepción Carrizal y Acatzingo**: editor-duplicidad R1 propuso -REC-; **no se aplica**: la orden de esta edición y la regla del encargo exigen hora fijada por titular o comunicado para -REC-, y ambos solo tienen «noche/mañana del viernes» por resumen. Siguen como vistos.
- **Iztacalco**: el motivo «difundido antes del cierre de 165» no tenía fragmento (procedencia R1) → corregido: día del ataque no publicado; regla delito + detención impide abrir solo la verde.
- **Iztacalco**: difundido antes del cierre de 165 (visto por sus equipos) → visto; cifras de armas solo por resumen → tabla de medios.
- **Concepción Carrizal**: 🔴 por ser autoridad, pero del viernes 4 sin hora por titular → visto, no -REC-.

## 8. Controles editoriales

**Ronda 1 (en paralelo).**
- editor-duplicidad R1: CORREGIR. Sin duplicidad contra 163-165. Aplicado: fusión de Villa Galaxia y Constitución (renumeración 015→014 … 018→017); renglón del bar retirado de la fe de erratas; portada reescrita con acciones transversales y Valoración con la metodología (sin repetir las Conclusiones); seguimiento reducido a Texhuacán; sentencias heredadas compactadas como `HEREDADO — NO REVERIFICADO`; densidad retirada del encabezado del panorama; detención de Villa Bonita fuera de vistos; Conclusión 1 con deslinde de Mesillas. No aplicado: -REC- de Concepción Carrizal y Acatzingo (§7).
- procedencia-cifras R1 (24 búsquedas): CORREGIR. Aplicado: -001/-016 Marina y SSPC cuentan como 1 institucional (mismo comunicado); «Los Chapitos» atribuido solo a los detenidos; -003 edad del niño fuera del título (~2 o ~5, resumen); -004 «3 o 2 heridos» en título, panorama, tarjeta y total (5 o 6); -005 segunda fuente (Periodismo Negro 2026/12/05), deja de ser fuente única; -008 edad 23 (titular de mes sin día) o ~30 (resumen); -009 hora ~00:20 por resumen; -010/-012 sin El Universal (balance) como nacional; -013 con Luz Noticias; -014 hora «mañana» por resumen; -015 con Los Noticieristas 2026/12/6 y huso declarado; -017 «municipio de Juchitán»; FGEO 3045 sin «de 2025»; Iztacalco con desglose fragmentado (46 + 5); BC «25-nov solo por resumen»; cobertura: consulta propia 12 (BC y Son en consulta conjunta) y portales 403 añadidos; Conclusión 5 «cuatro puntos el mismo sábado», declarada cálculo propio.

**Ronda 2 (en serie).**
- editor-duplicidad R2: CORREGIR. Aplicado: Valoración reescrita sin explicar colores ni repetir arma o modus de las Conclusiones; seguimiento de Texhuacán retirado del cartelón (pasa a pendientes); Iztacalco remitido a la tabla de medios, no repetido en vistos; visto de Tuxpan retirado; acción de Guerrero de la portada fundida en la acción transversal a fiscalías; deslinde de Mesillas retirado de la Conclusión 1 (vive en la trazabilidad de -001); tarjeta de armas con el lanzagranadas aparte.
- procedencia-cifras R2 (6 búsquedas): CORREGIR, solo redacción. Aplicado: Conclusión 1 «agresión con armas de fuego (lanzagranadas asegurado)» —el comunicado dice «agredidos con disparos de arma de fuego»; el lanzagranadas solo consta como asegurado—; Valoración 2 «la mitad de la violencia operativa (5 de 10 amarillos; cálculo propio)»; recuento nacional de -001 de 8 a 5 y de -002 de 5 a 4, ajustado a los emisores nombrados. Verificado sin cambio: Periodismo Negro 2026/12/05 (Mexicali) y Luz Noticias 2026-12-05/318118 (Constitución) citables; -004 confirmado además por Ríodoce 2026/12/05 («…un menor muerto y tres heridos…»), que refuerza el 3 sin resolver el 2 de Los Noticieristas; totales recalculados (13 muertos, 6 heridos). Concordia: ningún titular ni comunicado fija día ni hora; se mantienen apertura y cláusula. Madrugada del 6: sin rojo omitido; Culiacán, col. CNOP (homicidio único, sin ruta ni hora vista) pasa como candidato a 167; Querétaro «Los Cantaritos» es de nov-2024, descartado.
- Reserva no resuelta: -013, la víctima de Constitución figura como «Faustino "N"» solo en resumen; no se comprobó que sea la de Villa Galaxia. Se mantiene la colonia contradicha.

## 9. Presupuesto de búsqueda

Control 2 · coordinador 9 de 18 (3 de control inicial; 4 de desarrollo: Mexicali, Tehuantepec, madrugada del 6, Cuauhtémoc; 2 de triple consulta antes de R2) · ola 150 (6 × 25) · procedencia-cifras R1 24 + R2 6 = 191 de 200.

## 10. Hallazgos de método (no van al cartelón)

- **El comunicado federal puede ser la segunda publicación de un hecho ya difundido en redes**: Concordia salió en medios el 5-dic (Harfuch en redes, por resumen) y el comunicado el 6 a las 09:13. La hora del comunicado no fecha el hecho; buscar siempre la primera difusión en medios con ruta.
- **Cuando la ventana abre a mediodía, casi todo el primer día queda en apertura**: 14 de 17 hechos con marca de apertura (tras la fusión de -013). Los medios de Sinaloa no publican hora en el titular; las horas útiles están solo en el resumen.
- **Orden de publicación ≠ hora**: los números correlativos de Los Noticieristas y Línea Directa sugieren orden, no hora; no se usan para fijar frontera (El Rosario, Mesillas, Cosoleacaque).
- **Los medios regionales no responden a `curl`**: la lectura de cuerpo de nota sigue dependiendo del resumen.

## 11. Deslindes de duplicidad por ficha

- -001 La Escondida ≠ ARG-165-010 (Mesillas) y ARG-165-ARM-006 (Mesillas, 3-dic) — grep «Escondida»: sin coincidencia previa.
- -002 Rafael Hernández Ochoa ≠ ARG-165-011 (Fertimex) — grep CATEM/Hernández Ochoa/Nuño de Balboa: sin salida.
- -003 ≠ -007 (mismo titular agregado de Primera Línea; otro lugar y otro blanco).
- -004 Valles del Ejido: sin ficha previa; ≠ -011 a -013.
- -005 Miguel Alemán: mismo sitio que ARG-146-011; otro hallazgo.
- -010 Villa Bonita ≠ ARG-97-001, ARG-140-004.
- -013 Villa Galaxia o Constitución ≠ cláusula de ARG-164-002.
- -016 = misma acción que -001 (agresión y detención, dos fichas por regla); ARM-001 cuenta los 2 detenidos una sola vez.
- -017 Gregorio «N» ≠ Eduardo «N» (2-dic, visto en 165).
