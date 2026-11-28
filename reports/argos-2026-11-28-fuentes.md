# ARGOS 160 — Archivo de fuentes (corte 2026-11-28)

## 1. Identidad y ventana

- **ARGOS 160** · archivo `argos-2026-11-28.html` · generador `tools/datos-argos-160.py` (plantilla: `argos-2026-11-27.html`).
- **Ventana**: vie 27-nov-2026 08:03 CDMX (cierre de 159) → sáb 28-nov-2026 16:57 CDMX.
  - **Por qué cierra a las 16:57**: el Bloque 0 se hizo primero en otro clon (`claude/argos-160-criminal-intelligence-qk2a17`, 15:42), pero la sesión que produce esta edición no lo había hecho. El Comisario dio el «Procede» en esta sesión y aquí se rehízo el Bloque 0 a las 16:57.
  - **Cómo se rehízo**: fusión *fast-forward* de esa rama, HEAD `6b6544a`, 359 archivos en `reports/`, `curl gob.mx/fgr` → `000`.
  - **Hora de cierre**: se fijó a las 16:57, la del arranque real de esta sesión, dentro de las dos horas del Bloque 0 del otro clon.
- **Duración**: 32 h 54 min (1 974 min), cálculo propio con `date`:
  - vie 27: 08:03 → 24:00 (15 h 57).
  - sáb 28: 00:00 → 16:57 (16 h 57).
  - Sin superlativos.
- **Radar**: `WINDOW_DAYS = 2`. La plantilla de 159 ya lo traía, así que no hubo reemplazo; el generador comprueba que aparece una sola vez.
- **Ciclo**: **C** (Occidente + Sureste encabezan el triaje judicial), aplicado después de la prioridad sobre el ciclo:
  - Sentencias: BC, BCS, Son, NL, CDMX, Pue, Camp, Yuc.
  - Armamento: BC, BCS, Son, Sin, Dgo, Jal, Col, Nay, Ags, Gto, Pue, Gro.
  - Alto impacto: 16 entidades.
- **Red**: `curl https://www.gob.mx/fgr` → `000` (28-nov 16:57). Egreso bloqueado: solo WebSearch. Techo de confianza ★★★★☆.
- **Rama**: `claude/clever-bohr-u9rie3`, encima de `claude/argos-160-criminal-intelligence-qk2a17` (= 159 en `claude/argos-159-criminal-intelligence-44b282`).

## 2. Resultado del corte

- **Hechos propios**: 16 en 7 entidades.
  - 🔴 4: `-001` a `-004`.
  - 🟡 7: `-005` a `-011`.
  - 🟢 5: `-012` a `-016`.
- **Recuperaciones**: 0.
- **Totales** (cálculo propio): 8 muertos por agresión · 5 heridos · 3 cuerpos.
- **Armamento**: n/d (ninguna cifra por titular o autoridad).
- **Sentencias**: 0 integrables.
- **Densidad**: 0,49 hechos/hora · 0,12 rojos/hora.
- **Reparto por día asignado**: vie 27, 14 · sáb 28, 2.
- **Marcas**: 14 `PUBLICADO EL DÍA DE APERTURA SIN HORA`, 2 `FRONTERA DE VENTANA — HORA NO FIJADA`, 14 cláusulas de retiro.
- **Dos rojos con hora anterior a las 08:03, solo por resumen**:
  - `-002` El Tiro: 07:20-07:30, según vecinos citados por Línea Directa.
  - `-004` Tapanatepec: hallazgo ~07:30.
  - Por la regla de la orden, al no fijar la hora un titular, quedan como **fichas propias con cláusula de retiro** y no como `-REC-`. Si un titular la fija antes de las 08:03, pasan a la ventana de 159 como `ARG-161-REC-` y se retiran del total de 160.

## 3. Fe de erratas a ediciones anteriores (códigos solo aquí y en el índice)

- `ARG-160-FE-001` — **ARG-159-002 Zinapécuaro**: heridos 2 → **3**.
  - **Respaldo de 3**: seis titulares con ruta del 27 (Grupo Marmor, RED Michoacán, Diario de Yucatán, MVS, Proyecto Puente, El Diario de Chihuahua).
  - **Única fuente de 2**: Meganoticias, sin fecha en la ruta.
  - **Efecto sobre 159**: 5 hechos · 2 🔴 · 2 🟡 · 1 🟢 · 7 muertos · 3 heridos · 0 cuerpos · 3 entidades.
- `ARG-160-FE-002` — **ARG-154-008 Río Bravo**: la publicación del 18-nov queda fijada por ruta (Elefante Blanco y CN Tamaulipas 2026/11/18). El hallazgo del martes 17 sigue solo por resumen. Se retira la marca «día solo por resumen» sobre la publicación.
- **Retirado de candidatos de sentencias**: Chihuahua, 16 años y 8 meses.
  - Es la tercera edición sin boletín identificable.
  - Se publicó el 25-nov (La Opción, Al Instante y El Bordo 20261125).

## 4. Boletín federal (triple consulta)

- **26-nov**: republicadores (RED113 2026/11; Tallapolítica); la portada de `gob.mx/sspc` lista Tamazula.
- **27-nov**: `SIN RESULTADO INDEXADO EN VENTANA` en las tres formas:
  - por día (`site:gob.mx/sspc`);
  - por agregado («26 y 27»);
  - por título sin `site:`.
- **28-nov**: SRIV.
- **Señuelo de año**: «acciones relevantes del jueves 27 de noviembre de 2025» (gob.mx/sspc).
- **Repetición antes de R2**: ver §8.

## 5. Resolución de encargos

1. **Ciclo C**: declarado (§1).
2. **Cláusulas de retiro de 159**:
   - `-001`: hora ~19:15 solo por resumen; cruce mayoritario Agustín Melgar y Revolución, sin titular. **Sigue**.
   - `-002`: noche del 26 por resumen (SSP Michoacán citada); rutas del 27. **Sigue**. Heridos corregidos a 3 (FE-001).
   - `-003`: captura sin titular (publicación del 26 por rutas de Informador, PorEsto, Grupo Marmor y Código QRO). **Sigue**.
   - `-004`: sin hora. **Sigue**.
   - `-005`: Meganoticias ~18:30 solo por resumen. **Sigue**.
3. **Reservas de 159**:
   - `-002`: ninguna declaración documentada de la FGE de Michoacán (solo SSP por resumen).
   - `-003`: cifras de armamento siguen solo por resumen.
   - `-REC-002` Navolato: sin búsqueda (presupuesto del Noroeste agotado).
4. **Cláusulas heredadas**:
   - 158 `-005` Ixtapaluca: sin hora (Cúspide y Seuno 2026/11/23).
   - 158 `-006`: 4 heridos por titular (Hora Cero); «solo dos» de la FGJNL por resumen. Sin arbitrar.
   - 158 `-018` Atzitzintla: rutas del 26 (Heraldo, El Financiero, Expansión); sin vinculación.
   - 157 `-002` Tepexco: bloqueo Cuautla–Izúcar el lunes 23, solo por resumen.
   - 156 `-003` Nopaltepec: «deja dos muertos» por titular sin fecha (La Prensa OEM).
   - 156 `-004` Pueblo Nuevo: día por ruta del 20 (Proceso; Diario de Yucatán).
   - 155 `-009` Tepeaca: 22 cargadores solo por resumen.
   - 153 `-002` Acaponeta: La Razón 2026/11/16.
   - 152 `-001` Galeana y 152 `-004` Lachigalla: sin avance.
   - **No revisadas** (presupuesto): 158 `-001` Santa Ana, `-008` Ahome, `-012` Progreso (sin hora; SSP Yucatán noticia 1031), `-015`; 157 `-001`, `-003/-009`, `-008`, `-010`; 156 `-012`; 155 `-006`; 154 `-005`; 153 `-003` (sin novedad); 152 `-002`, `-003`, `-005`.
5. **Vistos con posible ascenso**:
   - Chulavista: 21:20 del 26 solo por resumen. Visto.
   - Poza Rica: cinco emisores, deja de ser fuente única; noche del 26 por resumen. Visto, ventana de 159.
   - Atotonilco de Tula: La Silla Rota 2026/11/26, noche del 25. Visto.
   - Ciudad Aldama: ruta del 25 (El Diario de Chihuahua; El Pueblo). Fuera de ventana.
   - Anzaldúas: sin día por ruta. Visto.
   - Viesca: balance del 26 (El Periódico de Saltillo). Sin `-REC-`.
   - Informaoriente / Ucareo: primer parte de ARG-159-002, posible duplicidad.
6. **Sentencias candidatas**:
   - FGR 846/26: 26-nov, fuera de ventana.
   - Jiquipilco: publicado el 26 y el 27; sin boletín de la FGJEM.
   - Tamaulipas FGJE-476-2026: tres republicadores sin fecha en la ruta.
   - Campeche, 39 años: fuera de ventana.
   - Chihuahua: retirado.
   - **Nuevos**: Tlajomulco (FGE Jalisco 2196, título con ruta del 27), FGR DPE/5420/2026 Cancún, Noticaribe Playa del Carmen y Tulum, Zapopan repartidor, FGR Cajeme.
7. **Seguimientos**:
   - Peribán: fuera de ventana.
   - Cerro del Cuatro: 4 por titular (Informador 20261126).
   - Atzitzintla, Juchitán y Texhuacán: sin novedad.
   - Zapopan: comunicado 2201 del 27 (ficha ARG-160-016).
   - **No revisados**: El Platanito/Guasave, Cajeme (sí sentencia FGR), Tecate, Stanza Torralba, Carrillo (sin novedad), Lachigalla (sin avance).

## 6. Fuentes por ficha (lista íntegra)

| ARG-ID | Fuentes |
|---|---|
| `-001` | Latinus 2026/11/27 (latinus.us/mexico/2026/11/27/asesinan-a-balazos-a-regidor-del-ayuntamiento-de-culiacan-al-llegar-a-su-domicilio-183686.html) · El Imparcial 2026/11/27 y 2026/11/28 · Infobae 2026/11/28 · El Heraldo de México 2026/11/28 · El Diario 2026/nov/28 · Ejecentral, La Unión y Central Municipal (resumen de horas) |
| `-002` | Ríodoce 2026/11/27 · Línea Directa 2026-11-27 (__1745843 y __1746082, Semefo) · Proyecto Puente 2026/11/27 · Infobae 2026/11/27 · Latinus 2026/11/27 · El Diario del Noroeste 2026/nov/27 · Diario.mx 2026/nov/27 · Noroeste BF27661891 · SDP Noticias · Sinaloahoy · López-Dóriga · Meganoticias 792825 · Por los Pasillos · El Congresista (mezcla Navolato) |
| `-003` | RED Michoacán 2026/11/27 · La Voz de Michoacán (dos notas) · Respuesta / PCM / IMN (misma nota) · Contramuro · CB Televisión · Quadratín · Periódico La Redacción (~09:45) |
| `-004` | La Prensa de Coahuila 2026/11/28 · Síntesis 2026/11/28 · Excélsior · UnoTV · El Universal Oaxaca · El Imparcial de Oaxaca · Quadratín y Quadratín Oaxaca · NVI Noticias · El Piñero · Diario Portal · Estrella Digital · El Congresista (dos notas) |
| `-005` | Línea Directa 2026-11-27 (__1746099) · Noroeste OE27679997 · Sinaloahoy · Quadratín |
| `-006` | Línea Directa 2026-11-27 (__1746163) · Los Noticieristas 2026/11 (1174564) · Azteca Sinaloa |
| `-007` | Línea Directa 2026-11-28 (__1746198) |
| `-008` | Luz Noticias 2026-11-27 (317083) · La Silla Rota 2026/11/28 · UnoTV · Quadratín |
| `-009` | Infobae 2026/11/27 · Excélsior · Los Noticieristas 2026/11 (1174098) · Quadratín Sinaloa · UnoTV (resumen) |
| `-010` | AM 2026/11/28 (1871575) |
| `-011` | Proyecto Puente 2026/11/28 |
| `-012` | Excélsior · Infobae 2026/11/27 · Los Noticieristas |
| `-013` | El Imparcial 2026/11/28 (son/hermosillo) |
| `-014` | FGEO boletín 3020 (título por buscador) · ABC Noticias 2026/11/27 · El Heraldo de México 2026/11/28 · La Razón 2026/11/28 |
| `-015` | veracruz.gob.mx 2026/11/27 (título) · Municipio Sur, Nius de Veracruz, Horacero 2026/11/27 · El Demócrata |
| `-016` | fiscalia.jalisco.gob.mx comunicado-2201-20261127 (título) |

## 7. Procedencia: decisiones de clasificación

- **`-002` El Tiro, 🔴**: el titular dice «atacan a policías» y la SSP, citada por medios, dice que el GOE fue agredido. Por eso el grupo es quien inicia. Patrullaje no acreditado por titular. Los abatidos no mueven el color ni entran en muertos por agresión.
- **`-009` Montebello, 🟡**: agresión a fuerzas de seguridad sin bajas, con agresor individual (exagente de tránsito) sin vínculo con un grupo criminal acreditado. La detención va en ficha propia (`-012`).
- **`-004` Tapanatepec**: las víctimas se cuentan como cuerpos porque la causa de muerte no la informa la autoridad (las heridas de bala salen solo por resumen). Es 🔴 por hallazgo de cuerpos múltiples con un exservidor público.
- **`-008`**: el excandidato no ocupa un cargo público vigente, así que queda en 🟡.
- **`-007`**: un titular agrega dos ataques. No se dividen sin fuente; el bar de la Marina queda como posible parte.
- **`-014`, `-015`, `-016`**: comunicado oficial conocido solo por su título → Institucional 0 (criterio uniforme desde 157).
- **Tlajomulco (sentencia)**: título institucional con ruta del 27; cuerpo no leído. `PENDIENTE` por la serie (ningún comunicado leído desde el bloqueo).
- **Descartados**:
  - Huimanguillo: el mismo patrón se publicó hace unos 294 días (El Heraldo de Tabasco).
  - Chaparaco: no era rojo sin ruta, la fijó la ruta de RED Michoacán del 27 (coordinador).
  - Querétaro, «nueve cateos»: son de junio y julio.

## 8. Controles editoriales

(se completa tras R1 y R2)

## 9. Presupuesto de búsqueda

- **Control**: 2.
- **Coordinador**: 18:
  - boletín federal, 3;
  - recall por día, 2;
  - El Tiro, 1;
  - título del 27, 1;
  - dominios federales, 4;
  - FGR 846/26, 1;
  - Chaparaco, 1;
  - Huimanguillo, 1;
  - El Tiro, hora, 1;
  - Tapanatepec, 1;
  - el resto de 18, en la repetición antes de R2.
- **Ola**: 150 (6 × 25; ninguno sobre el tope).
- **procedencia-cifras**: R1 24 · R2 6.

## 10. Hallazgos de método (no van al cartelón)

1. **Doble Bloque 0**: el «Procede» llegó a otra sesión distinta de la que hizo el primer Bloque 0. Se rehízo la base por *fast-forward* de la rama de aquella y se fijó la ventana a la hora del arranque real aquí.
2. **Hora anterior a la apertura en rojos del día de apertura** (El Tiro y Tapanatepec): ambas solo por resumen. La regla de la orden de 160 resolvió sin ambigüedad: ficha propia con cláusula.
3. **Tabasco**: una consulta del Golfo usó `OR` entre dominios (regla 5b); armamento de Tabasco `NO REVISADA`.
4. **Sureste**: sin consulta propia de alto impacto en ninguna de sus cinco entidades; Chis y Yuc siguen como prioridad.
5. **Noreste**: no hizo `site:` de sentencias en Coah, SLP ni Zac.
