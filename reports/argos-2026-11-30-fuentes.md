# ARGOS 161 — Archivo de fuentes (corte 2026-11-30)

## 1. Identidad y ventana

| Campo | Valor |
|---|---|
| Número | ARGOS 161 |
| Ventana | **sáb 28-nov 16:57 → lun 30-nov 14:20 CDMX** (45 h 23 min); cierre a la hora real del Bloque 0 (14:20); el «Procede» llegó a las 15:42, dentro de las dos horas |
| Calendario | sáb 28 (16:57–24:00, 7 h 03) · dom 29 (24 h) · lun 30 (00:00–14:20, 14 h 20) · `WINDOW_DAYS = 3` |
| Archivos | `argos-2026-11-30.html`, `-movil.html`, `.txt`, `-equipos.md`, `-encargo-comun.md`, generador `tools/datos-argos-161.py` |
| Base | Bloque 0 en esta misma sesión: 24 fusiones *fast-forward* hasta `claude/clever-bohr-u9rie3`; 366 archivos en `reports/` |
| Ciclo | **A** (Noroeste + Centro encabezan el triaje judicial), tras la prioridad sobre el ciclo (sentencias `NO REVISADA` 12, armamento `NO REVISADA` 9 de ARGOS 160) |
| Consulta | última búsqueda: 30-nov 16:13 (cierre de procedencia-cifras R2) |

## 2. Resultado del corte

- **18 hechos propios** · 6 🔴 · 5 🟡 · 7 🟢 · 9 entidades · densidad 0,40 hechos/h · 0,13 rojos/h (cálculo propio).
- Reparto por fecha asignada (verdes por publicación): sáb 28: 7 · dom 29: 5 · lun 30: 6.
- 8 muertos por agresión · 7 heridos · 3 cuerpos sin causa oficial (cálculo propio).
- Marcas: 8 de apertura sin hora con cláusula de retiro (-005, -006, -008, -009, -011, -012, -013, -016) · 5 de frontera de cierre (-002, -014, -015, -017, -018).
- **Armamento** (solo cifras leídas en portal): 25 armas (1 corta, 9 largas, 15 sin categoría) · 2 aditamentos lanzagranadas (fuera de «armas») · 1,525 cartuchos · 66 cargadores · 30 detenidos · 12 renglones; 6 armas con marca `EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE` (Juventino Rosas, Guadalupe Victoria).
- **Sentencias**: 1 integrada (Yucatán, Tizimín, 8 años, abreviado), comunicado leído.
- **Recuperaciones**: ninguna. Tulum (-006) es la candidata más probable si un titular fija la madrugada del 28.

## 3. Fe de erratas a ARGOS 160 (códigos solo aquí y en el índice)

- `ARG-161-FE-001` · ARG-160-004 Tapanatepec: se resuelve «director o exdirector» → **exdirector** (Tribuna y Sociedad Noticias 2026/11/28; El Sol del Soconusco 2026/11/29). La fecha de El Congresista (21-nov) es la de la desaparición (dato del archivo de fuentes de 160, no del cartelón).
- `ARG-161-FE-002` · ARG-160-014 San Antonio de la Cal: boletín 3020 leído por el equipo Sureste en `portal.fgeo.gob.mx` (publicado el 27; fotos con marca de 15:09-15:19); sin armas; el texto no da el día del cateo.
- `ARG-161-FE-003` · ARG-160-015: acciones de Coatzacoalcos del miércoles 25 y jueves 26 (resumen del portal); la cifra «1 corta, 1 larga, 3 detenidos» puede ser de otro boletín republicado con el mismo título (masnoticias / El Demócrata): deja de citarse. `veracruz.gob.mx` no respondió (503 y 000).
- `ARG-161-FE-004` · ARG-160-ARM-005 Chapala = ARG-158-016 (Ajijic): 1,507 cartuchos, 73 cargadores, 10 granadas en el balance del 25 (Milenio). Sigue fuera del total.
- `ARG-161-FE-005` · Sentencias de ARGOS 160: 2 → 3; personas 3 → 4; pena acumulada 60 años 3 días → 256 años 3 días (cálculo propio). Omitida: Querétaro, «196 años de prisión para "El Escuincle" por cuatro homicidios calificados» (49 × 4), Tribunal de Enjuiciamiento, sentencia del 25-sep-2026, hechos del 9-oct-2024 en Buenavista, Santa Rosa Jáuregui; publicada el 27-nov (ventana de 160), leída por Centro y por procedencia R2. **No se abre `-REC-`**: la recuperación es para hechos de alto impacto del semáforo, y una sentencia no es un evento del semáforo; se corrige el conteo por fe de erratas.
- `ARG-161-FE-006` · ARG-160-002 El Tiro: posible correspondencia con ARG-161-ARM-002 (boletín del 27-29: 4 largas, 9 cargadores, 245 cartuchos; Línea Directa 2026-11-30 lo titula «tras abatimiento de cuatro hombres armados en El Tiro»). El agregado no fija el día: identidad no confirmada; integrado al total de 161 sin marca de evento anterior.

## 4. Boletín federal (triple consulta)

- Listado `gob.mx/sspc/archivo/prensa` **leído** con `curl` a las 14:20 y a las 16:07: agregado «acciones relevantes del 27, 28 y 29 de noviembre de 2026», publicado el 30 a las 10:59, leído íntegro. No hubo boletín diario del 27 ni del 28. Comunicado propio de Mazatlán (30-nov 08:26) leído. Aduana de Ciudad Hidalgo (30-nov 15:14): posterior al cierre, para ARGOS 162.
- Consulta por título sin dominio (repetición antes de R2, coordinador): devuelve el republicador Tallapolítica; mismo contenido.
- Semar: sin comunicado operativo en la ventana (28-nov 18:39, ceremonia; 29-nov 15:51, aduana AICM). Defensa: 28-nov 15:59 y 16:02, **antes** de la apertura (plantíos y una detención en apoyo a la FGE): ventana de 160, verdes, no se recuperan. Guardia Nacional: último comunicado del 25-nov, de proximidad. `gob.mx/guardianacional/prensa` da 404; la ruta válida es `/guardianacional/archivo/prensa`.
- `gabinetedeseguridad.gob.mx/resultados/` responde 200; no se extrajeron cifras preliminares de homicidio (página pesada en imágenes; deuda para 162).

## 5. Resolución de encargos

1. **Ciclo A** aplicado tras la prioridad: Noroeste y Centro encabezaron sentencias. Aporte: la única sentencia integrada vino del Sureste (Yucatán) por lectura directa del coordinador, no de la rotación; Centro aportó la omisión de Querétaro (fe de erratas).
2. **Cláusulas de retiro de 160 (14)**: ninguna hora por titular; ninguna activa `-REC-` de 159. Horas por resumen, una reproducción: -001 911 hacia las 19:00; -003 ~09:45; -010 22:25; Tapanatepec «~07:30» reaparece solo por resumen (dos redacciones del buscador, ningún titular). Se mantienen todas.
3. **Reservas de 160**: -004 resuelta (FE-001) · -006 sin día para Los Noticieristas y Azteca Sinaloa (sigue `POSIBLE DUPLICIDAD`) · -007 sin reparto · -009 sin corporación · -014 resuelta en parte (FE-002) · -015 (FE-003) · ARM-005 (FE-004) · balance de Meganoticias del 27: no localizado.
4. **Cláusulas heredadas (159 a 152)**: sin novedad; no revisadas una por una por presupuesto.
5. **Vistos con posible ascenso**: Juan José Ríos, Mocorito y Tijuana Primer Ayuntamiento: `NO REVISADOS` · Apaseo el Grande: 27-nov, ventana de 160 · Los Toscano: 27-nov · Los Gavilanes / Guadalupe Victoria: madrugada del 28 (Retodiario y Síntesis 2026/11/28), ventana de 160, 🟡, no `-REC-`; su aseguramiento entra como ARM-011 con marca de evento anterior · Chilpancingo, sargento: 27-nov ~16:00, ventana de 160 · Valerio Trujano: madrugada del 28, ventana de 160 · Anzaldúas: restos del 23-nov; se cierra el visto · FGEO 3018 y 3019: sin armas; fuera.
6. **Sentencias candidatas**: Cancún DPE/5420 y 5421 y Noticaribe (Tulum, Playa): 27-nov, fuera; posible duplicidad entre sí · Cajeme FGR: sin URL propia; sábado 28 sin hora · **Reynosa 125 años: retirada** (segunda edición sin boletín en `fgjtam.gob.mx`, que además da 403) · Jiquipilco: 26-nov, fuera; sin boletín en `fgjem.edomex.gob.mx` (503).
7. **Seguimientos**: Texhuacán → ARG-161-014 · Galeana → ARG-161-013 · Atzitzintla, Juchitán, Lachigalla, Zapopan (influencer), El Platanito, Carrillo, Cajeme, Tecate, Stanza Torralba, Cerro del Cuatro, Peribán–Jilotlán: sin novedad indexada o no revisados · Magdalena de Kino (ARG-144-001): condena de 25 años a cada uno de dos, por medios · Mazatlán, cerrajería (ARG-159-001): imputación a un detenido (Línea Directa 2026-11-30).

## 6. Fuentes por ficha

Lista íntegra con URL en `reports/argos-2026-11-30-equipos.md`. Añadidas en los controles: Luz Noticias 2026-11-28 (317156, Hospital Militar; 317188, Gabriel Leyva); La Silla Rota 2026/11/30 «Con huellas de violencia, hallan sin vida a guardia nacional desaparecido en Mazatlán»; Quinto Poder 2026/11/30 (causas naturales, sin fuente oficial); Entre Líneas y El Bordo (Chihuahua); Línea Directa 2026-11-30 (1746790, San Marcos); Café Negro (San Marcos, «presunto agresor»); Viva la Noticia y Sinaloa Hoy (detenida).

## 7. Procedencia: decisiones de clasificación

- **ARG-161-017 San Marcos**: integrado con `FRONTERA DE VENTANA` (horas contradichas ~14:00 o ~14:30 CDMX, a ambos lados del cierre; regla: se integra a la edición que lo ve primero). Pasó de 🔴 a 🟡 en R2 de duplicidad: los titulares dicen que los agentes fueron atacados, pero el contexto (patrullaje u operativo) no está determinado; por la regla de quién inicia, en duda, amarillo. Si un titular fija la hora después de las 14:20, pasa a 162.
- **ARG-161-006 Tulum**: «madrugada del sábado» solo por resumen (dos redacciones); ningún titular. Se mantiene con cláusula de retiro (la regla de 160 exige titular para `-REC-`).
- **ARG-161-004 GN**: rojo por víctima autoridad; causa contradicha (huellas de violencia, titular, frente a causas naturales, sin fuente oficial). Si la autoridad informa muerte natural, se reevalúa.
- **ARG-161-008**: «a las 17:00 horas» (Meganoticias Culiacán, una reproducción) interpretada como hora de Sinaloa = 18:00 CDMX; se mantiene la cláusula por no tener segunda reproducción.
- **ARG-161-013 y -014** en 🟢: detenciones del corte por delitos de cortes pasados (regla operativa de CLAUDE.md). -013 con vínculo a ARG-152-001 solo por titular (Boca del Refugio frente a ejido San Lucas): no confirmado; la detención es verde por derecho propio. Criterio adoptado: una captura con orden cumplimentada o con varios detenidos nuevos va al semáforo; una mera imputación o vinculación de detenidos ya publicados va a seguimiento.
- **Aditamentos lanzagranadas**: «especial», fuera de «armas» (el boletín dice «aditamento»).
- **ARM-011 Guadalupe Victoria**: se cuentan 10 detenidos y 4 armas del boletín; la FGE de Puebla da 17 detenidos en 8 cateos (medios): una vez, en «reportado por medios».
- **Ecatepec (-002)**: se mantiene la marca de frontera aunque las horas por resumen (~08:00) son anteriores al cierre: ninguna por titular.

## 8. Controles editoriales

- **R1 editor-duplicidad**: `CORREGIR ANTES DE PUBLICAR` → corregido: El Tiro como posible mismo hecho; «aditamento lanzagranadas»; fe de erratas depurada (El Congresista fuera; Querétaro añadida); ARG-158-002; Coahuila a constatada; Ocozocoautla como visto; portada sin hechos ni cifras; conclusiones y valoración sin repetición; bloques de método fuera; remisiones (ARG-157-007, ARG-151-001). Sin duplicidad real.
- **R1 procedencia-cifras (24 de 24)**: `CORREGIR ANTES DE PUBLICAR` → corregido: balance de Zócalo era del 8-nov (retirado); Tulum madrugada; Texhuacán 4 detenidos por titular y día contradicho; Chihuahua sin fuente única, 4 detenidos; -009 con Luz Noticias; -008 hora de Sinaloa; GN causa contradicha; San Marcos integrado; Gabriel Leyva añadido; Irapuato con fuentes de los 3 heridos; Galeana fecha divergente.
- **R2 editor-duplicidad (en serie)**: `CORREGIR` → corregido: deslindes -008/ARG-160-005 y -009/-016; valoración línea 3; conclusiones 1, 3 y 5; -013 «vínculo no confirmado»; reparto por fecha unificado (verdes por publicación); San Marcos a 🟡; fe de erratas de Querétaro completa.
- **R2 procedencia-cifras (6 de 6, en serie)**: `CORREGIR` → corregido: San Marcos en hora CDMX y «contexto no determinado»; -016 «posible deceso posterior, no verificado» (Noroeste, sin fecha); Entre Líneas sin fecha en la ruta; «flagrancia» solo por resumen; Querétaro confirmada (4 × 49, sentencia del 25-sep). Tulum: ningún titular fija la madrugada.
- `node tools/validar.js` → validación OK; `gen-movil.py` → contadores 6/5/7, tarjetas 18/18, validación OK.

## 9. Presupuesto de búsqueda

Control 2 · coordinador 9 de 18 (recall por día 3, desarrollo 5, repetición de la triple consulta 1; la otra reservada no se gastó porque el listado se leyó directo) · ola 149 de 150 · procedencia R1 24 · R2 6 = **190 de 200**. Lecturas directas con `curl` (fuera del tope): gob.mx (SSPC, Semar, Defensa, GN), fiscaliaguerrero (API de WordPress con hora de publicación), fge.yucatan.

## 10. Hallazgos de método (no van al cartelón)

1. **La red no está abierta como se declaró el 29-nov.** Con `curl` desde la sesión: 200 en gob.mx, gabinetedeseguridad, fiscaliaguerrero, portal.fgeo, fge.yucatan, fgjcdmx, sitio.fgecoahuila, fiscalia.jalisco (Angular). 000/403/503 en fgr.org.mx, fgjtam, fiscaliatabasco, fiscaliasinaloa, fiscalia.sonora, fiscaliamorelos, fiscalia.puebla, fgjem.edomex, veracruz.gob.mx, fgeqroo, fge.chiapas, fiscalia.durango, fiscalia.chihuahua, fiscalianl. **Los agentes de la ola no leen con WebFetch** (ENOTFOUND en medios y en varias fiscalías): la lectura de portales debe hacerla el coordinador con `curl`.
2. **La API de WordPress da la hora de publicación** (`/wp-json/wp/v2/posts?_fields=date,title`): resolvió tres comunicados de Guerrero frente a las 16:57 del 28 y las 14:20 del 30 (Iguala, 14:54: posterior). Probar en otros portales WordPress.
3. **Huso horario de Sinaloa (UTC-7)**: las horas de medios de Sinaloa están en hora local; convertir a CDMX antes de cotejar con la ventana. Cambió la lectura de -008 y de San Marcos.
4. **Señuelo de «este sábado»**: el balance de Zócalo era del 8-nov. Fijar la ruta de todo balance antes de citarlo.
5. **Los vistos de la ventana anterior se ven mejor desde la siguiente**: Guadalupe Victoria, Valerio Trujano, Villanueva y Querétaro quedaron fijados en 160 solo al mirarlos desde 161.
6. **Equipos**: Noroeste sin vistos ni seguimientos por presupuesto; Noreste sin `site:` de SSP; Centro rebasó lecturas WebFetch (19 de 12); Sureste cumplió consulta propia en las seis entidades.
