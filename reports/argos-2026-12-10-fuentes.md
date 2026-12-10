# ARGOS 169 — Archivo de fuentes (corte 2026-12-10)

## 1. Identidad y ventana

- **Edición**: ARGOS 169 · archivo `argos-2026-12-10.html` · generador `tools/datos-argos-169.py` (plantilla: `argos-2026-12-09.html`; `WINDOW_DAYS` 3 → 2, asertado con una sola aparición).
- **Ventana**: mié 9-dic 06:29 → jue 10-dic 06:22 CDMX (23 h 53 min): mié 9 17 h 31 · jue 10 6 h 22. Arranque (Bloque 0) a las 06:22; «Procede» a las 06:55, dentro del plazo de dos horas.
- **Bloque 0**: `date` = 2026-12-10; ninguna rama ni archivo `argos-2026-12-10` previo; los 32 merges, fast-forward.
- **Ciclo de rotación**: **C** (Occidente + Sureste encabezan el triaje judicial), aplicado **después** de la prioridad sobre el ciclo con lo NO REVISADA de 168:
  - sentencias (10 heredadas: BC, BCS, Sin, Son, NL, Pue, Tlax, Hgo, Qro, Camp): pasan a revisadas BC, BCS, Son (SRIV, Sonora solo con convocatoria y protocolo indexados), NL, Pue, Tlax, Hgo, Qro; **siguen NO REVISADA Sin y Camp** (Campeche sin dominio de fiscalía confirmado).
  - armamento (12 heredadas: BC, BCS, Son, Chih, Sin, Dgo, NL, Edomex, Mor, Qro, Tab, Chis): pasan a revisadas Chih, NL, Edomex, Qro, Tab, Chis; **siguen NO REVISADA BC, BCS, Son, Sin, Dgo, Mor**.
  - **Qué aportó**: Sonora sale de cinco ediciones sin revisar en sentencias (SRIV). Ciclo C: Occidente y Sureste revisaron por dominio sus doce fiscalías; ninguna publicó sentencia legible. El único candidato de Occidente (Colima, boletín 4983) depende de un portal que no responde.
- **Consulta**: última búsqueda del coordinador 07:20 CDMX (ver §8).

## 2. Resultado del corte

- **Hechos**: 13 (🔴 4 · 🟡 7 · 🟢 2); 6 entidades (Sin, Gro, Jal, Oax, Ver, CDMX).
- **Densidad**: 0,54 hechos/h y 0,17 rojos/h (cálculo propio).
- **Víctimas**: muertos por agresión 4, heridos 6 (sin agresores), cuerpos hallados 6.
- **Armamento integrado**: 5 renglones; 34 armas (12 cortas, 22 largas), 1,711 cartuchos, 62 cargadores, 9 AEI y 20 detenidos. 26 de esas armas son EAP.
- **Fe de erratas en el cartelón**: retiro de ARG-167-001, edad en ARG-168-016 y pena de Navolato retirada de la tabla de sentencias no integradas.
- **Sentencias**: 0 integradas. 4 casos en «no se integran» más 5 heredados.
- **Marcas**: 11 de apertura, todas con cláusula de retiro; 2 de frontera de ventana (-010 y -011); ninguna recuperación.

## 3. Fe de erratas

### A ARGOS 167

- **ARG-167-001 (Villanueva, Zac., Tuxtuac) se retira**: `DÍA SOLO POR RESUMEN EN TRES EDICIONES`. El equipo Noreste gastó tres búsquedas, dos abiertas y una `site:ssp.zacatecas.gob.mx`. No encontró ningún titular ni comunicado con día: Proceso 2026/12/6 fija solo la publicación; UnoTV, NTR (ruta de mes), El Circo, Express Zacatecas, ECOdiario y Gaceta Mexicana van sin día. El «sábado 5» sale solo por resumen.
- Totales de 167 corregidos (aserciones de `tools/datos-argos-167.py`: 9 hechos, 2 rojos, 3 cuerpos, 5 entidades): hechos 9 → 8, rojos 2 → 1, cuerpos 3 → 0, entidades 5 → 4. Es la única fe de erratas del cartelón.
- -002 Reynosa: sin cambio. Debate 20261207-0106 fija solo la publicación; el día del hecho sigue solo por resumen. Sigue la cláusula.

### A ARGOS 168

- **Dos correcciones** (más el retiro de ARG-167-001, que suma tres fe de erratas en el cartelón):
  - ARG-168-016, edad de la víctima **21 años** por titular (Línea Directa 2026-12-09 1750071, «Saúl Armando, de 21 años, es el hombre asesinado a balazos en Las Glorias»; nombre no copiado al cartelón), frente a «~25 años (resumen)» publicado. Va en el cartelón como fe de erratas.
  - Navolato (FGR): se retira la pena «9 años 9 meses 10 días», publicada solo por resumen en las tablas de sentencias no integradas de ARGOS 167 y 168. No tuvo efecto en totales.
- Estado de las cláusulas de 168:
  - **-002 Escuinapa (Salud)**: el día queda fijado por tres rutas del 7 (Línea Directa 1749190, Luz Noticias 318280, Los Noticieristas 165554). Pasa de RETD a «hora no fijada»: mañana del 7 por resumen. La cláusula sigue en la forma de apertura.
  - **-008 Jáltipan**: «la noche del lunes» por titular (Headtopics). Es la noche del 7, posterior a las 03:10: **cláusula cerrada**. Edad 20 (Diario del Istmo) o 18 (El Piñero, La Nigua, e-Veracruz, Municipio Sur).
  - **-007 Dolores Hidalgo**: Correo 2026/dec/07 «Hombre muere baleado al interior de florería…» fija el día 7. Hora ~21:00 solo por resumen; deja de ser fuente única.
  - **-001 Copalillo** (cláusula parcial): la hora del primer hallazgo sigue sin fijar y los resúmenes se contradicen (Milenio ~01:10; El Sur «poco después de la una»; Azteca «poco después de la medianoche»; El Universal/Yahoo ~04:00; Columna Digital 03:40). Sin titular con hora, no se mueve nada. Casquillos: 196/198 en el sitio 2 + ~30 en el sitio 1, solo por resumen; el 227 de IRZA no se reprodujo. Sin comunicado de la FGE Guerrero (comprobado también por `curl`).
  - -009, -011, -017, -020, -021: sin hora fijada. Siguen. -017 Tijuana no se consultó.
- **Reservas de 168**:
  - -005/-018: el agregado del 8 publica las cantidades (9 largas, 6 cortas, 8 cargadores, 430 cartuchos) → ARG-169-ARM-003 (EAP), con 0 detenidos para no repetir los 6 de 168. Sexto detenido: el agregado dice «seis personas… además de un menor de edad», sin nombre. Sin vinculación publicada; Proceso 2026/12/9: los líderes habrían escapado (resumen).
  - -009: día 7 (titular de N+) frente a martes 8 ~07:15 (El Sol de Cuautla, resumen); los dos caen en 168.
  - -015: sigue `POSIBLE DUPLICIDAD` («Atado de manos… Los Ángeles»). Luz 318606 y Línea Directa 1750001, ambas con ruta del 9, identifican a un hombre de 63 años; faltan dos campos individualizadores.
  - -016: ~20:30 del 8 por resumen (Línea Directa 1750071). Texto del mensaje: sin dato. Edad: ver fe de erratas.
  - -019: segundo objeto, presunto («aparentemente», titular). Sin peritaje.
  - -020: edad 39 (mayoría, resumen) o 36 (Yahoo/El Universal).
  - -012: colonia Urías solo por resumen (Quadratín, sin fecha).
  - -010 Ecatepec: deja de ser fuente única (El Gráfico 2026/12/08 + N+).

### Discrepancias en ediciones anteriores (NO van al cartelón)

- **Tocatic, ARG-165-ARM-001**. El coordinador leyó con `curl` el comunicado de la SSP Zacatecas del 5-dic 10:13 (WordPress, búsqueda «Tlaltenango»): «Cinco fusiles de asalto. Un arma corta. Un aditamento lanzagranadas. Dos granadas calibre 40 milímetros. 13 granadas de humo. 51 cargadores. Más de mil cartuchos». El agregado federal da 4 largas y 1,104 cartuchos. La cifra de 165 tiene respaldo literal en una autoridad estatal leída, así que **no hay fe de erratas**. Se registra la discrepancia entre las dos autoridades; en el cartelón queda solo una línea, en «Ya contados».
- **La Escondida, ARG-166-ARM-001**: no consultada (el equipo Noroeste agotó su presupuesto). Pasa a 170.

## 4. Boletín federal (triple consulta)

- Listado `gob.mx/sspc` leído dos veces (06:3x y 07:08). Último agregado: **«acciones relevantes del 8 de diciembre de 2026», publicado el 9-dic 10:28, dentro de la ventana** → sus renglones son EAP. Renglones con armas o detenidos: CDMX/Edomex (3 detenidos; 21 cartuchos y 1 cargador según Semar) · Arcelia y Totolapan · Apatzingán · Reynosa (50 kg de marihuana) · Culiacán (5,890 l de químicos).
- **Agregado del 9**: no publicado. Se buscó por día (consulta de control en los dos modos), por agregado y por título sin dominio (búsquedas 5 y 6 del coordinador, antes de R2): solo devuelven el del 8 y sus republicadores (Milenio, RED113, Tallapolítica, Certeza Diario) → `SIN RESULTADO INDEXADO EN VENTANA`.
- Defensa, 9-dic 10:22 (Apatzingán): mismo evento que el renglón federal; añade **9 AEI**. Marina, 9-dic 16:52 (Iztacalco–Neza): mismo evento que el renglón federal. Guardia Nacional: último comunicado del 3-dic. `gob.mx/fgr`: último de 2023.

## 5. Lectura directa de portales (coordinador, `curl`)

Ver `argos-2026-12-10-lecturas.md`. En resumen:
- **Respondieron 200**: gob.mx (SSPC, Semar, Defensa, GN), fiscaliaguerrero, portal.fgeo, fge.yucatan, fgjcdmx, sitio.fgecoahuila, ssp.zacatecas y ssp.michoacan (listado HTML; su wp-json da 403 del propio sitio).
- **Denegado por el proxy**: fgenay, fiscaliasinaloa, veracruz.gob.mx, www.fiscaliamorelos y www.fgjtam.
- **Fallo TLS**: fiscalia.durango, fgr.org.mx, spsc.campeche, www.veracruz.
- **Conexión fallida**: comunicacion.fiscaliamichoacan (35) y fgecolima.mx (301 a un host que no resuelve).
- No se rodeó ningún bloqueo.
- **Cuerpos leídos**: FGEO 3,057 (Los Santos) y 3,056 (Tlaxiaco); Defensa (Apatzingán); Semar (Iztacalco–Neza); SSP Zacatecas (Tocatic, 5-dic); SSPC 9-dic 12:27 (indicadores).
- Los títulos de SSP con «operativo», «despliegue», «hechos» o «agresión» publicados en la ventana: ninguno en SSP Zacatecas ni en SSP Michoacán.

## 6. Resolución de encargos

- **1. Cláusulas de 168**: ver §3.
- **2. Reservas de 168**: ver §3.
- **3. Cláusulas de 167**: Tuxtuac retirado; Reynosa sigue; -003 a -007 sin horas nuevas; RETP de -008 y -009 sin día nuevo (no consultadas por presupuesto: siguen).
- **4. Discrepancias**: Tocatic, decidido sin fe de erratas (§3). La Escondida, no consultada.
- **5. Sentencias candidatas**:
  - **Navolato**: publicada el 6-dic (ventana de 167); sin comunicado de la FGR → heredado.
  - **Colima, Francisco «N»** (boletín 4983, «07/12/2026» por resumen, 7 años 9 meses 10 días, abreviado, tentativa de homicidio; Colima Noticias, AF Medios, En Red Colima, Vadenuez): portal no legible → PENDIENTE.
  - **Tabasco, Zac.**: NTR (ruta 2026/12), Imagen Zacatecas, Express Zacatecas, El Circo. Hombre, 11 años 8 meses por AEI; mujer, 3 años 11 meses por 2 cargadores y 13 cartuchos (resumen); ~3-4 dic → PENDIENTE.
  - **D'Bar**: La Silla Rota 2026/12/1 «…condena de 121 años…»; sin boletín de la FGE Tabasco → heredado.
  - **Kanasín**: causa 04/2025 no hallada; sin pena.
  - **BC 14993**: no consultada.
  - **Morelos 11716 y 11712**: indexados sin fecha; portal denegado → heredados.
  - **Nuevo — Tamaulipas FGJE-508-2026**: 3 sentenciados a 18 años cada uno por extorsión agravada en Cd. Victoria (9-dic por resumen; La Verdad 2026/12/339816; Milenio sin fecha); portal denegado → PENDIENTE.
  - **Nuevo — Jalisco**: sentencia del 9-dic por robo de vehículo en Zapopan, solo por resumen y sin URL → PENDIENTE.
- **6. Vistos**:
  - Ensenada «otro cuerpo»: no hallado; solo un cuerpo, el de -168-004.
  - Mazatlán, Colosio Sí: martes 8 por ruta (Los Noticieristas 165775), 2 heridos y 3 detenidos; ventana de 168.
  - Villa Mitras: Meganoticias da la cifra del Gabinete (3,208/72) y Milenio, Telediario y Enfoque Monterrey 2026/12/08 dan la de la FGR (4 granadas, 4,422, 73); sin cambio.
  - «Dos conductores… México 15» (Línea Directa 2026-12-08 1749558) = ARG-168-ARM-012.
  - Río Tehuantepec: domingo 6 (ventana de 167).
  - Cancún, Región 96: sin resultado.
  - Mesillas, Quilá (siete avionetas, Yahoo sin fecha) y El Salado: sin fecha.
- **7. Seguimientos**:
  - Totolapan/Arcelia: sin vinculación; Proceso, fuga de líderes; Tribuna 2026/12/09, declaración de que no hubo presión de EUA.
  - Enjambre: 9 de 28 vinculados (resumen); el comunicado SSPC del 9-dic cita 138 servidores detenidos desde nov-2024 y 27 presidentes municipales en funciones.
  - Valle de Bravo: sin vinculación (resumen); el *liveblog* de Infobae del 9 dice «procesan a la alcaldesa… por extorsión agravada» y no se usa.
  - Ometepec, Jabalíes, Concordia, «El General», Nayarit y Chenalhó: sin novedad o sin consulta. Chenalhó: operativo del 1-dic, fuera de la ventana.
- **8. Boletines federales del 8 y del 9-dic**: §4.

## 7. Decisiones de clasificación

- **-001 Piggy Back 🔴**: titular de Los Noticieristas que cita a la SSPE: «Agresión a militares desató enfrentamiento». «Recorrido preventivo» solo consta por resumen. Por la regla de quién inicia es ataque contra autoridades. Heridos: 4 (Línea Directa) o 5 (Luz Noticias, Cafenegro) por titular, menos 2 agresores → al menos 2 civiles, uno de ellos un menor de 6 años (HE 2, cálculo propio). 2 detenidos por titular de Línea Directa, trazados en «Reportado por medios». No se abre ficha verde: no hay comunicado que fije a los detenidos (excepción declarada, sin efecto sobre el rojo). Corregido tras procedencia-cifras R1 (§7 bis).
- **-002 Cuajinicuilapa 🔴**: homicidio múltiple. La víctima era exdirector, no autoridad en funciones; el color no depende de eso. **Hora ~06:00 solo por resumen**: si se confirma, es de la ventana de 168 y se retira. No es -REC- porque ningún titular ni comunicado fija la hora.
- **-003 Benito Juárez 🔴**: 4 cuerpos calcinados en un vehículo baleado; el titular del Heraldo («exmando… y otros cinco hombres») une -002 y -003 (1 + 4). Localidad contradicha.
- **-004 Zapopan 🔴**: dos cuerpos con huellas de violencia, embolsados → hallazgo múltiple con signos de violencia. «Esta mañana» y ~8 h de evolución solo por resumen: posible madrugada del 9; cláusula de apertura.
- **-005 / -012 Los Santos**: la autoridad inicia (cateos) y un implicado dispara → 🟡, más 🟢 por la detención. Son dos fichas. Sin agentes lesionados, solo por resumen. El vínculo con ARG-152-004 lo afirma la FGEO como línea de investigación, no ARGOS.
- **-009**: dos ataques en una ficha, porque la única fuente con fecha los publica juntos y no hay datos que los separen.
- **-009 / -011**: deslinde mutuo. Otra fecha de publicación (9 contra 10 en la ruta), otra colonia (Pradera Dorada y San Antonio contra Jesús Osuna) y otras víctimas. La mujer herida de -011 (21 años) no es la de -009.
- **-010 / -011**: misma fuente (Los Noticieristas 165893/165894), misma ruta del 10, sectores distintos (Jabalíes, Jesús Osuna) y hechos distintos (vivienda sin lesionados / mujer herida). La lección (b) de 168 pide mismo medio y mismo sector: no se cumple; se registran como fichas separadas. Ruta del día de cierre sin hora → `FRONTERA DE VENTANA`. Por resumen ocurrieron la noche del 9, dentro de la ventana en cualquier caso.
- **-013 Santa Teresa 🟢**: 5 detenidos por titular de medio; armas sin cantidad → «Reportado por medios». Los detenidos entran en el conteo de detenidos de fichas verdes (cálculo propio, declarado), no en armamento.
- **Rojos vistos sin ficha**: Soteapan (dirigente de Antorcha Campesina; «noche del martes» por resumen → ventana de 168, sin hora por titular: no -REC-); Nezahualcóyotl (4 lesionados) y Puebla (2 muertos), sin fecha en la ruta; Acapulco, taller con 3 muertos (solo un titular dentro de un resumen); El Universal «…dañan otra con un explosivo artesanal» (sin fecha; posible -168-019).
- **Tijuana, «El Chocorrol»**: la orden de aprehensión cumplida y el cuerpo enterrado son citados por medios con rutas del 9 y del 10, pero varias fuentes dan la captura el 19-oct (resumen) → visto.

## 7 bis. Correcciones de los controles R1

- **procedencia-cifras R1** (20 de 24 búsquedas):
  - -001: se retiran «1 arma larga y 1 motocicleta» y «1 detenido». Son de otro hecho: Los Noticieristas, julio de 2026, El Diez, Marina; es el patrón Huajicori. Queda «2 detenidos» (titular de Línea Directa) y armas y vehículo sin cantidad. «Recorrido preventivo» sale del encabezado y queda como dato de resumen. Heridos civiles: al menos 2, cálculo propio (4 o 5 heridos por titular, menos 2 agresores) → HE 6.
  - -003: localidad atribuida bien: San Jerónimo (titulares de Azteca Guerrero y SurAcapulco), Llano Real (titular de Meganoticias), Paso Real (resumen del Heraldo); el titular de Bajo Palabra no la nombra.
  - -007: el día pasa a fijado por ruta (Heraldo 2026/12/9: «…deja a un joven de 20 años herido»; N+ «hoy miércoles 9»). La marca cambia de RETD a apertura con cláusula. «Al menos 2 lesionados» solo consta en la ruta de Diario de México. El post de la SSC en X no se integra: solo se conoce por resumen.
  - -008: colonia contradicha (Francisco Villa / fracc. Reforma / Jardines del Toreo).
  - -009: Noroeste coincide sin fecha en la ruta → deja de ser fuente única (★★★☆☆); colonias y sexos de las víctimas, solo por resumen.
  - -013: armas contradichas, «cinco pistolas» (El Universal, ruta sin fecha) o sin cantidad; se declara en «Reportado por medios».
  - Sentencias: Tamaulipas, «18 años» por titular de La Verdad (ruta 2026/12). Colima: nota del 7-dic, anterior a la ventana, y riesgo de caso homónimo. **Navolato: la pena se retira** (tres ediciones solo por resumen; `CANTIDAD NO DETERMINADA — NO SE INTEGRA AL TOTAL NUMÉRICO`) con fe de erratas en el cartelón.
  - Tarjetas de cartuchos y cargadores: «mínimo publicado».
  - Indicador: el `PORTAL NO DISPONIBLE` de sentencias se aclara.
  - Tocatic, Tlaxiaco (1 detenido) e indicadores: transcritos ahora en el archivo de lecturas.
- **editor-duplicidad R1**: sin duplicados reales. Correcciones:
  - fe de erratas de -168-016;
  - deslinde entre -009 y -011;
  - indicador de sentencias con los cuatro casos citados;
  - nota de ARM-003 (el menor es dato nuevo y no se cuenta);
  - rótulo de detenidos (5 por medios);
  - C2 en modo hipótesis y C3 con fuente;
  - Valoración 3 y 4 reescritas para no calcar la de 168.

## 8. Presupuesto de búsqueda

- **Control**: 2 (standard + extended, «acciones relevantes del 9 de diciembre»).
- **Coordinador**: 6 de 18. Zapopan, «El Chocorrol» y dos de la triple consulta repetida antes de R2; el resto, lectura por `curl`.
- **Ola**: 150 de 150 (6 × 25), todas extended. Los cupos de ruta fechada se gastaron al final; el Sureste señala que las consultas de ruta con varias entidades dan poca señal.
- **procedencia-cifras**: R1 ≤ 24 · R2 ≤ 6 (ver §12).

## 9. Hallazgos de método (no van al cartelón)

1. **Hallazgos de paso entre regiones**: dos de los cuatro rojos (Cuajinicuilapa y Zapopan) los trajo primero un equipo de otra región (Occidente y Golfo). Zapopan no lo trajo Occidente. Línea para 170: el coordinador coteja la sección «Ajenos» de cada informe antes de cerrar la ola.
2. **Titulares agrupadores**: el Heraldo («exmando policiaco y otros cinco hombres») une dos hechos de regiones distintas de Guerrero. Un titular de balance sirve para corroborar la cifra, pero no fija el día de ninguno de los dos.
3. **Rojo de la apertura con hora por resumen anterior a la apertura** (Cuajinicuilapa ~06:00): se queda con cláusula. No basta para -REC- ni para retirarlo.
4. **Copalillo**: cinco resúmenes con horas distintas del mismo hallazgo; ninguno cita fuente. Hace falta un titular o el comunicado de la FGE Guerrero.

## 10. Deslindes de duplicidad por ficha

Ver el campo `desl` de cada ficha en `tools/datos-argos-169.py`; en el cartelón solo queda la marca. Grep de cotejo de los equipos sobre las ediciones 05 a 09, el índice y los archivos de fuentes y equipos de 168: sin coincidencias para Piggy, Campo El Diez, Buenos Aires de Culiacán, Pradera Dorada, Jesús Osuna, Villalta, Amantla, El Terrero, Lachigalla, Tlaxiaco ni Mirador; «Lachigalla» solo en ARG-152-004 (agente municipal, 15-nov), otro hecho que la ficha -012 cita como línea de la FGEO. «Santa Teresa» = ARG-154-005, otro hecho. «Francisco Villa» = ARG-162-005, otro municipio. «Cuajinicuilapa» = ARG-138-REC-001, otro hecho.

## 11. Fuentes por ficha

- **-001**: Los Noticieristas 2026/12/9 (165888, 165891) · Línea Directa 2026-12-09 1750317 · Luz Noticias 2026-12-10 318721 · Cafenegro (slug «cinco lesionados entre ellos una niña de seis años») · Sinaloa Hoy · Extraoficial.
- **-002**: Heraldo de México 2026/12/9 2930308 · Azteca Guerrero · Quadratín Guerrero · Meganoticias 796730 · El Sol de Acapulco (OEM 33517737).
- **-003**: Heraldo de México 2026/12/9 · Bajo Palabra · SurAcapulco.
- **-004**: Informador 20261209-0108 · Milenio · N+.
- **-005 / -012**: FGEO 3,057 (leído) · Rioaxaca 2026/12/09 · El Imparcial de Oaxaca · SDP Noticias · NVI Noticias 197257 · La Nigua · Blog del Narco (NO OFICIAL, no se usa).
- **-006**: Diario del Istmo 20261209-0064 · Golpe Político 2026/12/09.
- **-007**: Infobae 2026/12/10 · Excélsior · TV Azteca · Diario de México.
- **-008**: Línea Directa 2026-12-09 1750231 · Quadratín Sinaloa · El Universal.
- **-009**: Línea Directa 2026-12-09 1750266 · Noroeste (sin fecha en la ruta).
- **-010**: Los Noticieristas 2026/12/10 165894.
- **-011**: Los Noticieristas 2026/12/10 165893.
- **-013**: Luz Noticias 2026-12-09 318705 · Los Noticieristas 2026/12/9 165883 · Noroeste JP27933497 · Meganoticias 796777.
- **Armamento**: BF8 (SSPC 9-dic 10:28) · Defensa 9-dic 10:22 · Semar 9-dic 16:52 · FGEO 3,056 y 3,057.

## 12. Controles editoriales

- **editor-duplicidad R1**: CORREGIR ANTES DE PUBLICAR. Hallazgos: fe de erratas de 168-016, deslinde -009/-011, indicador de 4 casos citados, nota del menor en ARM-003, rótulo de detenidos, C2 y C3, Valoración 3 y 4. Todos corregidos.
- **procedencia-cifras R1** (20 de 24 búsquedas): CORREGIR ANTES DE PUBLICAR. Correcciones en §7 bis.
- **editor-duplicidad R2**: CORREGIR ANTES DE PUBLICAR. H1: las Conclusiones repetían una por una las cinco solicitudes de la portada; se reescribieron como patrones entre fichas sin los ARG-ID de la portada (salvo -012, que sostiene las armas de C4). H2: nota de Tamps y Jal en la casilla SRIV. H3: Navolato rotulado como 167 y 168. H4: este archivo, §3, §7 y §11. H5: Valoración 2 sustituida por un juicio de riesgo. Todo corregido.
- **procedencia-cifras R2** (0 de 6 búsquedas; todo verificado en lecturas y datos), en serie tras editor-duplicidad R2: CORREGIR ANTES DE PUBLICAR. Correcciones aplicadas:
  - C1: vigilancia nombrando las cuatro colonias, porque «norte del puerto» solo vale para -011.
  - C2: el menor de Arcelia queda «referido junto a» los detenidos, no «entre» ellos, y sale «células armadas».
  - C4: cita -012 por las armas; «un implicado abrió fuego»; se retira «cateos pendientes», que no tenía respaldo.
  - C5: «Marina, SSPC y FGR»; «red» pasa a «vínculo entre los domicilios no publicado».
  - Valoración 2: «de los cuatro rojos».
- Validación: escritorio con `validar.js`, «validación OK» (7 páginas, 13 fichas, 3 recuadros); móvil con la validación propia de `gen-movil.py` (13 tarjetas / 13), «validación OK». `validar.js` no aplica al móvil, que da los mismos fallos estructurales con el de 168. Hora de consulta: 07:20, la de la última búsqueda.
