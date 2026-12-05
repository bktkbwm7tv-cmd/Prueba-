# ARGOS 165 — Archivo de fuentes (corte 2026-12-05)

## 1. Identidad y ventana

| Campo | Valor |
|---|---|
| Número | ARGOS 165 |
| Ventana | **vie 4-dic 08:00 → sáb 5-dic 13:22 CDMX** (29 h 22 min). Abre en el cierre de ARGOS 164 |
| Calendario | vie 4 (08:00–24:00, 16 h) · sáb 5 (00:00–13:22, 13 h 22) · `WINDOW_DAYS = 2` (la plantilla de 164 ya traía 2; assert sin reemplazo) |
| Archivos | `argos-2026-12-05.html`, `-movil.html`, `.txt`, `-equipos.md`, `-encargo-comun.md`, `-lecturas.md` (fragmentos literales de portal), generador `tools/datos-argos-165.py`, plantilla `tools/plantilla-equipos-165.md` |
| Base | Bloque 0 sin incidencias; última edición `argos-2026-12-04`; red de portales oficiales operativa (`gob.mx`, `gabinetedeseguridad.gob.mx`, portales estatales) |
| Ciclo | **B** (Noreste + Golfo encabezan el triaje judicial), tras la prioridad sobre el ciclo (sentencias `NO REVISADA` de 164: BC, Son, Chih, Nay, Tlax, Hgo) |
| Consulta | 5-dic-2026, **14:05 CDMX** (hora real del coordinador al cierre de procedencia-cifras R2; marca «consulta» de cada ficha). Pie del cartelón: 13:22, cierre de la ventana, como en 164 (08:00) |

## 2. Resultado del corte

- **15 hechos propios** · **4 🔴** · 7 🟡 · 4 🟢 · 6 entidades (Zac, Sin, Camp, Ver, CDMX, Dgo) · densidad 0,51 hechos/h · 0,14 rojos/h (cálculo propio).
- Rojos: -001 Tlaltenango (agresión a patrullaje acreditada por comunicado SSP Zacatecas + narcobloqueos en Momax y Mezquital del Oro) · -002 Mazatlán, bar «El Famoso» (artefacto explosivo, 1 muerto) · -003 El Rosario, carretera a Cacalotán (2 muertos) · -004 Ciudad del Carmen, col. Electricistas (2 muertos; SPSC por titular).
- Reparto por fecha asignada: vie 4: 10 · sáb 5: 5 (verdes sin día publicado, por publicación).
- 11 muertos por agresión (sin el agresor abatido en Tlaltenango) · 4 heridos (Culiacán 1, Mazatlán 1 + 2) · 0 cuerpos · 1 detenido en fichas verdes (CDMX, CS2026-430).
- Marcas: 10 de apertura sin hora fijada (001, 002, 004, 005, 006, 007, 008, 009, 012, 013); 3 de frontera de cierre (003, 010, 011); 12 con cláusula de retiro (cálculo propio del generador).
- **Recuperaciones**: ninguna (ver §7, Carmen).
- **Armamento**: 6 renglones integrados con cifra leída en portal (5 `EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE`, del agregado federal del 3-dic; 1 de la ventana, Tlaltenango): 3 cortas · 8 largas · 1 especial (aditamento lanzagranadas) · 4,060 cartuchos · 87 cargadores · 16 granadas (2 de 40 mm, 13 de humo, 1 sin tipo) · 6 detenidos (cálculo propio). Dos cifras de medios en «no se suma» (Tlaltenango según Defensa citada; SSP Veracruz, titular sin cuerpo leído).
- **Sentencias**: 2 integradas, ambas con comunicado leído en el portal: Oaxaca, 21 años por violación agravada (boletín 3,040) · CDMX, 17 años 9 meses por robo agravado en pandilla (CS2026-428).

## 3. Fe de erratas a ARGOS 163/164 (solo sobre lo publicado; códigos solo aquí y en el índice)

- `ARG-165-FE-001` · **ARG-164-005 Valle Verde (Cancún)**: 164 publicó «1 o 2 heridos». PorEsto 2026/12/4, titular: «Confirman como sobreviviente a la adolescente lesionada…» → 1 herida. Total de heridos de 164 sin cambio (contaba 1).
- `ARG-165-FE-002` · **ARG-164-003 Shimizu (Mazatlán)**: edad 42 años por titular (Debate 20261203); deja de ser fuente única (Luz Noticias 2026-12-03).
- `ARG-165-FE-003` · **ARG-164-006 Tuxpan, Ver.**: tres emisores con ruta del 4-dic (La Opinión, Imagen del Golfo 20261204-0011, Hoy Xalapa 2026/12/04); deja de ser fuente única; el día (jueves 3) sigue por resumen; cláusula vigente.
- `ARG-165-FE-004` · **ARG-164-011 San Marcos (Mazatlán)**: es otra captura, del 3-dic (Luz Noticias 2026-12-03, titular). La de `ARG-163-ARM-010` es la del 30-nov/1-dic (Los Noticieristas 2026/12/1, titular), identidad con ARG-161-018 por resumen → **ARG-163-ARM-010 queda excluida definitivamente**; nunca integró un total publicado. Se levanta la posible duplicidad de -011.
- `ARG-165-FE-005` · **ARG-164-013 Apatzingán**: cifra de medios 418 cartuchos frente a 423 del boletín federal del 3-dic (Loma de los Hoyos). Mismo hecho solo probable (municipio, 2 detenidos, 2 largas, 14 cargadores y Ejército coinciden; cartuchos y paraje no). 164 no integró cifras; se integra la federal una sola vez como ARG-165-ARM-002.
- Neto sobre 164: detenidos de 27 a 28 (se levanta la duplicidad de -011; cálculo propio). Cláusulas de retiro de 164: ninguna hora publicada antes de las 06:28 del 3; siguen vigentes.
- No se publica como errata: Juquila (jueves 3 por ruta; hora no fijada; cláusula sigue) · Sirines (-010, captura ≤3-dic por ruta; nada que corregir) · Plaza Oaxaca (-009, 3-dic por ruta, ya así).

## 4. Boletín federal (triple consulta)

- Listado `gob.mx/sspc/archivo/prensa` **leído con `curl`**: último agregado «acciones relevantes del 03 de diciembre de 2026» (4-dic 10:59), leído íntegro → 5 renglones EAP de armamento (Tijuana, Nopaltepec, Apatzingán, Angostura, Mesillas) y Culiacán Corral Viejo (áreas de concentración, sin armamento: nota, no renglón).
- Repetición antes de R2 (2 búsquedas reservadas del coordinador): «acciones relevantes del 4 de diciembre» por día, por rango («4 y 5 de diciembre») y por título sin dominio → **sin resultado**. Listado SSPC releído a las 13:51 y portal `gabinetedeseguridad.gob.mx/resultados` (entrada 10512) sin el agregado del 4-dic → `SIN RESULTADO INDEXADO EN VENTANA` para el agregado del 4.
- Comunicado conjunto SSPC/Semar 5-dic 12:27 (laboratorios de Bacatá y Bayosa) → -014, -015. Día de la acción no publicado: marca RETP.
- Agregado del 2-dic, releído para cotejo: renglón de Juchitán (orden de aprehensión por homicidio calificado) → decide el retiro de la ficha de Juchitán (§7).

## 5. Lectura directa de portales (coordinador, `curl`)

Fragmentos literales en `reports/argos-2026-12-05-lecturas.md`.

| Portal | Resultado |
|---|---|
| ssp.zacatecas.gob.mx (API `posts`) | 5-dic 10:13 «Repelen Fuerzas de Seguridad agresión armada y aseguran arsenal en Tlaltenango» → -001, ARM-001. Sin día ni hora del hecho |
| portal.fgeo.gob.mx (API `noticias`) | **3,040 sentencia 21 años → SEN-001** · 3,041 narcomenudeo (detención 24-nov) · 3,042 aprehensión abuso sexual · 3,043 fraude (Concreces) · 3,044 localización en Tonameca: ninguna es hecho del corte con armamento |
| fgjcdmx.gob.mx | **CS2026-428 sentencia 17 años 9 meses → SEN-002** · CS2026-430 aprehensión por feminicidio de 2019 → -012 · CS2026-429 y -431 vinculaciones (no son sentencias ni hechos del corte) |
| fiscaliaguerrero.gob.mx (API `posts`) | 4-dic 17:13 captura de Eduardo «N» (Juchitán) → visto (§7) · nada más en la ventana → sentencias `SIN ACTUALIZACIÓN CONSTATADA` |
| fge.yucatan.gob.mx | «Hallado culpable por robo de motocicleta» (4-dic, Kanasín): fallo sin pena → «no se integra» |
| sitio.fgecoahuila.gob.mx | último 31-ago |
| ssp.michoacan.gob.mx (API) | último comunicado 1-dic |
| gob.mx (SSPC, Semar, Defensa, GN) | ver §4; Defensa: último 3-dic (Nayarit) |

Sin respuesta o denegado: `fiscaliamorelos.gob.mx` (000), `fgenay.gob.mx` (403), `comunicacion.fiscaliamichoacan.gob.mx` (000), `fiscalia.durango.gob.mx` (TLS), `veracruz.gob.mx` (000), `spsc.campeche.gob.mx` (000), `fiscaliasinaloa.mx` (403) → `PORTAL NO DISPONIBLE`.

## 6. Resolución de encargos

0. **Ciclo B** aplicado tras la prioridad (BC, Son, Chih, Nay, Tlax, Hgo). Aporte: Noreste fijó el día de Tlaltenango por nueve rutas y halló el caso de Tabasco, Zac. (pendiente); Golfo halló el doble homicidio de Carmen, Fertimex y el titular oficial de SSP Veracruz. **Siguen `NO REVISADA` en sentencias**: BC, Son, Chih, Nay, Tlax, Hgo y Campeche (fgecam). Nayarit lleva dos ediciones sin revisar: encabeza 166.
1. **Lección (a) de 164 — Michoacán con búsqueda propia de agresión a fuerzas**: hecha por Occidente → `SIN RESULTADO INDEXADO EN VENTANA` (drones del 4-dic en Risaralda, Colombia: señuelo).
2. **Cláusulas de retiro de 164**: Juquila jueves 3 por ruta (Aristegui /0312/, periodistasoaxaca 2026/12/03), hora no fijada → sigue · Tuxpan, Ver.: noche del jueves 3, ≥3 emisores → sigue · Barrancos: hora no publicada → sigue · Constitución vs Olímpica (-002 de 164): no arbitrado.
3. **Arrastrados**: ARM-010 (163) → excluida (§3) · Cochoapa El Grande: «21:30» del 2-dic solo por resumen → no -REC- · Tecpan sin avance.
4. **Sentencias candidatas**: Durango, Gómez Palacio, 8 años 9 meses (Milenio y Telediario, sin fecha en la ruta; notas de ~2-dic; multa de 107 mil por resumen; otros casos de Gómez Palacio con la misma pena y multas de 65,356 y 68,399) → `PENDIENTE DE CONFIRMACIÓN OFICIAL` + posible homónimo · Tabasco, Zac. (FGR; NTR ruta de mes; posible confusión con un caso de agosto) → pendiente · Morelos 11716 y 11712: portal sin respuesta → pendiente · D'Bar 121 años 6 meses (1-dic, sin boletín) → fuera · FGR Nayarit 60 años (2-dic) → fuera · General Bravo (30-nov) → fuera · FGJE Tamps 498 (2-dic) → fuera · Yucatán 10 años → homónimo, fuera de ventana.
5. **Seguimientos**: Nayarit (ARG-163-001/-011) «31 vehículos calcinados, siete detenidos y tres muertos» por titular (NTV 2026/12/02): dos abatidos y un chofer · Irapuato (ARG-163-003) 3 muertas, fiscal no descarta crimen organizado (Portal Guanajuato 2026/12/04) · Enjambre (ARG-164-007) «suma 28 detenidos» (El Financiero 2026/12/05) · expolicía del ataque del 27-nov en Culiacán vinculado (Los Noticieristas 2026/12/4) · Texhuacán: prisión preventiva de 4 · Chenalhó: vinculación de los 5 no localizada.

## 7. Decisiones de clasificación

- **Tlaltenango (-001) 🔴**: el comunicado de la SSP Zacatecas dice «durante patrullajes de vigilancia… fue agredido con armas de fuego» → agresión iniciada por el grupo criminal contra patrullaje acreditado (lección (d) de 164), más narcobloqueos. El agresor abatido no cuenta en muertos. Día por titulares (vie 4); hora no fijada → apertura y cláusula.
- **Mazatlán, bar (-002) 🔴**: artefacto explosivo (agravante del semáforo).
- **El Rosario (-003) 🔴**: homicidio múltiple; disparos desde las 23:30 del viernes y reporte ~07:10 local del sábado, solo por resumen → frontera.
- **Ciudad del Carmen (-004) 🔴, no -REC-**: hecho del viernes 4 con hora «5:30» solo por resumen. Si fuera anterior a las 08:00 sería de la ventana de 164, pero la regla -REC- exige hora fijada por titular o comunicado: se integra aquí con apertura y cláusula de retiro.
- **Juchitán, Gro. — ficha retirada (decisión tras R1)**: el renglón del agregado federal del 2-dic coincide con el comunicado de la FGE del 4-dic en municipio, corporaciones, orden de aprehensión, delito y una persona → la captura es del 2-dic; hecho anterior, a «Vistos», fuera de totales. Sin ficha, el panorama baja a 1 detenido.
- **Mazatlán, cuatro homicidios del 4-dic**: -006 Libertad o Juan Carrasco (colonia contradicha: Línea Directa frente a Luz Noticias 2026-12-04, Noroeste y Sinaloa Hoy; mismo cruce y víctima según resumen: un solo hecho), -007 Canaco, -008 Loma Bonita y -002 bar. Quadratín (sin fecha) titula Canaco y Libertad como dos hechos; Meganoticias, «Cuatro asesinados y tres heridos». La nota de Los Noticieristas sin colonia («afuera de su domicilio», 48 años) se atribuye a Libertad; podría ser la de Canaco (anotado en el deslinde de -006).
- **Montebello (-009) 🟡**: «dos mecánicos» y «un hombre y un menor» son titulares compatibles: dos heridos, uno menor de edad.
- **Fertimex (-011) 🟡**: «habría ocurrido durante la noche del viernes» por titular; hallazgo el sábado → frontera.
- **Apatzingán (ARG-164-013)**: ninguna fuente acredita patrullaje → se mantiene 🟡 (lección (d)).
- **Ixhuatlancillo** (feminicidio-suicidio, noche del jueves 3) y **La Marina, Mazatlán** (madrugada del 4, sin heridos): ventana de 164, amarillos → vistos; no se recuperan.
- **Campeche, col. Bellavista**: ya visto en 163 → no se repite en vistos.
- **El Parotal, Gro.** (drones contra la casa de un sacerdote, 29-nov): hecho anterior → visto.
- **Acapulco, Vicente Guerrero / Huitzuco** (restos humanos): sin fecha en la ruta → vistos, 🔴 si se fija el día.

## 8. Controles editoriales

**Ronda 1 (en paralelo).**
- editor-duplicidad R1: CORREGIR. Aplicado: Juchitán retirado (coincidencia con el agregado del 2-dic); Bellavista fuera de vistos (visto en 163); fe de erratas «163/164» y ARM-010 «excluida definitivamente»; Apatzingán como «mismo hecho solo probable»; referencias cruzadas renumeradas.
- procedencia-cifras R1 (24 búsquedas): CORREGIR. Aplicado: -006 a col. Libertad (Línea Directa) y nueva ficha -007 Canaco (Luz Noticias); -008 con Luz Noticias (R=2); Montebello con titulares compatibles; -002 edad «45 a 50 o 50 a 55»; -003 disparos desde las 23:30 por resumen; -011 «noche del viernes» por titular; Bayosa con un nacional (Heraldo); MED Veracruz sin «1 larga»; Durango posible homónimo; Tabasco, Zac. posible confusión con agosto; Campeche FGE a `NO REVISADA`; cobertura de armamento separando lectura directa de búsqueda; Valoración línea 4 y 5; Conclusiones 1, 4 y 5.

**Ronda 2 (en serie).**
- editor-duplicidad R2: CORREGIR (sin duplicidad ni descuadre; todas las referencias renumeradas correctas). Aplicado: hora de consulta real en las 15 fichas (el borrador salió sin `ARGOS_CONSULTA`); móvil regenerado con la hora de corte 13:22, igual que el escritorio; Conclusión 3 reescrita (El Rosario no es Mesillas; 3,560 cartuchos con su ARG-ID; sin «menos de una hora»); Valoración 2 y 3 sin repetir arma ni modus de las Conclusiones.
- procedencia-cifras R2 (6 búsquedas): CORREGIR. Aplicado: -006 colonia contradicha «Libertad o Juan Carrasco» con Luz Noticias 2026-12-04 en Trazabilidad (R=3) y título; -004 hora «~05:30 (resumen de PorEsto); sin hora en titular ni comunicado» — si se acredita antes de las 08:00 es REC de 164 (rojos 4→3, muertos 11→9); -002 edades por medio, todas por resumen; Valoración 3 sin «el riesgo se desplaza» (no hay base comparativa); Valoración 4, Conclusión 4, portada y título de página sin «sierra» (los comunicados dicen «poblado de Bacatá» y «poblado de Bayosa»); Conclusión 1, repliegue como hipótesis; Conclusión 5 «madrugada (resumen)». **No adoptado**: retirar «federal 23» — lo sostiene el titular de Heraldo 2026/12/4 «Civiles armados agreden a fuerzas de seguridad en la carretera federal 23 de Zacatecas» (informe Noreste). -007 Canaco sigue fuente única (Reporte18 sin fecha).

## 9. Presupuesto de búsqueda

Control 2 · coordinador 13 de 18 (7 iniciales; 4 de cotejo; 2 de triple consulta antes de R2) · ola 150 (6 × 25) · procedencia-cifras R1 24 + R2 6 = 30. **Total: 195 de 200** (5 del coordinador sin usar).

## 10. Hallazgos de método (no van al cartelón)

- **La captura publicada por una fiscalía estatal sin día puede estar ya en el agregado federal de días antes**: Juchitán se publicó el 4-dic y el federal la tenía el 2-dic. Antes de abrir ficha verde de una aprehensión estatal sin día, cotejar con los agregados federales de los tres días previos.
- **Un solo medio con varias notas el mismo día no fija colonias**: Los Noticieristas dio tres hechos de Mazatlán sin colonia; las colonias vinieron de Línea Directa y Luz Noticias. Para Mazatlán, buscar siempre los tres medios.
- **El comunicado estatal que acredita patrullaje resuelve el color aunque no dé día**: Tlaltenango es 🔴 por el texto oficial; el día lo dan los titulares. Separar las dos funciones evita bajar a 🟡 por falta de hora.
- **Dos medios con ruta del mismo día pueden dar colonias distintas para el mismo hecho**: Libertad (Línea Directa) frente a Juan Carrasco (Luz Noticias) en -006. La colonia no se arbitra por mayoría de medios sin fecha; se publica contradicha.
- **Los titulares «dos mecánicos» / «un hombre y un menor» no se contradicen**: antes de marcar contradicción, comprobar si los dos titulares pueden describir a las mismas personas.

## 11. Deslindes de duplicidad por ficha

- -001 Tlaltenango: sin ficha previa (grep Tlaltenango/Momax/Mezquital: sin archivos).
- -002 bar «El Famoso», Mazatlán: sin ficha previa del bar.
- -003 El Rosario ≠ -010 Mesillas (otro municipio; mismo balance de Línea Directa).
- -004 Ciudad del Carmen, Electricistas ≠ homicidio en gasolinera (visto en 164, 2-dic) ≠ Bellavista (visto en 163).
- -005 Culiacán, col. San Juan: sin ficha previa.
- -006 Libertad / -007 Canaco / -008 Loma Bonita / -009 Montebello: entre sí, cuatro colonias; ≠ ARG-164-002/-003 (Constitución u Olímpica; Shimizu).
- -010 Mesillas ≠ ARG-165-ARM-006 (aseguramiento del 3-dic en el mismo poblado; no se atan).
- -011 Fertimex: sin ficha previa.
- -012 CDMX: feminicidio de 2019; sin ficha previa del caso.
- -013 El Quemadito: sin ficha previa.
- -014 Bacatá / -015 Bayosa: sin ficha previa; ≠ Culiacán Corral Viejo (agregado del 3-dic, nota).
- ARM-002 Apatzingán: probable mismo hecho que ARG-164-013, contado una vez.
- ARM-001 a -006: ARM-002 a -006 son renglones del agregado del 3-dic no publicados por 164 (164 cerró a las 08:00 del 4; el agregado salió a las 10:59).
