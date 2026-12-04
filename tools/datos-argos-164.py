# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 163.
Uso: python3 tools/datos-argos-163.py reports/argos-2026-12-01.html reports/argos-2026-12-03.html
Ventana: 1-dic 08:11 → 3-dic 06:28 CDMX (46 h 17 min; mar 1 · mié 2 · jue 3). Archivo: argos-2026-12-03.html.
La hora de «Consulta» se fija al cierre de procedencia-cifras R2 con la variable ARGOS_CONSULTA (HH:MM)."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "163", "2026-12-03", "06:28"
CONSULTA = "2026-12-03, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "46 h 17 min"
ESTR = {"★★★☆☆": "🟡 Medio", "★★☆☆☆": "🟠 Bajo", "★★★★☆": "🟢 Alto"}
FLAG = {"rojo": ("alto", "ROJO"), "amarillo": ("medio", "AMARILLO"), "verde": ("bajo", "VERDE"), "rec": ("sindato", "RECUPERACIÓN")}
SEM = {"rojo": "🔴 Rojo", "amarillo": "🟡 Amarillo", "verde": "🟢 Verde"}
FR = "<code>FRONTERA DE VENTANA — HORA NO FIJADA</code>"
AP = "<code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code>"
RES = "<code>SOLO POR RESUMEN</code>"
SB = "<span class=\"muted-note\">SIN BOLETÍN</span>"
NIN = "<span class=\"muted-note\">ninguna</span>"
PR = " <span class=\"muted-note\">(solo por resumen)</span>"
PT = " <span class=\"muted-note\">(por titular)</span>"
RET = "<code>SI RESULTA ANTERIOR A LAS 08:11 DEL 1, ES DE LA VENTANA DE ARGOS 162 Y SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
E = [
 # ======================= ROJOS
 dict(id="ARG-163-001", estado="MX-NAY", region="Occidente", color="rojo", impacto="grande", fecha="2026-12-01", hora="no fijada; día por ruta y titular", mu=0, he=0, cu=1, hk=9,
  ent="Nayarit", mun="Ahuacatlán y Santa María del Oro (bloqueos en varios municipios)", dia="MAR 1-DIC, POR RUTA; APERTURA",
  fecha_txt="martes 1-dic, por ruta y titular; hora no fijada",
  title="NAYARIT · AHUACATLÁN — INTERCEPTAN A AGENTES DE LA FISCALÍA ESTATAL; TRAS LA CAPTURA DE «EL CHINO», BLOQUEOS CON VEHÍCULOS INCENDIADOS",
  hecho="Ahuacatlán · martes 1-DIC, por ruta (La Razón 2026/12/01: «Marina detiene a 3 ligados a El Chino tras emboscada en Nayarit; se registran narco bloqueos»; Reporte Índigo 20261201: «…tras agresión a agentes de la Fiscalía de Nayarit») · " + AP + " · " + RET + " · integrantes de la FGE Nayarit <b>interceptados por personal armado de la delincuencia organizada</b> (comunicado Semar/SSPC, leído) (🔴 ataque contra autoridades: el grupo inicia) · <b>bloqueos con vehículos incendiados</b> en la carretera Ahuacatlán–Santa María del Oro (comunicado) (🔴 narcobloqueo con quema de vehículos) · <b>1 cuerpo calcinado</b>, por titular (Infobae 2026/12/02; La Prensa de Coahuila 2026/12/02) · <b>31 vehículos calcinados</b>, por titular (ntv 2026/12/02; Tribuna de la Bahía) · «más de 40 autos quemados» (Infobae): contradicho · 48 vehículos afectados en total (ruta de El Heraldo de México 2026/12/2; desglose por resumen) · 9 municipios, " + RES + " · jornada con <b>3 muertos</b>, por titular (El Heraldo de México 2026/12/2): <b>un chofer de tráiler y 2 presuntos criminales abatidos</b> (El Informador 20261202); relación del chofer con el cuerpo calcinado no establecida · agentes lesionados: ninguno informado · detenidos: 3 (Semar), 4 (agregado federal) o 7 (ntv, titular): contradicho",
  panel="<b>Agentes de la FGE interceptados</b>; bloqueos con <b>vehículos incendiados</b>; 1 cuerpo calcinado", inst="Semar · SSPC (comunicado leído)", nac="La Razón · Reporte Índigo · La Jornada · Infobae", conf="★★★★☆",
  campo="hora de la agresión no fijada; saldo de los bloqueos contradicho", I=1, N=4, R=2, A=0,
  fechadas=["La Razón (2026/12/01)", "El Heraldo de México (2026/12/2)"], estatus="Confirmado", arm=None,
  desl="Ahuacatlán figura en ARG-119-009 (La Gloria, 5-sep): otro hecho. La detención es ficha aparte (ARG-163-011): delito y respuesta institucional en la misma ventana. En los totales entra solo el cuerpo calcinado; el chofer no se suma por posible identidad con él y los 2 abatidos quedan fuera del saldo de víctimas. Detenidos 3 (comunicado Semar), 4 (agregado federal) o 7 (ntv): contradicho; se integran 3. Narcomanta firmada por el CJNG en Tuxpan (Infobae 2026/12/03): hecho conexo, sin ficha."),
 dict(id="ARG-163-002", estado="MX-CHP", region="Sureste", color="rojo", impacto="grande", fecha="2026-12-01", hora="no fijada; día por ruta", mu=1, he=2, cu=0, hk=10,
  ent="Chiapas", mun="Chenalhó (Tzanembolom) y Pantelhó", dia="MAR 1-DIC, POR RUTA; APERTURA",
  fecha_txt="martes 1-dic, por ruta; hora no fijada",
  title="CHIAPAS · CHENALHÓ — ATACAN A BALAZOS UN OPERATIVO ESTATAL EN TZANEMBOLOM: MUERE UN GUARDIA ESTATAL",
  hecho="Chenalhó · <code>TZANEMBOLOM</code> · martes 1-DIC, por ruta (MVS 2026/12/1: «Atacan a policías durante operativo en Chenalhó y Pantelhó, Chiapas») · " + AP + " · " + RET + " · operativo de la Secretaría de Seguridad del Pueblo y la FGE con apoyo del Ejército y la GN, <b>agredido con disparos</b> · <b>1 guardia estatal muerto</b>, por titular (Diario de Yucatán 2026/12/02: «Muere policía estatal durante operativo de seguridad en los Altos de Chiapas») · 2 policías heridos, " + RES + " · 1 presunto agresor abatido, por titular (Milenio: «Abaten a presunto asesino de activista y caen cinco en Chiapas»), fuera del saldo de víctimas (🔴 muerte de personal de seguridad, con independencia de quién inició)",
  panel="<b>1 guardia estatal muerto</b> y 2 heridos en un operativo", inst=SB, nac="MVS · Milenio · La Razón · Infobae", conf="★★★☆☆",
  campo="hora no fijada; heridos solo por resumen; ninguna fuente institucional leída", I=0, N=4, R=3, A=0,
  fechadas=["MVS (2026/12/1)", "Síntesis (2026/12/02)"], estatus="Parcialmente corroborado", arm=None,
  desl="Chenalhó en ediciones previas: ARG-144-004 (defensor asesinado en Yabteclum, 28-oct) y ARG-146-020 (2 detenidos por ese homicidio): el abatido, «El Botas», sería el presunto asesino del activista Reynaldo Pérez (Milenio; Tribuna 2026/12/02, titulares); la identidad de ese activista con la víctima de ARG-144-004 es cotejo de ARGOS, no acreditado. Las detenciones del operativo son ficha aparte (ARG-163-012). El Universal titula «Pantelhó y Chenalhó, Sinaloa»: error de entidad del medio."),
 dict(id="ARG-163-003", estado="MX-GUA", region="Occidente", color="rojo", impacto="grande", fecha="2026-12-01", hora="~22:00 (solo por resumen)", mu=3, he=1, cu=0, hk=22,
  ent="Guanajuato", mun="Irapuato (San Miguel El Brete)", dia="MAR 1-DIC, NOCHE, POR RESUMEN; RUTA DEL 2",
  fecha_txt="martes 1-dic, ~22:00, solo por resumen; ruta del 2-dic",
  title="GUANAJUATO · IRAPUATO — COMANDO ASESINA EN SU CASA A UNA BEBÉ, SU MADRE Y SU ABUELA EN SAN MIGUEL EL BRETE; UNA NIÑA GRAVE",
  hecho="Irapuato · <code>SAN MIGUEL EL BRETE</code>, cerca de Pueblo Nuevo · publicado el miércoles 2-DIC, por ruta (Proceso 2026/12/2: «Asesinan a madre, abuela y bebé en Irapuato; otra menor está grave»; Debate 20261202) · noche del martes 1, ~22:00, " + RES + " · <b>3 muertas: una bebé, su madre y su abuela</b>, por titular · <b>1 niña herida grave</b>, por titular (🔴 homicidio múltiple) · edades: bebé de 1 año 3 meses, madre de 15 o 17 años y abuela de 35; niña de 10, 12 o 14 años, " + RES + ", contradichas · " + NOD,
  panel="<b>3 muertas</b> (bebé, madre y abuela) y <b>1 niña grave</b> en su vivienda", inst=SB, nac="Proceso · López-Dóriga · Debate", conf="★★★☆☆",
  campo="hora y edades solo por resumen; Fiscalía citada por medios", I=0, N=3, R=4, A=0,
  fechadas=["Proceso (2026/12/2)", "Diario de Yucatán (2026/12/02)"], estatus="Parcialmente corroborado", arm=None,
  desl="San Miguel El Brete (también «Alberete») no figura en ediciones previas; los hechos de Irapuato publicados (ARG-140-014, -144-005, -146-006, -149-008, -150-009, -150-013, -155-004, -157-007, -157-008, -161-001) son otros lugares y fechas. Droga y mensaje en el domicilio: El Universal, sin confirmación de la Fiscalía. Identidades: no publicadas."),
 dict(id="ARG-163-004", estado="MX-GRO", region="Sureste", color="rojo", impacto="grande", fecha="2026-12-01", hora="~19:40 a ~20:00 (solo por resumen)", mu=0, he=0, cu=3, hk=20,
  ent="Guerrero", mun="Cualác (crucero a Olinalá, La Montaña)", dia="MAR 1-DIC, NOCHE, SOLO POR RESUMEN",
  fecha_txt="martes 1-dic, ~19:40 a ~20:00, solo por resumen; DÍA SOLO POR RESUMEN",
  title="GUERRERO · CUALÁC — HALLAN ASESINADOS CON TIRO DE GRACIA A UNA MUJER, SU HIJO Y SU PAREJA EN EL CRUCERO A OLINALÁ",
  hecho="Cualác · carretera Olinalá–Huamuxtitlán, entre Nuevo Paraíso y el crucero a la cabecera, " + RES + " · " + DSR + " (martes 1, ~19:40 o ~20:00; ninguna ruta con fecha) · " + "<code>SI UNA FUENTE LO SITÚA FUERA DE LA VENTANA, SE RETIRA DE ESTE TOTAL</code>" + " · <b>3 cuerpos: una mujer, su hijo y la pareja de ella</b>, por titular (Quadratín Guerrero: «Matan con tiro de gracia a mujer, su pareja y su hijo menor en La Montaña»; Milenio: «Asesinan a balazos mujer, su pareja e hijo Montaña de Guerrero») · <b>tiro de gracia</b>, por titular; huellas de tortura, " + RES + " (🔴 homicidio múltiple) · " + NOD,
  panel="<b>3 cuerpos</b> con tiro de gracia: mujer, hijo y pareja", inst=SB, nac="Milenio", conf="★★★☆☆",
  campo="día solo por resumen; ninguna ruta fechada", I=0, N=1, R=4, A=0,
  fechadas=[], estatus="Pendiente de corroboración", arm=None,
  desl="Cualác no figura en ediciones previas. Asesinato de la esposa del exalcalde de Olinalá en Huitzuco (15-nov) y seis cuerpos descuartizados en Olinalá (El Sur, sin fecha): otros hechos. Edad del hijo: 27 años (resumen) o menor (titular de Quadratín y Milenio): contradicha. Identidades: no se reproducen."),
 # ======================= AMARILLOS
 dict(id="ARG-163-005", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-12-01", hora="después de las 13:00 hora de Sinaloa, ~14:00 CDMX (solo por resumen)", mu=1, he=0, cu=0, hk=14,
  ent="Sinaloa", mun="Mazatlán (col. Benito Juárez)", dia="MAR 1-DIC, POR RUTA",
  fecha_txt="martes 1-dic, por ruta; después de las 13:00 hora de Sinaloa, solo por resumen",
  title="SINALOA · MAZATLÁN — EJECUTAN A UN HOMBRE AFUERA DE UNA TIENDA, FRENTE A OFICINAS DE LA FISCALÍA Y DEL REGISTRO CIVIL",
  hecho="Mazatlán · <code>COL. BENITO JUÁREZ</code>, av. Insurgentes y calle 13 de Abril, " + RES + " · martes 1-DIC, por ruta (Luz Noticias 2026-12-01: «Ejecutan a un hombre afuera de una tienda en la colonia Benito Juárez de Mazatlán»; Debate 20261201: «Asesinan a balazos a un hombre en el exterior de un Oxxo…») · después de las 13:00 hora de Sinaloa, " + RES + " · <b>1 hombre muerto</b>, ~25 años " + PR + " (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto</b> afuera de una tienda de conveniencia", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora y edad solo por resumen; ninguna fuente institucional", I=0, N=0, R=4, A=0,
  fechadas=["Luz Noticias (2026-12-01)", "Línea Directa (2026-12-01)"], estatus="Parcialmente corroborado", arm=None,
  desl="Distinto de ARG-163-006 (otra colonia, dentro de la tienda). La col. Benito Juárez de ARG-161-ARM-003 es de Salvador Alvarado. ARG-160-006 (Benito Juárez, 27-nov, 1 muerto y 1 herida) y ARG-159-001 (cerrajería, 26-nov): otras fechas, calles y saldos. Identidad: no se reproduce."),
 dict(id="ARG-163-006", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-12-01", hora="tarde o noche (solo por resumen, contradicho)", mu=1, he=0, cu=0, hk=18,
  ent="Sinaloa", mun="Mazatlán (col. Gabriel Leyva, Ciudad Perdida)", dia="MAR 1-DIC, POR RUTA",
  fecha_txt="martes 1-dic, por ruta; tarde o noche, solo por resumen",
  title="SINALOA · MAZATLÁN — EJECUTAN A UN HOMBRE DENTRO DE UNA TIENDA EN LA COLONIA GABRIEL LEYVA",
  hecho="Mazatlán · <code>COL. GABRIEL LEYVA</code>, Zaragoza y Gabriel Leyva, " + RES + " · martes 1-DIC, por ruta (Luz Noticias 2026-12-01: «Ejecutan a un hombre dentro de una tienda en la colonia Gabriel Leyva en Mazatlán»; Los Noticieristas 2026/12/1: «Matan a balazos a joven en tienda de conveniencia en Mazatlán, Sinaloa») · tarde o noche, " + RES + " · <b>1 hombre muerto</b>, poco más de 30 años " + PR + ", atacado mientras compraba (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto</b> dentro de una tienda", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Luz Noticias (2026-12-01)", "Los Noticieristas (2026/12/1)"], estatus="Parcialmente corroborado", arm=None,
  desl="Gabriel Leyva en ARG-161-016: ataque del 28-nov en la calle, la víctima murió en el hospital (fe de erratas de 162): otro hecho. Distinto de ARG-163-005 (Meganoticias: sin relación establecida). «El Rótulo» asesinado en una tienda del Centro (Línea Directa 2026-12-01): identidad con este hecho por resumen, no se cuenta aparte."),
 dict(id="ARG-163-007", estado="MX-MEX", region="Centro", color="amarillo", impacto="mediano", fecha="2026-12-01", hora="~23:00 (solo por resumen)", mu=1, he=1, cu=0, hk=23,
  ent="Estado de México", mun="Ixtapaluca (bazar de San Buenaventura)", dia="MAR 1-DIC, NOCHE, POR RESUMEN; RUTA DEL 2",
  fecha_txt="martes 1-dic, ~23:00, solo por resumen; ruta del 2-dic",
  title="ESTADO DE MÉXICO · IXTAPALUCA — ATAQUE A BALAZOS EN UN BAZAR DE SAN BUENAVENTURA: UN MUERTO Y UNA MUJER HERIDA",
  hecho="Ixtapaluca · <code>BAZAR DE SAN BUENAVENTURA</code> · publicado el miércoles 2-DIC, por ruta (Cúspide 2026/12/02; El Gráfico 2026/12/02) · martes 1, ~23:00, " + RES + " · <b>1 hombre muerto y 1 mujer herida</b>, por titular (🟡 homicidio doloso único con un herido) · 1 detenido, " + RES + "; víctima posible policía de franco, sin confirmar",
  panel="<b>1 muerto y 1 herida</b> en un bazar", inst=SB, nac="El Universal", conf="★★★☆☆",
  campo="hora y detenido solo por resumen; ninguna fuente institucional", I=0, N=1, R=3, A=0,
  fechadas=["Cúspide (2026/12/02)", "El Gráfico (2026/12/02)"], estatus="Parcialmente corroborado", arm=None,
  desl="ARG-158-005 (Cerro del Elefante, 23-nov) es otro hecho de Ixtapaluca. Si la víctima resulta servidor público, el color sube a 🔴."),
 dict(id="ARG-163-008", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-12-02", hora="minutos antes de las 17:30 hora de Sinaloa, ~18:30 CDMX (solo por resumen)", mu=1, he=0, cu=0, hk=18,
  ent="Sinaloa", mun="Culiacán (col. Gustavo Díaz Ordaz)", dia="MIÉ 2-DIC, POR RUTA",
  fecha_txt="miércoles 2-dic, por ruta; ~17:30 hora de Sinaloa, solo por resumen",
  title="SINALOA · CULIACÁN — MOTOCICLISTAS ASESINAN A UN HOMBRE DE 65 AÑOS SENTADO EN SU CASA, EN LA DÍAZ ORDAZ",
  hecho="Culiacán · <code>COL. GUSTAVO DÍAZ ORDAZ</code>, calle Luis G. Monzón, " + RES + " · miércoles 2-DIC, por ruta (Línea Directa 2026-12-02: «Sentado en su domicilio, asesinan a hombre de 65 años en la Díaz Ordaz en Culiacán»; Los Noticieristas 2026/12/2: «Motociclistas asesinan a adulto mayor…») · reporte al 911 minutos antes de las 17:30, " + RES + " · <b>1 hombre de 65 años muerto</b>, por titular (🟡 homicidio doloso único) · 6 o 7 impactos, " + RES + " · " + NOD,
  panel="<b>1 adulto mayor muerto</b> en su domicilio", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen; ninguna fuente institucional", I=0, N=0, R=4, A=0,
  fechadas=["Luz Noticias (2026-12-02)", "Línea Directa (2026-12-02)"], estatus="Parcialmente corroborado", arm=None,
  desl="ARG-145-001 (cabeza en una hielera, col. Díaz Ordaz, 29-oct) es otro hecho. Identidad: no se reproduce."),
 dict(id="ARG-163-009", estado="MX-MEX", region="Centro", color="amarillo", impacto="pequeno", fecha="2026-12-02", hora="no fijada", mu=1, he=0, cu=0, hk=12,
  ent="Estado de México", mun="Ecatepec (San Agustín)", dia="MIÉ 2-DIC, POR RUTA",
  fecha_txt="miércoles 2-dic, por ruta; hora no fijada",
  title="ESTADO DE MÉXICO · ECATEPEC — ASESINAN A UN LAVADOR DE AUTOS EN UNA RIÑA EN SAN AGUSTÍN",
  hecho="Ecatepec · <code>SAN AGUSTÍN</code> · miércoles 2-DIC, por ruta (El Heraldo de México 2026/12/2; El Gráfico 2026/12/02) · <b>1 hombre muerto</b>, lavador de autos, por titular (🟡 homicidio doloso único) · riña previa, " + RES + " · 1 detenido de 23 años, " + RES,
  panel="<b>1 muerto</b> tras una riña", inst=SB, nac="El Heraldo de México · N+", conf="★★★☆☆",
  campo="mecánica y detenido solo por resumen; ninguna fuente institucional", I=0, N=2, R=1, A=0,
  fechadas=["El Heraldo de México (2026/12/2)", "El Gráfico (2026/12/02)"], estatus="Parcialmente corroborado", arm=None,
  desl="San Agustín, Ecatepec, no figura en ediciones previas con este hecho. Identidad: no se reproduce."),
 dict(id="ARG-163-010", estado="MX-VER", region="Golfo", color="amarillo", impacto="pequeno", fecha="2026-12-02", hora="mañana (solo por resumen)", mu=1, he=0, cu=0, hk=9,
  ent="Veracruz", mun="Omealca (Mata Tenatito)", dia="MIÉ 2-DIC, POR RUTA",
  fecha_txt="miércoles 2-dic, por ruta; mañana, solo por resumen",
  title="VERACRUZ · OMEALCA — ASESINAN A BALAZOS A UN MECÁNICO EN MATA TENATITO",
  hecho="Omealca · <code>MATA TENATITO</code>, " + RES + " · miércoles 2-DIC, por ruta (Imagen de Veracruz 20261202-0066: «Mecánico pierde la vida tras ataque armado dentro de su taller en comunidad de Veracruz») · <b>1 hombre muerto</b>, mecánico, por titular (La Silla Rota 2026/12/2: «Matan a balazos a Heriberto, mecánico en Omealca»; Golpe Político 2026/12/02) (🟡 homicidio doloso único) · dentro de su taller (Imagen de Veracruz) o mientras circulaba en motocicleta (N+, sin fecha): contradicho · " + NOD,
  panel="<b>1 mecánico muerto</b>", inst=SB, nac="La Silla Rota", conf="★★★☆☆",
  campo="mecánica contradicha; ninguna fuente institucional", I=0, N=1, R=2, A=0,
  fechadas=["La Silla Rota (2026/12/2)", "Golpe Político (2026/12/02)"], estatus="Parcialmente corroborado", arm=None,
  desl="e-veracruz.mx («Asesinan a balazos a «El peludo» en su taller de motocicletas en Omealca», sin fecha) coincide por topónimo y modus. Omealca en ARG-125-008 y ARG-160-015: otros hechos."),
 # ======================= VERDES
 dict(id="ARG-163-011", estado="MX-NAY", region="Occidente", color="verde", impacto="grande", fecha="2026-12-01", hora="no fijada; comunicado del 2-dic", mu=0, he=0, cu=0, hk=8,
  ent="Nayarit", mun="Ahuacatlán", dia="MAR 1-DIC, POR RUTA; APERTURA",
  fecha_txt="martes 1-dic, por ruta y boletín federal; hora no fijada",
  title="NAYARIT · AHUACATLÁN — MARINA DETIENE A «EL CHINO» Y A DOS HOMBRES MÁS; ASEGURA 3 ARMAS LARGAS Y 2 CORTAS",
  hecho="Ahuacatlán · martes 1-DIC (boletín federal «acciones relevantes del 1 de diciembre», leído) · " + AP + " · " + RET + " · Sector Naval de Boca de Chila en apoyo a la FGE Nayarit · <b>3 detenidos, entre ellos Carlos Alberto «N», «El Chino»</b> (comunicado Semar/SSPC, leído); el boletín federal da <b>4 detenidos y 5 armas</b> · <b>3 armas largas y 2 cortas</b>, 2 vehículos, equipo de comunicación y táctico (comunicado) · ARG-163-ARM-001",
  panel="<b>«El Chino» y 2 más detenidos</b>; 5 armas", inst="Semar · SSPC (comunicado y boletín leídos)", nac="La Razón · La Jornada · Infobae", conf="★★★★☆",
  campo="hora no fijada; detenidos 3 o 4 entre dos documentos oficiales", I=1, N=3, R=1, A=0,
  fechadas=["La Razón (2026/12/01)", "La Silla Rota (2026/12/1)"], estatus="Confirmado", arm="ARG-163-ARM-001",
  desl="Comunicado Semar/SSPC y renglón de Ahuacatlán del boletín del 1-dic: un solo hecho, contado una vez. Ejército: 4 detenidos, 9 vehículos y 8 armas (ntv 2026/12/02, resumen): en «reportado por medios»."),
 dict(id="ARG-163-012", estado="MX-CHP", region="Sureste", color="verde", impacto="mediano", fecha="2026-12-01", hora="no fijada", mu=0, he=0, cu=0, hk=11,
  ent="Chiapas", mun="Chenalhó y Pantelhó", dia="MAR 1-DIC, POR RUTA; APERTURA",
  fecha_txt="martes 1-dic; publicado el 2-dic, por ruta; hora no fijada",
  title="CHIAPAS · CHENALHÓ — CINCO DETENIDOS EN EL OPERATIVO DE LOS ALTOS, ENTRE ELLOS EL PRESUNTO AUTOR DEL HOMICIDIO DEL GUARDIA",
  hecho="Chenalhó y Pantelhó · operativo del martes 1-DIC · " + AP + " · " + RET + " · <b>5 detenidos</b>, por titular (El Heraldo de México 2026/12/2: «Cae célula criminal en Chenalhó, Chiapas: hay cinco detenidos y dos muertos») · entre ellos José «N», «La Sombra» o «El Diablo», señalado como presunto autor material del homicidio del guardia, " + RES + " · 8 detenidos, 5 civiles y 3 funcionarios municipales, " + RES + ": no se integran; en los totales entran 5 (cifra de medios, sin comunicado)",
  panel="<b>5 detenidos</b> en el operativo", inst=SB, nac="El Heraldo de México · Milenio", conf="★★★☆☆",
  campo="cifra por titular de medios; ninguna fuente institucional leída", I=0, N=2, R=2, A=0,
  fechadas=["El Heraldo de México (2026/12/2)", "La Razón (2026/12/03)"], estatus="Parcialmente corroborado", arm=None,
  desl="Hecho delictivo en ficha aparte (ARG-163-002). 2 detenidos por la Fuerza de Reacción Pakal (Meganoticias): posible parte de los 5, no se suman."),
 dict(id="ARG-163-013", estado="MX-MIC", region="Occidente", color="verde", impacto="grande", fecha="2026-12-01", hora="no fijada", mu=0, he=0, cu=0, hk=7,
  ent="Michoacán", mun="Altamar, 160 millas náuticas al SO de Lázaro Cárdenas", dia="MAR 1-DIC, BOLETÍN FEDERAL; APERTURA",
  fecha_txt="martes 1-dic, boletín federal; hora no fijada",
  title="MICHOACÁN · ALTAMAR FRENTE A LÁZARO CÁRDENAS — MARINA ASEGURA 64 BULTOS, CERCA DE 2,942 KG DE PRESUNTA COCAÍNA",
  hecho="160 millas náuticas (296 km) al suroeste de Lázaro Cárdenas · martes 1-DIC (boletín federal del 1-dic, leído) · " + AP + " · " + RET + " · Octava Región Naval, patrullaje marítimo · <b>64 bultos</b>: 61 de ~47 kg y 3 de ~25 kg, <b>~2,942 kg</b> (comunicado Semar del 2-dic, leído); peso ministerial pendiente · trasladados en el buque ARM «Hidalgo» a Lázaro Cárdenas, a disposición de la FGR · " + NOD,
  panel="<b>~2,942 kg de cocaína</b> en altamar", inst="Semar · SSPC (comunicado y boletín leídos)", nac="—", conf="★★★★☆",
  campo="hora del aseguramiento no publicada; peso ministerial pendiente", I=1, N=0, R=1, A=0,
  fechadas=["gob.mx/semar (2-dic)"], estatus="Confirmado", arm=None,
  desl="Comunicado Semar y renglón del boletín del 1-dic: un solo hecho. Embarcación y tripulantes: no informados."),
 dict(id="ARG-163-014", estado="MX-PUE", region="Centro", color="verde", impacto="grande", fecha="2026-12-01", hora="no fijada", mu=0, he=0, cu=0, hk=6,
  ent="Puebla", mun="San Pedro Cholula (barrio de Santa María Xixitla)", dia="MAR 1-DIC, BOLETÍN FEDERAL; APERTURA",
  fecha_txt="martes 1-dic, boletín federal; hora no fijada",
  title="PUEBLA · SAN PEDRO CHOLULA — CATEO EN SANTA MARÍA XIXITLA: 343 MIGRANTES RESCATADOS Y 12 DETENIDOS",
  hecho="San Pedro Cholula · <code>BARRIO DE SANTA MARÍA XIXITLA</code> · martes 1-DIC (boletín federal, leído) · " + AP + " · " + RET + " · FGR, GN, Ejército y SSPC catean un inmueble · <b>343 migrantes rescatados</b> · <b>12 detenidos, 3 extranjeros</b> · 1 tractocamión, 4 vehículos, 7 celulares y 1 laptop (boletín)",
  panel="<b>343 migrantes rescatados</b>; 12 detenidos", inst="SSPC (boletín leído)", nac="Excélsior · Debate", conf="★★★★☆",
  campo="hora no fijada; cifras contradichas por medios", I=1, N=2, R=2, A=0,
  fechadas=["Síntesis (2026/12/01)", "Diario Puntual (2026/12/02)"], estatus="Confirmado", arm=None,
  desl="Medios: 360 migrantes y 7 detenidos, cifra atribuida a la FGR (Síntesis 2026/12/01, resumen): se publica la del boletín. Red de tráfico de Tijuana y Corregidora (ARG-160-019): otra estructura."),
 dict(id="ARG-163-015", estado="MX-TAB", region="Golfo", color="verde", impacto="mediano", fecha="2026-12-01", hora="no fijada", mu=0, he=0, cu=0, hk=5,
  ent="Tabasco", mun="Centro (Villahermosa, ranchería Alvarado)", dia="MAR 1-DIC, BOLETÍN FEDERAL; APERTURA",
  fecha_txt="martes 1-dic, boletín federal; hora no fijada",
  title="TABASCO · VILLAHERMOSA — CATEO EN LA RANCHERÍA ALVARADO: 104,190 LITROS DE GASOLINA Y DOS DETENIDOS",
  hecho="Villahermosa · <code>LOC. ALVARADO</code> (Alvarado Guardacosta, según medios) · martes 1-DIC (boletín federal, leído) · " + AP + " · " + RET + " · GN, FGR y SSPC catean un inmueble · <b>104,190 litros de gasolina</b> · <b>2 detenidos</b> · 2 retroexcavadoras, 3 excavadoras, 21 frac tank, 4 volteos, 1 autotanque (boletín)",
  panel="<b>104,190 l de gasolina</b>; 2 detenidos", inst="SSPC (boletín leído)", nac="—", conf="★★★★☆",
  campo="hora no fijada", I=1, N=0, R=3, A=0,
  fechadas=["gob.mx/sspc (2-dic)"], estatus="Confirmado", arm=None,
  desl="Medios locales dicen «hidrocarburo» o «probable hidrocarburo» y atribuyen el cateo a la FGR (Diario Presente; Tabasco Hoy; La Nigua): mismo hecho. Sin ficha previa de Alvarado, Tabasco."),
 dict(id="ARG-163-016", estado="MX-SIN", region="Noroeste", color="verde", impacto="mediano", fecha="2026-12-02", hora="publicado el 2-dic a las 16:19; día del hecho no publicado", mu=0, he=0, cu=0, hk=16,
  ent="Sinaloa", mun="Mazatlán (carretera federal 15, km 33+450)", dia="PUBL. MIÉ 2-DIC; DÍA DEL HECHO NO PUBLICADO",
  fecha_txt="publicado el miércoles 2-dic; día del hecho no publicado",
  title="SINALOA · MAZATLÁN — 26,000 LITROS DE PRECURSOR PARA METANFETAMINA TRANSPORTADOS COMO «SOLVENTES»; DETENIDO EL CONDUCTOR",
  hecho="Carretera federal libre 15 Mazatlán–Culiacán, <code>KM 33+450</code>, puesto de atención ciudadana · comunicado SSPC del miércoles 2-DIC, 16:19 (leído); día del hecho no publicado · <b>26,000 litros</b> de una sustancia para drogas sintéticas en bidones sin etiquetado, declarados como solventes · <b>1 detenido</b>, conductor del tractocamión (comunicado)",
  panel="<b>26,000 l de precursor</b>; 1 detenido", inst="SSPC (comunicado leído)", nac="—", conf="★★★★☆",
  campo="día del hecho no publicado", I=1, N=0, R=2, A=0,
  fechadas=["Los Noticieristas (2026/12/2)", "Línea Directa (2026-12-03)"], estatus="Confirmado", arm=None,
  desl="Sin ficha previa de este punto. El Diez, Culiacán (8,307 kg de químicos, ARGOS 161) es otro aseguramiento."),
 dict(id="ARG-163-017", estado="MX-NAY", region="Occidente", color="verde", impacto="mediano", fecha="2026-12-02", hora="publicado el 2-dic a las 14:45; día del hecho no publicado", mu=0, he=0, cu=0, hk=14,
  ent="Nayarit", mun="Bahía de Banderas (Bucerías)", dia="PUBL. MIÉ 2-DIC; DÍA DEL HECHO NO PUBLICADO",
  fecha_txt="publicado el miércoles 2-dic; día del hecho no publicado",
  title="NAYARIT · BUCERÍAS — MARINA Y FGR DETIENEN A «TAGAYAS», PRESUNTO INTEGRANTE DE LA ESTRUCTURA DE «EL JARDINERO»",
  hecho="Bucerías, Bahía de Banderas · comunicado SSPC del miércoles 2-DIC, 14:45 (leído); día no publicado · Marina, FGR (AIC y FEMDO) y SSPC, <b>dos órdenes de cateo</b> · <b>1 detenido: Óscar «N», «Tagayas»</b>, señalado como tercer nivel de una estructura vinculada con Audias «N», «El Jardinero»; relacionado con fraude de tiempos compartidos, secuestro, extorsión y tráfico de armas (comunicado) · 1 inmueble asegurado; trasladado en aeronave de Marina a la Ciudad de México",
  panel="<b>«Tagayas» detenido</b> en dos cateos", inst="Semar · SSPC (comunicado leído)", nac="Infobae", conf="★★★★☆",
  campo="día del hecho no publicado", I=1, N=1, R=0, A=0,
  fechadas=["gob.mx/sspc (2-dic)"], estatus="Confirmado", arm=None,
  desl="Sin ficha previa de este detenido. Es otra estructura de la de «El Chino» (ARG-163-011)."),
 dict(id="ARG-163-018", estado="MX-CMX", region="Centro", color="verde", impacto="mediano", fecha="2026-12-02", hora="no fijada", mu=0, he=0, cu=0, hk=13,
  ent="Ciudad de México", mun="Coyoacán (av. del Imán)", dia="MIÉ 2-DIC, POR RUTA",
  fecha_txt="miércoles 2-dic, por ruta y listado de la FGJCDMX; hora no fijada",
  title="CIUDAD DE MÉXICO · COYOACÁN — DETIENEN A DAVID «N», «EL PISTACHE», PRESUNTO LÍDER DE LA UNIÓN TEPITO",
  hecho="Coyoacán · <code>AV. DEL IMÁN</code>, " + RES + " · miércoles 2-DIC (comunicado CS2026-425 en el listado de <code>fgjcdmx.gob.mx</code>, leído; cuerpo no legible) · <b>1 detenido: David «N», «El Pistache»</b>, presunto líder de «La Unión Tepito» (titular del comunicado) · El Heraldo de México 2026/12/2, MVS 2026/12/2",
  panel="<b>«El Pistache» detenido</b>", inst="FGJCDMX (listado leído)", nac="El Heraldo de México · MVS · Radio Fórmula · Publimetro", conf="★★★★☆",
  campo="hora y aseguramientos no leídos en el comunicado", I=1, N=4, R=1, A=0,
  fechadas=["El Heraldo de México (2026/12/2)", "MVS (2026/12/2)"], estatus="Confirmado", arm=None,
  desl="Sin ficha previa de este detenido."),
 dict(id="ARG-163-019", estado="MX-GRO", region="Sureste", color="verde", impacto="pequeno", fecha="2026-12-02", hora="comunicado del 2-dic a las 20:49", mu=0, he=0, cu=0, hk=20,
  ent="Guerrero", mun="Iguala (col. Centro)", dia="MIÉ 2-DIC, COMUNICADO",
  fecha_txt="miércoles 2-dic, comunicado",
  title="GUERRERO · IGUALA — TERCER DETENIDO POR EL HOMICIDIO DE UN CHOFER DEL TRANSPORTE PÚBLICO (CASO DE ARG-162-010)",
  hecho="Iguala · <code>COL. CENTRO</code> · miércoles 2-DIC (comunicado de la FGE Guerrero, 20:49, leído: «este 2 de diciembre») · orden de aprehensión cumplida por FGE, Defensa, GN y SSP Guerrero · <b>1 detenido: Alan «N»</b>, por homicidio calificado del chofer asesinado el 12-nov · suman 3 detenidos por el caso (comunicado)",
  panel="<b>3.er detenido</b> por el homicidio de un chofer (caso de ARG-162-010)", inst="FGE Guerrero (comunicado leído)", nac="—", conf="★★★★☆",
  campo="hora de la captura no publicada", I=1, N=0, R=0, A=0,
  fechadas=["fiscaliaguerrero.gob.mx (2026/12/02)"], estatus="Confirmado", arm=None,
  desl="Seguimiento de ARG-162-010 (2 detenidos, 30-nov): hecho nuevo, la captura del 2-dic. El comunicado ubica el homicidio en la col. Chapultepec; 162 publicó Las Américas II por el comunicado del 30: lugar contradicho entre comunicados."),
 dict(id="ARG-163-020", estado="MX-OAX", region="Sureste", color="verde", impacto="mediano", fecha="2026-12-02", hora="boletín del 2-dic a las 11:41; día de la detención no publicado", mu=0, he=0, cu=0, hk=11,
  ent="Oaxaca", mun="Juchitán de Zaragoza (1.ª sección, col. Centro)", dia="PUBL. MIÉ 2-DIC; DÍA DEL HECHO NO PUBLICADO",
  fecha_txt="publicado el miércoles 2-dic; día de la detención no publicado",
  title="OAXACA · JUCHITÁN — DETIENEN A «EL POLLO», SEGUNDO MANDO DE «LOS CROMOS», CON UN AR-15 Y 1,011 CARTUCHOS",
  hecho="Juchitán · <code>1.ª SECCIÓN, COL. CENTRO</code> · boletín 3,034 de la FGEO, miércoles 2-DIC 11:41 (leído); día no publicado · AEI de la Vicefiscalía del Istmo con SEMAR, DEFENSA, GN y Policía Estatal · <b>1 detenido, «El Pollo», 22 años</b>, segunda línea de mando de «Los Cromos» · <b>1 fusil AR-15 Colt sin matrícula</b> · <b>651 cartuchos 7.62 y 360 cartuchos 5.56: 1,011</b> · 52 dosis de cristal (boletín) · ARG-163-ARM-006",
  panel="<b>«El Pollo» detenido</b>: 1 AR-15 y 1,011 cartuchos", inst="FGE Oaxaca (boletín leído)", nac="—", conf="★★★★☆",
  campo="día de la detención no publicado", I=1, N=0, R=2, A=0,
  fechadas=["portal.fgeo.gob.mx (2-dic)"], estatus="Confirmado", arm="ARG-163-ARM-006",
  desl="«Los Cromos» en ARG-156-015 y -016 (7 detenidos, 19 y 21-nov): otras capturas de la misma célula."),
 # ======================= VILLANUEVA, ZACATECAS (añadidos tras la lectura del portal de la SSP de Zacatecas, 3-dic 06:55)
 dict(id="ARG-163-021", estado="MX-ZAC", region="Noreste", color="rojo", impacto="grande", fecha="2026-12-01", hora="«un par de horas» después de las ~06:30 (comunicado); hora aproximada", mu=0, he=1, cu=0, hk=8,
  ent="Zacatecas", mun="Villanueva (entrada a la comunidad El Chique)", dia="MAR 1-DIC, COMUNICADO; APERTURA",
  fecha_txt="martes 1-dic, por comunicado; «un par de horas» después de las ~06:30: hora aproximada",
  title="ZACATECAS · VILLANUEVA — ESTALLA UN SEGUNDO ARTEFACTO EXPLOSIVO A LA ENTRADA DE EL CHIQUE: LESIONADOS Y UNA PATRULLA DAÑADA",
  hecho="Villanueva · <code>ENTRADA A LA COMUNIDAD EL CHIQUE</code> · martes 1-DIC (comunicado de la SSP de Zacatecas, 1-dic 16:51, leído) · «un par de horas» después del primer estallido de las ~06:30 (comunicado): hora aproximada · " + AP + " · " + RET + " · <b>1 artefacto explosivo detonado</b> (🔴 ataque con explosivos) · <b>1 o 2 lesionados, fuera de peligro</b>: «una persona» y «dos persona» en el mismo comunicado; «dos heridos», por titular (Proceso 2026/12/1; Diario de Yucatán 2026/12/02; El Gráfico 2026/12/02); «un herido» (NX, titular sin fecha) · daños a una <b>patrulla de la Policía Vial Preventiva</b> y a una vagoneta (comunicado) · <b>11 casas dañadas</b> por las explosiones, por titular (La Silla Rota 2026/12/2); reparto por punto no fijado · municipio de El Chique: Villanueva (comunicado) o Tabasco (UnoTV, NX; sin fecha) · 1 detenido (ARG-163-022)",
  panel="<b>Segundo artefacto explosivo</b>: 1 o 2 lesionados, patrulla dañada", inst="SSP Zacatecas (comunicado leído)", nac="La Jornada · El Financiero · Infobae · Proceso", conf="★★★★☆",
  campo="lesionados contradichos (1 o 2); hora aproximada", I=1, N=9, R=2, A=1,
  fechadas=["ssp.zacatecas.gob.mx (1-dic 16:51)", "Proceso (2026/12/1)"], estatus="Confirmado", arm=None,
  desl="Villanueva figura por la agresión a la FRIZ del 27-nov (ventana de 160): otro hecho. El primer estallido del 1-dic (~06:30, cabecera) es de la ventana de 162: ARG-163-REC-001. «4.⁰ coche-bomba» en Zacatecas en 2026, por titular (La Razón 2026/12/02; Madison Intelligence, abierta): antecedentes no fichados, no se integran. «~200 kg de explosivo» y «36 inmuebles»: sin titular, no se publican."),
 dict(id="ARG-163-022", estado="MX-ZAC", region="Noreste", color="verde", impacto="pequeno", fecha="2026-12-01", hora="antes de las 16:51 (comunicado)", mu=0, he=0, cu=0, hk=16,
  ent="Zacatecas", mun="Villanueva", dia="MAR 1-DIC, COMUNICADO",
  fecha_txt="martes 1-dic, por comunicado de las 16:51",
  title="ZACATECAS · VILLANUEVA — DETIENEN A UN PROBABLE RESPONSABLE DE LAS EXPLOSIONES, IDENTIFICADO POR CÁMARAS",
  hecho="Villanueva · martes 1-DIC (comunicado de la SSP de Zacatecas, 16:51, leído) · " + AP + " · " + RET + " · instituciones federales y Mesa Estatal de Construcción de Paz · <b>1 detenido: Kevin Abel «N»</b>, identificado por cámaras de seguridad (comunicado) · alcance: una o las dos explosiones, contradicho (El Financiero 2026/12/01: «…de dos ataques»; Radio Fórmula 20261202: «…por explosión de coche bomba») · despliegue para localizar al resto de los responsables · FGJE Zacatecas integra las carpetas · " + NOD.replace("ningún detenido publicado", "armas no publicadas"),
  panel="<b>Kevin Abel «N» detenido</b> por las explosiones", inst="SSP Zacatecas (comunicado leído)", nac="El Financiero · Infobae · Radio Fórmula · El Informador", conf="★★★★☆",
  campo="alcance de la imputación contradicho", I=1, N=6, R=0, A=0,
  fechadas=["ssp.zacatecas.gob.mx (1-dic 16:51)", "El Financiero (2026/12/01)"], estatus="Confirmado", arm=None,
  desl="Delito y captura en la misma ventana: dos fichas (ARG-163-021 y esta). Sin ficha previa de este detenido."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
F = {
 "001": dict(tipo="autoridad", lug="Destacamento de la FGE en Ahuacatlán (resumen); bloqueos en la carretera Ahuacatlán–Santa María del Oro (comunicado), la autopista Tepic–Guadalajara cerca de Chapalilla y otros tramos (resumen)", cuando="Mar 1-dic · hora no fijada", vic="<b>Agentes de la FGE Nayarit</b> interceptados; lesionados no informados · <b>1 cuerpo calcinado</b> (titular) · un chofer de tráiler muerto (titular); posible identidad con el calcinado", agr="<b>Personal armado de la delincuencia organizada</b> (comunicado); célula atribuida al CJNG por medios", modus="Intercepción de agentes; tras la captura, <b>bloqueos con vehículos incendiados</b> para impedir el despliegue (comunicado); <b>31 vehículos calcinados</b> (titular); 48 afectados en total; 9 municipios (resumen)", armas="Armas de fuego (3 largas y 2 cortas aseguradas, ARG-163-ARM-001)", aut="Semar (Sector Naval de Boca de Chila) · FGE Nayarit · Policía Estatal · GN", rsv="saldo de bloqueos contradicho"),
 "002": dict(tipo="autoridad", lug="Comunidad de Tzanembolom, Chenalhó, Altos de Chiapas (resumen)", cuando="Mar 1-dic · hora no fijada", vic="<b>1 guardia estatal muerto</b> (titular); <b>2 policías heridos</b> (resumen)", agr="Hombres armados; disparos desde las montañas (resumen) · 1 presunto agresor abatido (titular: Milenio)", modus="<b>Agresión armada contra un operativo</b> de 800 elementos (titulares: Infobae 2026/12/01, «800 militares»; Resumen Latinoamericano 2026/12/02, «800 elementos de seguridad»; identidad con el operativo agredido, por resumen) que cumplía órdenes en Pantelhó y Tzanembolom (resumen)", armas="Arma de fuego; calibre no publicado", aut="Secretaría de Seguridad del Pueblo · FGE Chiapas · Ejército · GN", rsv="heridos por resumen"),
 "003": dict(tipo="homicidio", lug="Vivienda en San Miguel El Brete, cerca de Pueblo Nuevo, Irapuato", cuando="Mar 1-dic · ~22:00 (resumen)", vic="<b>3 muertas: bebé de 1 año, su madre adolescente y su abuela</b> (titular; edades por resumen) · <b>1 niña herida grave</b> (titular)", agr="<b>Comando armado</b> en 2 vehículos; huyó (resumen) · <b>0 detenidos</b>", modus="<b>Irrupción en el domicilio</b> cuando la familia se preparaba para dormir; disparos (resumen)", armas="Arma de fuego; calibre no publicado", aut="Fiscalía de Guanajuato: carpeta abierta (citada por medios)", rsv="hora y edades por resumen"),
 "004": dict(tipo="hallazgo", lug="Carretera Olinalá–Huamuxtitlán, crucero a la cabecera de Cualác, La Montaña (resumen)", cuando="Mar 1-dic · ~19:40 o ~20:00 (resumen); <b>día solo por resumen</b>", vic="<b>3 cuerpos: mujer de 50 años, su hijo (menor, por titular de Quadratín; 27 años por resumen) y la pareja de ella</b>, vecinos de Tlapa (resumen; edades por resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Tiro de gracia</b> (titular); <b>huellas de tortura</b> (resumen)", armas="Arma de fuego; calibre no publicado", aut="Policía estatal · FGE Guerrero (Semefo) (resumen)", rsv="día solo por resumen"),
 "005": dict(tipo="homicidio", lug="Afuera de una tienda de conveniencia, av. Insurgentes y calle 13 de Abril, frente al Registro Civil y la Fiscalía, col. Benito Juárez, Mazatlán (resumen)", cuando="Mar 1-dic · después de las 13:00 hora de Sinaloa, ~14:00 CDMX (resumen)", vic="<b>1 hombre muerto</b> (titular), ~25 años (resumen)", agr="<b>Sujetos armados en un vehículo</b> (resumen) · <b>0 detenidos</b>", modus="<b>Disparos desde un vehículo</b> en varias ocasiones (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "006": dict(tipo="homicidio", lug="Tienda en Zaragoza y Gabriel Leyva, col. Gabriel Leyva (Ciudad Perdida), Mazatlán (resumen)", cuando="Mar 1-dic · tarde o noche (resumen, contradicho)", vic="<b>1 hombre muerto</b> (titular), poco más de 30 años (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque dentro de la tienda</b> mientras compraba (titular y resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora contradicha"),
 "007": dict(tipo="homicidio", lug="Bazar de San Buenaventura, Ixtapaluca", cuando="Mar 1-dic · ~23:00 (resumen)", vic="<b>1 hombre muerto</b> y <b>1 mujer herida</b> (titular); posible policía de franco (resumen, sin confirmar)", agr="1 detenido (resumen)", modus="Ataque a balazos en el bazar (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora y detenido por resumen"),
 "008": dict(tipo="homicidio", lug="Calle Luis G. Monzón, col. Gustavo Díaz Ordaz, sur de Culiacán (resumen)", cuando="Mié 2-dic · reporte minutos antes de las 17:30 hora de Sinaloa, ~18:30 CDMX (resumen)", vic="<b>1 hombre de 65 años muerto</b>, sentado en su domicilio (titular)", agr="<b>Motociclistas</b> (titular: Los Noticieristas); huyeron · <b>0 detenidos</b>", modus="Disparos desde la motocicleta; 6 o 7 impactos (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "009": dict(tipo="homicidio", lug="San Agustín, Ecatepec", cuando="Mié 2-dic · hora no fijada", vic="<b>1 hombre muerto</b>, lavador de autos (titular)", agr="1 detenido de 23 años (resumen)", modus="Agresión tras una riña (resumen)", armas="No publicadas", aut="—", rsv="mecánica por resumen"),
 "010": dict(tipo="homicidio", lug="Taller mecánico en Mata Tenatito, Omealca (resumen)", cuando="Mié 2-dic · mañana (resumen)", vic="<b>1 hombre muerto</b>, mecánico (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Disparos</b> dentro de su taller (titular) o en motocicleta (N+): contradicho", armas="Arma de fuego; calibre no publicado", aut="—", rsv="mecánica contradicha"),
 "011": dict(tipo="detencion", lug="Ahuacatlán; localidad Heriberto Jara (resumen)", cuando="Mar 1-dic · hora no fijada (detención ~8:17, huso no dicho, resumen)", vic="—", agr="<b>3 detenidos</b>: Carlos Alberto «N», «El Chino», presunto tercer nivel de la célula, Carlos Manuel «N» y Silvano «N» (comunicado); 4 según el boletín federal", modus="Apoyo naval a la FGE tras la intercepción de sus agentes (comunicado)", armas="<b>3 armas largas y 2 cortas</b>, 2 vehículos, equipo de comunicación y táctico (comunicado)", aut="Semar · FGE Nayarit · SSPC · GN", rsv="detenidos 3 o 4"),
 "012": dict(tipo="detencion", lug="Chenalhó y Pantelhó, Altos de Chiapas", cuando="Mar 1-dic · hora no fijada", vic="—", agr="<b>5 detenidos</b> (titular) u 8 con 3 funcionarios municipales (resumen); José «N», «La Sombra» o «El Diablo», presunto autor material del homicidio del guardia (resumen)", modus="Detenciones durante el operativo agredido (ARG-163-002)", armas="No publicadas", aut="Secretaría de Seguridad del Pueblo · FGE Chiapas · Ejército · GN", rsv="cifra de medios, sin comunicado"),
 "013": dict(tipo="detencion", lug="Océano Pacífico, 160 millas náuticas (296 km) al SO de Lázaro Cárdenas", cuando="Mar 1-dic (boletín federal) · hora no publicada", vic="—", agr="Ningún detenido publicado", modus="<b>64 bultos</b> localizados en patrullaje marítimo: 61 de ~47 kg y 3 de ~25 kg; <b>~2,942 kg</b> de presunta cocaína (comunicado)", armas="—", aut="Semar (Octava Región Naval) · FGR · SSPC", rsv="peso ministerial pendiente"),
 "014": dict(tipo="rescate", lug="Inmueble en el barrio de Santa María Xixitla, San Pedro Cholula", cuando="Mar 1-dic (boletín federal) · hora no publicada", vic="<b>343 migrantes rescatados</b> (boletín)", agr="<b>12 detenidos, 3 de ellos extranjeros</b> (boletín)", modus="Cateo; resguardo de migrantes en un inmueble; 1 tractocamión y 4 vehículos asegurados (boletín)", armas="—", aut="FGR · GN · Ejército · SSPC", rsv="cifras contradichas por medios"),
 "015": dict(tipo="detencion", lug="Inmueble en la localidad Alvarado, Villahermosa (boletín); ranchería Alvarado Guardacosta (medios)", cuando="Mar 1-dic (boletín federal) · hora no publicada", vic="—", agr="<b>2 detenidos</b> (boletín)", modus="<b>Almacenamiento de hidrocarburo</b>: <b>104,190 l de gasolina</b>, 21 frac tank, maquinaria pesada y 1 autotanque (boletín)", armas="—", aut="GN · FGR · SSPC", rsv="producto contradicho"),
 "016": dict(tipo="detencion", lug="Puesto de atención ciudadana, carretera federal libre 15 Mazatlán–Culiacán, km 33+450", cuando="Comunicado mié 2-dic · 16:19 · día del hecho no publicado", vic="—", agr="<b>1 detenido</b>, conductor del tractocamión (comunicado)", modus="<b>26,000 l de precursor</b> para drogas sintéticas en bidones sin etiquetado, <b>declarados como solventes</b> (comunicado)", armas="—", aut="SSPC · Defensa · Marina · GN · FGR", rsv="día del hecho no publicado"),
 "017": dict(tipo="detencion", lug="Inmediaciones de Bucerías, Bahía de Banderas", cuando="Comunicado mié 2-dic · 14:45 · día de la captura no publicado", vic="—", agr="<b>1 detenido: Óscar «N», «Tagayas»</b>, tercer nivel de una estructura vinculada con «El Jardinero» (comunicado)", modus="<b>Dos órdenes de cateo</b>; inmueble asegurado; traslado aéreo a la Ciudad de México (comunicado)", armas="—", aut="Semar · FGR (AIC, FEMDO) · SSPC", rsv="día no publicado"),
 "018": dict(tipo="detencion", lug="Av. del Imán, Coyoacán (resumen)", cuando="Mié 2-dic · hora no fijada", vic="—", agr="<b>1 detenido: David «N», «El Pistache»</b>, presunto líder de «La Unión Tepito» (comunicado, titular)", modus="Captura (cuerpo del comunicado no leído)", armas="No leídas", aut="FGJCDMX", rsv="cuerpo del comunicado no leído"),
 "019": dict(tipo="detencion", lug="Col. Centro, Iguala", cuando="Mié 2-dic · comunicado 20:49", vic="Chofer del transporte público asesinado el 12-nov en la col. Chapultepec (comunicado)", agr="<b>1 detenido: Alan «N»</b>; suman 3 por el caso (comunicado)", modus="Tres hombres en <b>dos motocicletas</b> interceptan la unidad y disparan (comunicado)", armas="Arma de fuego", aut="FGE Guerrero · Defensa · GN · SSP Guerrero", rsv="lugar del homicidio contradicho"),
 "020": dict(tipo="detencion", lug="Calles de la 1.ª sección de la col. Centro, Juchitán", cuando="Boletín mié 2-dic · 11:41 · día de la detención no publicado", vic="—", agr="<b>1 detenido: «El Pollo», 22 años</b>, segunda línea de mando de «Los Cromos»; asignaba encomiendas a sicarios y extorsionadores (boletín)", modus="Recorridos e investigación de la AEI (boletín)", armas="<b>1 fusil AR-15 Colt sin matrícula</b> · <b>651 cartuchos 7.62 y 360 cartuchos 5.56</b> (boletín)", aut="FGE Oaxaca · SEMAR · DEFENSA · GN · Policía Estatal", rsv="día no publicado"),
 "021": dict(tipo="explosivo", lug="Entrada a la comunidad El Chique, Villanueva (comunicado)", cuando="Mar 1-dic · «un par de horas» después de las ~06:30 (comunicado); hora aproximada", vic="<b>1 o 2 lesionados</b>, fuera de peligro (comunicado contradictorio; «dos heridos», titulares)", agr="No identificados; <b>1 detenido</b> (ARG-163-022)", modus="<b>Artefacto explosivo detonado</b> a la entrada de la comunidad; segundo estallido del día en el municipio (comunicado)", armas="<b>Artefacto explosivo</b>; tipo y carga no publicados (peritajes de la FGJE)", aut="SSP Zacatecas · Mesa Estatal de Construcción de Paz · FGJE Zacatecas", rsv="lesionados y municipio contradichos"),
 "022": dict(tipo="detencion", lug="Villanueva (comunicado)", cuando="Mar 1-dic · antes de las 16:51 (comunicado)", vic="—", agr="<b>1 detenido: Kevin Abel «N»</b>, identificado por cámaras de seguridad (comunicado); alcance: una o dos explosiones, contradicho", modus="Captura tras revisar cámaras de la zona; búsqueda del resto de los responsables (comunicado)", armas="No publicadas", aut="Instituciones federales · Mesa Estatal de Construcción de Paz · SSP Zacatecas", rsv="alcance de la imputación contradicho"),
 "REC-001": dict(tipo="explosivo", lug="Entrada a la cabecera municipal de Villanueva (comunicado)", cuando="Mar 1-dic · <b>~06:30</b> (comunicado) · ventana de ARGOS 162", vic="Sin lesionados informados en este punto; <b>varios inmuebles dañados</b> (comunicado); 11 casas en total por las explosiones (titular)", agr="No identificados; 1 detenido, alcance contradicho (ARG-163-022)", modus="<b>Artefactos explosivos colocados en un vehículo gris</b> (comunicado): coche bomba", armas="<b>Artefactos explosivos</b>; tipo no publicado", aut="SSP Zacatecas · FGJE Zacatecas", rsv="hora aproximada"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

SEN = [
 dict(id="ARG-163-SEN-001", fis="FGE Oaxaca · boletín 3,033 del 2-dic 08:00 (leído)", ent="Oaxaca · Santa Cruz Xoxocotlán (col. Mi Ranchito)", delito="Violación tumultuaria y homicidio calificado con premeditación y ventaja contra una adolescente (hechos del 8-may-2011)", n=3, pena="70 años a cada uno; 210 en conjunto (boletín)", multa="multa individual; monto no publicado", rep="89,586 pesos (daño material; total o por sentenciado, no especificado)", tipo="Sentencia condenatoria del 15-dic-2025, confirmada en segunda instancia el 18-nov-2026 (toca penal 07/2026)", firme="<b>firme</b> (boletín)"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (1, 3)

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = [
 dict(id="ARG-163-REC-001", estado="MX-ZAC", region="Noreste", fecha="2026-12-01", hora="~06:30 (comunicado)", orig="ARGOS 162", col_orig="rojo", mu=0, he=0, cu=0,
  ent="Zacatecas", mun="Villanueva (entrada a la cabecera)", dia="MAR 1-DIC, ~06:30, COMUNICADO",
  fecha_txt="martes 1-dic, ~06:30, por comunicado: ventana de ARGOS 162",
  title="ZACATECAS · VILLANUEVA — ESTALLAN ARTEFACTOS EXPLOSIVOS COLOCADOS EN UN VEHÍCULO A LA ENTRADA DE LA CABECERA: INMUEBLES DAÑADOS",
  hecho="<code>VENTANA DE ORIGEN: ARGOS 162</code> (~06:30 del 1, por comunicado; ARGOS 162 cerró a las 08:11 del 1 sin este hecho) · Villanueva · <code>ENTRADA A LA CABECERA MUNICIPAL</code> · <b>artefactos explosivos colocados en un vehículo gris</b> (comunicado de la SSP de Zacatecas, 1-dic 16:51, leído) (🔴 ataque con explosivos) · <b>varios inmuebles dañados</b>: fracturas, puertas y ventanas rotas (comunicado) · «Estalla un auto con explosivos en Villanueva, Zacatecas; no reportan muertos», por titular (La Jornada 2026/12/01) · número de artefactos en este punto no fijado (comunicado: «los artefactos») · 1 detenido, alcance contradicho (ARG-163-022) · no entra en los totales de este corte",
  panel="<b>Vehículo con explosivos</b>: inmuebles dañados", inst="SSP Zacatecas (comunicado leído)", nac="La Jornada · El Financiero · Infobae · Proceso",
  conf="★★★★☆", campo="hora aproximada (~06:30, comunicado)", I=1, N=9, R=2, A=1,
  fechadas=["ssp.zacatecas.gob.mx (1-dic 16:51)", "La Jornada (2026/12/01)"], estatus="Confirmado",
  desl="No figura en ARGOS 162. Segundo estallido del mismo día: ARG-163-021."),
]
for r in R:
    r["F"] = F["REC-001"] if r["id"].endswith("REC-001") else None
for r in R:
    r["color"] = "rec"; r["impacto"] = "grande" if r["col_orig"] == "rojo" else "mediano"

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
BF1 = "gob.mx/sspc, «El Gabinete de Seguridad del Gobierno de México informa acciones relevantes del 1 de diciembre de 2026», publicado el 2-dic 09:31 (leído)"
BF30 = "gob.mx/sspc, «…acciones relevantes del 30 de noviembre de 2026», publicado el 1-dic 09:11 (leído)"
D1 = "mar 1-dic, boletín · hora no publicada · <code>APERTURA — SI ES ANTERIOR A LAS 08:11 DEL 1, PASA A ARGOS 162</code>"
D30 = "30-nov, boletín · " + EAP
def A(i, est, reg, ent, mun, c, corp, nota, fecha="2026-12-01", ftxt=D1, nd=None, ficha=None, fuentes=None, color="verde"):
    d = dict(id=f"ARG-163-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf="Medio", nota=nota, integra=True, ficha=ficha or f"ARG-163-ARM-{i:03d}", fuentes=fuentes or [BF1])
    if nd: d["nd"] = nd
    return d
ARM = [
 A(1, "MX-NAY", "Occidente", "Nayarit", "Ahuacatlán", [2, 3, 0, 0, 0, 0, 0, 0, 0, 3], "Semar, FGE Nayarit, SSPC y GN",
   "comunicado Semar/SSPC del 2-dic (3 largas, 2 cortas, 3 detenidos) y renglón del boletín (5 armas, 4 detenidos): una sola vez; se cuentan 3 detenidos, la cifra desglosada",
   ficha="ARG-163-011", color="rojo",
   fuentes=["gob.mx/sspc, «Marina y FGE Nayarit… detienen a Carlos Alberto “N”, alias “El Chino”, en Ahuacatlán, Nayarit», 2-dic (leído)", BF1]),
 A(2, "MX-JAL", "Occidente", "Jalisco", "Guadalajara", [0, 1, 0, 0, 62, 1, 0, 0, 0, 1], "FGR, SSPC y Ejército",
   "fuente oficial única; 1 vehículo, 3 teléfonos y dosis"),
 A(3, "MX-SIN", "Noroeste", "Sinaloa", "Concordia (Malpica, 2 campamentos)", [0, 1, 0, 0, 1656, 50, 0, 0, 0, 0], "Ejército",
   "fuente oficial única; campamentos inhabilitados; 5 chalecos, 9 mochilas tácticas, 4 antenas de radio"),
 A(4, "MX-VER", "Golfo", "Veracruz", "Mecatlán (col. Centro)", [1, 0, 0, 0, 10, 1, 0, 0, 0, 0], "GN, Ejército, Fiscalía y Policía Estatal (cateo)",
   "fuente oficial única; 113 kg de metanfetamina y 110 kg de marihuana; 6 chalecos"),
 A(5, "MX-VER", "Golfo", "Veracruz", "Yanga (col. Del Cerrito)", [5, 0, 0, 0, 0, 4, 0, 0, 0, 2], "Marina, Fiscalía y Policía Estatal (cateo)",
   "fuente oficial única; «diversos cartuchos»: " + CND + "; 14 celulares", nd=[4]),
 A(6, "MX-OAX", "Sureste", "Oaxaca", "Juchitán de Zaragoza (col. Centro)", [0, 1, 0, 0, 1011, 0, 0, 0, 0, 1], "FGE Oaxaca (AEI) con SEMAR, DEFENSA, GN y Policía Estatal",
   "boletín 3,034 (2-dic 11:41, leído); 651 cartuchos 7.62 y 360 cartuchos 5.56, suma del boletín; día de la detención no publicado",
   fecha="2026-12-02", ftxt="publicado mié 2-dic · día no publicado", ficha="ARG-163-020",
   fuentes=["portal.fgeo.gob.mx, boletín 3,034, 2-dic 11:41 (leído)"]),
 A(7, "MX-CHP", "Sureste", "Chiapas", "Jiquipilas (col. Santa Cruz)", [0, 4, 0, 0, 59, 4, 0, 0, 0, 4], "GN y Policía Estatal",
   "fuente oficial única; un menor entre los detenidos; 80 dosis de metanfetamina", fecha="2026-11-30", ftxt=D30, fuentes=[BF30]),
 A(8, "MX-CHH", "Noroeste", "Chihuahua", "Juan Aldama (El Morrión)", [0, 4, 0, 0, 1680, 43, 0, 0, 0, 0], "Ejército, Fiscalía y Policía Estatal",
   "fuente oficial única; 4 chalecos, 2 placas balísticas, 4 radios, 2 vehículos", fecha="2026-11-30", ftxt=D30, fuentes=[BF30]),
 A(9, "MX-MIC", "Occidente", "Michoacán", "Arteaga (Linda Vista)", [0, 6, 0, 0, 1195, 38, 0, 0, 0, 0], "Ejército y GN (reconocimientos)",
   "fuente oficial única; «una ametralladora» contada en largas con las otras 5; 6 chalecos", fecha="2026-11-30", ftxt=D30, fuentes=[BF30]),
 A(10, "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. San Marcos)", [1, 0, 0, 0, 7, 0, 0, 0, 0, 1], "Marina",
   "fuente oficial única; 1 vehículo · " + PD + ": coincide con ARG-161-018 (San Marcos, 30-nov, 1 detenida tras el ataque a agentes) en fecha, municipio, colonia y número de detenidos; corporación distinta (Marina frente a FGE)", fecha="2026-11-30", ftxt=D30, fuentes=[BF30]),
 A(11, "MX-VER", "Golfo", "Veracruz", "Mecatlán (col. Francisco I. Madero)", [0, 0, 0, 5, 0, 0, 0, 0, 0, 0], "Ejército, Marina, GN, Fiscalía y Policía Estatal (2 cateos)",
   "fuente oficial única; <b>5 morteros artesanales</b> en «especial»; el resumen del boletín añade «tres objetos explosivos» que el renglón estatal no repite: " + CND + ", no se integran; 4 kg de cristal y 245 kg de marihuana", fecha="2026-11-30", ftxt=D30, fuentes=[BF30]),
 A(12, "MX-OAX", "Sureste", "Oaxaca", "Santa María Colotepec (col. Marinero)", [1, 0, 0, 0, 0, 0, 0, 0, 0, 4], "FGE Oaxaca (AEI) y Fiscalía de Chiapas",
   "boletín 3,030 (1-dic 11:30, leído; fechado el 27-nov); pistola Glock 9 mm «abastecida con cartuchos»: " + CND + "; 4 detenidos por orden de Chiapas", fecha="2026-11-27", ftxt="27-nov, boletín · " + EAP, nd=[4],
   fuentes=["portal.fgeo.gob.mx, boletín 3,030, 1-dic 11:30 (leído)"]),
]
for a in ARM:
    if a["id"] == "ARG-163-ARM-010": a["integra"] = False
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-163-011", "Nayarit", "Ahuacatlán", "4 detenidos · 9 vehículos · 8 armas", "Ejército, citado por ntv (2026/12/02); cifras por resumen; mismo operativo"),
 ("visto, sin ficha", "Guerrero", "Tecoanapa", "9 detenidos · 7 armas largas · 1 corta · 13 cargadores · 302 cartuchos · 10 explosivos artesanales", "Quadratín Guerrero y Bajo Palabra («Detienen a nueve personas con armas y explosivos artesanales en Tecoanapa»); sin fecha en la ruta; día 2-dic y cifras por resumen"),
 ("visto, sin ficha", "Sinaloa", "El Rosario y El Habal (Mazatlán)", "3 artefactos explosivos improvisados destruidos · armas sin cifra", "Los Noticieristas (2026/12/2: «Aseguran armas y destruyen explosivos improvisados en el sur de Sinaloa»); Marina; cifra por resumen"),
 ("visto, sin ficha", "Tabasco", "Centro", "1 revólver · 2 detenidos", "Diario de Tabasco (2026/12/02: «Caen pareja con droga, un revólver y dos vehículos en Centro…»); día del hecho no fijado"),
]


TOT = [sum(a["c"][i] for a in ARM if a["integra"]) for i in range(10)]
ARMAS = TOT[0] + TOT[1] + TOT[2]  # los morteros artesanales («especial») no se cuentan como armas
ND = [True] * 10 if not any(a["integra"] for a in ARM) else [all(i in a.get("nd", []) for a in ARM if a["integra"]) for i in range(10)]
def tv(i, f=str): return "n/d" if ND[i] else f(TOT[i])
cnt = {k: sum(1 for e in E if e["color"] == k) for k in ("rojo", "amarillo", "verde")}
cnt_rec = {k: sum(1 for r in R if r["col_orig"] == k) for k in ("rojo", "amarillo", "verde")}
ENT = sorted(set(e["estado"] for e in E))
MU = sum(e["mu"] for e in E); HE = sum(e["he"] for e in E); CU = sum(e["cu"] for e in E)
NFR = sum(1 for e in E if "FRONTERA DE VENTANA" in e["hecho"])
NAP = sum(1 for e in E if "DÍA DE APERTURA" in e["hecho"])
NRET = sum(1 for e in E if "SE RETIRA DE ESTE TOTAL" in e["hecho"])
HORAS = 46 + 17 / 60
DENS = f"{len(E) / HORAS:.2f}".replace(".", ",")
RPH = f"{cnt['rojo'] / HORAS:.2f}".replace(".", ",")
ENT_ROJO = sorted(set(e["estado"] for e in E if e["color"] == "rojo"))
RREG = {g: sum(1 for e in E if e["color"] == "rojo" and e["region"] == g) for g in ("Noroeste", "Noreste", "Occidente", "Centro", "Golfo", "Sureste")}
AREG = {}
for a in [a for a in ARM if a["integra"]]:
    g = AREG.setdefault(a["region"], [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
EAPN = sum(sum(a["c"][:3]) for a in ARM if a["integra"] and "EVENTO ANTERIOR" in a["fecha_txt"])
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert TOT == [9, 20, 0, 5, 5673, 141, 0, 0, 0, 15] and ARMAS == 29, (TOT, ND)
assert EAPN == 15, EAPN
assert AREG == {"Occidente": [12, 1257, 39, 4], "Noroeste": [5, 3336, 93, 0], "Golfo": [6, 10, 5, 2], "Sureste": [6, 1070, 4, 9]}, AREG
assert cnt == {"rojo": 5, "amarillo": 6, "verde": 11}, cnt
assert cnt_rec == {"rojo": 1, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (10, 5, 4), (MU, HE, CU)
assert DENS == "0,48" and RPH == "0,11", (DENS, RPH)
assert (NAP, NFR, NRET) == (9, 0, 10), (NAP, NFR, NRET)
assert len(ENT) == 13 and len(ENT_ROJO) == 5, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 0, "Noreste": 1, "Occidente": 2, "Centro": 0, "Golfo": 0, "Sureste": 2}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-163-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-01" <= x["fecha"] <= "2026-12-03", x["id"]
    assert x["conf"] != "★★★☆☆" or len(x["fechadas"]) + (x["I"] + x["N"] + x["R"]) >= 2, x["id"]
    assert x["conf"] != "★★★★☆" or x["I"] >= 1, x["id"]
    assert x["conf"] != "★★☆☆☆" or "FUENTE ÚNICA" in x["desl"] or x["N"] + x["R"] <= 1, x["id"]

def fmt(n): return f"{n:,}"

# Iconos de trazo monocromo (heredan currentColor): mismo criterio que la taxonomía de armamento.
_P = {
 "lug": '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2"/>',
 "cuando": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "vic": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "agr": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>',
 "modus": '<path d="M4 6h16M4 12h11M4 18h7"/>',
 "armas": '<path d="M3 9h15v3h-4l-1 2h-2l-1 6H6l1-8H3z"/><path d="M18 10h3"/>',
 "aut": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>',
 "homicidio": '<path d="M12 3v18M7 8h10"/>',
 "autoridad": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "hallazgo": '<path d="M6 21V10a6 6 0 0 1 12 0v11M4 21h16M12 9v5M10 11h4"/>',
 "agresion": '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
 "detencion": '<circle cx="8" cy="12" r="3.5"/><circle cx="16" cy="12" r="3.5"/><path d="M11.5 12h1"/>',
 "rescate": '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
 "explosivo": '<path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M5 19l3-3M16 8l3-3"/><circle cx="12" cy="12" r="3"/>',
 "hechos": '<path d="M8 6h13M8 12h13M8 18h13M3 6h1M3 12h1M3 18h1"/>',
 "muertos": '<path d="M12 3v18M7 8h10"/>',
 "heridos": '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
 "cuerpos": '<path d="M6 21V10a6 6 0 0 1 12 0v11M4 21h16M12 9v5M10 11h4"/>',
 "recup": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5"/>',
 "entidades": '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2"/>',
 "detenidos": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "sentencia": '<path d="M5 21h14M12 3v14M6 8l6-5 6 5M4 13l2-5 2 5a2 2 0 0 1-4 0zM16 13l2-5 2 5a2 2 0 0 1-4 0z"/>',
}
def svg(k, w=14):
    return f'<svg class="ico" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-2px;flex:none;">{_P[k]}</svg>'
TIPO_TXT = {"homicidio": "Homicidio", "autoridad": "Agresión a autoridad", "hallazgo": "Hallazgo de cuerpos", "agresion": "Agresión armada", "detencion": "Detención", "rescate": "Localización de víctimas", "explosivo": "Ataque con explosivos"}
CAMPOS = [("lug", "LUGAR"), ("cuando", "CUÁNDO"), ("vic", "VÍCTIMAS"), ("agr", "AGRESORES"), ("modus", "MODUS"), ("armas", "ARMAS"), ("aut", "AUTORIDAD")]

def ficha(e, rec=False):
    cls, lab = FLAG[e["color"]]
    f = e["F"]
    filas = "".join(
        f'<div style="display:flex;gap:8px;padding:3px 0;border-bottom:1px dotted rgba(127,200,230,.18);">'
        f'<span style="display:flex;align-items:center;gap:5px;min-width:92px;color:#5fd3f3;font-size:9.5px;letter-spacing:.08em;">{svg(k)}{lbl}</span>'
        f'<span style="flex:1;">{f[k]}</span></div>'
        for k, lbl in CAMPOS if f.get(k) and f[k] != "—")
    marcas = []
    if "DÍA DE APERTURA" in e["hecho"]: marcas.append("apertura sin hora")
    if "FRONTERA DE VENTANA" in e["hecho"]: marcas.append("frontera de ventana")
    if RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 08:11 del 1, pasa a ARGOS 162")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: día solo por resumen")
    if "POSIBLE DUPLICIDAD" in e["desl"]: marcas.append("posible duplicidad")
    fech = " · ".join(e["fechadas"][:2]) if e["fechadas"] else "ninguna"
    mk = (" · ⚠ " + "; ".join(marcas)) if marcas else ""
    return f'''  <div class="nota" id="{e["id"]}">
    <div class="nota-header"><h3>{svg(f["tipo"], 16)} {e["title"]}</h3><span class="risk-flag {cls}">{lab}</span></div>
    <div class="nota-body">
      <div class="apartado"><span class="k">HECHO</span>
        {filas}
      </div>
      <div class="apartado"><span class="k">TRAZABILIDAD</span>
        <span class="muted-note"><code>{e["id"]}</code> · {ESTR[e["conf"]]} {e["conf"]} · Fuentes: {e["I"]} instit. · {e["N"]} nac. · {e["R"]} reg. · {e["A"]} abiertas · con fecha: {fech} · {e.get("estatus", "Parcialmente corroborado")} · reserva: {f["rsv"]}{mk} · consulta {CONSULTA[-5:]} · detalle en el archivo de fuentes</span>
      </div>
    </div>
  </div>
'''

def footer():
    return f'''  <footer class="footbar">
    <span>Versión 3.0</span>
    <span>Fecha: {FECHA} · Hora: {HORA} (CDMX)</span>
    <span>Corte: Matutino</span>
    <span>ARGOS N.° {NUM}</span>
    <span class="uso">USO INSTITUCIONAL</span>
  </footer>
'''

def page(title, body):
    return f'<section class="page">\n  <div class="section-head"><h2 style="font-size:14px;">{title}</h2></div>\n\n{body}\n{footer()}</section>\n'

def prow(e, rec=False):
    mun = e["mun"]
    dia = e["dia"] if not rec else "VENTANA " + e["orig"]
    sem = SEM[e["color"]] if not rec else SEM[e["col_orig"]] + ' <span class="muted-note">(en su ventana)</span>'
    st = ' style="opacity:.72;"' if rec else ""
    return f'      <tr{st}><td><b>{e["ent"]}</b><br>{mun}<br><span class="muted-note">{dia}</span></td><td>{svg(e["F"]["tipo"])} <span class="muted-note">{TIPO_TXT[e["F"]["tipo"]]}</span><br>{e["panel"]}</td><td>{sem}</td><td>{e["inst"]}</td><td>{e["nac"]}</td><td>{e["conf"]}</td><td><a href="#{e["id"]}"><code>{e["id"]}</code></a></td></tr>'

def strip(s): return H.unescape(re.sub(r"<[^>]+>", "", s))

def ev_json(e):
    return {"id": e["id"], "estado": e["estado"], "region": e["region"], "color": e["color"], "impacto": e["impacto"],
            "hecho": strip(e["hecho"]), "fuentes": e["fechadas"] or ["Fuentes regionales sin fecha en la ruta"],
            "confianza": e["conf"], "fecha": e["fecha"], "hora": e["hora"] + (" · día solo por resumen" if "DÍA SOLO POR RESUMEN" in e.get("fecha_txt", "") else "") + (" · fecha de publicación; día del hecho no fijado" if e.get("dia", "").startswith("PUBL") else "")}

def arm_json(a):
    c = [("n/d" if i in a.get("nd", []) else v) for i, v in enumerate(a["c"])]
    return {"id": a["id"], "estado": a["estado"], "region": a["region"], "color": a["color"], "impacto": "grande" if sum(a["c"]) > 30 else "mediano",
            "hecho": f'{a["mun"]}, {a["ent"]}: {c[0]} cortas, {c[1]} largas, {c[2]} sin categoría, {c[3]} especial, {c[4]} cartuchos, {c[5]} cargadores, {c[6]} granadas, {c[7]} AEI, {c[8]} explosivos, {c[9]} detenidos. {a["corp"]}. {a["nota"]}. Ficha: {a["ficha"]}. Confianza {a["conf"]}',
            "fuentes": a["fuentes"], "confianza": a["conf"], "fecha": a["fecha"], "hora": a["hora"]}




# ================================================================= PÁGINAS
tpl = open(sys.argv[1], encoding="utf-8").read()
head = tpl[:tpl.index("<body>") + len("<body>")] + "\n"
head = head.replace("<title>ARGOS 162 — Reporte Nacional de Seguridad — 2026-12-01</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
assert f"<title>ARGOS {NUM}" in head
script = tpl[tpl.index("<script>"):tpl.index("</script>") + len("</script>")]
tail = tpl[tpl.index("</script>") + len("</script>"):]

port = f'''<section class="page">
  <header class="masthead">
    <div class="brand">
      <div class="argos-num"><span class="w">ARGOS</span><span class="n">{NUM}</span></div>
      <div class="sub">SISTEMA DE INTELIGENCIA CRIMINAL TRAZABLE</div>
    </div>
    <div class="titles">
      <h1>REPORTE NACIONAL DE SEGURIDAD</h1>
      <h2>REPORTE DIARIO DE INTELIGENCIA CRIMINAL</h2>
      <div class="motto">INVESTIGACIONES, BÚSQUEDA Y VERDAD</div>
    </div>
    <div class="corte">
      CORTE INFORMATIVO<br>
      <b>Fecha:</b> {FECHA}<br>
      <b>Hora:</b> {HORA} (CDMX)
    </div>
  </header>

  <div class="cover-visuals">
    <div class="panel">
      <div class="panel-title"><span>RADAR CENTRAL</span><span>EN VIVO</span></div>
      <div class="radar-box" id="argos-radar"></div>
      <div class="radar-stats" id="argos-radar-stats"><div>🔴 Alto impacto<br><b>{cnt["rojo"]}</b></div><div>🟡 Violencia operativa<br><b>{cnt["amarillo"]}</b></div><div>🟢 Acciones institucionales<br><b>{cnt["verde"]}</b></div></div>
    </div>
    <div class="panel">
      <div class="panel-title"><span>MAPA NACIONAL — FOCOS DEL CORTE</span><span>GIS POR ENTIDAD</span></div>
      <div class="map-box" id="argos-map"></div>
      <div class="map-caption">Pase el cursor sobre un estado.</div>
    </div>
  </div>

  <div class="section-head">SEMÁFORO ARGOS</div>
  <div class="semaforo">
    <div class="sem-item alto"><span class="dot"></span><span class="lbl">🔴 ROJO — ALTO IMPACTO</span><div class="val">{cnt["rojo"]} evento{"" if cnt["rojo"] == 1 else "s"}</div></div>
    <div class="sem-item medio"><span class="dot"></span><span class="lbl">🟡 AMARILLO — VIOLENCIA OPERATIVA</span><div class="val">{cnt["amarillo"]} evento{"" if cnt["amarillo"] == 1 else "s"}</div></div>
    <div class="sem-item bajo"><span class="dot"></span><span class="lbl">🟢 VERDE — ACCIONES INSTITUCIONALES</span><div class="val">{cnt["verde"]} evento{"" if cnt["verde"] == 1 else "s"}</div></div>
  </div>

  <div class="alerta contexto">
    <div class="flag">LO QUE DEBE HACER EL MANDO</div>
    <p>
      <b>1. SOLICITE A LA FISCALÍA DE NAYARIT EL PARTE CON HORA DE LA INTERCEPCIÓN DE SUS AGENTES Y EL SALDO OFICIAL DE LOS BLOQUEOS: VÍCTIMAS, VEHÍCULOS Y MUNICIPIOS</b> (ARG-163-001).
      <br><b>2. SOLICITE A LA FISCALÍA DE CHIAPAS EL PARTE DE LA AGRESIÓN EN TZANEMBOLOM, EL ESTADO DE LOS DOS POLICÍAS HERIDOS Y LA SITUACIÓN JURÍDICA DE LOS CINCO DETENIDOS</b> (ARG-163-002 Y -012).
      <br><b>3. SOLICITE A LA FISCALÍA DE GUANAJUATO EL INFORME BALÍSTICO DEL ATAQUE DE SAN MIGUEL EL BRETE Y SU COTEJO CON LOS DEMÁS ATAQUES ARMADOS DE IRAPUATO</b> (ARG-163-003).
      <br><b>4. SOLICITE A LA FISCALÍA DE GUERRERO EL DÍA Y LA HORA OFICIALES DEL HALLAZGO DE CUALÁC Y LA IDENTIFICACIÓN DE LA TERCERA VÍCTIMA</b> (ARG-163-004).
      <br><b>5. SOLICITE A LA FISCALÍA DE ZACATECAS EL PERITAJE DE LOS ARTEFACTOS DE VILLANUEVA Y EL CHIQUE —TIPO, CARGA E INICIACIÓN— Y LA HORA DE CADA ESTALLIDO</b> (ARG-163-021 Y -REC-001).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-01", "2026-12-02", "2026-12-03")}
assert DIA == {"2026-12-01": 14, "2026-12-02": 8, "2026-12-03": 0}, DIA
DETF = {"011": 3, "012": 5, "014": 12, "015": 2, "016": 1, "017": 1, "018": 1, "019": 1, "020": 1, "022": 1}
NDETF = sum(DETF.values())
assert NDETF == 28 and all({e["id"]: e for e in E}[f"ARG-163-{k}"]["color"] == "verde" for k in DETF)
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "agresión a autoridad · narcobloqueo · homicidio múltiple · explosivos"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "homicidio único"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "capturas · cocaína · huachicol · migrantes · precursor"),
 ptile("muertos", "Muertos por agresión", MU, "1 guardia estatal; sin abatidos ni el chofer de Nayarit; cálculo propio"),
 ptile("heridos", "Heridos", HE, "2 de Chenalhó por resumen; 6 si en Villanueva son 2; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Cualác 3 · Nayarit 1 calcinado"),
 ptile("armas", "Armas aseguradas", ARMAS, f"cifra de autoridad; {EAPN} de hechos anteriores"),
 ptile("detenidos", "Detenidos", NDETF, "en fichas verdes; 29 si Ahuacatlán son 4; 5 de Chenalhó por medios; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, f"{NPERS} personas · Oaxaca, firme"),
 ptile("recup", "Recuperaciones", len(R), "ventana de 162"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>1-dic 08:11 → 3-dic 06:28 CDMX</b> (<b>{DUR}</b>) · mar 1 (desde 08:11; 15 h 49) · mié 2 (24 h) · jue 3 (hasta 06:28; 6 h 28) · <b>{len(E)} hechos propios</b> en <b>{len(ENT)} entidades</b> ·
    <b>densidad {DENS} hechos/hora</b> · por fecha asignada (verdes sin día publicado, por publicación): mar 1 <b>{DIA["2026-12-01"]}</b> · mié 2 <b>{DIA["2026-12-02"]}</b> · jue 3 <b>{DIA["2026-12-03"]}</b>; duración, densidad y reparto, <b>cálculo propio</b> · <b>1 recuperación de la ventana de ARGOS 162</b> (ARG-163-REC-001), fuera de los totales
  </p>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Entidad · Municipio</th><th>Hecho</th><th>Nivel de riesgo</th><th>Fuente institucional</th><th>Fuente nacional</th><th>Confianza</th><th>ARG-ID</th></tr></thead>
    <tbody>
{rows_own}
{rows_rec}
    </tbody>
  </table></div>

  <div class="section-head" style="margin-top:10px;">TOTALES DEL CORTE — CÁLCULO PROPIO DE ARGOS</div>
  <p class="muted-note" style="margin:0 0 6px 0;">
    <code>NINGUNA AUTORIDAD PUBLICÓ UN AGREGADO NACIONAL DE HECHOS DE ESTA VENTANA.</code>
  </p>
  <div class="conteo">
{ptiles}
  </div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <b>Detenidos</b>: suma de las fichas verdes (Ahuacatlán con la cifra desglosada del comunicado, 3) · <b>armas</b>: total de la página de armamento · <b>cuerpos</b>: sin causa de muerte informada por autoridad
    <br><code>BALANCES, NO SE INTEGRAN</code>: Sinaloa, noviembre, 164 homicidios y feminicidios según la FGE (Luz Noticias 2026-12-01, {RES}) · Nayarit, 31 vehículos calcinados, 7 dañados, 8 robados y 2 abandonados (48) en 9 municipios según la fiscal estatal (Infobae 2026/12/03, {RES}).
    <br><b>Vistos, fuera de totales</b>: <b>Culiacán, col. Esperanza</b>, motociclista perseguido y baleado (Luz Noticias 2026-12-01; saldo no fijado; otra colonia que ARG-162-005 y -012) · <b>Azcapotzalco, Clavería</b>, motociclista de 19 años muerto tras una riña vial la noche del 2 (El Heraldo de México 2026/12/3; fuente única) · <b>Campeche, col. Bellavista</b>, hombre asesinado afuera de un expendio, «primer ejecutado de diciembre» (Lainoticias; sin fecha en la ruta) · <b>Celaya</b>, «Dos ataques armados…», 3 muertos y 5 heridos (El Universal; sin fecha en la ruta) · <b>Guasave</b>: la camioneta con cuerpos calcinados frente a una primaria es del 21-nov (Luz Noticias 2026-11-21); la del 2-dic fue asegurada sin cuerpos (Los Noticieristas 2026/12/2) · <b>Tlaquepaque, Huerta de Peña</b>: casa de seguridad con restos hallada por Hasta Encontrarlos, publicada el 30-nov (La Razón y MVS 2026/11/30): ventana de 162 · <b>Viesca, Salitrillo</b>: fosas en búsqueda desde octubre; última ruta fechada, 26-nov (23 fosas, Periódico de Saltillo); sin hallazgo fechado en la ventana.
    <br><code>FE DE ERRATAS — ARGOS 162</code>: <b>Texhuacán (ARG-161-014)</b>: 162 dio por resuelto el día de la detención («domingo 29 a las 20:15», un medio); vuelve a <b>contradicho, 29 o 30-nov</b> (El Financiero 2026/11/30) ; sin efecto en totales. · <b>Corerepe, Guasave (ARG-162-011)</b>: lo que 162 publicó como ataque armado y persecución con 3 muertos lo desmienten la GN y el jefe policiaco —balaceras y cuerpos—, por titular (Luz Noticias 2026-11-30: «Guardia Nacional descarta reporte de tres cuerpos en Corerepe, Guasave»; «Desmiente jefe policiaco balaceras y hallazgo de tres cuerpos en Guasave…»): <b>se retira de ARGOS 162</b>; su saldo pasa a <code>CANTIDAD NO DETERMINADA — NO SE INTEGRA AL TOTAL NUMÉRICO</code> · <b>Villanueva, ~06:30 del 1 (ARG-163-REC-001)</b>: hecho 🔴 de la ventana de 162 que 162 no publicó. <b>162 neto</b> con ambas correcciones: 12 hechos (−1 +1), 3 rojos, 5 muertos, 6 entidades (cálculo propio).
    <br><b>Seguimiento, fuera del semáforo</b>: <b>Salamanca (ARG-162-001)</b>: el saldo de 5 heridos queda sostenido por titulares posteriores (La Silla Rota 2026/12/1; Debate 20261201); el de 2 era el primer parte · <b>Francisco Villa (ARG-162-005)</b>: «noche del lunes 30» ({RES}): queda en 162 · <b>Tecpan (ARG-162-003)</b> y <b>Vista Hermosa (ARG-162-008)</b>: sin titular nuevo; condición del adolescente no informada · <b>Texhuacán</b>: 4 imputados el 1-dic, prisión preventiva oficiosa ({RES}); vinculación no confirmada · <b>Peribán (ARG-161-005)</b>: «El Maníaco», entre los dos cuerpos del 28-nov (El Heraldo de México 2026/12/2) · <b>Zapopan</b>: audiencia del 2-dic sin resultado indexado.
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-163-{i:03d}"]) for i in (1, 11, 2, 12, 3, 4, 21, 22)) + "\n" + "\n".join(ficha(r, True) for r in R)
co2 = "\n".join(ficha(byid[f"ARG-163-{i:03d}"]) for i in (5, 6, 8, 7, 9, 10, 13, 14, 15, 16, 17, 18, 19, 20))
assert sorted(re.findall(r'id="(ARG-163-0\d\d)"', co1 + co2)) == sorted(byid)
assert re.findall(r'id="(ARG-163-REC-\d\d\d)"', co1) == [r["id"] for r in R]

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
tiles = "\n".join([
 tile(0, "Armas cortas", tv(0), "Yanga 5 · Ahuacatlán 2"),
 tile(1, "Armas largas", tv(1), "Arteaga 6 (con 1 ametralladora) · Jiquipilas · Juan Aldama"),
 tile(2, "Sin categoría", tv(2), "—"),
 tile(3, "Cartuchos", tv(4, fmt), "más «diversos» sin cifra (Yanga, Colotepec)"),
 tile(4, "Cargadores", tv(5), "Concordia 50 · Juan Aldama 43 · Arteaga 38"),
 tile(5, "Granadas", tv(6), "ninguna publicada"),
 tile(6, "AEI", tv(7), "ninguno con cifra de autoridad"),
 tile(7, "Explosivos", tv(8), "«tres objetos explosivos» de Mecatlán sin renglón: no se integran"),
 tile(8, "Armamento especial", tv(3), "5 morteros artesanales (Mecatlán); fuera de «armas»"),
 tile(9, "Detenidos", tv(9), "en eventos con aseguramiento de armas"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · {EAPN} de las {ARMAS} armas son de hechos del 27 y 30-nov publicados en la ventana (<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>).
  </p>
  <div class="conteo">
{tiles}
  </div>

  <div class="panel" style="margin-top:8px;">
    <div class="panel-title"><span>MAPA DE ASEGURAMIENTOS — SEMÁFORO ARGOS</span><span>GIS POR ENTIDAD</span></div>
    <div class="map-box" id="argos-map-arm"></div>
    <div class="map-caption">Pase el cursor sobre un estado.</div>
  </div>
'''
def armrow(a):
    c = a["c"]
    nd = a.get("nd", [])
    cells = "".join(f"<td>{'n/d' if i in nd else ('<b>'+fmt(v)+'</b>') if v else '0'}</td>" for i, v in enumerate(c[:9]))
    det = "n/d" if 9 in nd else (f"<b>{c[9]}</b>" if c[9] else "0")
    st = '' if a["integra"] else ' style="opacity:.72;"'
    fl = f'<br><a href="#{a["ficha"]}"><code>{a["ficha"]}</code></a>' if a["ficha"] != a["id"] else ""
    return f'      <tr id="{a["id"]}"{st}><td><code>{a["id"]}</code>{fl}</td><td>{a["ent"]}</td><td>{a["mun"]}</td><td>{a["fecha_txt"]}</td>{cells}<td>{det}</td><td>{a["corp"]}</td><td><b>{a["conf"]}</b><br><span class="muted-note">{a["nota"]}</span></td></tr>'

def mlink(x): return x if not x.startswith("ARG-") else f'<a href="#{x}"><code>{x}</code></a>'
medrows = "\n".join(f'      <tr><td>{mlink(m[0])}</td><td><b>{m[1]}</b><br>{m[2]}</td><td>{m[3]}</td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in MED)
armrows = "\n".join(armrow(a) for a in ARM)
def pl(n, s, p): return f"{fmt(n)} {s if n == 1 else p}"
REG = " · ".join(f"{g} {pl(v[0], 'arma', 'armas')}, {pl(v[1], 'cartucho', 'cartuchos')}, {pl(v[2], 'cargador', 'cargadores')}, {pl(v[3], 'detenido', 'detenidos')}" for g, v in AREG.items())

arm2 = f'''  <div class="table-wrap"><table class="exec wide">
    <thead><tr>
      <th>ARG-ID</th><th>Entidad</th><th>Municipio</th><th>Fecha del hecho</th>
      <th>Cortas</th><th>Largas</th><th>Sin categoría</th><th>Especial</th><th>Cartuchos</th><th>Cargadores</th><th>Granadas</th><th>AEI</th><th>Explosivos</th>
      <th>Detenidos</th><th>Corporación</th><th>Confianza</th>
    </tr></thead>
    <tbody>
{armrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <b>Fuente</b>: boletines del Gabinete de Seguridad del 30-nov y del 1-dic, <b>leídos en gob.mx/sspc</b> (publicados el 1-dic 09:11 y el 2-dic 09:31), comunicado Semar/SSPC de Ahuacatlán (2-dic) y boletines 3,030 y 3,034 de la FGE Oaxaca (leídos) · <b>Lectura regional</b> (cálculo propio): {REG}.
  </p>
  <div class="section-head" style="margin-top:10px;">REPORTADO POR MEDIOS — NO SE SUMA AL TOTAL</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Ficha</th><th>Entidad · Municipio</th><th>Cifra publicada</th><th>Quién la publica</th></tr></thead>
    <tbody>
{medrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <br><b>BOLETÍN FEDERAL</b>: __FED17__.
    <br><b>Acciones de los mismos boletines sin armamento</b>: Tijuana, 1 detenido y 20 kg de metanfetamina · Almoloya de Juárez, orden de aprehensión por trata · Cotija, Plan del Cerro, vehículo robado con blindaje artesanal, sin armas · Monclova, Coah., 171,800 l de hidrocarburo (30-nov; <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>) · Lázaro Cárdenas, San Pedro Cholula y Villahermosa: fichas ARG-163-013 a -015.
    <br><code>NO INTEGRADOS</code>: <b>Peribán, Mich.</b>, SSP Michoacán, 20 y 10 armas (25 y 26-nov; slugs del portal sin fecha en la ruta): anteriores a la ventana; candidato a la cifra de ARG-158-013, sin integrar detenidos (8, 10 o 3 según el emisor).
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
sent = f'''  <div class="conteo">
    <div class="tile">{svg("sentencia", 22)}<span class="lbl">Sentencias condenatorias</span><span class="num">{NSEN}</span><span class="sub">comunicado leído · firme</span></div>
    <div class="tile">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">violación tumultuaria y homicidio</span></div>
    <div class="tile">{svg("cuando", 22)}<span class="lbl">Pena acumulada</span><span class="num">210 años</span><span class="sub">70 a cada uno (boletín)</span></div>
    <div class="tile">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">89,586</span><span class="sub">pesos, daño material; total o por sentenciado, no especificado</span></div>
    <div class="tile">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">1</span><span class="sub">Oaxaca</span></div>
  </div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">ARG-163-SEN-001: publicada el miércoles 2-dic a las 08:00, dentro de la ventana (hora del portal) · la firmeza la da la resolución de segunda instancia del 18-nov · nombres de los sentenciados: no se reproducen; alias, en el boletín.</p>
''' + f'''  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Tamaulipas</b><br>Victoria</td><td>Comunicado FGJE-498-2026 del 2-dic, en la portada de <code>fgjtam.gob.mx</code> ({RES})</td><td>4 años, {RES}</td><td>FGJ Tamaulipas</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · portal sin respuesta a lectura directa · delito y sentenciado no fijados</td><td>No confirmado</td></tr>
      <tr><td><b>Yucatán</b><br>Mérida</td><td>Titular «Sentenciado a 10 años por violencia familiar» en el listado del 2-dic, <b>leído</b></td><td>10 años, por titular</td><td>FGE Yucatán</td><td>La URL del titular devuelve un boletín de 17-sep-2025 con el mismo encabezado: <code>POSIBLE CASO HOMÓNIMO — NO INTEGRAR HASTA VALIDACIÓN</code></td><td>Bajo</td></tr>
      <tr><td><b>Baja California Sur</b><br>La Paz</td><td>Comunicado 1051-2026: procedimiento abreviado del 27-nov, abuso sexual agravado de una adolescente (leído en el portal)</td><td>4 años</td><td>PGJE BCS</td><td>Fecha de publicación no fijada: no se ata a la ventana</td><td>Medio</td></tr>
      <tr><td><b>Tamaulipas</b><br>Matamoros</td><td>«Sentencian a halcones en Matamoros» (La Verdad, ruta 2026/12 sin día)</td><td>4 años 8 meses, {RES}</td><td>—</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · solo medio</td><td>Bajo</td></tr>
      <tr><td colspan="6"><b>Ya consignadas, siguen sin comunicado leído</b>: Tabasco, masacre del D'Bar, 121 años 6 meses, <code>PENA COMPUESTA — REQUIERE REVISIÓN JURÍDICA</code> (La Silla Rota 2026/12/1; fallo del 28-nov, {RES}) · General Terán o General Bravo, NL, 8 años, FGR (MVS 2026/11/30; topónimo contradicho) · Magdalena de Kino, 25 años a cada uno de 2 (rutas del 30-nov) · Chicoloapan y Metepec, FGJEM · <b>Fuera de ventana o sin fecha</b>: Champotón, Mayatecún II, 66 años 8 meses (PorEsto 2026/11/6) · Morelos, 26 años (Jiutepec) y 26 años 8 meses (Yautepec), portada sin fecha · Jalisco, robo de cableado en la col. Americana ({RES}; fuera de delitos prioritarios).</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, por búsqueda dirigida; <code>fgr.org.mx</code> sin lectura directa (certificado TLS no verificable)</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>27 de 32</b>; lectura directa del portal: Oaxaca, Guerrero, Yucatán, CDMX y Coahuila</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Oaxaca, boletín del 2-dic, <b>leído en el portal</b></td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code></td><td><b>4</b>: Guerrero, CDMX (listados leídos; ninguna sentencia en la ventana) · Coahuila (último boletín de agosto) · Yucatán (un titular de sentencia, caso homónimo)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>22</b>: BC, BCS (comunicado 1051 leído, publicación no fijada), Chih, Sin (portal no disponible) · NL, Tamps (portal no disponible; FGJE-498 y Matamoros: candidatos sin comunicado leído), SLP, Zac · Jal, Nay, Col, Ags, Mich, Gto · Edomex, Pue, Qro, Mor · Ver, Tab · Chis, QRoo</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>5</b>: Son (dominio sin páginas indexadas) · Dgo · Tlax, Hgo · Camp (<code>fgecam.campeche.gob.mx</code> sin respuesta)</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Semar, Defensa, GN), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>fgjcdmx.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code>, <code>pgjebcs.gob.mx</code>, <code>fiscalia-aguascalientes.gob.mx</code>, <code>seguridad.slp.gob.mx</code>, <code>ssp.yucatan.gob.mx</code> · <b>sin respuesta</b>: <code>fgr.org.mx</code> (TLS), <code>fgjtam.gob.mx</code> y <code>fgecam.campeche.gob.mx</code> (proxy), <code>fiscaliasinaloa.mx</code> (403): <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: <b>consulta propia</b> en 30 entidades; solo consulta amplia en 2 —Col, Ags— · <b>armamento: 22 de 32 por dominio oficial</b> más los boletines federales · <code>NO REVISADA</code> por dominio (10): BC, Chih, Dgo · Jal, Col, Nay, Ags, Gto · Chis, QRoo</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 11 fichas y en la recuperación (en -018 solo el listado), 11 renglones de armamento integrados y 1 sentencia, sin fotografía ni documento íntegro verificado, o con un campo contradicho, en todas</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Alto impacto</b> en Nayarit, Chiapas, Guanajuato, Guerrero y Zacatecas (ARG-163-001 a -004 y -021).
      <br><b>2.</b> <b>Los ataques contra autoridades en funciones y el uso de explosivos</b> (-001, -002 y -021) pesan más que el número de víctimas.
      <br><b>3.</b> <b>Violencia operativa</b> en Sinaloa, Estado de México y Veracruz: homicidios únicos (-005 a -010).
      <br><b>4.</b> <b>Respuesta institucional</b>: capturas de mandos de célula en tres entidades, cocaína en altamar, huachicol, precursor y rescate de migrantes, con documento oficial leído en nueve de once fichas (-011 a -020 y -022).
      <br><b>5.</b> <code>TOTALES NO COMPARABLES SIN MÁS CON LOS DE OTRAS EDICIONES: VENTANA DE 46 H 17 MIN FRENTE A 17 H 51 MIN DE ARGOS 162; NUEVE HECHOS DEL DÍA DE APERTURA SIN HORA FIJADA (TRES ROJOS) Y UN ROJO CON EL DÍA SOLO POR RESUMEN, LOS DIEZ CON CLÁUSULA DE RETIRO; TRES VERDES SIN DÍA DEL HECHO PUBLICADO. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. BLOQUEOS COMO REACCIÓN A LA CAPTURA DE UN MANDO</b> (ARG-163-001 y -011): tras detener a «El Chino», vehículos incendiados en al menos cuatro municipios de Nayarit y narcomanta del CJNG en Tuxpan. Línea: <b>vigilar los corredores Tepic–Guadalajara y Tepic–Mazatlán en las 72 horas siguientes a cada captura en la entidad</b>.
      <br><b>2. FUEGO CONTRA OPERATIVOS EN COMUNIDADES INDÍGENAS DE LOS ALTOS</b> (ARG-163-002 y -012): disparos desde las montañas contra un despliegue de 800 elementos; el abatido es señalado por medios como asesino de un activista, cuya identidad con la víctima de octubre (ARG-144-004; 2 detenidos en ARG-146-020) está por cotejar. Línea: <b>solicitar a la FGE Chiapas el peritaje balístico y su cotejo con el homicidio de octubre en Yabteclum</b>.
      <br><b>3. EJECUCIÓN DE NÚCLEOS FAMILIARES COMPLETOS</b> (ARG-163-003 y -004): tres mujeres de tres generaciones asesinadas en su vivienda de Irapuato y una madre, su hijo y su pareja con tiro de gracia en La Montaña. Línea: <b>solicitar a las fiscalías de Guanajuato y Guerrero si las víctimas tenían denuncias o vínculos previos con un grupo criminal</b>.
      <br><b>4. ARTEFACTOS EXPLOSIVOS EN ACCESOS DE VILLANUEVA, ZACATECAS</b> (ARG-163-021, -022 y -REC-001): dos puntos de acceso atacados con artefactos en una misma mañana, el segundo junto a una patrulla; la captura salió de cámaras de vigilancia. Línea: <b>vigilar los accesos a la cabecera y a las comunidades del municipio, y solicitar a la SSP Zacatecas los registros de cámaras de ambos puntos</b>.
      <br><b>5. INSUMOS DE LA CADENA CRIMINAL POR CARRETERA Y MAR</b> (ARG-163-016, -013 y -020): 26,000 litros de precursor declarados como solventes, cerca de 2.9 t de cocaína en altamar (redondeo propio de 2,942 kg) y 1,011 cartuchos de fusil de asalto con un mando de «Los Cromos». Línea: <b>solicitar a la FGR la empresa remitente y el destino del precursor, y el rastreo del lote de cartuchos de Juchitán</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>gabinetedeseguridad.gob.mx</b> — cifras preliminares de homicidio no extraídas en esta edición · <b>SESNSP e INEGI</b>: <code>NO REVISADOS</code> en esta edición.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "«acciones relevantes del 30 de noviembre» (publicado el 1-dic 09:11) y «del 1 de diciembre» (2-dic 09:31), leídos en <code>gob.mx/sspc</code>; el de las acciones del 2-dic no figuraba en el listado releído a las 06:51 del 3-dic ni por rango ni por título (<code>SIN RESULTADO INDEXADO EN VENTANA</code>) · Semar y SSPC: comunicados de Ahuacatlán, Lázaro Cárdenas, Bucerías y Mazatlán (2-dic); 3-dic, balance anual de Colima (no es hecho) · Defensa: último comunicado del 28-nov · Guardia Nacional: sin comunicado operativo en la ventana")
arm2 = arm2.replace("__FED17__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO: AHUACATLÁN, CHENALHÓ, IRAPUATO, CUALÁC Y VILLANUEVA · RECUPERACIÓN DE LA VENTANA DE 162", co1)
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA Y ACCIONES INSTITUCIONALES: MAZATLÁN, CULIACÁN, IXTAPALUCA, ECATEPEC, OMEALCA · COCAÍNA, MIGRANTES, HUACHICOL, PRECURSOR Y CAPTURAS", co2)
 + page("CONTEO NACIONAL DE ARMAMENTO Y ARTEFACTOS EXPLOSIVOS ASEGURADOS", arm1 + arm2)
 + page("RASTREO NACIONAL DE SENTENCIAS Y RESULTADOS JUDICIALES", sent)
 + page("VALORACIÓN ARGOS, CONCLUSIONES E INDICADORES", cierre)
 + "\n")

ev = ",\n".join("  " + json.dumps(ev_json(e), ensure_ascii=False) for e in sorted(E, key=lambda x: {"verde":0,"amarillo":1,"rojo":2}[x["color"]]) + R)
ea = ",\n".join("  " + json.dumps(arm_json(a), ensure_ascii=False) for a in ARM if a["integra"] and any(a["c"]))
if os.environ.get("ARGOS_BORRADOR") != "1":
    assert "__" not in CONSULTA, "escribir la hora real de la última búsqueda (ARGOS_CONSULTA)"
    assert "__" not in body, "marcador sin sustituir (ARGOS_FED17)"
script = re.sub(r'const CONSULTA_TXT = "[^"]*";', f'const CONSULTA_TXT = "{CONSULTA}";', script)
assert f'const CONSULTA_TXT = "{CONSULTA}";' in script
script = re.sub(r'const CORTE_FECHA = "[^"]*";', f'const CORTE_FECHA = "{FECHA}";', script)
script = re.sub(r'const EVENTOS = \[\n.*?\n\];', lambda m: "const EVENTOS = [\n" + ev + "\n];", script, flags=re.S)
script = re.sub(r'const EVENTOS_ARM = \[\n.*?\n\];', lambda m: "const EVENTOS_ARM = [\n" + ea + "\n];", script, flags=re.S)
assert script.count("const EVENTOS_ARM = [\n" + ea + "\n];") == 1
# la ventana de 163 toca tres fechas de calendario (1, 2 y 3-dic); la plantilla de 162 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1, "plantilla de 162 con WINDOW_DAYS = 2"
script = script.replace("WINDOW_DAYS = 2;", "WINDOW_DAYS = 3;")
assert script.count("WINDOW_DAYS = 3;") == 1 and "WINDOW_DAYS = 2;" not in script
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
