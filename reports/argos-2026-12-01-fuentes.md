# ARGOS 162 — Archivo de fuentes (corte 2026-12-01)

## 1. Identidad y ventana

| Campo | Valor |
|---|---|
| Número | ARGOS 162 |
| Ventana | **lun 30-nov 14:20 → mar 1-dic 08:11 CDMX** (17 h 51 min). Bloque 0 a las 08:01; «Procede» leído a las 08:11. **Se cerró a la hora del «Procede» (08:11) y no a la del Bloque 0**, porque la FGE Oaxaca publicó la sentencia «2,029» a las 08:01:10 (hora de la API del portal), en el filo del Bloque 0; la plantilla autoriza «hora real de arranque (o del Procede)» |
| Calendario | lun 30 (14:20–24:00, 9 h 40) · mar 1 (00:00–08:11, 8 h 11) · `WINDOW_DAYS = 2` (la plantilla de 161 traía 3; reemplazo asertado, una ocurrencia) |
| Archivos | `argos-2026-12-01.html`, `-movil.html`, `.txt`, `-equipos.md`, `-encargo-comun.md`, generador `tools/datos-argos-162.py` |
| Base | Bloque 0 en esta misma sesión: 25 fusiones *fast-forward* hasta `claude/argos-161-startup-ym72cv`; 374 archivos en `reports/` |
| Ciclo | **B** (Noreste + Golfo encabezan el triaje judicial), tras la prioridad sobre el ciclo (sentencias `NO REVISADA` 3, armamento `NO REVISADA` 13, alto impacto solo amplia 8 de ARGOS 161). Golfo cubrió además Campeche |
| Consulta | última búsqueda: 1-dic 08:37 (cierre de procedencia-cifras R2) |

## 2. Resultado del corte

- **12 hechos propios** · 3 🔴 · 7 🟡 · 2 🟢 · 5 entidades · densidad 0,67 hechos/h · 0,17 rojos/h (cálculo propio).
- Reparto: lun 30: 11 · mar 1: 1.
- 7 muertos por agresión (el presunto agresor de Corerepe, fuera) · 11 heridos · 0 cuerpos (cálculo propio).
- Marcas: 3 de apertura sin hora (-007, -008, -011), 4 con cláusula de retiro (-003, -007, -008, -011; dos rojos: -003 y -011), 2 de frontera (-005 cierre; -008 apertura).
- **Armamento**: `SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE`. Ninguna autoridad publicó en la ventana un aseguramiento de armas con cifra; ningún medio con cifra y día de la ventana. Primera edición sin renglón de armamento desde el rediseño.
- **Sentencias**: 1 integrada (Oaxaca, 26 años), comunicado leído.
- **Recuperaciones**: ninguna. Corerepe (-011) y Tecpan (-003) son probable ventana de 161 por resumen; sin titular que fije hora o día, se integran aquí por la regla de frontera (se integra a la edición que lo ve primero), con cláusula de retiro.

## 3. Fe de erratas a ARGOS 161 (códigos solo aquí y en el índice)

- `ARG-162-FE-001` · ARG-161-016 Gabriel Leyva: el herido murió en el hospital (Noroeste, titular sin fecha en la ruta: «Muere en hospital hombre atacado a balazos en la colonia Gabriel Leyva, en Mazatlán»; ataque 21:00 del 28, hora de Sinaloa, por resumen). Saldo de 161: 8 → 9 muertos, 7 → 6 heridos (cálculo propio). Color sin cambio. Línea Directa 2026-11-29 (pescador baleado muerto en la unidad médica): identidad no probada.
- `ARG-162-FE-002` · ARG-161-014 Texhuacán: se resuelve el día publicado como contradicho: domingo 29 a las 20:15 en Córdoba (un medio, por resumen). Sin efecto en totales.
- No se publican como errata (161 ya los consignó bien): Chihuahua 3 de Mayo (domingo 29 ~23:30, ya en 161) · Peribán (identidad «El Maníaco» por La Jornada 2026/11/30: va a seguimiento).

## 4. Boletín federal (triple consulta)

- Listado `gob.mx/sspc/archivo/prensa` **leído con `curl`** a las 08:05 y a las 08:35: el último agregado sigue siendo «acciones relevantes del 27, 28 y 29 de noviembre» (30-nov 10:59, ventana de 161). Posteriores: aduana de Ciudad Hidalgo (30-nov 15:14, leído íntegro → ARG-162-009). El comunicado de Mazatlán (30-nov 08:26) es de 161 (ARG-161-010).
- Consulta por título sin dominio (coordinador, antes de R2): devuelve republicadores de agregados anteriores (Tallapolítica 27-28-29); ninguno del 30-nov.
- Semar: 30-nov 05:44 (sargazo) y 1-dic 05:59 (AICM): sin comunicado operativo. Defensa: último 28-nov 16:02. GN (`/guardianacional/archivo/prensa`): último 25-nov.
- `gabinetedeseguridad.gob.mx/resultados/`: **filtro anti-bot Radware** (también con Chromium/Playwright): cifras preliminares no extraídas.

## 5. Lectura directa de portales (coordinador, `curl`)

| Portal | Resultado |
|---|---|
| fiscaliaguerrero.gob.mx (API WordPress `/index.php/wp-json/wp/v2/posts`) | 30-nov 14:54 Iguala (→ -010), 19:51 institucional, 22:08-22:16 Alertas Amber/Alba; nada el 1-dic. `SIN ACTUALIZACIÓN CONSTATADA` en sentencias |
| portal.fgeo.gob.mx (API `/wp-json/wp/v2/noticias`) | 3,028 (30-nov 17:30, violencia familiar, fuera de alcance); «2,029» (1-dic 08:01:10, sentencia → SEN-001). La API de `posts` no trae comunicados; usar `noticias` |
| fge.yucatan.gob.mx/comunicacion-social/listado | 30-nov: vinculaciones; la sentencia de 8 años es ARG-161-SEN-001 |
| fgjcdmx.gob.mx/comunicacion | 30-nov: vinculaciones; carpeta de oficio de Azcapotzalco (→ -007; cuerpo del comunicado no leído) |
| sitio.fgecoahuila.gob.mx (API) | último 31-ago |
| ssp.zacatecas.gob.mx (API) | último 29-nov 17:30 (proximidad): `SIN ACTUALIZACIÓN CONSTATADA` en armamento |
| fiscaliageneralqro.gob.mx | 403 (WAF) |
| Medios (am.com.mx, tribuna, mvsnoticias, lineadirectaportal) | 000 por proxy: no se leen |

Sin respuesta (000, 403, 404, 500 o anti-bot): fgr.org.mx (TLS), fgjtam (301 → 000), fiscaliasinaloa.mx (Cloudflare), fiscalianl (403), fiscalia.sonora, fiscalia.chihuahua, fiscalia.durango (certificado), fgebc, fiscaliaveracruz, veracruz.gob.mx, fiscaliatabasco (`/Boletin/Historico` 404 sin www; con www el proxy rechaza), fgeqroo, fge.chiapas, ssp.chiapas, fiscaliamichoacan, ssp.michoacan (500), fgjem.edomex (reset), fiscalia.puebla, fiscaliamorelos, fiscaliaslp (proxy 403), fiscaliazacatecas, fgenay (403), fgeguanajuato (403), ucs.campeche, fgecam.campeche (proxy 403), gabinetedeseguridad (anti-bot).

## 6. Resolución de encargos

0. **Ciclo B** aplicado tras la prioridad. Aporte: Noreste y Golfo no hallaron sentencia integrable; la única vino del Sureste (Oaxaca) por lectura directa del coordinador, como en 161. Golfo halló el dominio de la FGE Campeche (`fgecam.campeche.gob.mx`), que el proxy rechaza.
1. **Cláusulas de retiro de 161 (8)**: -006 Tulum: ningún titular fija la madrugada; Quadratín «~5:45» solo por resumen (una reproducción): se mantiene en 161. -016: el herido murió (FE-001); ataque 21:00 hora de Sinaloa, posterior a las 16:57 CDMX (resumen). -005, -008, -009, -011, -012, -013: sin hora nueva; se mantienen.
2. **Frontera de cierre de 161 (5)**: -017/-018 San Marcos: horas por resumen «poco después de la 1» o «alrededor de las 13:30», huso no determinado: **se quedan en 161**. Contexto: diligencias de la Vicefiscalía Zona Sur (resumen). -002 Ecatepec: mañana (resumen), sigue en 161. -014: domingo 29 20:15 (FE-002). -015: domingo 29 ~23:30 (resumen).
3. **Reservas de 161**: -004 GN: causa no determinada, sin dictamen · -005: identidad del presunto mando «El Maníaco» por fuentes gubernamentales citadas por La Jornada 2026/11/30; Peribán o Los Reyes, contradicho · -007 mensaje: sin novedad · -013 vínculo con ARG-152-001: solo por medios (MVS, El Mañana, Heraldo de Saltillo, Puntoxpunto 2026/11/29) · -016: muerte (FE-001) · -017: contexto de diligencias; muerto = presunto agresor (resumen) · ARM-002 El Tiro: no localizado · ARM-011: 10 (federal) frente a 17 (FGE Puebla, medios): sin comunicado estatal leído.
4. **Vistos sin día**: Zaachila dom 29 (resumen), fuera · Xel-Há–Chemuyil dom 29 ~22:30 (resumen), fuera · Cuautla y Temixco sin día · Ocozocoautla sin día del aseguramiento.
5. **Sentencias candidatas**: Magdalena de Kino (El Imparcial, Tribuna, Infobae 2026/11/30; sin comunicado; `fiscalia.sonora` sin respuesta) · General Terán (MVS 2026/11/30; FGR/FECOR; General Bravo por resumen) · SLP FGR (Potosinoticias 2026/11/29): fuera · Chicoloapan y Metepec (rutas del 30, sin comunicado) · Cajeme FGR: 7 sentenciados, 14 años 6 meses (5) y 17 (2), publicado 28/29: fuera. **Ninguna integrable.** Nueva no integrada: D'Bar, Tabasco (121 años; Diario de Tabasco 2026/11/30).
6. **Seguimientos**: cerrajería de Mazatlán (ARG-159-001): no revisado · Texhuacán: sin vinculación indexada · Galeana: sin novedad · Zapopan (influencer): comunicado 2201 del 27-nov; audiencia de vinculación 2-dic 15:30 (resumen) · Atzitzintla: el estado asumió la seguridad (resumen), sin hecho nuevo · El Platanito, Tecate: no revisados · Montebello (ARG-160-009/-012): orden de aprehensión cumplida al mismo detenido del 27, al salir del hospital: seguimiento.
7. **No revisados en 161**: Juan José Ríos, Mocorito, Tijuana Primer Ayuntamiento, Navolato (159-REC-002): **siguen no revisados** · fosas por entidad fronteriza: Tamaulipas propia (sin ventana); BC, Son, Chih en consulta combinada (Suaqui Grande, 28 o 29-nov, fuera) · gabinetedeseguridad: anti-bot.

## 7. Decisiones de clasificación

- **-002 León, San José de Cementos (1 muerto + 1 herido)**: 🟡, por el criterio de ediciones previas (ARG-146-014, 149-009, 150-015, 150-016, 151-004, 155-004, 157-007, 160-005). **Deuda de método: fijar en CLAUDE.md el umbral de «víctimas múltiples» con un solo muerto.** Salamanca (1 + 5, con una menor) queda 🔴 (precedente de Cócorit, 126).
- **-003 Tecpan**: 🔴 por explosivos lanzados desde drones contra población civil y persona defensora. Día domingo 29 en todas las fuentes, solo por resumen (ningún titular): sin -REC- (exige titular); se integra con cláusula de retiro. El Rinconcito (Ajuchitlán): otro municipio, visto.
- **-008 Vista Hermosa**: 🟡 por quién inicia (diligencia de la autoridad repelida). Si el adolescente fue ajeno al hecho, sube a 🔴. «14 años» retirado: es de otro caso (Correo 20250209).
- **-011 Corerepe**: 🔴 homicidio múltiple. El presunto agresor está entre los tres muertos (Sinaloa Hoy, resumen): se cuentan 2 víctimas en el saldo. Mañana del 30 por resumen: probable ventana de 161; Sinaloa Hoy publicó que la GN no halló cuerpos en calles 300 y 7 (lugar contradicho).
- **-005 Culiacán, Francisco Villa**: «cerca de la medianoche del 30» hora de Sinaloa (Extraoficial, resumen) = madrugada del 1 en CDMX; fecha asignada 1-dic por publicación.
- **Montebello**: seguimiento, no ficha (mismo detenido del 27, dos campos individualizadores: nombre de pila y edad, mismo lugar).
- **Iguala -010**: 🟢 por orden cumplida; el homicidio del 12-nov no se recupera (🟡 único).

## 8. Controles editoriales

- **R1 editor-duplicidad**: `CORREGIR` → corregido: León Cementos a 🟡; Tecpan sin El Universal y con día no fijado por titular; reserva de saldo en Salamanca; Vista Hermosa con frontera; fe de erratas depurada (3 de Mayo retirado, Peribán a seguimiento, Texhuacán como resolución); valoración fusionada; conclusiones 2 y 5 sustituidas (repetían la 1 de 161; «cobro de piso» sin dato); Magdalena de Kino, Ocozocoautla y Guadalupe Victoria sin repetición. Sin duplicidad real.
- **R1 procedencia-cifras (24 de 24)**: `CORREGIR` → corregido: lesionado de Tecpan por titular de Pulso (no «subsecretario»); «7 artefactos» sobre el caserío; Azcapotzalco 43/41; Vista Hermosa sin edad; Mazatlán sin «~12 disparos» ni «Ejército»; Francisco Villa con medianoche y Extraoficial; D'Bar con Diario de Tabasco y pena compuesta; **añadidas Corerepe (-011) y Hacienda del Valle (-012)**.
- **R2 editor-duplicidad (en serie)**: `CORREGIR` → corregido: Valoración 1 y 2 sin re-narrar hechos; etiquetas de -007 y -011; reserva del agresor. Sin duplicidad.
- **R2 procedencia-cifras (6 de 6, en serie)**: `CORREGIR` → corregido: agresor de Corerepe entre los tres (2 víctimas en el saldo); San Marcos «~13:30, huso no determinado». Hacienda del Valle, Tecpan y Gabriel Leyva confirmados.
- `node tools/validar.js` → OK; `gen-movil.py` → 3/7/2, tarjetas 12/12, OK; móvil sin desbordamiento (390 px); escritorio sin errores de JavaScript.

## 9. Presupuesto de búsqueda

Control 2 · coordinador 11 de 18 (San Marcos/recall 1, Culiacán 1, Fuerza Civil 1, León 2, Tecpan 1, Zihuatanejo 1, madrugada 1, Luz Noticias 1, Francisco Villa 1, triple consulta 1) · ola 150 de 150 · procedencia R1 24 · R2 6 = **193 de 200**.

## 10. Hallazgos de método (no van al cartelón)

1. **El 30-nov fue un día de alta densidad en Sinaloa y Guanajuato que la ola vio tarde**: Corerepe y Hacienda del Valle solo los vio procedencia R1. Repetir en 163 la búsqueda «Luz Noticias AAAA-MM-DD» por día **y** «Los Noticieristas AAAA/MM/D» (la ruta de Los Noticieristas usa el día sin cero: `2026/12/1`).
2. **API de WordPress**: funciona en Guerrero (`posts`), Oaxaca (`noticias`, no `posts`), Coahuila y SSP Zacatecas. Querétaro bloquea la API (403).
3. **Medios no legibles por `curl`** (proxy 000): la hora de los hechos sigue dependiendo del resumen del buscador.
4. **Umbral de víctimas múltiples con un muerto**: sin regla escrita; la práctica de las ediciones es 🟡 para 1 + 1. Proponer redacción en CLAUDE.md.
5. **Hechos con día solo por resumen anteriores a la apertura** (Tecpan, Corerepe): la regla de -REC- exige titular; la de frontera manda integrarlos donde se ven primero. Ambas convivieron sin conflicto con cláusula de retiro, pero la valoración debe advertirlo (hecho).
