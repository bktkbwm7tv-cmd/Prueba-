# ARGOS 163 — Archivo de fuentes (corte 2026-12-03)

## 1. Identidad y ventana

| Campo | Valor |
|---|---|
| Número | ARGOS 163 |
| Ventana | **mar 1-dic 08:11 → jue 3-dic 06:28 CDMX** (46 h 17 min). Bloque 0 a las 06:28; «Procede» a las 06:29 (dentro del plazo de dos horas) |
| Calendario | mar 1 (08:11–24:00, 15 h 49) · mié 2 (24 h) · jue 3 (00:00–06:28, 6 h 28) · `WINDOW_DAYS = 3` (la plantilla de 162 traía 2; reemplazo asertado, una ocurrencia) |
| Archivos | `argos-2026-12-03.html`, `-movil.html`, `.txt`, `-equipos.md`, `-encargo-comun.md`, generador `tools/datos-argos-163.py` |
| Base | Bloque 0: todas las fusiones *fast-forward* hasta `claude/argos-162-startup-uajgir`; 382 archivos en `reports/` |
| Ciclo | **C** (Occidente + Sureste encabezan el triaje judicial), tras la prioridad sobre el ciclo (sentencias `NO REVISADA` 6 y armamento `NO REVISADA` 12 de ARGOS 162) |
| Consulta | última búsqueda: 3-dic 07:17 CDMX (cierre de procedencia-cifras R2; hora escrita en cada «consulta» del cartelón, escritorio y móvil) |

## 2. Resultado del corte

- **22 hechos propios** · 5 🔴 · 6 🟡 · 11 🟢 · 13 entidades · densidad 0,48 hechos/h · 0,11 rojos/h (cálculo propio).
- Reparto: mar 1: 14 · mié 2: 8 · jue 3: 0.
- 10 muertos por agresión (sin los 2 abatidos ni el chofer de Nayarit, ni el abatido de Chenalhó) · 5 heridos (6 si en Villanueva son 2) · 4 cuerpos · 28 detenidos en fichas verdes (32 si Ahuacatlán son 4 y Chenalhó 8) (cálculo propio).
- Marcas: 9 de apertura sin hora fijada (tres rojos: -001 Ahuacatlán, -002 Chenalhó, -021 Villanueva; y -011, -012, -013, -014, -015, -022); 10 con cláusula de retiro (las 9 de apertura y -004 Cualác, con el día solo por resumen); 0 de frontera de cierre.
- **Recuperación**: 1, ARG-163-REC-001 (Villanueva, ~06:30 del 1-dic, ventana de 162), fuera de los totales.
- **Armamento**: 11 renglones integrados con cifra leída en portal (6 de la ventana; 5 `EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE`) y 1 en `POSIBLE DUPLICIDAD` fuera del total (ARM-010, Mazatlán San Marcos, frente a ARG-161-018): 9 cortas · 20 largas · 5 morteros artesanales (especial) · 5,673 cartuchos · 141 cargadores · 15 detenidos (cálculo propio). Cuatro cifras de medios en la tabla «no se suma».
- **Sentencias**: 1 integrada (Oaxaca, 210 años, 3 personas, sentencia firme; boletín 3,033 leído).

## 3. Fe de erratas a ARGOS 162 (solo sobre lo publicado; códigos solo aquí y en el índice)

- `ARG-163-FE-001` · ARG-161-014/ARG-162-FE-002 Texhuacán: la fe de erratas de 162 fijó la detención el domingo 29 a las 20:15 por un medio y por resumen; los medios de la ventana la sitúan el 29 o el 30 (contradicho), y la imputación del 1-dic identifica al detenido como «exalcalde de Tlaquilpa» (La Silla Rota 2026/12/1; Imagen del Golfo 20261201). Sin efecto en totales.
- `ARG-163-FE-002` · **ARG-162-011 Corerepe, Guasave: se retira de ARGOS 162 por desmentido.** 162 lo publicó con el titular de Luz Noticias 2026-11-30 «Ataque armado y persecución dejan tres muertos cerca de Corerepe, Guasave» (https://www.luznoticias.mx/2026-11-30/policiaca/ataque-armado-y-persecucion-dejan-tres-muertos-cerca-de-corerepe-guasave/317263); el mismo día lo desmintieron la GN («Guardia Nacional descarta reporte de tres cuerpos en Corerepe, Guasave», https://www.luznoticias.mx/2026-11-30/policiaca/guardia-nacional-descarta-reporte-de-tres-cuerpos-en-corerepe-guasave/317300) y el jefe policiaco («Desmiente jefe policiaco balaceras y hallazgo de tres cuerpos en Guasave; reconoce que persiste el miedo», https://www.luznoticias.mx/2026-11-30/policiaca/desmiente-jefe-policiaco-balaceras-y-hallazgo-de-tres-cuerpos-en-guasave-reconoce-que-persiste-el-miedo/317321). Saldo: `CANTIDAD NO DETERMINADA — NO SE INTEGRA AL TOTAL NUMÉRICO`. Efecto en 162 (cálculo propio): 12 → 11 hechos; 3 → 2 rojos; 7 → 5 muertos; densidad 0,67 → 0,62; reparto lun 30: 11 → 10.
- `ARG-163-FE-003` · **ARG-163-REC-001 Villanueva (~06:30 del 1-dic)**: hecho 🔴 de la ventana de 162 no publicado por 162. Efecto en 162 (cálculo propio, con FE-002): 11 → 12 hechos; 2 → 3 rojos; 5 → 6 entidades (Zacatecas); muertos sin cambio (5); heridos sin cambio (11); reparto mar 1: 1 → 2.
- No se publican como errata: Salamanca (162-001, 5 heridos sostenido por AM 2026/11/30, Debate 20261201-0069 y La Silla Rota 2026/12/1: lo publicado era correcto) · Francisco Villa (162-005, «noche del lunes 30» por resumen: se queda en 162).

## 4. Boletín federal (triple consulta)

- Listado `gob.mx/sspc/archivo/prensa` **leído con `curl`** a las 06:39 y **releído a las 06:51** del 3-dic: agregados «acciones relevantes del 30 de noviembre» (1-dic 09:11) y «del 1 de diciembre» (2-dic 09:31), leídos íntegros. **El de las acciones del 2-dic no figura** a la hora de cierre.
- Repetición antes de R2 (búsquedas 17 y 18 del coordinador): por día («"acciones relevantes del 2 de diciembre"») y por rango/título sin dominio («"1 y 2 de diciembre"»): solo republicadores del 1-dic de 2026 y agregados de 2024-2025. `SIN RESULTADO INDEXADO EN VENTANA` para el 2-dic.
- Comunicados sueltos leídos: Ahuacatlán (2-dic 06:56), Lázaro Cárdenas (2-dic 08:13), Bucerías (2-dic 14:45), Mazatlán precursor (2-dic 16:19); Semar 3-dic: balance de Colima (no es hecho). Defensa: último 28-nov. GN: sin comunicado operativo en la ventana (el de Juventino Rosas, 30-nov, es de 162).

## 5. Lectura directa de portales (coordinador, `curl`)

| Portal | Resultado |
|---|---|
| portal.fgeo.gob.mx (API `noticias`) | 3,030 (Colotepec, 27-nov → ARM-012, EAP) · **3,033 sentencia firme 210 años → SEN-001** · 3,034 Juchitán «El Pollo» → -020 y ARM-006 · 3,036 aprehensión (caso de 2012) |
| fiscaliaguerrero.gob.mx (API `posts`) | 2-dic 20:49 tercer detenido de Iguala → -019 · Huitzuco (2025) · Has Visto A · entrada intrusa en inglés del 2-dic 07:02 descartada |
| fgjcdmx.gob.mx | «El Pistache» → -018 · incendio de bodega en col. Morelos (maltrato animal, fuera de alcance) |
| fge.yucatan.gob.mx | vinculaciones; sentencia de 10 años por violencia familiar: la URL por *slug* devolvió un boletín de 17-sep-2025 → `POSIBLE CASO HOMÓNIMO — NO INTEGRAR HASTA VALIDACIÓN` |
| pgjebcs (comunicado 1051-2026) | procedimiento abreviado del 27-nov, 4 años; fecha de publicación no fijada → no se integra |
| **ssp.zacatecas.gob.mx (API `posts`)** | **1-dic 16:51 «Mantienen fuerzas de seguridad despliegue operativo en Villanueva» → -021, -022, REC-001** (visto el 3-dic 06:55, después de la ola; ver §10). Literal: «el primero de los hechos se registró aproximadamente a las 06:30 horas cerca de la entrada a la cabecera municipal de Villanueva en donde fue localizado un vehículo de motor, color gris en el que al parecer fueron colocados los artefactos explosivos» · «el segundo de los eventos se registró un par de horas más tarde, a la entrada de la comunidad El Chique» · «En los hechos, una persona resultó con lesiones leves» · «dos persona resultó con lesiones» · «Kevin Abel “N”, quien fue identificado luego de revisar las cámaras de seguridad» · resto: proximidad |
| sitio.fgecoahuila.gob.mx | último 31-ago |
| seguridad.slp, fiscalia-aguascalientes | sin hechos; vinculaciones |
| www.zacatecas.gob.mx | 000 (proxy) |

Sin respuesta: fgr.org.mx (TLS), fgjtam, fiscaliasinaloa.mx (anti-bot), fgecam.campeche (proxy), gabinetedeseguridad.gob.mx (anti-bot) y el resto de la lista de 162.

## 6. Resolución de encargos

0. **Ciclo C** aplicado tras la prioridad. Aporte: Sureste dio la única sentencia integrable (Oaxaca, lectura directa) y el rojo de Chenalhó; Occidente fijó Ahuacatlán e Irapuato. Las fiscalías que 162 dejó `NO REVISADA` (BC, BCS, Son, Chih, Sin, Camp) se revisaron salvo Son y Camp; Sinaloa por medios por día (Luz Noticias, Los Noticieristas).
1. **Cláusulas de retiro de 162 (4)**: -003 Tecpan: sin titular con día; se mantiene · -007 Azcapotzalco y -008 Vista Hermosa: sin hora nueva · -011 Corerepe: día 30 por ruta, sin hora; la GN y el jefe policiaco lo desmienten por titular (Luz Noticias 2026-11-30): **se retira de 162** (fe de erratas FE-002, §3).
2. **Frontera de 162 (1)**: -005 Francisco Villa: «noche del lunes 30» (Tribuna 2026/12/01; Los Noticieristas 2026/12/1, por resumen) → se queda en 162.
3. **Reservas de 162**: Salamanca 5 heridos sostenido · Vista Hermosa: estado del adolescente no precisado; «14 años» sigue sin confirmar · Peribán: «El Maníaco» hallado muerto el 28-nov (Debate 20261130; Heraldo 2026/12/2), seguimiento.
4. **Sentencias candidatas**: D'Bar (Tabasco, fallo 28-nov, 121 a 6 m, pena compuesta; La Silla Rota 2026/12/1; sin boletín) · General Terán (MVS 2026/11/30; sin comunicado FGR; topónimo Terán/Bravo) · FGJE Tamaulipas 498-2026 (4 años, delito no fijado, solo resumen) · Magdalena de Kino (fuera de ventana) · Chicoloapan, Metepec: sin comunicado. **Ninguna integrable salvo SEN-001.**
5. **Seguimientos**: Zapopan, audiencia del 2-dic: `SIN RESULTADO INDEXADO EN VENTANA` · Texhuacán: imputación del 1-dic con prisión preventiva oficiosa; vinculación no confirmada · Iguala: tercer detenido (-019) · Viesca/Salitrillo: hallazgo en curso, sin ruta en ventana.
6. **No revisados que 162 heredó**: Juan José Ríos, Mocorito, Navolato: siguen sin revisar (cuarta edición) · Tijuana Primer Ayuntamiento: 27-nov, fuera.

## 7. Decisiones de clasificación

- **-001 Ahuacatlán**: 🔴 por ataque contra autoridades (el grupo intercepta a agentes de la FGE) y narcobloqueos con quema de vehículos. Detenciones en ficha aparte (-011, 🟢). 3 detenidos (Semar) frente a 4 (agregado federal y Ejército): se integra 3 en armamento (ARM-001) y el 4 va a la tabla de medios.
- **-002 Chenalhó**: 🔴 por muerte de personal (agravante), aunque la autoridad ejecutaba órdenes de cateo. 5 detenidos en ficha aparte (-012).
- **-003 Irapuato**: 🔴 homicidio múltiple (tres mujeres de tres generaciones) con una niña herida.
- **-004 Cualác**: 🔴 homicidio múltiple; día solo por resumen, ★★★☆☆ (fuentes sin ruta fechada); cláusula de retiro propia.
- **-021 Villanueva (El Chique)**: 🔴 por uso de explosivos. «Un par de horas» después de las ~06:30 = alrededor de la apertura de la ventana (08:11): hora aproximada, marca de apertura y cláusula de retiro. Primer estallido (~06:30, hora del comunicado oficial) → **-REC-** 🔴 de 162. Detención en ficha aparte (-022, también con apertura: hora no publicada). Lesionados: el comunicado dice «una persona» (sumario) y «dos persona» (cuerpo); Proceso, Diario de Yucatán, El Gráfico y El Universal titulan «dos heridos»: **1 o 2, contradicho; se integra 1**. Municipio de El Chique: Villanueva (comunicado) o Tabasco (UnoTV, NX). Cuerpo del comunicado guardado por el coordinador (API WordPress, 3-dic 07:30) y citado literalmente en §5.
- **-019 Iguala**: se mantiene como hecho propio 🟢 (captura nueva en la ventana), con remisión a ARG-162-010 en titular y panorama; el control R1 proponía sacarlo del semáforo como seguimiento.
- **Homicidios únicos** (-005, -006, -008, -009, -010) y 1 + 1 (-007): 🟡.
- **Mecatlán, «tres objetos explosivos»** del resumen del agregado: `CANTIDAD NO DETERMINADA`, no se integran; los 5 morteros artesanales van a «especial» y no se cuentan como armas.
- **Guasave, camioneta con cuerpos calcinados**: hecho del 21-nov (Luz Noticias 2026-11-21): descartado.

## 8. Controles editoriales

- Los dos controles R1 se lanzaron y se perdieron con un **reinicio del contenedor**; se relanzaron sobre el borrador ya con Villanueva.
- **R1 editor-duplicidad**: `CORREGIR` → corregido: frase «ninguna recuperación» (había una); Iguala con remisión a ARG-162-010 (se mantiene 🟢, ver §7); **ARM-010 San Marcos a `POSIBLE DUPLICIDAD`** con ARG-161-018 (fecha, municipio, colonia y detenido coinciden; corporación distinta), fuera del total; deslindes de -005 y -006 completados; cobertura de BCS y Tamaulipas con sus candidatos; techo de confianza recontado; marca de apertura en armamento del 1-dic; Valoración 2 y Conclusión 4 sin re-narrar («carretera federal 54» retirada: sin fuente); Texhuacán sin «exalcalde» (ya en 161); deslindes volcados a §11. Sin duplicidad real con 160-162.
- **R1 procedencia-cifras (20 de 24)**: `CORREGIR` → corregido: **Villanueva corroborado por medios nacionales** (La Jornada, El Financiero, Infobae, Proceso 2026/12/01; Diario de Yucatán, El Gráfico, La Silla Rota, La Razón 2026/12/02…), ★★☆☆☆ → ★★★★☆, lesionados 1 o 2, 11 inmuebles, alcance del detenido contradicho; **Corerepe a fe de erratas** (FE-002); Ahuacatlán 48 dañados / 31 calcinados / 3 muertos de la jornada (chofer y 2 abatidos, fuera de totales salvo el calcinado), 3 o 4 detenidos; Chenalhó 800 (no «más de 800»), 5 u 8 detenidos, vínculo con ARG-144-004 como cotejo pendiente; Cualác hijo menor por titular; Omealca con La Silla Rota y Golpe Político (★★★☆☆), mecánica contradicha; SEN-001 reparación total o por persona no especificada; 2.9 t como redondeo propio.
- **R2 editor-duplicidad (en serie)**: `CORREGIR` (redacción, sin cifras) → corregido: techo de confianza («sin fotografía ni documento íntegro…»); Valoración 4 «tres entidades» con mandos; Valoración 2 sin explicar agravantes (criterio: ataque contra autoridades, muerte de personal y explosivos son agravantes de la escala, aquí y no en el cartelón); reservas comprimidas a ≤ 5 palabras; Corerepe citado como lo publicó 162 («ataque armado y persecución, 3 muertos») y con «balaceras»; Conclusión 2 con ARG-146-020; Sinaloa y Tamaulipas «portal no disponible»; deslinde de -001 con ARG-119-009; **`tools/gen-texto.py` corregido**: desde el rediseño de 160 el `.txt` solo imprimía el campo LUGAR de cada ficha (cortaba en el primer `</div>`); ahora imprime los siete campos.
- **R2 procedencia-cifras (6 de 6, en serie)**: `CORREGIR` (atribución, sin descuadres aritméticos) → corregido: fe de erratas del efecto neto de REC-001 sobre 162 (FE-003) y FE-002 por desmentido, con el titular original; Ahuacatlán con 31 calcinados por titular (ntv 2026/12/02), 48 afectados y 9 municipios por resumen, «8» retirado, detenidos 3, 4 o 7; Villanueva «11 casas» sin reparto por punto, alcance del detenido contradicho también en REC-001, NX «un herido»; Chenalhó 800 reatribuido (Infobae «800 militares»; Resumen Latinoamericano «800 elementos»), 8 detenidos solo por resumen (variante «32» retirada: 29 si Ahuacatlán son 4); Cualác «vecinos de Tlapa» por resumen; Omealca: Imagen de Veracruz (no «del Golfo»), titular neutro. Hora del segundo estallido de Villanueva: sin titular (resúmenes «~11:30» y «después de las 12:00», incoherentes con el comunicado); se mantiene apertura y cláusula. Cualác: sin ruta con fecha. FGE Nayarit: sin comunicado con saldo.

## 9. Presupuesto de búsqueda

Coordinador 18 de 18 (16 de desarrollo y Sinaloa por día + 2 reservadas para la triple consulta antes de R2) · ola 150 de 150 (6 × 25) · procedencia R1 20 de 24 · R2 6 de 6.

## 10. Hallazgos de método (no van al cartelón)

1. **El rojo de Villanueva lo vio el coordinador por un resultado colateral de la triple consulta**, no la ola: el Noreste declaró SSP Zacatecas `NO REVISADA` en armamento y el coordinador había leído el listado de la SSP Zacatecas solo por títulos de armamento («proximidad, sin armas»). **El título «Mantienen fuerzas de seguridad despliegue operativo en Villanueva» no dice «explosivo»**: leer el cuerpo de todo comunicado de la SSP con «operativo», «despliegue», «hechos» o «agresión» en el título.
2. **Reinicio del contenedor** durante R1: los dos controles se perdieron y se relanzaron sobre el borrador ya con Villanueva. Los scripts y lecturas de `/tmp/claude-0` sobrevivieron.
3. **API de WordPress de la SSP Zacatecas** (`/wp-json/wp/v2/posts?search=`): devuelve el cuerpo íntegro; usarla con `search=` por municipio.
4. **`www.zacatecas.gob.mx`** no responde por el proxy (000).

## 11. Deslindes de duplicidad por ficha

- `ARG-163-001` · Ahuacatlán no figura en ediciones previas. La detención es ficha aparte (ARG-163-011): delito y respuesta institucional en la misma ventana. En los totales entra solo el cuerpo calcinado; el chofer no se suma por posible identidad con él y los 2 abatidos quedan fuera del saldo de víctimas. Detenidos 3 (comunicado Semar) o 4 (agregado federal): contradicho. Narcomanta firmada por el CJNG en Tuxpan (Infobae 2026/12/03): hecho conexo, sin ficha.
- `ARG-163-002` · Chenalhó en ediciones previas: ARG-144-004 (defensor asesinado en Yabteclum, 28-oct) y ARG-146-020 (2 detenidos por ese homicidio): el abatido, «El Botas», sería el presunto asesino del activista Reynaldo Pérez (Milenio; Tribuna 2026/12/02, titulares); la identidad de ese activista con la víctima de ARG-144-004 es cotejo de ARGOS, no acreditado. Las detenciones del operativo son ficha aparte (ARG-163-012). El Universal titula «Pantelhó y Chenalhó, Sinaloa»: error de entidad del medio.
- `ARG-163-003` · San Miguel El Brete (también «Alberete») no figura en ediciones previas; los hechos de Irapuato publicados (ARG-140-014, -144-005, -146-006, -149-008, -150-009, -150-013, -155-004, -157-007, -157-008, -161-001) son otros lugares y fechas. Droga y mensaje en el domicilio: El Universal, sin confirmación de la Fiscalía. Identidades: no publicadas.
- `ARG-163-004` · Cualác no figura en ediciones previas. Asesinato de la esposa del exalcalde de Olinalá en Huitzuco (15-nov) y seis cuerpos descuartizados en Olinalá (El Sur, sin fecha): otros hechos. Edad del hijo: 27 años (resumen) o menor (titular de Quadratín y Milenio): contradicha. Identidades: no se reproducen.
- `ARG-163-005` · Distinto de ARG-163-006 (otra colonia, dentro de la tienda). La col. Benito Juárez de ARG-161-ARM-003 es de Salvador Alvarado. ARG-160-006 (Benito Juárez, 27-nov, 1 muerto y 1 herida) y ARG-159-001 (cerrajería, 26-nov): otras fechas, calles y saldos. Identidad: no se reproduce.
- `ARG-163-006` · Gabriel Leyva en ARG-161-016: ataque del 28-nov en la calle, la víctima murió en el hospital (fe de erratas de 162): otro hecho. Distinto de ARG-163-005 (Meganoticias: sin relación establecida). «El Rótulo» asesinado en una tienda del Centro (Línea Directa 2026-12-01): identidad con este hecho por resumen, no se cuenta aparte.
- `ARG-163-007` · ARG-158-005 (Cerro del Elefante, 23-nov) es otro hecho de Ixtapaluca. Si la víctima resulta servidor público, el color sube a 🔴.
- `ARG-163-008` · ARG-145-001 (cabeza en una hielera, col. Díaz Ordaz, 29-oct) es otro hecho. Identidad: no se reproduce.
- `ARG-163-009` · San Agustín, Ecatepec, no figura en ediciones previas con este hecho. Identidad: no se reproduce.
- `ARG-163-010` · e-veracruz.mx («Asesinan a balazos a «El peludo» en su taller de motocicletas en Omealca», sin fecha) coincide por topónimo y modus. Omealca en ARG-125-008 y ARG-160-015: otros hechos.
- `ARG-163-011` · Comunicado Semar/SSPC y renglón de Ahuacatlán del boletín del 1-dic: un solo hecho, contado una vez. Ejército: 4 detenidos, 9 vehículos y 8 armas (ntv 2026/12/02, resumen): en «reportado por medios».
- `ARG-163-012` · Hecho delictivo en ficha aparte (ARG-163-002). 2 detenidos por la Fuerza de Reacción Pakal (Meganoticias): posible parte de los 5, no se suman.
- `ARG-163-013` · Comunicado Semar y renglón del boletín del 1-dic: un solo hecho. Embarcación y tripulantes: no informados.
- `ARG-163-014` · Medios: 360 migrantes y 7 detenidos, cifra atribuida a la FGR (Síntesis 2026/12/01, resumen): se publica la del boletín. Red de tráfico de Tijuana y Corregidora (ARG-160-019): otra estructura.
- `ARG-163-015` · Medios locales dicen «hidrocarburo» o «probable hidrocarburo» y atribuyen el cateo a la FGR (Diario Presente; Tabasco Hoy; La Nigua): mismo hecho. Sin ficha previa de Alvarado, Tabasco.
- `ARG-163-016` · Sin ficha previa de este punto. El Diez, Culiacán (8,307 kg de químicos, ARGOS 161) es otro aseguramiento.
- `ARG-163-017` · Sin ficha previa de este detenido. Es otra estructura de la de «El Chino» (ARG-163-011).
- `ARG-163-018` · Sin ficha previa de este detenido.
- `ARG-163-019` · Seguimiento de ARG-162-010 (2 detenidos, 30-nov): hecho nuevo, la captura del 2-dic. El comunicado ubica el homicidio en la col. Chapultepec; 162 publicó Las Américas II por el comunicado del 30: lugar contradicho entre comunicados.
- `ARG-163-020` · «Los Cromos» en ARG-156-015 y -016 (7 detenidos, 19 y 21-nov): otras capturas de la misma célula.
- `ARG-163-021` · Villanueva figura por la agresión a la FRIZ del 27-nov (ventana de 160): otro hecho. El primer estallido del 1-dic (~06:30, cabecera) es de la ventana de 162: ARG-163-REC-001. «4.⁰ coche-bomba» en Zacatecas en 2026, por titular (La Razón 2026/12/02; Madison Intelligence, abierta): antecedentes no fichados, no se integran. «~200 kg de explosivo» y «36 inmuebles»: sin titular, no se publican.
- `ARG-163-022` · Delito y captura en la misma ventana: dos fichas (ARG-163-021 y esta). Sin ficha previa de este detenido.
- `ARG-163-REC-001` · No figura en ARGOS 162. Segundo estallido del mismo día: ARG-163-021.
