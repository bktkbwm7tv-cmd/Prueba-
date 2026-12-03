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
| Consulta | ver §8 (cierre de procedencia-cifras R2) |

## 2. Resultado del corte

- **22 hechos propios** · 5 🔴 · 6 🟡 · 11 🟢 · 13 entidades · densidad 0,48 hechos/h · 0,11 rojos/h (cálculo propio).
- Reparto: mar 1: 14 · mié 2: 8 · jue 3: 0.
- 10 muertos por agresión · 5 heridos · 4 cuerpos (cálculo propio).
- Marcas: 8 de apertura sin hora fijada (tres rojos: -001 Ahuacatlán, -002 Chenalhó, -021 Villanueva); 9 con cláusula de retiro (las 8 de apertura y -004 Cualác, con el día solo por resumen); 0 de frontera de cierre.
- **Recuperación**: 1, ARG-163-REC-001 (Villanueva, ~06:30 del 1-dic, ventana de 162), fuera de los totales.
- **Armamento**: 12 renglones integrados con cifra leída en portal (6 de la ventana; 6 `EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE`): 10 cortas · 20 largas · 5 morteros artesanales (especial) · 5,680 cartuchos · 141 cargadores · 16 detenidos (cálculo propio). Cuatro cifras de medios en la tabla «no se suma».
- **Sentencias**: 1 integrada (Oaxaca, 210 años, 3 personas, sentencia firme; boletín 3,033 leído).

## 3. Fe de erratas a ARGOS 162 (solo sobre lo publicado; códigos solo aquí y en el índice)

- `ARG-163-FE-001` · ARG-161-014/ARG-162-FE-002 Texhuacán: la fe de erratas de 162 fijó la detención el domingo 29 a las 20:15 por un medio y por resumen; los medios de la ventana la sitúan el 29 o el 30 (contradicho), y la imputación del 1-dic identifica al detenido como «exalcalde de Tlaquilpa» (La Silla Rota 2026/12/1; Imagen del Golfo 20261201). Sin efecto en totales.
- No se publican como errata: Salamanca (162-001, 5 heridos sostenido por La Silla Rota 2026/12/1 y AM 2026/11/30: lo publicado era correcto) · Corerepe (162-011, existencia contradicha por SSC Guasave y GN: se mantiene en 162 con la reserva; va a pendientes) · Francisco Villa (162-005, «noche del lunes 30» por resumen: se queda en 162).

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
| **ssp.zacatecas.gob.mx (API `posts`)** | **1-dic 16:51 «Mantienen fuerzas de seguridad despliegue operativo en Villanueva» → -021, -022, REC-001** (visto el 3-dic 06:55, después de la ola; ver §10) · resto: proximidad |
| sitio.fgecoahuila.gob.mx | último 31-ago |
| seguridad.slp, fiscalia-aguascalientes | sin hechos; vinculaciones |
| www.zacatecas.gob.mx | 000 (proxy) |

Sin respuesta: fgr.org.mx (TLS), fgjtam, fiscaliasinaloa.mx (anti-bot), fgecam.campeche (proxy), gabinetedeseguridad.gob.mx (anti-bot) y el resto de la lista de 162.

## 6. Resolución de encargos

0. **Ciclo C** aplicado tras la prioridad. Aporte: Sureste dio la única sentencia integrable (Oaxaca, lectura directa) y el rojo de Chenalhó; Occidente fijó Ahuacatlán e Irapuato. Las fiscalías que 162 dejó `NO REVISADA` (BC, BCS, Son, Chih, Sin, Camp) se revisaron salvo Son y Camp; Sinaloa por medios por día (Luz Noticias, Los Noticieristas).
1. **Cláusulas de retiro de 162 (4)**: -003 Tecpan: sin titular con día; se mantiene · -007 Azcapotzalco y -008 Vista Hermosa: sin hora nueva · -011 Corerepe: día 30 por ruta, sin hora; SSC Guasave («eran cohetes de una fiesta yoreme», Noroeste) y GN niegan cuerpos: **existencia contradicha**, se mantiene con reserva y pasa a pendientes.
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
- **-021 Villanueva (El Chique)**: 🔴 por uso de explosivos. «Un par de horas» después de las ~06:30 = alrededor de la apertura de la ventana (08:11): hora aproximada, marca de apertura y cláusula de retiro. Primer estallido (~06:30, hora del comunicado oficial) → **-REC-** 🔴 de 162. Detención en ficha aparte (-022). Lesionados: el comunicado dice «una persona» en el sumario y en el párrafo final, y «dos persona» en un párrafo: se integra 1.
- **Homicidios únicos** (-005, -006, -008, -009, -010) y 1 + 1 (-007): 🟡.
- **Mecatlán, «tres objetos explosivos»** del resumen del agregado: `CANTIDAD NO DETERMINADA`, no se integran; los 5 morteros artesanales van a «especial» y no se cuentan como armas.
- **Guasave, camioneta con cuerpos calcinados**: hecho del 21-nov (Luz Noticias 2026-11-21): descartado.

## 8. Controles editoriales

_(se completa al cierre de R1 y R2)_

## 9. Presupuesto de búsqueda

Coordinador 18 de 18 (16 de desarrollo y Sinaloa por día + 2 reservadas para la triple consulta antes de R2) · ola 150 de 150 (6 × 25) · procedencia R1 _ de 24 · R2 _ de 6.

## 10. Hallazgos de método (no van al cartelón)

1. **El rojo de Villanueva lo vio el coordinador por un resultado colateral de la triple consulta**, no la ola: el Noreste declaró SSP Zacatecas `NO REVISADA` en armamento y el coordinador había leído el listado de la SSP Zacatecas solo por títulos de armamento («proximidad, sin armas»). **El título «Mantienen fuerzas de seguridad despliegue operativo en Villanueva» no dice «explosivo»**: leer el cuerpo de todo comunicado de la SSP con «operativo», «despliegue», «hechos» o «agresión» en el título.
2. **Reinicio del contenedor** durante R1: los dos controles se perdieron y se relanzaron sobre el borrador ya con Villanueva. Los scripts y lecturas de `/tmp/claude-0` sobrevivieron.
3. **API de WordPress de la SSP Zacatecas** (`/wp-json/wp/v2/posts?search=`): devuelve el cuerpo íntegro; usarla con `search=` por municipio.
4. **`www.zacatecas.gob.mx`** no responde por el proxy (000).
