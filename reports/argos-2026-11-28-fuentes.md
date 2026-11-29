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

- **Hechos propios**: 18 en 7 entidades.
  - 🔴 4: `-001` a `-004`.
  - 🟡 9: `-005` a `-011`, `-017` y `-018` (los dos últimos los añadió la ronda 1 de procedencia).
  - 🟢 5: `-012` a `-016`.
- **Recuperaciones**: 0.
- **Totales** (cálculo propio): 9 muertos por agresión · 7 heridos · 3 cuerpos.
- **Armamento**: n/d (ninguna cifra por titular o autoridad).
- **Sentencias**: 0 integrables.
- **Densidad**: 0,55 hechos/hora · 0,12 rojos/hora.
- **Reparto por día asignado**: vie 27, 14 · sáb 28, 4.
- **Marcas**: 14 `PUBLICADO EL DÍA DE APERTURA SIN HORA`, 3 `FRONTERA DE VENTANA — HORA NO FIJADA`, 14 cláusulas de retiro.
- **Ningún rojo con hora fijada por titular.**
  - **`-004` Tapanatepec**: la hora ~07:30 (Síntesis, por resumen) que trajo la ronda 1 no se reprodujo en la ronda 2. Queda «hora no fijada», con cláusula de retiro. Si un titular fija la hora antes de las 08:03, pasa a la ventana de 159 como `ARG-161-REC-`.
- **El Tiro `-002`**: la hora «07:20-07:30 según vecinos» que trajo el equipo no se reprodujo en la ronda 1 (todas las notas dicen «por la mañana»; las horas 9:24 de Ríodoce y 11:37 de Reforma son de publicación). Se retiró y queda «mañana, solo por resumen», con cláusula de retiro.

## 3. Fe de erratas a ediciones anteriores (códigos solo aquí y en el índice)

- `ARG-160-FE-001` — **ARG-159-002 Zinapécuaro**: heridos 2 → **3**.
  - **Respaldo de 3**: titulares con ruta del 27 reproducidos en la ronda 1 (Media News, Herqles, Potosinoticias). Los seis que citó el equipo de Occidente no se reprodujeron.
  - **Reserva de fecha**: Contramuro sitúa el ataque el miércoles 25, solo por resumen.
  - **Deslinde de 159 que se mantiene**: «Informaoriente / Ucareo», `NO ACREDITADO SI ES EL MISMO HECHO`.
  - **Única fuente de 2**: Meganoticias, sin fecha en la ruta.
  - **Efecto sobre 159**: 5 hechos · 2 🔴 · 2 🟡 · 1 🟢 · 7 muertos · 3 heridos · 0 cuerpos · 3 entidades.
- `ARG-160-FE-002` — **ANULADO en la ronda 1** (editor-duplicidad): ARG-154-008 Río Bravo ya publicaba en ARGOS 154 la ruta del 18-nov. La corrección no corregía nada y 159 no lo publicó. Queda solo como constancia de que Elefante Blanco y CN Tamaulipas 2026/11/18 se reverificaron.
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
- **Repetición antes de R2**: no se hizo (presupuesto del coordinador agotado); SRIV del 27 y 28 sin reverificar.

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
| `-001` | Quinto Poder 2026/11/27 · Línea Directa 2026-11-27 (__1746101) · Proceso 2026/11/28 · El Diario del Noroeste 2026/nov/28 · UnoTV · Excélsior · (no reproducidos en R1: Latinus 2026/11/27; El Imparcial 2026/11/27) · El Imparcial 2026/11/28 · Infobae 2026/11/28 · El Heraldo de México 2026/11/28 · El Diario 2026/nov/28 · Ejecentral, La Unión y Central Municipal (resumen de horas) |
| `-002` | Ríodoce 2026/11/27 · Línea Directa 2026-11-27 (__1745843 y __1746082, Semefo) · Proyecto Puente 2026/11/27 · Infobae 2026/11/27 · Latinus 2026/11/27 · El Diario del Noroeste 2026/nov/27 · Diario.mx 2026/nov/27 · Noroeste BF27661891 · SDP Noticias · Sinaloahoy · López-Dóriga · Meganoticias 792825 · Por los Pasillos · El Congresista (mezcla Navolato) |
| `-003` | RED Michoacán 2026/11/27 · La Voz de Michoacán (dos notas) · Respuesta / PCM / IMN (misma nota) · Contramuro · CB Televisión · Quadratín · Periódico La Redacción (~09:45) |
| `-004` | Infobae 2026/11/28 · La Prensa de Coahuila 2026/11/28 · Síntesis 2026/11/28 · Excélsior · UnoTV · El Universal Oaxaca · El Imparcial de Oaxaca · Quadratín y Quadratín Oaxaca · NVI Noticias · El Piñero · Diario Portal · Estrella Digital · El Congresista (dos notas) |
| `-005` | Línea Directa 2026-11-27 (__1746099) · Noroeste OE27679997 · Sinaloahoy · Quadratín |
| `-006` | Línea Directa 2026-11-27 (__1746163) · Los Noticieristas 2026/11 (1174564) · Azteca Sinaloa |
| `-007` | Línea Directa 2026-11-28 (__1746198) |
| `-008` | Luz Noticias 2026-11-27 (317083) · La Silla Rota 2026/11/28 · UnoTV · Quadratín |
| `-009` | Línea Directa 2026-11-27 (__1746009) · Los Noticieristas 2026/11 (1174293) · Infobae 2026/11/27 · Excélsior · Los Noticieristas 2026/11 (1174098) · Quadratín Sinaloa · UnoTV (resumen) |
| `-010` | AM 2026/11/28 (1871575) |
| `-011` | Proyecto Puente 2026/11/28 |
| `-012` | Excélsior · Infobae 2026/11/27 · Los Noticieristas |
| `-013` | El Imparcial 2026/11/28 (son/hermosillo) · Proyecto Puente 2026/11/28 · Tribuna 2026/11/28 |
| `-014` | La Razón 2026/11/28 · Página 3 · FGEO boletín 3020 (título por buscador, no reconfirmado) · ABC Noticias 2026/11/27 · El Heraldo de México 2026/11/28 · La Razón 2026/11/28 |
| `-015` | veracruz.gob.mx 2026/11/27 (título) · Municipio Sur, Nius de Veracruz, Horacero 2026/11/27 · El Demócrata |
| `-016` | fiscalia.jalisco.gob.mx comunicado-2201-20261127 (título, no reconfirmado) · El Financiero 2026/11/27 · Línea Directa 2026-11-27 (__1746151) · Informador 20261127 |
| `-017` | Línea Directa 2026-11-28 (__1746249) · Meganoticias 793173 · Quadratín Sinaloa · Noroeste FL27683978 |
| `-018` | Línea Directa 2026-11-28 (__1746204) |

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

### R1 de editor-duplicidad: `CORREGIR ANTES DE PUBLICAR`

1. **Río Bravo**: fe de erratas retirada del cartelón; `FE-002` anulado.
2. **Efecto sobre 159**: se añaden las 2 recuperaciones. El «primer parte» de Ucareo se retira y vuelve el deslinde de 159.
3. **Tapanatepec**: se añade ARG-151-003 al deslinde y a la Conclusión 3.
4. **`-005` frente a `-006`**: se separan por las notas distintas de Línea Directa (__1746099, herido varón; __1746163, madre herida), y así se escribe en ambos deslindes.
5. **`-006` frente a ARG-159-001**: `POSIBLE DUPLICIDAD`, declarada en el deslinde. No se retira del total: la ruta del 27 de Línea Directa publica una víctima (madre herida) que la cerrajería no tuvo.
   - Decisión: se conserva, con marca.
6. **Conclusión 5**: «hasta tres», con posible duplicidad.
7. **Reynosa**: marcado como candidato de 159, segunda edición, con retirada si llega a 161 sin boletín. Se conserva porque ahora tiene tres republicadores con titular.
   - El cambio de confianza «No confirmado» → «Bajo» se debe a esos titulares (Hoy Tamaulipas, El Mañana, Milenio).
8. **Vistos**: † en Anzaldúas y Poza Rica.
9. **Seguimientos**: se retiran del cartelón los que no traen dato nuevo (Atzitzintla, Juchitán, Peribán).
10. **«No integrados»**: arma de `-012`, 3 detenidos de `-015` y cartuchos de `-002` en la tarjeta.
11. **Portada 4 y Conclusión 4**: diferenciadas. La Valoración 3 ya no repite `-009`.
12. **Índice**: se carga al cierre.

### R1 de procedencia-cifras: `CORREGIR ANTES DE PUBLICAR` (24 de 24)

1. **Hechos omitidos**, ahora fichados:
   - **`-017`** bar de la Marina, Mazatlán: Línea Directa 2026-11-28; Meganoticias; Quadratín.
   - **`-018`** Los Ángeles, Culiacán: Línea Directa 2026-11-28, 2 heridos.
2. **`-002`**: se quita la hora 07:20-07:30 (ver §2); se añade el titular de Canal 44 («salen ilesos»).
3. **`-004`**: cargo contradicho («director», Excélsior e Infobae, frente a «exdirector», UnoTV y Síntesis). Narcomensaje por titular (Infobae 2026/11/28). Reserva de Telediario (cuerpos calcinados). La Prensa de Coahuila figura como republicador.
4. **`-001`**: Latinus y El Imparcial del 27 no se reprodujeron; se sustituyen por:
   - Quinto Poder 2026/11/27;
   - Línea Directa 2026-11-27 __1746101 (Isla Musala);
   - Proceso 2026/11/28;
   - El Diario del Noroeste 2026/nov/28;
   - UnoTV y Excélsior.
   - Hora: ~19:00 (Reforma vía El Diario del Noroeste). Las 22:11 de UnoTV son hora de publicación.
5. **`-003`**: el titular de Quadratín, no reconfirmado, sale de las comillas.
6. **`-006`**: los titulares de Los Noticieristas y Azteca Sinaloa, no reproducidos, salen de las comillas. La colonia queda como dato de notas sin día.
7. **`-007`**: segunda fuente parcial (El Sol de Mazatlán, Shimizú). Se declara la diferencia con el balance de Meganoticias.
8. **`-008`**: el titular de Luz Noticias no se reprodujo. Se sostiene con La Silla Rota y Revista Espejo 2026/11/28 y TV Azteca.
9. **`-009`**: Los Noticieristas se sustituye por «¡Fue agente de Tránsito!…» (1174293) y Línea Directa 2026-11-27 __1746009. Corporación del agresor contradicha.
10. **`-013`**: deja de ser fuente única (Proyecto Puente y Tribuna 2026/11/28) → ★★★☆☆.
11. **`-014`**: titulares de La Razón y Página 3. La ruta del 27 de ABC y el título del boletín 3020 quedan «no reconfirmados».
12. **`-015`**: posible evento anterior (miércoles y jueves, La Nigua, solo por resumen).
13. **`-016`**: deja de ser fuente única (El Financiero, Línea Directa, Informador 20261127) → ★★★☆☆.
14. **Tlajomulco**: se retira «procedimiento abreviado». La reparación del daño queda solo por resumen.
    - **No se integra**, contra el criterio del agente: desde el bloqueo de egreso la serie no integra ninguna sentencia cuyo cuerpo no se leyó (FGR 846/26, Jiquipilco), y el título no da número de sentenciados ni fecha de la sentencia.
    - Decisión escrita aquí, como exige CLAUDE.md.
15. **FGR DPE/5420/2026**: el fragmento del listado lleva 27-nov-2026, pero el buscador lo data «hace 138 días». Año a verificar.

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
  - Tapanatepec, 1.
  - Total: 18 de 18; no quedó ninguna para repetir la triple consulta antes de R2 (deuda de método).
- **Ola**: 150 (6 × 25; ninguno sobre el tope).
- **procedencia-cifras**: R1 24 · R2 6.
- **Total**: 200 de 200.
- **Consulta**: última búsqueda a las 17:25 CDMX (cierre de R2).

## 10. Hallazgos de método (no van al cartelón)

1. **Doble Bloque 0**: el «Procede» llegó a otra sesión distinta de la que hizo el primer Bloque 0. Se rehízo la base por *fast-forward* de la rama de aquella y se fijó la ventana a la hora del arranque real aquí.
2. **Hora anterior a la apertura en rojos del día de apertura** (El Tiro y Tapanatepec): ambas solo por resumen. La regla de la orden de 160 resolvió sin ambigüedad: ficha propia con cláusula.
3. **Tabasco**: una consulta del Golfo usó `OR` entre dominios (regla 5b); armamento de Tabasco `NO REVISADA`.
4. **Sureste**: sin consulta propia de alto impacto en ninguna de sus cinco entidades; Chis y Yuc siguen como prioridad.
5. **Noreste**: no hizo `site:` de sentencias en Coah, SLP ni Zac.
6. **Titulares que no existen literalmente, otra vez**: seis en la fe de erratas de Zinapécuaro y los de Latinus, El Imparcial, Luz Noticias, Los Noticieristas y Azteca Sinaloa no se reprodujeron en R1. Se repite la lección de 159: los equipos parafrasean titulares dentro de comillas.
7. **Hora atribuida a vecinos sin fuente** (El Tiro): una hora que habría movido un rojo de ventana salió de un resumen que la ronda 1 no reprodujo.
8. **Homicidios del mismo municipio que la ola no vio**: bar de la Marina (Mazatlán) y Los Ángeles (Culiacán) solo los encontró procedencia-cifras. Las búsquedas por ruta de Luz Noticias del Noroeste devolvieron cero páginas; Línea Directa sí indexa con fecha en la ruta.
9. **Sin presupuesto para repetir la triple consulta federal antes de R2**: el coordinador gastó sus 18 en desarrollo de rojos.

### R2 de editor-duplicidad (en serie): `CORREGIR ANTES DE PUBLICAR` → corregido

- Todas las correcciones de la ronda 1 constan aplicadas.
- `-017` y `-018`: sin duplicidad.
- Aritmética verificada: 18 · 4/9/5 · 9 muertos · 7 heridos · 3 cuerpos · 7 entidades · 14/4 · 5 amarillos en Mazatlán · 10 hechos de Sinaloa.
- Única corrección: el deslinde de `-017` ahora cita ARG-138-006 y ARG-145-REC-002 (zona de la Marina, octubre).

### R2 de procedencia-cifras (en serie, 6 de 6): `CORREGIR ANTES DE PUBLICAR` → corregido

1. **`-017`**:
   - Se añade el titular de Noroeste.
   - Se retira de las comillas el de Quadratín, no reconfirmado.
   - Hora contradicha: 00:15 o 00:30.
2. **`-018`**:
   - Deja de ser fuente única: Noroeste, Luz Noticias 2026-11-28 y Extraoficial. Pasa a ★★★☆☆.
   - Hecho de la noche del 27 o la madrugada del 28: dentro de ventana en ambos casos.
3. **`-004`**:
   - Se quita la hora ~07:30.
   - Titular de Infobae con «narcomensaje» reconfirmado.
   - Se añade que El Congresista fecha el hallazgo el 21-nov.
4. **`-001`**:
   - Isla Musala, por Zeta.
   - Se añade La Razón 2026/11/27 (nacional).
   - Hora contradicha: 18:50 o ~22:00.
   - El titular de Línea Directa __1746101 no se reprodujo en R2; queda solo como ruta fechada.
5. **`-002`**:
   - Ningún titular fija la hora.
   - Se añade el deslinde de «neutralizados» (Forbes México).
6. **Fe de erratas de 159-002**:
   - Media News y Herqles no se reprodujeron en R2. Sí se reprodujeron en R1, con URL y ruta del 27 (medianews.mx/index.php/2026/11/27/…; herqles.com/2026/11/27/…; potosinoticias.com/2026/11/27/…). Se conservan citables por la ronda 1.
   - Decisión: se mantiene «3 heridos», con las reservas de Meganoticias y Contramuro publicadas.

## 11. Rediseño posterior al cierre (29-nov, instrucción del destinatario)

- **Estructura**: ficha por campos criminológicos y trazabilidad en una línea; armamento y sentencias en dos niveles; panorama con tarjetas e iconos. Regla escrita en CLAUDE.md («Rediseño ARGOS 160»).
- **Red**: el 29-nov se abrieron en el entorno `gob.mx`, `gabinetedeseguridad.gob.mx`, FGR y 41 portales estatales. Comprobación con `curl`: `www.gob.mx/fgr` 200; `fiscalia.jalisco.gob.mx` 200; `portal.fgeo.gob.mx` 200; `gabinetedeseguridad.gob.mx` 200; `fgr.org.mx` 000.
- **Lectura directa** (sin búsquedas; el tope de 200 no cambia):
  - **gob.mx/sspc, listado de prensa**:
    - Último boletín diario: el del 26, publicado el **27-nov a las 08:59**, dentro de la ventana.
    - No hay boletín del 27 ni del 28 → `SIN ACTUALIZACIÓN CONSTATADA`.
    - Comunicado del **28-nov a las 11:35**: red de tráfico de personas → **ARG-160-019** 🟢 (nuevo).
  - **Boletín del 26** → armamento integrado con `EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE`:
    - `ARG-160-ARM-001` San Quintín: 1,103 cartuchos, 49 cargadores.
    - `-ARM-002` Ocotlán: 1 corta, 1 larga, 1 detenido; una caja de cartuchos sin cifra.
    - `-ARM-003` Querétaro: 1 larga, 12 cartuchos, 4 detenidos.
    - `-ARM-004` Escuinapa: 942 cartuchos, 2 cargadores.
    - `-ARM-005` Chapala: 6 largas, 10 granadas, 2 lanzagranadas, 73 cargadores, 1,507 cartuchos. **No integrado**: posible duplicidad con ARG-158-016 (Ajijic).
    - **Total** (cálculo propio): 1 corta · 2 largas · 2,057 cartuchos · 51 cargadores · 5 detenidos · 4 entidades.
  - **Comunicado de la SSPC del 26-nov, 15:31 (Tamazula)**:
    - Confirma 4 largas, 8 cargadores, 260 cartuchos, 6 chalecos y 4 detenidos (uno menor), cerca de Cupia.
    - Fe de erratas a ARG-159-003 (`ARG-160-FE-003`): armamento de 159 = 4 largas · 260 cartuchos · 8 cargadores · 4 detenidos.
  - **FGE Jalisco**:
    - Comunicado 2196 (27-nov): Tlajomulco, 1 sentenciado, 20 años, procedimiento abreviado, reparación de $579,684; hecho del 30-oct-2023 → **ARG-160-SEN-001**.
    - Comunicado 2202 (28-nov): Zapopan, 2 sentenciados en juicio oral (20 años y 20 años 3 días), reparación de $508,919 + $75,000, multa de $2,535; hechos de 2019 → **ARG-160-SEN-002**.
    - Comunicado 2201 (27-nov) → ARG-160-016 pasa a Institucional 1 y ★★★★☆ (aprehensión en la col. Anexo San Rafael, Uruapan; orden del Juzgado Décimo Tercero).
    - Comunicados del 28 no integrados por delito no prioritario: 2205 (robo a un despacho, 5 años) y la posesión simple de narcótico.
- **Totales nuevos de 160**:
  - 19 hechos: 4 🔴 · 9 🟡 · 6 🟢.
  - 9 muertos · 7 heridos · 3 cuerpos · 8 entidades.
  - Armamento: 3 armas · 2,057 cartuchos · 51 cargadores · 5 detenidos en aseguramiento.
  - Sentencias: 2 sentencias · 3 personas · 60 años 3 días · reparación de $1,163,603 (cálculo propio).
- **No se repitieron los controles editoriales** sobre lo añadido. Todo procede de documentos oficiales leídos íntegros y se transcribió tal cual.
