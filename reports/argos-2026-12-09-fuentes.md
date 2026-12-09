# ARGOS 168 — Archivo de fuentes (corte 2026-12-09)

## 1. Identidad y ventana

- **Edición**: ARGOS 168 · archivo `argos-2026-12-09.html` · generador `tools/datos-argos-168.py` (plantilla: `argos-2026-12-07.html`, `WINDOW_DAYS = 3`).
- **Ventana**: lun 7-dic 03:10 → mié 9-dic 06:29 CDMX (51 h 19 min): lun 7 20 h 50 · mar 8 24 h · mié 9 6 h 29. El arranque fue a las 06:29 y el «Procede» llegó a las 06:36, dentro del plazo de dos horas.
- **Antecedente**: la orden original era para el martes 8. Esa edición no se hizo y la orden se rehízo para el 9. No existe ARGOS fechado el 8-dic.
- **Ciclo de rotación**: **B** (Noreste + Golfo encabezan el triaje judicial). Antes se aplicó la prioridad sobre el ciclo con las sentencias NO REVISADA heredadas de 167 (Son, Chih, SLP, NL, Edomex, Chis):
  - pasan a SRIV: Chih, SLP, Edomex y Chis;
  - siguen NO REVISADA: Son (sin páginas indexadas) y NL (sin sala de prensa indexada).
  - **Qué aportó**: Chiapas y Chihuahua quedan revisadas por dominio. Ninguna de ellas publicó sentencia. La única fiscalía con sentencias, Guerrero, salió de la lectura directa del coordinador.
- **Consulta**: última búsqueda 06:54 CDMX, 9-dic.

## 2. Resultado del corte

- **Hechos**: 21 (🔴 5 · 🟡 15 · 🟢 1); 8 entidades.
- **Densidad**: 0,41 hechos/h y 0,10 rojos/h (cálculo propio).
- **Víctimas**: muertos por agresión 21, heridos 0, cuerpos hallados 5.
- **Armamento integrado**: 13 renglones; 54 armas (14 cortas, 33 largas, 7 sin categoría), 7,073 cartuchos, 153 cargadores y 16 detenidos. 35 de esas armas son EAP (agregado del 4-6).
- **Sentencias**: 7, con 16 personas, todas de la FGE Guerrero con el cuerpo del boletín leído. Pena acumulada: 514 años, cálculo propio, entre personas distintas y sin penas concurrentes.
- **Marcas**: 8 de apertura; cláusulas de retiro en 9 fichas (-001 parcial, -002, -007, -008, -009, -011, -017, -020, -021); ninguna recuperación.

## 3. Fe de erratas a ARGOS 167 (solo sobre lo publicado)

- No hay corrección de cifra, fecha ni URL.
- **ARG-167-001 (Tuxtuac)**:
  - «la tarde de este sábado» sigue apareciendo solo en paráfrasis del resumidor; ningún titular lo dice.
  - Proceso 2026/12/6 fija únicamente la publicación.
  - La cláusula de retiro sigue abierta: no hay titular ni comunicado que la dispare.
  - **Decisión**: no se retira por resumen. Pasa a 169 con una prioridad: si 169 tampoco lo fija, aplicar el umbral de dos ediciones y retirar por fe de erratas con `DÍA SOLO POR RESUMEN EN TRES EDICIONES`.
- **ARG-167-002 (Reynosa)**: Debate 20261207-0106 fija la publicación del lunes 7. El «domingo 6 por la tarde» sigue solo por resumen. La cláusula sigue abierta.
- **ARG-167-003 a -007**: las rutas del 6 se confirman y las horas siguen solo por resumen. En -004 hay dos edades (45 / 30-35). Sin cambio.
- **ARG-167-008 y -009 (RETP)**: el día de la acción sigue sin publicarse. Sin cambio.

### Discrepancias en ediciones anteriores a 167 (NO van al cartelón: la orden limita la fe de erratas a lo publicado por 167)

- **ARG-165-ARM-001 (Tlaltenango, Tocatic)**:
  - 165 integró la cifra de la SSP Zacatecas: 1 corta, 5 largas, 51 cargadores, 15 granadas, cartuchos n/d («más de mil»).
  - El agregado federal del 4-6 da 4 largas, 1 corta, 1 aditamento lanzagranadas, 15 granadas, 51 cargadores y **1,104 cartuchos**.
  - **Pendiente**: decidir en 169 si se fija la cifra de cartuchos con la federal (fe de erratas a 165).
- **ARG-166-ARM-001 (Concordia, La Escondida)**: el agregado da «más de 2,361 cartuchos» y 121 cargadores. Cotejar con lo integrado en 166.

## 4. Boletín federal (triple consulta)

**Listado `gob.mx/sspc/archivo/prensa`, leído a las 06:40:**

| Publicado | Agregado | Clasificación |
|---|---|---|
| 7-dic 09:20 | acciones del 4, 5 y 6-dic | EAP |
| 8-dic 09:24 | acciones del 7-dic | del corte |

- **Agregado del 8-dic**: no publicado al cierre. Se consultó:
  1. por día: control ×2;
  2. por título sin dominio: devolvió solo el del 7 y sus republicadores;
  3. por agregado (rango 7-8): mismo resultado.
- **Repetición antes de R2 (07:05)**: listado `gob.mx/sspc/archivo/prensa` releído con `curl` (último: agregado del 7, publicado 8-dic); 2 búsquedas reservadas, por título sin dominio y por rango «7 y 8»: solo el del 7 y sus republicadores (Ultranoticias, 88.9, Tallapolítica, RED113, Argonmexico 2026/12/08). Resultados de «6 al 8» y «lunes 08» son de 2024 y 2025. **Agregado del 8-dic: no publicado al cierre** → encargo a 169.
- **Duplicados no sumados**: La Escondida (= ARG-166-ARM-001), Tocatic (= ARG-165-ARM-001) y Acayucan, Marte (= ARG-164-ARM-002).
- **Arroyo Hondo**: el comunicado de Semar del 7-dic 18:08 y el renglón del agregado del 4-6 son el mismo hecho y se cuentan una vez (ARM-006).

## 5. Lectura directa de portales (coordinador, `curl`)

Ver `reports/argos-2026-12-09-lecturas.md`.

- **Red**:
  - 403 del proxy: fgenay, fiscaliasinaloa y veracruz.gob.mx (nuevo; en 167 fallaba por TLS).
  - Fallo TLS: fiscalia.durango, fgr.org.mx y spsc.campeche.
  - Errores de conexión: código 35 en fiscaliamichoacan; código 56 en fiscaliamorelos y fgjtam.
  - Sin respuesta (000): fgecolima.mx.
- **Defensa, 8-dic 21:49**: se releyó el cuerpo a las 06:50. Anuncia **seis** detenidos y **nombra cinco**: Franco N «Frank», Carlos N «La Beky»/«R1», Cindy N, Ángel N «El Negro» y Edder N «El Pavo». La ficha lo declara así.

## 6. Resolución de encargos

1. **Cláusulas de 167**: ver §3.
2. **Reservas de 167**:
   - **-001**: 3 víctimas por titular (UnoTV, NTR, El Circo), no 5. Vehículos: 2 por titular y 3 por Express Zacatecas; por resumen, la Mesa habló de tres asegurados. El comunicado de la Mesa no se leyó (ssp.zacatecas sin entrada operativa).
   - **-003**: quién inició, sin determinar.
   - **-004**: hora contradicha.
   - **-006**: sigue como fuente única.
   - **ARM-001/-002**: sin tipo ni calibre.
3. **Cláusulas de 166**:
   - **La Escondida**: rutas del 5 (Heraldo, Línea Directa); hora no publicada.
   - **-006 Uruapan**: ~17:00 del 5 por resumen; se mantiene.
   - **-017 Ometepec**: sin vinculación indexada.
4. **Sentencias candidatas**:
   - **Navolato** (FGR): primera ruta Línea Directa 2026-12-06, anterior a la ventana. El comunicado no se leyó por el fallo TLS. Queda como no integrada.
   - **Gómez Palacio**: nada en la ventana (FGED, último 20-ago).
   - **Tabasco, Zac.**: Imagen Zacatecas sin fecha; queda pendiente.
   - **D'Bar**: fallo del 28-nov, sin boletín de la FGET.
   - **Kanasín**: sin pena.
   - **Morelos 11716/11712**: portal sin respuesta; cuerpo no leído.
   - **Nuevo, Colima**: Francisco «N», «07 DIC» solo por resumen; portal sin respuesta.
5. **Vistos**:
   - **Huauchinango**: Reporteros en Movimiento 2026/12/08 (publicación); día 6 por resumen → 167, visto.
   - **Tehuacán**: 6-dic.
   - **Río Tehuantepec**: domingo 6 por resumen. La mujer fue identificada; estaba desaparecida desde el 24-nov.
   - **Cancún, Región 96**: sin fijar.
   - **Mesillas**: sin fijar.
   - **Quilá y El Salado**: sin comunicado.
6. **Seguimientos**:
   - **Concordia**: sin vinculación indexada.
   - **«El General» y Valle de Bravo**: sin desarrollo.
   - **Enjambre**: sin vinculación.
   - **Nayarit**: 3 detenidos (sin cambio).
   - **Tuxpan (164)**: el cuerpo del trébol de Boca del Monte es otro hallazgo, de la noche del 3 (Noticias Veracruz 2026/12/04), de la ventana de 164/165.
   - **Chenalhó**: denuncia del Frayba (Alerta Chiapas 2026/12/07).
7. **Boletines federales**: ver §4.

## 7. Decisiones de clasificación

- **-001 Copalillo** 🔴: homicidio múltiple, 8 muertos (mu, no cu: los titulares dicen «asesinados»).
  - Día por titular: Azteca Guerrero, «suman ocho víctimas este lunes».
  - Hora del primer hallazgo: «madrugada» o «minutos después de la una» o «4 horas», todas por resumen. Se integra con `PUBLICADO EL DÍA DE APERTURA SIN HORA` y una cláusula parcial (4 muertos pasan a 167 si el hallazgo resulta anterior a 03:10). No es -REC-: no hay hora por titular ni comunicado.
  - Los dos puntos van en una sola ficha (titulares «suman ocho»).
- **-002 Escuinapa** 🔴: la víctima es trabajador de la Secretaría de Salud, es decir, servidor público (agravante de la lista roja). La ruta del 7 confirma el lunes; el «lunes cívico» es por resumen.
- **-003 Axapusco** 🔴: desaparición múltiple seguida de hallazgo de cuerpos. Las dos alternativas de día (noche del 7, madrugada del 8) caen en la ventana, así que lleva DSR sin retiro.
- **-004 Ensenada** 🔴: cuerpo enterrado hallado en una jornada de búsqueda (inhumación clandestina). Fecha por la ruta de El Imparcial 2026/12/08. El Vigía 2026/12/9 («otro cuerpo») no se integra.
- **-005 Totolapan** 🟡: el comunicado dice que la agresión ocurrió «durante esta última acción» (la detención). La autoridad inició, así que es 🟡; los medios hablan de «emboscada». El agresor abatido y el lesionado quedan fuera de mu/he.
- **-018** 🟢: detención aparte (delito y detención son dos eventos).
- **-009 Cuautla** y **-010 Ecatepec**: titulares N+ con «Hoy 7/8 de diciembre». Son notas de un solo hecho, no *liveblogs* (no agregan sucesos), y se aceptan como fecha por titular. El N+ «hoy-8-diciembre» de Totolapan, con forma de cobertura, no se usó.
- **Las Chopas (ARM-007)**: los 2 detenidos tenían orden por homicidio calificado; el homicidio no se identificó y no se ficha.
- **-019 Jabalíes** 🔴: ataque con explosivo contra vivienda (lista roja: ataques con explosivos), sin peritaje. Se integra 1 artefacto detonado; el segundo objeto es «aparentemente sin estallar» (Línea Directa) y no se cuenta como artefacto. Ninguno entra a la tabla de armamento: sin cifra de autoridad, nota cualitativa.
- **-020 Escuinapa chofer** 🟡: homicidio único de civil; distinto de -002 (otra calle, otra víctima). Edad 39 (Luz) vs 36 (El Universal), declarada.
- **-021 Mazatlán Independencia** 🟡: homicidio único; dos rutas fechadas (Los Noticieristas 2026/12/7, Línea Directa 2026-12-07). El nombre de pila que publica Línea Directa no se usa. La «edad 19» atribuida a Azteca Sinaloa no se verificó en R2: retirada.
- **-015 / -016**: Los Noticieristas «Atado de manos y asesinado localizan a hombre en Los Ángeles, Culiacán» (2026/12/8) no se atribuye a ninguna de las dos; se deja en -015 como `POSIBLE DUPLICIDAD` y el atributo «atado de manos» no se integra. -016 se sostiene en Ríodoce 2026/12/08 y Línea Directa 2026-12-08 (titular: «Asesinan a balazos a un hombre en el fraccionamiento Las Glorias…»; el mensaje lo sostienen Ríodoce y Luz Noticias 2026-12-08).
- **Verdes de agregados federales**: sin ficha, solo renglón de armamento (precedente 165). Por eso «Detenidos» en el panorama = 6 (ficha) y en armamento = 16.

## 8. Controles editoriales

**R1 (paralelo)** — editor-duplicidad y procedencia-cifras: CORREGIR. Corregido: atribución de «atado de manos»; casquillos de Copalillo (227 por titular de IRZA; 196/198 y ~30 por resumen); Cuautla («conductor de transporte público», carretera, día contradicho con fecha de página); Ecatepec deja de ser fuente única (El Gráfico 2026/12/08); Perisur sin cartulina; colonia de -012 por resumen; El Castillo taquería/birriería; «emboscada» solo por Azteca Guerrero; armas duplicadas en -005; renglón MED de -018 retirado (pasa a cualitativo); portada sin Navolato/ARG-167-001; reparación «3 ordenadas sin monto». El coordinador abrió -019, -020 y -021 con búsquedas propias.

**R2 (en serie)**
1. *editor-duplicidad*: CORREGIR. Corregido: -015/-016 (ver §7); -019 a la nota cualitativa de armamento; cobertura (Col y Tamps: portal no disponible, revisadas por buscador; Morelos PORTAL NO DISPONIBLE, suma 32); Valoración sin «siete»; Conclusiones 3-5 como patrón. Sin duplicidad contra 167 ni anteriores para -019, -020, -021. Punto 7 (aclarar «siguen abiertas las cláusulas»): no se cambia; la fe de erratas ya dice «sin correcciones».
2. *procedencia-cifras*: CORREGIR. Corregido: -019 «2 artefactos» → 1 detonado + 1 objeto «aparentemente sin estallar»; «el Ejército retiró» → «se notificó al Ejército»; -020 edad contradicha 39/36; -021 segunda fuente fechada (Línea Directa 2026-12-07), fuera «fuente única», confianza ★★★☆☆; -010 titular de El Gráfico literal; Conclusión 4 en modo hipótesis. Aritmética: todo cuadra (21 · 21 muertos · 5 cuerpos · 14/33/7 armas · 7,073 · 153 · 16 · 16 sentenciados · 514 años · $2,000).

## 9. Presupuesto de búsqueda

| Partida | Usadas |
|---|---|
| Control | 2 |
| Coordinador | 4 (Escuinapa, Copalillo/Fiscalía, Ensenada, Tuxtuac) + 4 (fichas -019 a -021 y cotejo R1) + 2 reservadas (agregado del 8) + las de antes de la ola (ver lecturas) |
| Ola | 150 (6 × 25) |
| procedencia-cifras | R1 24 · R2 7 (una sobre el tope: repetición de Ecatepec) |

## 10. Hallazgos de método (no van al cartelón)

- El buscador indexa mal la prensa del Noreste del 8 y el 9-dic: el equipo no halló ningún hecho con día fijado. Es SRIV, no ausencia.
- El resumidor colocó dos hechos de noviembre en el 7-dic (regidor del PVEM en Culiacán, 27-nov; Suaqui Grande, nov). La ruta los neutralizó.
- La ventana de 51 h produce horas de frontera solo en la apertura (lunes 7). Ningún hecho del miércoles 9 antes de las 06:29.

## 11. Deslindes de duplicidad por ficha

En el campo `desl` de cada ficha del generador. Cotejo grep de los seis equipos:

| Patrón | Coincidencia en el índice | Mismo hecho |
|---|---|---|
| Copalillo | ARG-141-007 | No |
| Xalostoc | ARG-144-007 y -019 | No |
| Ruta 6 | ARG-93-001 (Ruta 69) | No |
| El Castillo | ARG-127-004 y -128-004 (penal) | No |
| Totolapan | ago–oct | No |
| Infonavit Presidentes, Perisur, Las Glorias, Imala, Oztutla, Acozac, Jurisdicción Sanitaria, El Gallo | sin coincidencia | — |
| Jabalíes | ataques del 2-sep y de noviembre (no fichados) | No |
| Independencia (Mazatlán) | ARG-166-009 y ARG-164-SEN-001: otras entidades | No |
| Escuinapa | sin ficha en 166-167; Línea Directa 2026-12-06 (ventana de 167) | No |

## 12. Otras notas

- **Zinapécuaro (-006)**: el «niño muerto» que aparece en resúmenes es el hecho del 26-nov cerca de Ucareo; otro hecho, no se integra.
- **Línea Directa 2026-12-08 «Detienen a dos conductores… México 15»**: probablemente el mismo hecho que ARM-012 (agregado del 7); no se suma.
- **Discrepancias anteriores a 167** (Tocatic, La Escondida): ver §3; no van al cartelón.
