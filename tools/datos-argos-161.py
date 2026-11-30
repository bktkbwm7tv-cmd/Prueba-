# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 161.
Uso: python3 tools/datos-argos-161.py reports/argos-2026-11-28.html reports/argos-2026-11-30.html
Ventana: 28-nov 16:57 → 30-nov 14:20 CDMX (45 h 23 min; sáb 28 · dom 29 · lun 30). Archivo: argos-2026-11-30.html.
La hora de «Consulta» se fija al cierre de procedencia-cifras R2 con la variable ARGOS_CONSULTA (HH:MM)."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "161", "2026-11-30", "14:20"
CONSULTA = "2026-11-30, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "45 h 23 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 16:57 DEL 28, ES DE LA VENTANA DE ARGOS 160 Y SE RETIRA DE ESTE TOTAL</code>"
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
 dict(id="ARG-161-001", estado="MX-GUA", region="Occidente", color="rojo", impacto="grande", fecha="2026-11-29", hora="~17:00 (solo por resumen)", mu=2, he=3, cu=0, hk=17,
  ent="Guanajuato", mun="Irapuato (col. San Gabriel, campos Fresigol)", dia="DOM 29-NOV, POR RUTA",
  fecha_txt="domingo 29-nov, por ruta; ~17:00, solo por resumen",
  title="GUANAJUATO · IRAPUATO — MOTOCICLISTAS DISPARAN CONTRA ESPECTADORES EN UN CAMPO DE FUTBOL: DOS MUERTOS Y TRES HERIDOS",
  hecho="Irapuato · campos de futbol de la col. San Gabriel, por titular (Milenio) · domingo 29-NOV, por ruta (El Diario de Chihuahua 2026/nov/29: «Matan a dos en cancha de futbol llanero en Irapuato»; Latinus 2026/11/29) · ~17:00, " + RES + " · <b>2 hombres muertos y 3 heridos</b>, por titular (El Universal: «Ataque armado en campos de futbol de Irapuato deja dos muertos y tres heridos; motociclistas disparan contra espectadores») (🔴 homicidio múltiple) · " + NOD,
  panel="<b>2 muertos y 3 heridos</b> en un campo de futbol", inst=SB, nac="El Universal · Milenio · Latinus · MVS", conf="★★★☆☆",
  campo="hora y número de agresores solo por resumen; ninguna fuente institucional", I=0, N=5, R=2, A=0,
  fechadas=["El Diario de Chihuahua (2026/nov/29)", "Latinus (2026/11/29)", "MVS Noticias (2026/11/30; 3 heridos)", "Diario de Yucatán (2026/11/30; 3 heridos)"], estatus="Parcialmente corroborado", arm=None,
  desl="Fresigol y San Gabriel no figuran en ediciones previas; el ataque en los campos Estrella (col. Las Delicias, 22-nov) es ARG-157-007, otro hecho. Recuento de víctimas en canchas del año (Latinus): no se integra. Identidades: no se reproducen."),
 dict(id="ARG-161-002", estado="MX-MEX", region="Centro", color="rojo", impacto="grande", fecha="2026-11-30", hora="mañana (solo por resumen)", mu=2, he=0, cu=0, hk=10,
  ent="Estado de México", mun="Ecatepec (col. La Veleta)", dia="LUN 30-NOV, POR RUTA",
  fecha_txt="lunes 30-nov, por ruta; mañana, solo por resumen",
  title="ESTADO DE MÉXICO · ECATEPEC — MOTOSICARIOS ATACAN UN TAXI EN LA VELETA: DOS MUERTOS",
  hecho="Ecatepec · <code>COL. LA VELETA</code>, calle Faisán Norte, " + RES + " · lunes 30-NOV, por ruta (Reporteros en Movimiento 2026/11/30: «Dos muertos tras ataque a taxi por motosicarios en Ecatepec»; adn40 2026-11-30) · mañana, " + RES + " · " + FR + " · <b>2 muertos, hombre y mujer</b>, por titular (UnoTV: ataque armado deja 2 muertos en calles de Ecatepec) (🔴 homicidio múltiple) · " + NOD,
  panel="<b>2 muertos</b> en un taxi atacado por motosicarios", inst=SB, nac="adn40 · UnoTV · N+", conf="★★★☆☆",
  campo="hora solo por resumen; ninguna fuente institucional", I=0, N=3, R=3, A=0,
  fechadas=["Reporteros en Movimiento (2026/11/30)", "adn40 (2026-11-30)"], estatus="Parcialmente corroborado", arm=None,
  desl="La Veleta no figura en ediciones previas. N+ «Balacera en Ecatepec hoy 30 de noviembre»: forma de liveblog, no fija el día. adn40 titula «varios muertos»: se acogen 2, mayoría de titulares. Identidades: no se reproducen."),
 dict(id="ARG-161-003", estado="MX-SIN", region="Noroeste", color="rojo", impacto="grande", fecha="2026-11-29", hora="noche, ~19:00 a ~20:00 (solo por resumen)", mu=2, he=0, cu=0, hk=19,
  ent="Sinaloa", mun="Culiacán (zona de invasiones junto a Valles del Sol, canal El 7)", dia="DOM 29-NOV, POR RUTA",
  fecha_txt="domingo 29-nov, por ruta; noche, solo por resumen",
  title="SINALOA · CULIACÁN — ASESINAN A UN HOMBRE Y UNA MUJER DENTRO DE UNA VIVIENDA CERCA DE VALLES DEL SOL",
  hecho="Culiacán · vivienda cerca de <code>VALLES DEL SOL</code>, junto al canal El 7, por titular (Ríodoce 2026/11/29: «Un hombre y una mujer son ejecutados a balazos en Valles del Sol en Culiacán»; Extraoficial: «…dentro de una vivienda junto al canal El 7, al sur de Culiacán») · domingo 29-NOV, por ruta (Ríodoce 2026/11/29; Línea Directa 2026-11-29; Debate 20261129) · noche, " + RES + " · <b>1 hombre y 1 mujer muertos</b>, por titular (🔴 homicidio múltiple) · " + NOD,
  panel="<b>2 muertos</b> dentro de una vivienda", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen; ninguna fuente institucional", I=0, N=0, R=6, A=0,
  fechadas=["Ríodoce (2026/11/29)", "Línea Directa (2026-11-29)", "Debate (20261129)"], estatus="Parcialmente corroborado", arm=None,
  desl="Valles del Sol y canal El 7 no figuran en ediciones previas. Relación de pareja y origen de las víctimas: " + RES + ", no se integran. Identidades: no se reproducen."),
 dict(id="ARG-161-004", estado="MX-SIN", region="Noroeste", color="rojo", impacto="grande", fecha="2026-11-29", hora="no fijada", mu=0, he=0, cu=1, hk=12,
  ent="Sinaloa", mun="Culiacán (canal San Lorenzo)", dia="DOM 29-NOV, POR RUTA",
  fecha_txt="domingo 29-nov, por ruta; hora no fijada",
  title="SINALOA · CULIACÁN — HALLAN SIN VIDA EN EL CANAL SAN LORENZO A UN AGENTE DE LA GUARDIA NACIONAL DESAPARECIDO EN MAZATLÁN",
  hecho="Culiacán · <code>CANAL SAN LORENZO</code>, por titular (Línea Directa 2026-11-29: «Era agente activo de la Guardia Nacional el hombre localizado en el canal San Lorenzo, en Culiacán») · domingo 29-NOV, por ruta · hora no fijada · <b>1 cuerpo: agente de la Guardia Nacional</b>, por titular (Síntesis 2026/11/30: elemento de la GN desaparecido localizado sin vida en Sinaloa) (🔴 hallazgo de cuerpo; víctima autoridad) · desaparecido desde el 18-nov en Mazatlán, con ficha de búsqueda, " + RES + " · «con huellas de violencia», por titular (La Silla Rota 2026/11/30) frente a «causas naturales» según resultados forenses, sin fuente oficial (Quinto Poder 2026/11/30): contradicho · causa de muerte no informada por autoridad: se cuenta como cuerpo · " + NOD,
  panel="<b>Agente de la GN</b> hallado sin vida en un canal", inst=SB, nac="SDP Noticias · Eje Central", conf="★★★☆☆",
  campo="causa de muerte contradicha y no informada por autoridad; hora no fijada", I=0, N=3, R=4, A=0,
  fechadas=["Línea Directa (2026-11-29)", "Síntesis (2026/11/30)", "La Silla Rota (2026/11/30)"], estatus="Parcialmente corroborado", arm=None,
  desl="Si la autoridad informa muerte natural, el color se reevalúa. Canal San Lorenzo no figura en ediciones previas. Desaparición del 18-nov: no fichada en su ventana. Identidad: no se reproduce."),
 dict(id="ARG-161-005", estado="MX-MIC", region="Occidente", color="rojo", impacto="grande", fecha="2026-11-28", hora="tarde (solo por resumen)", mu=0, he=0, cu=2, hk=15,
  ent="Michoacán–Jalisco", mun="Peribán (brecha San José Pupátaro–Los Tazumbos, límite con Jalisco)", dia="SÁB 28-NOV, POR RUTA",
  fecha_txt="sábado 28-nov, por ruta; tarde, solo por resumen",
  title="MICHOACÁN · PERIBÁN — HALLAN DOS CUERPOS BALEADOS EN UNA BRECHA DEL LÍMITE CON JALISCO",
  hecho="Peribán · brecha San José Pupátaro–Los Tazumbos, " + RES + " · <b>2 cuerpos</b>, por titular (Heraldo de México 2026/11/28: «Localizan 2 cuerpos en el límite entre Michoacán y Jalisco»; Quadratín: «Hallan 2 cuerpos baleados en límites de Michoacán y Jalisco») (🔴 hallazgo de cuerpos) · sábado 28-NOV, por ruta (Heraldo de México; Latinus 2026/11/28) · tarde, " + RES + " · " + AP + " · " + RET + " · uno sería un presunto jefe de célula del Cártel de Los Reyes, por titular de Latinus; identidad no confirmada por autoridad · causa de muerte no informada por autoridad: se cuentan como cuerpos · Los Reyes como lugar (TV Azteca): ubicación contradicha · " + NOD,
  panel="<b>2 cuerpos baleados</b> en una brecha", inst=SB, nac="Heraldo de México · Latinus · Infobae", conf="★★★☆☆",
  campo="hora no fijada en el día de apertura; identidad no confirmada; ubicación contradicha", I=0, N=3, R=3, A=0,
  fechadas=["Heraldo de México (2026/11/28)", "Latinus (2026/11/28)", "El Independiente (2026/11/29)", "Infobae (2026/11/29)"], estatus="Parcialmente corroborado", arm=None,
  desl="Desarrollo posible del enfrentamiento del 25-nov en Peribán–Jilotlán (ARG-158-002; detenciones en ARG-158-013): vínculo no acreditado. San José Pupátaro y Los Tazumbos no figuran en ediciones previas. Identidades: no se reproducen."),
 dict(id="ARG-161-006", estado="MX-ROO", region="Sureste", color="rojo", impacto="mediano", fecha="2026-11-28", hora="madrugada (solo por resumen)", mu=0, he=0, cu=0, hk=3,
  ent="Quintana Roo", mun="Tulum (carretera Tulum–Cobá)", dia="SÁB 28-NOV, POR RUTA",
  fecha_txt="sábado 28-nov, por ruta; hora no fijada",
  title="QUINTANA ROO · TULUM — ATACAN A BALAZOS LAS OFICINAS DE LA FISCALÍA DEL ESTADO",
  hecho="Tulum · oficinas de la FGE, carretera Tulum–Cobá, por titular (Sol Quintana Roo: «Atacan a balazos oficinas de la Fiscalía en Tulum; dejan seis impactos») · sábado 28-NOV, por ruta (El Imparcial 2026/11/28: «Atacan a balazos por segunda ocasión la Fiscalía de Quintana Roo en Tulum»; Sociedad Noticias 2026/11/28) · madrugada, " + RES + ", dos reproducciones: probable ventana de ARGOS 160; ningún titular fija la hora · " + AP + " · " + RET + " · <b>ataque armado contra instalaciones de la Fiscalía</b> (🔴 ataque contra autoridades) · seis o cinco impactos, contradicho por titular (El Buen Tono: cinco) · <b>ningún lesionado</b>, " + RES + " · dos hombres en motocicleta, " + RES + " · " + NOD,
  panel="<b>Ataque a balazos</b> contra oficinas de la Fiscalía", inst=SB, nac="El Imparcial · Telediario", conf="★★★☆☆",
  campo="madrugada solo por resumen: cláusula de retiro probable; agresores e impactos contradichos; Fiscalía citada por medios", I=0, N=2, R=5, A=0,
  fechadas=["El Imparcial (2026/11/28)", "Sociedad Noticias (2026/11/28)"], estatus="Parcialmente corroborado", arm=None,
  desl="Sede atacada antes el 16-mar-2025, " + RES + ": antecedente, no hecho del corte. Manta con amenazas en Chemuyil: sin día, no se integra."),
 dict(id="ARG-161-017", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-30", hora="poco después de las 13:00 o ~13:30 hora de Sinaloa, contradicha (solo por resumen)", mu=0, he=2, cu=0, hk=14,
  ent="Sinaloa", mun="Mazatlán (fracc. San Marcos)", dia="LUN 30-NOV, POR RUTA",
  fecha_txt="lunes 30-nov, por ruta; ~13:00 o ~13:30 hora de Sinaloa, contradicha, solo por resumen",
  title="SINALOA · MAZATLÁN — ATACAN A AGENTES DE INVESTIGACIÓN EN SAN MARCOS: DOS AGENTES HERIDOS Y UN AGRESOR MUERTO",
  hecho="Mazatlán · <code>FRACC. SAN MARCOS</code>, por titular (Noroeste: «Ataque armado contra agentes de Investigación deja un hombre muerto y dos heridos en el fraccionamiento San Marcos, Mazatlán») · lunes 30-NOV, por ruta (Revista Espejo 2026/11/30: «Deja tiroteo 2 agentes de la FGE heridos y un hombre abatido en Mazatlán»; Los Noticieristas 2026/11/30) · «poco después de la 1:00 de la tarde», Fiscalía citada por Línea Directa, o «alrededor de las 13:30» (Noroeste), hora de Sinaloa, " + RES + ": ~14:00 a ~14:30 CDMX, a ambos lados del cierre · " + FR + " · agentes atacados durante labores de investigación, por titulares (Noroeste; Línea Directa 2026-11-30: «Agreden a policías de FGE en fraccionamiento de Mazatlán; hay dos agentes lesionados»); <code>CONTEXTO DE LOS AGENTES (PATRULLAJE U OPERATIVO) NO DETERMINADO</code> (🟡 agresión a fuerzas de seguridad sin bajas) · el muerto es «presunto agresor» (Café Negro) o «civil» (Sinaloa Hoy): contradicho · <b>2 agentes heridos</b>, por titular · <b>1 agresor muerto</b>, por titular (fuera de muertos por agresión) · detención de una mujer: ARG-161-018",
  panel="<b>2 agentes heridos</b> en un ataque; un agresor muerto", inst=SB, nac="Yahoo Noticias", conf="★★★☆☆",
  campo="hora contradicha a ambos lados del cierre; contexto de los agentes no determinado; Fiscalía citada por medios", I=0, N=1, R=7, A=0,
  fechadas=["Revista Espejo (2026/11/30)", "Línea Directa (2026-11-30)", "Los Noticieristas (2026/11/30)"], estatus="Parcialmente corroborado", arm=None,
  desl="San Marcos de Mazatlán no figura en ARGOS 158 a 160 por un ataque a agentes. SI UN TITULAR FIJA LA HORA DESPUÉS DE LAS 14:20 CDMX (13:20 HORA DE SINALOA), PASA A ARGOS 162. Delito y detención en la misma ventana: dos fichas (-017 y -018). Identidades: no se reproducen."),
 # ======================= AMARILLOS
 dict(id="ARG-161-007", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-29", hora="tarde-noche, ~17:30 hora de Sinaloa (solo por resumen)", mu=1, he=0, cu=0, hk=18,
  ent="Sinaloa", mun="Culiacán (col. CNOP)", dia="DOM 29-NOV, POR RUTA",
  fecha_txt="domingo 29-nov, por ruta; tarde-noche, solo por resumen",
  title="SINALOA · CULIACÁN — ASESINAN A UN HOMBRE DENTRO DE UNA VIVIENDA DE LA CNOP Y LE DEJAN UN MENSAJE",
  hecho="Culiacán · vivienda de la <code>COL. CNOP</code>, por titular (Línea Directa 2026-11-29: «Asesinan a balazos a un hombre dentro de una vivienda en la colonia CNOP, en Culiacán») · domingo 29-NOV, por ruta (Línea Directa 2026-11-29; Luz Noticias 2026-11-29) · tarde-noche, ~17:30 hora de Sinaloa, " + RES + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · <b>mensaje junto al cuerpo</b>, por titular (Luz Noticias: «Asesinan a balazos a un hombre y le dejan un mensaje en una vivienda en la colonia CNOP, en Culiacán»); contenido no publicado · " + NOD,
  panel="<b>Hombre asesinado</b> en una vivienda; dejan mensaje", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Línea Directa (2026-11-29)", "Luz Noticias (2026-11-29)"], estatus="Parcialmente corroborado", arm=None,
  desl="La CNOP figura por ARG-148-005 (5-nov): otro hecho. Identidad: no se reproduce."),
 dict(id="ARG-161-008", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-28", hora="~17:00 hora de Sinaloa, ~18:00 CDMX (solo por resumen, una fuente)", mu=1, he=0, cu=0, hk=17,
  ent="Sinaloa", mun="Mazatlán (Libramiento Dos, a la altura del fracc. Misiones)", dia="SÁB 28-NOV, POR RUTA",
  fecha_txt="sábado 28-nov, por ruta; ~17:00 hora de Sinaloa, solo por resumen, una fuente",
  title="SINALOA · MAZATLÁN — ASESINAN A UN MOTOCICLISTA TRAS PERSEGUIRLO EN EL LIBRAMIENTO DOS",
  hecho="Mazatlán · Libramiento Dos y av. Óscar Pérez Escobosa, fracc. Misiones, " + RES + " · sábado 28-NOV, por ruta (Línea Directa 2026-11-28: «Motociclista es asesinado tras ser perseguido en Mazatlán; otro ataque armado deja un herido») · «a las 17:00 horas» (Meganoticias Culiacán, sin fecha en la ruta), " + RES + ", una fuente; probable hora de Sinaloa (UTC-7) = ~18:00 CDMX · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · persecución previa, por titular · " + NOD,
  panel="<b>Motociclista asesinado</b> tras una persecución", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen, una fuente, junto a la frontera de las 16:57", I=0, N=0, R=3, A=0,
  fechadas=["Línea Directa (2026-11-28)"], estatus="Parcialmente corroborado", arm=None,
  desl="Bar de la Marina (madrugada del 28, ARG-160-017) y puesto de flores de la av. Óscar Pérez Escobosa (viernes 27, ARG-160-005): otros hechos, otro día y otras víctimas. Balance de Meganoticias «Dos asesinados y dos heridos dejan ataques en Mazatlán» (28-nov): no se integra. Identidad: no se reproduce."),
 dict(id="ARG-161-009", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="pequeno", fecha="2026-11-28", hora="no fijada", mu=0, he=1, cu=0, hk=12,
  ent="Sinaloa", mun="Mazatlán (Rincón de Mazatlán)", dia="SÁB 28-NOV, POR RUTA",
  fecha_txt="sábado 28-nov, por ruta; hora no fijada",
  title="SINALOA · MAZATLÁN — ATAQUE ARMADO EN UN DOMICILIO DE RINCÓN DE MAZATLÁN: UN HERIDO",
  hecho="Mazatlán · domicilio en Rincón de Mazatlán, " + RES + " · frente al Hospital Militar, por titular (Luz Noticias 2026-11-28: «Hombre resulta herido a balazos en colonia frente al Hospital Militar en Mazatlán») · sábado 28-NOV, por ruta (Línea Directa 2026-11-28, titular compartido con ARG-161-008: «…otro ataque armado deja un herido») · hora no fijada, casi a la vez que ARG-161-008 (resumen) · " + AP + " · " + RET + " · <b>1 herido</b>, por titular (🟡 agresión armada sin muertos) · " + NOD,
  panel="<b>1 herido</b> en un ataque a un domicilio", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora no fijada; ninguna fuente institucional", I=0, N=0, R=2, A=0,
  fechadas=["Línea Directa (2026-11-28)", "Luz Noticias (2026-11-28)"], estatus="Parcialmente corroborado", arm=None,
  desl="Frente a ARG-161-016 (col. Gabriel Leyva, por titular): la colonia de este hecho es la menos sostenida (resumen); el balance de Meganoticias da dos heridos: hechos distintos. Rincón de Mazatlán no figura en ARGOS 158 a 160. Identidad: no publicada."),
 dict(id="ARG-161-016", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="pequeno", fecha="2026-11-28", hora="noche (solo por resumen)", mu=0, he=1, cu=0, hk=21,
  ent="Sinaloa", mun="Mazatlán (col. Gabriel Leyva)", dia="SÁB 28-NOV, POR RUTA",
  fecha_txt="sábado 28-nov, por ruta; noche, solo por resumen",
  title="SINALOA · MAZATLÁN — HIEREN A BALAZOS A UN HOMBRE EN LA COLONIA GABRIEL LEYVA",
  hecho="Mazatlán · <code>COL. GABRIEL LEYVA</code>, por titular (Luz Noticias 2026-11-28: «Hombre resulta herido a balazos en la colonia Gabriel Leyva, en Mazatlán») · sábado 28-NOV, por ruta · noche, " + RES + " · " + AP + " · " + RET + " · <b>1 hombre herido</b>, por titular (🟡 agresión armada sin muertos) · «Muere en hospital hombre atacado a balazos en la colonia Gabriel Leyva, en Mazatlán» (Noroeste, sin fecha en la ruta): <code>POSIBLE DECESO POSTERIOR, NO VERIFICADO</code> · " + NOD,
  panel="<b>1 herido</b> a balazos; posible deceso no verificado", inst=SB, nac="—", conf="★★☆☆☆",
  campo="fuente única; hora solo por resumen", I=0, N=0, R=1, A=0,
  fechadas=["Luz Noticias (2026-11-28)"], estatus="Pendiente de corroboración", arm=None,
  desl=FU + " · Frente a ARG-161-009 (frente al Hospital Militar): otra nota de Luz Noticias, otra colonia: hechos distintos. Gabriel Leyva no figura en ARGOS 158 a 160. Identidad: no publicada."),
 # ======================= VERDES
 dict(id="ARG-161-010", estado="MX-SIN", region="Noroeste", color="verde", impacto="grande", fecha="2026-11-30", hora="comunicado publicado a las 08:26; día de los cateos no fijado", mu=0, he=0, cu=0, hk=8,
  ent="Sinaloa", mun="Mazatlán (cinco domicilios)", dia="PUBL. LUN 30-NOV 08:26",
  fecha_txt="comunicado del lunes 30-nov, 08:26 (gob.mx/sspc); día de los cateos no fijado",
  title="SINALOA · MAZATLÁN — CINCO CATEOS FEDERALES: DETENIDO UN LÍDER DE CÉLULA Y NUEVE PERSONAS MÁS",
  hecho="Mazatlán · cinco cateos con orden judicial · <b>10 detenidos</b>, entre ellos un señalado líder de célula, por comunicado leído (SSPC, gob.mx/sspc, 30-nov 08:26: «En Mazatlán, autoridades federales detienen al líder de una célula criminal vinculada con homicidios y tráfico de droga») · SSPC, Marina, FGR (AIC y FEMDO), Defensa y GN · <b>9 armas de fuego</b>, cartuchos de uso exclusivo con antiblindaje .50 sin cifra, 1 aditamento lanzagranadas, mochila antidron, 4 vehículos y 3 inmuebles, por comunicado leído · célula dedicada a narcomenudeo y homicidios, según el comunicado · día de los cateos: sábado 28, " + RES + " (🟢 cateos y detención)",
  panel="<b>10 detenidos</b>; 9 armas y un aditamento lanzagranadas", inst="SSPC, comunicado del 30-nov", nac="La Razón", conf="★★★★☆",
  campo="día de los cateos no fijado", I=1, N=1, R=2, A=0,
  fechadas=["gob.mx/sspc (2026-11-30 08:26)", "La Razón (2026/11/30)", "Línea Directa (2026-11-30)"], estatus="Confirmado", arm="ARG-161-ARM-001",
  desl="Mismo operativo que el renglón de Mazatlán del boletín federal del 27 al 29: se cuenta una vez (ARG-161-ARM-001). Alias por titulares: no se reproduce."),
 dict(id="ARG-161-011", estado="MX-GRO", region="Sureste", color="verde", impacto="mediano", fecha="2026-11-28", hora="comunicado publicado a las 18:23; hora de la detención no fijada", mu=0, he=0, cu=0, hk=18,
  ent="Guerrero", mun="Acapulco", dia="SÁB 28-NOV, POR COMUNICADO",
  fecha_txt="detención del sábado 28-nov, por comunicado leído; publicado a las 18:23",
  title="GUERRERO · ACAPULCO — LA FISCALÍA DETIENE A UN PRESUNTO INTEGRANTE DE «LOS RUSOS» POR UN HOMICIDIO EN UN BAR",
  hecho="Acapulco · <b>1 detenido</b> por orden de aprehensión por homicidio calificado, por comunicado leído (FGE Guerrero, 28-nov, 18:23: «FGE Guerrero detiene a “El Abuelo”, presunto integrante de “Los Rusos”, por homicidio calificado en Acapulco») · FGE con Defensa, GN, Semar, SSPC y SSP Guerrero · detención «este 28 de noviembre», por comunicado; hora no fijada · " + AP + " · " + RET + " · homicidio del 19-sep-2026 en un bar de la Costera, fracc. Condesa (🟢 orden de aprehensión cumplimentada)",
  panel="<b>1 detenido</b> por un homicidio en un bar", inst="FGE Guerrero, comunicado del 28-nov", nac="—", conf="★★★☆☆",
  campo="fuente institucional única; hora de la detención no fijada", I=1, N=0, R=0, A=0,
  fechadas=["fiscaliaguerrero.gob.mx (2026/11/28 18:23)"], estatus="Confirmado", arm=None,
  desl="Homicidio del 19-sep: no figura en ediciones previas con la Condesa. Identidad: no se reproduce."),
 dict(id="ARG-161-012", estado="MX-GRO", region="Sureste", color="verde", impacto="mediano", fecha="2026-11-28", hora="comunicado publicado a las 22:07; hora de la detención no fijada", mu=0, he=0, cu=0, hk=22,
  ent="Guerrero", mun="La Unión (aprehensión en Bahía de Banderas, Nay.)", dia="SÁB 28-NOV, POR COMUNICADO",
  fecha_txt="detención del sábado 28-nov, por comunicado leído; publicado a las 22:07",
  title="GUERRERO · LA UNIÓN — APREHENDEN EN NAYARIT A UN IMPLICADO EN UN SECUESTRO CON VÍCTIMA ASESINADA",
  hecho="La Unión de Isidoro Montes de Oca · <b>1 detenido</b> en Bahía de Banderas, Nay., por comunicado leído (FGE Guerrero, 28-nov, 22:07: «FGE Guerrero detiene en Nayarit a “El Barber” por el delito de secuestro cometido en La Unión») · Fiscalía contra el Secuestro de Guerrero con la Fiscalía de Nayarit, Defensa y GN · detención «este 28 de noviembre», por comunicado; hora no fijada · " + AP + " · " + RET + " · secuestro del 6-ago-2024 en una tienda; víctima hallada sin vida en Lázaro Cárdenas, Mich., pese al pago del rescate (🟢 orden de aprehensión cumplimentada)",
  panel="<b>1 detenido</b> por un secuestro con víctima asesinada", inst="FGE Guerrero, comunicado del 28-nov", nac="—", conf="★★★☆☆",
  campo="fuente institucional única; hora de la detención no fijada", I=1, N=0, R=0, A=0,
  fechadas=["fiscaliaguerrero.gob.mx (2026/11/28 22:07)"], estatus="Confirmado", arm=None,
  desl="Secuestro de 2024: no figura en ediciones previas. Identidad: no se reproduce."),
 dict(id="ARG-161-013", estado="MX-NLE", region="Noreste", color="verde", impacto="mediano", fecha="2026-11-29", hora="tarde (solo por resumen)", mu=0, he=0, cu=0, hk=15,
  ent="Nuevo León", mun="Galeana (carretera a Rayones, ejido San Lucas)", dia="PUBL. DOM 29-NOV, POR RUTA",
  fecha_txt="detención del sábado 28-nov por la tarde, solo por resumen; publicación del domingo 29-nov, por ruta",
  title="NUEVO LEÓN · GALEANA — FUERZA CIVIL DETIENE A DOS IMPLICADOS EN EL ATAQUE A UNA FAMILIA",
  hecho="Galeana · carretera a Rayones, " + RES + " · <b>2 detenidos</b>, por titular (ABC Noticias 2026/11/29: «Fuerza Civil detiene a dos implicados en ataque a familia en Galeana»; El Heraldo de Saltillo 2026/11/29) · Fuerza Civil, por titular · publicación domingo 29-NOV, por ruta · detención del sábado 28 por la tarde, " + DSR + " · " + AP + " · " + RET + " · 2 armas largas, 4 cargadores, 51 cartuchos, " + RES + ": en «reportado por medios» · ataque a una familia del 15 o 16-nov (fuentes divergentes): ARG-152-001, vínculo por titular; Boca del Refugio frente a ejido San Lucas (🟢 detención)",
  panel="<b>2 detenidos</b> por el ataque a una familia", inst=SB, nac="—", conf="★★★☆☆",
  campo="día de la detención solo por resumen; cifras de armas solo por resumen; Fuerza Civil citada por medios", I=0, N=0, R=4, A=0,
  fechadas=["ABC Noticias (2026/11/29)", "El Mañana (2026/11/29)", "El Heraldo de Saltillo (2026/11/29)", "La Prensa de Coahuila (2026/11/29)"], estatus="Parcialmente corroborado", arm=None, cual=True,
  desl="<code>SEGUIMIENTO DE ARG-152-001</code>, vínculo por titular, sin dos campos individualizadores: no confirmado; si no se confirma, la detención sigue siendo verde por derecho propio. El delito no se recalifica. Detenidos fuera del conteo de detenidos en aseguramiento (cifra de medio). Identidades: no se reproducen."),
 dict(id="ARG-161-014", estado="MX-VER", region="Golfo", color="verde", impacto="mediano", fecha="2026-11-30", hora="no fijada", mu=0, he=0, cu=0, hk=10,
  ent="Veracruz", mun="Texhuacán (Fiscalía Regional de Córdoba)", dia="PUBL. LUN 30-NOV, POR RUTA",
  fecha_txt="publicación lunes 30-nov, por ruta; día de la detención no fijado",
  title="VERACRUZ · TEXHUACÁN — DETIENEN A UN EXALCALDE DE TLAQUILPA POR EL ASESINATO DE UNA REGIDORA Y UN DIRIGENTE",
  hecho="Texhuacán · <b>exalcalde de Tlaquilpa detenido</b>, por titular (La Silla Rota 2026/11/30: «Detienen a exalcalde de Tlaquilpa y excandidato del PT por crimen de regidora de Texhuacan») · <b>4 detenidos</b>, por titular (Heraldo de México 2026/11/30: «Detienen a cuatro por asesinato de regidora de San Juan Texhuacán en Veracruz»); órdenes cumplimentadas y tres detenidos antes, " + RES + " · FGE Veracruz, Fiscalía Regional de Córdoba, " + RES + " · publicación lunes 30-NOV, por ruta · detención del domingo 29 ~20:15 en Córdoba (resumen) o del lunes 30 (Meganoticias): contradicho · " + FR + " · homicidio del 14-nov: ARG-151-001 (🟢 orden de aprehensión cumplimentada)",
  panel="<b>Exalcalde detenido</b> por el asesinato de una regidora", inst=SB, nac="La Silla Rota · Heraldo de México · Infobae", conf="★★★☆☆",
  campo="día de la detención no fijado; FGE citada por medios", I=0, N=3, R=2, A=0,
  fechadas=["La Silla Rota (2026/11/30)", "Heraldo de México (2026/11/30)", "Infobae (2026/11/30)", "Formato 7 (2026/11/30)"], estatus="Parcialmente corroborado", arm=None,
  desl="<code>SEGUIMIENTO DE ARG-151-001</code>: el homicidio no se recalifica; captura con orden cumplimentada de un exalcalde: verde; los tres capturados antes constan como seguimiento en ARGOS 157-158 y no se cuentan aquí. Apellido de la víctima contradicho entre medios. Identidades: no se reproducen."),
 dict(id="ARG-161-015", estado="MX-CHH", region="Noroeste", color="verde", impacto="pequeno", fecha="2026-11-30", hora="no fijada", mu=0, he=0, cu=0, hk=6,
  ent="Chihuahua", mun="Chihuahua (col. 3 de Mayo)", dia="PUBL. LUN 30-NOV, POR RUTA",
  fecha_txt="publicación lunes 30-nov, por ruta; día de la detención no fijado",
  title="CHIHUAHUA · CHIHUAHUA — TRAS UN REPORTE DE DISPAROS, LA POLICÍA MUNICIPAL DETIENE A TRES ELEMENTOS DE LA GUARDIA NACIONAL",
  hecho="Chihuahua · col. 3 de Mayo, por titular (Entre Líneas, sin fecha en la ruta: «Reporte de disparos termina con cuatro detenidos y armas aseguradas en la 3 de Mayo; son agentes de la GN») · <b>3 elementos de la GN detenidos</b>, por titular (El Diario de Chihuahua 2026/nov/30: «Tras reporte de disparos, detienen a tres de la GN»); <b>4 detenidos</b>, por titular (Entre Líneas); tres de la GN y una civil, por titular (El Bordo: «Detienen a tres de GN y una civil por disparos») · Policía Municipal, " + RES + " · publicación lunes 30-NOV, por ruta · noche del domingo 29, ~23:30, " + RES + " · " + FR + " · 1 o 2 pistolas 9 mm, cargadores y 15 cartuchos, " + RES + ", contradicho: en «reportado por medios» (🟢 detención)",
  panel="<b>4 detenidos</b>, 3 de ellos elementos de la GN, tras disparos", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora y armas solo por resumen; Policía Municipal citada por medios", I=0, N=0, R=9, A=0,
  fechadas=["El Diario de Chihuahua (2026/nov/30)", "diario.mx (2026/nov/30)"], estatus="Parcialmente corroborado", arm=None, cual=True,
  desl="Col. 3 de Mayo no figura en ediciones previas. «Detienen a 3, aseguran armas, droga y dinero en efectivo» (El Diario de Chihuahua 2026/nov/30): no acreditado si es el mismo hecho. Identidades: no publicadas."),
 dict(id="ARG-161-018", estado="MX-SIN", region="Noroeste", color="verde", impacto="pequeno", fecha="2026-11-30", hora="la del hecho asociado, contradicha (solo por resumen)", mu=0, he=0, cu=0, hk=14,
  ent="Sinaloa", mun="Mazatlán (fracc. San Marcos)", dia="LUN 30-NOV, POR RUTA",
  fecha_txt="lunes 30-nov, por la ruta del hecho asociado; hora contradicha",
  title="SINALOA · MAZATLÁN — DETIENEN A UNA MUJER TRAS EL ATAQUE A AGENTES EN SAN MARCOS",
  hecho="Mazatlán · San Marcos · <b>1 mujer detenida</b>, por titular; en flagrancia según la Fiscalía, " + RES + " (Viva la Noticia: «Un muerto y una mujer detenida tras ataque a elementos de Vicefiscalía en la zona sur en Mazatlán»; Sinaloa Hoy: «Ataque en San Marcos deja un civil sin vida y una mujer detenida; hay dos agentes involucrados») · Fiscalía de Sinaloa, " + RES + " · lunes 30-NOV, por la ruta del hecho asociado · " + FR + " · dos vehículos abandonados, " + RES + " (🟢 detención)",
  panel="<b>1 detenida</b> tras el ataque a agentes", inst=SB, nac="—", conf="★★★☆☆",
  campo="día solo por la ruta del hecho asociado; Fiscalía citada por medios", I=0, N=0, R=2, A=0,
  fechadas=["Revista Espejo (2026/11/30; hecho asociado)"], estatus="Parcialmente corroborado", arm=None,
  desl="Detención asociada a ARG-161-017: dos fichas por regla. Viva la Noticia sitúa el hecho en la «zona sur» y Noroeste en el norte de Mazatlán: contradicción de ubicación. Identidad: no se reproduce."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
F = {
 "001": dict(tipo="homicidio", lug="Campos de futbol Fresigol, calle Constituyentes, col. San Gabriel, Irapuato (resumen)", cuando="Dom 29-nov · ~17:00, al terminar un partido (resumen)", vic="<b>2 hombres muertos</b> (25 y 34 años, resumen) y <b>3 heridos</b>, espectadores (titular: El Universal; MVS y Diario de Yucatán 2026/11/30)", agr="Motociclistas, dos en una moto o cuatro (contradicho, resumen) · huyeron · <b>0 detenidos</b>", modus="Entran a la cancha y <b>disparan contra las gradas</b>", armas="Arma de fuego; tipo y calibre no publicados", aut="Fiscalía de Guanajuato (diligencias, resumen)", rsv="hora y agresores por resumen"),
 "002": dict(tipo="homicidio", lug="Calle Faisán Norte, col. La Veleta, Ecatepec (resumen)", cuando="Lun 30-nov · mañana (resumen)", vic="<b>2 muertos</b>, hombre y mujer, a bordo de un taxi", agr="<b>2 en una motocicleta</b>; huyeron (resumen) · <b>0 detenidos</b>", modus="Emparejan el taxi y <b>disparan</b>; el taxi choca contra una camioneta (resumen)", armas="Arma de fuego; calibre no publicado", aut="Fiscalía del Edomex; GN y Marina en el lugar (resumen)", rsv="hora por resumen"),
 "003": dict(tipo="homicidio", lug="Vivienda en zona de invasiones junto al canal El 7, cerca de Valles del Sol, sur de Culiacán", cuando="Dom 29-nov · noche (resumen)", vic="<b>1 hombre y 1 mujer muertos</b>", agr="No identificados · <b>0 detenidos</b>", modus="Ataque a balazos <b>dentro de la vivienda</b>", armas="Arma de fuego; calibre no publicado", aut="Fiscalía de Sinaloa (escena)", rsv="hora por resumen"),
 "004": dict(tipo="hallazgo", lug="Compuertas de un puente del canal San Lorenzo, sur de Culiacán", cuando="Dom 29-nov · hora no fijada", vic="1 hombre, 28 años (resumen), <b>agente activo de la Guardia Nacional</b>, desaparecido en Mazatlán desde el 18-nov (resumen)", agr="No identificados", modus="Cuerpo en el canal; «con huellas de violencia» (titular, La Silla Rota) frente a «causas naturales» (Quinto Poder, sin fuente oficial); causa <b>no informada por autoridad</b>", armas="—", aut="Bomberos de Culiacán (recuperación) · Semefo (resumen)", rsv="causa contradicha"),
 "005": dict(tipo="hallazgo", lug="Brecha San José Pupátaro (Peribán, Mich.)–Los Tazumbos (Jal.)", cuando="Sáb 28-nov · tarde (resumen); <b>hora frente a las 16:57 no fijada</b>", vic="<b>2 hombres</b>, de 25 a 30 años (resumen), <b>baleados</b>; uno sería un mando del Cártel de Los Reyes (titular, sin confirmar)", agr="No identificados", modus="Cuerpos en camino de terracería, con impactos de bala (resumen)", armas="Arma de fuego; calibre no publicado", aut="Fiscalía de Michoacán (levantamiento, resumen)", rsv="identidad sin confirmar"),
 "006": dict(tipo="autoridad", lug="Oficinas de la Fiscalía del Estado, carretera Tulum–Cobá", cuando="Sáb 28-nov · <b>madrugada</b> (resumen, dos reproducciones): <b>probable ventana de ARGOS 160</b>", vic="Instalaciones de la Fiscalía · <b>ningún lesionado</b>", agr="2 en motocicleta (Grupo Pirámide) o 3 hombres armados (Telediario): contradicho · huyeron · <b>0 detenidos</b>", modus="<b>Disparos contra la fachada</b>: 6 impactos (Sol Quintana Roo, en la ruta) o 5 (titular de El Buen Tono)", armas="Arma de fuego; calibre no publicado", aut="Fiscalía de Quintana Roo (citada por medios)", rsv="madrugada: probable retiro"),
 "007": dict(tipo="homicidio", lug="Vivienda de la col. CNOP, Culiacán", cuando="Dom 29-nov · tarde-noche, ~17:30 hora de Sinaloa (resumen)", vic="<b>1 hombre muerto</b>", agr="No identificados · <b>0 detenidos</b>", modus="Disparos dentro de la vivienda; <b>cartulina con mensaje</b> (titular: Noroeste; Luz Noticias)", armas="Arma de fuego; calibre no publicado", aut="Personal federal halló el cuerpo (resumen) · Fiscalía de Sinaloa", rsv="contenido del mensaje no publicado"),
 "008": dict(tipo="homicidio", lug="Libramiento Dos y av. Óscar Pérez Escobosa, fracc. Misiones, Mazatlán (resumen)", cuando="Sáb 28-nov · ~17:00 hora de Sinaloa, ~18:00 CDMX (resumen, una fuente)", vic="<b>1 hombre muerto</b>, motociclista, ~38 o ~40 años (resumen, contradicho)", agr="Dos hombres en otra motocicleta (resumen) · <b>0 detenidos</b>", modus="<b>Persecución</b> (titular) y disparos", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora junto a la frontera"),
 "009": dict(tipo="agresion", lug="Domicilio frente al Hospital Militar, Rincón de Mazatlán", cuando="Sáb 28-nov · hora no fijada", vic="<b>1 hombre herido</b>, 31 años, dos impactos (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="Ataque a balazos en un domicilio", armas="Arma de fuego", aut="—", rsv="hora no fijada"),
 "010": dict(tipo="detencion", lug="Cinco domicilios de Mazatlán", cuando="Comunicado lun 30-nov · 08:26 · cateos del sáb 28 (resumen)", vic="—", agr="<b>10 detenidos</b>, entre ellos un señalado líder de célula de narcomenudeo y homicidios (comunicado)", modus="Cinco cateos con orden judicial tras ubicar la zona de movilidad de la célula", armas="<b>9 armas de fuego</b>, cartuchos de uso exclusivo con antiblindaje .50, <b>1 aditamento lanzagranadas</b>, mochila antidron (comunicado)", aut="SSPC · Marina · FGR (AIC, FEMDO) · Defensa · GN · CNI", rsv="día de los cateos por resumen"),
 "011": dict(tipo="detencion", lug="Acapulco", cuando="Sáb 28-nov (comunicado) · publicado 18:23", vic="Hombre herido a balazos en un bar de la Costera, fracc. Condesa, el 19-sep; murió en el hospital", agr="<b>1 detenido</b>, señalado como integrante de «Los Rusos»", modus="Agresión armada en grupo dentro de un bar", armas="Arma de fuego", aut="FGE Guerrero · Defensa · GN · Semar · SSPC · SSP Guerrero", rsv="hora no fijada"),
 "012": dict(tipo="detencion", lug="Bahía de Banderas, Nay. (secuestro en La Unión, Gro.)", cuando="Sáb 28-nov (comunicado) · publicado 22:07", vic="Empleado de una tienda secuestrado el 6-ago-2024; <b>asesinado pese al pago</b>; cuerpo en Lázaro Cárdenas, Mich.", agr="<b>1 detenido</b>", modus="Privación de la libertad en una tienda; exigencia de rescate", armas="—", aut="FGE Guerrero (Fiscalía contra el Secuestro) · FGE Nayarit · Defensa · GN", rsv="hora no fijada"),
 "013": dict(tipo="detencion", lug="Carretera a Rayones, ejido San Lucas, Galeana (resumen)", cuando="Sáb 28-nov · tarde (resumen) · publicado dom 29", vic="Familia atacada el 15 o 16-nov, fuentes divergentes (ARG-152-001, <code>HEREDADO — NO REVERIFICADO</code>)", agr="<b>2 detenidos</b>, de 23 y 29 años, señalados de integrar una célula de sicarios (resumen)", modus="Detención en carretera", armas="2 largas, 4 cargadores, 51 cartuchos, 2 chalecos (resumen; no se suman)", aut="Fuerza Civil · Fiscalía de Nuevo León", rsv="vínculo con ARG-152-001 no confirmado"),
 "014": dict(tipo="detencion", lug="Sierra de Zongolica (Texhuacán y Tlaquilpa)", cuando="Publicado lun 30-nov · detención dom 29 ~20:15 o lun 30 (contradicho, resumen)", vic="Regidora y dirigente municipal asesinados el 14-nov en la carretera Apoxteca–Aticpac (ARG-151-001)", agr="<b>4 detenidos</b>, entre ellos el <b>exalcalde de Tlaquilpa</b> (titular); órdenes por homicidio y lesiones calificadas (resumen)", modus="Órdenes de aprehensión; internos en el penal de La Toma (resumen)", armas="—", aut="FGE Veracruz, Fiscalía Regional de Córdoba (resumen)", rsv="seguimiento de ARG-151-001; día contradicho"),
 "015": dict(tipo="detencion", lug="Col. 3 de Mayo, Chihuahua (resumen)", cuando="Noche del dom 29 · ~23:30 (resumen) · publicado lun 30", vic="—", agr="<b>3 elementos de la GN</b> y una mujer: <b>4 detenidos</b> (titulares)", modus="Reporte ciudadano de disparos", armas="1 o 2 pistolas 9 mm, cargadores, 15 cartuchos (resumen, contradicho; no se suman)", aut="Policía Municipal de Chihuahua (resumen)", rsv="armas contradichas"),
 "016": dict(tipo="agresion", lug="Col. Gabriel Leyva, Mazatlán", cuando="Sáb 28-nov · noche (resumen)", vic="<b>1 hombre herido</b>; posible deceso en el hospital, no verificado (Noroeste, sin fecha)", agr="No identificados · <b>0 detenidos</b>", modus="Ataque a balazos", armas="Arma de fuego", aut="—", rsv="posible deceso no verificado"),
 "017": dict(tipo="autoridad", lug="Calle San Alejandro, fracc. San Marcos, norte de Mazatlán (resumen)", cuando="Lun 30-nov · ~14:00 o ~14:30 CDMX (~13:00 o ~13:30 hora de Sinaloa; resumen, contradicho): <b>a ambos lados del cierre de las 14:20</b>", vic="<b>2 agentes de la Policía de Investigación heridos</b> (titular)", agr="<b>1 agresor muerto</b> en el lugar · 1 mujer detenida · Kia Río y Nissan Versa abandonados (resumen)", modus="<b>Ataque armado contra agentes</b> que realizaban trabajos de investigación (titular y resumen)", armas="Arma de fuego; calibre no publicado", aut="Fiscalía de Sinaloa (citada por medios)", rsv="hora y contexto no determinados"),
 "018": dict(tipo="detencion", lug="Fracc. San Marcos, Mazatlán", cuando="Lun 30-nov · hora del ataque, contradicha", vic="—", agr="<b>1 mujer detenida</b> (titular); en flagrancia (Fiscalía, resumen)", modus="Detención en el lugar del ataque a agentes (ARG-161-017)", armas="—", aut="Fiscalía de Sinaloa (resumen)", rsv="hora contradicha"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

SEN = [
 dict(id="ARG-161-SEN-001", fis="FGE Yucatán · comunicado del 30-nov (leído)", ent="Yucatán · Tizimín (col. Lázaro Cárdenas)", delito="Abuso sexual contra una menor de edad (causa penal 16/2026)", n=1, pena="8 años", multa="400 días de multa", rep="ordenada; monto no publicado", tipo="Procedimiento abreviado · Juez del Quinto Distrito Judicial", firme="no informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (1, 1)

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []
for r in R:
    r["color"] = "rec"; r["impacto"] = "grande" if r["col_orig"] == "rojo" else "mediano"

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
BF = "gob.mx/sspc, «El Gabinete de Seguridad del Gobierno de México informa acciones relevantes del 27, 28 y 29 de noviembre de 2026», publicado el 30-nov 10:59 (leído)"
AGR = "27 a 29-nov · agregado: <b>día no fijado</b>"
def A(i, est, reg, ent, mun, c, corp, nota, fecha="2026-11-29", ftxt=AGR, nd=None, ficha=None, fuentes=None, color="verde"):
    d = dict(id=f"ARG-161-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf="Medio", nota=nota, integra=True, ficha=ficha or f"ARG-161-ARM-{i:03d}", fuentes=fuentes or [BF])
    if nd: d["nd"] = nd
    return d
ARM = [
 A(1, "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (5 cateos)", [0, 0, 9, 1, 0, 0, 0, 0, 0, 10], "SSPC, Marina, FGR, Defensa y GN",
   "comunicado propio del 30-nov 08:26 y renglón del agregado: una sola vez; 9 armas sin desglose; cartuchos .50 y cargadores sin cifra; aditamento lanzagranadas en «especial», fuera de «armas»; mochila antidron",
   fecha="2026-11-30", ftxt="publicado lun 30-nov 08:26 · cateos del 28, solo por resumen", nd=[4, 5], ficha="ARG-161-010",
   fuentes=["gob.mx/sspc, «En Mazatlán, autoridades federales detienen al líder de una célula criminal vinculada con homicidios y tráfico de droga», 30-nov 08:26 (leído)", BF]),
 A(2, "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (El Tiro)", [0, 4, 0, 0, 245, 9, 0, 0, 0, 0], "Ejército y Policía Municipal (recorridos)",
   "fuente oficial única; 1 vehículo; <code>POSIBLE MISMO HECHO QUE ARG-160-002 — IDENTIDAD NO CONFIRMADA</code> (Línea Directa 2026-11-30 titula el aseguramiento «tras abatimiento de cuatro hombres armados en El Tiro»)"),
 A(3, "MX-SIN", "Noroeste", "Sinaloa", "Salvador Alvarado (Villa Benito Juárez)", [0, 1, 0, 0, 180, 0, 0, 0, 0, 0], "Ejército",
   "fuente oficial única; «una ametralladora» en largas; chaleco, 4 placas balísticas, casco, ponchallantas, vehículo robado"),
 A(4, "MX-SIN", "Noroeste", "Sinaloa", "El Rosario (Cajón Verde)", [0, 2, 0, 0, 300, 10, 0, 0, 0, 0], "Marina (recorridos)",
   "fuente oficial única; chaleco y 2 placas balísticas"),
 A(5, "MX-BCN", "Noroeste", "Baja California", "Playas de Rosarito y Tijuana (4 cateos)", [0, 0, 0, 0, 32, 3, 0, 0, 0, 2], "SSPC, FGR y Marina",
   "fuente oficial única; metanfetamina, 3 vehículos, 12 teléfonos"),
 A(6, "MX-BCN", "Noroeste", "Baja California", "Mexicali", [0, 0, 1, 0, 6, 1, 0, 0, 0, 2], "Marina y Policía Estatal",
   "fuente oficial única; «un arma de fuego» sin categoría; 2 vehículos"),
 A(7, "MX-BCN", "Noroeste", "Baja California", "Tecate (Chula Vista)", [0, 0, 0, 0, 60, 2, 0, 0, 0, 1], "Ejército (recorridos)",
   "fuente oficial única; radios y binoculares"),
 A(8, "MX-GUA", "Occidente", "Guanajuato", "Juventino Rosas (San Antonio de las Maravillas)", [0, 2, 0, 1, 37, 32, 0, 0, 0, 1], "GN y Fiscalía Estatal (cateo)",
   "fuente oficial única; aditamento lanzagranadas en «especial», fuera de «armas»; 55 kg de metanfetamina; 5 chalecos, 9 placas, 2 cascos; cateo del 27 solo por resumen", fecha="2026-11-27", ftxt="27-nov, solo por resumen · " + EAP),
 A(9, "MX-GRO", "Sureste", "Guerrero", "Iguala (cateo 1)", [1, 0, 0, 0, 29, 0, 0, 0, 0, 1], "FGR, SSPC y Ejército",
   "fuente oficial única; documentos y placas de circulación"),
 A(10, "MX-GRO", "Sureste", "Guerrero", "Iguala (cateo 2)", [0, 0, 1, 0, 4, 1, 0, 0, 0, 1], "SSPC, FGR y Ejército",
   "fuente oficial única; «un arma de fuego» sin categoría; equipos electrónicos y dosis"),
 A(11, "MX-PUE", "Centro", "Puebla", "Guadalupe Victoria (col. San José)", [0, 0, 4, 0, 55, 4, 0, 0, 0, 10], "GN, Ejército, Fiscalía, policías estatal y municipal",
   "fuente oficial única; «cuatro armas de fuego» sin categoría; 1 menor entre los detenidos; cateo con 5 policías heridos en la madrugada del 28, solo por resumen (ventana de 160); la FGE de Puebla da 17 detenidos en 8 cateos (por medios): se cuentan 10, una vez",
   fecha="2026-11-28", ftxt="madrugada del 28, solo por resumen · " + EAP, color="amarillo"),
 A(12, "MX-TAM", "Noreste", "Tamaulipas", "Nuevo Laredo", [0, 0, 0, 0, 577, 4, 0, 0, 0, 2], "Ejército y Fiscalía Estatal",
   "fuente oficial única; 1 persona liberada y 20 migrantes rescatados (2 menores); 4 vehículos, 3 robados"),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-161-013", "Nuevo León", "Galeana", "2 armas largas · 4 cargadores · 51 cartuchos · 2 chalecos · 2 detenidos", "ABC Noticias, El Mañana y El Heraldo de Saltillo (2026/11/29); cifras de armas por resumen"),
 ("ARG-161-015", "Chihuahua", "Chihuahua, col. 3 de Mayo", "1 o 2 pistolas 9 mm (contradicho) · cargadores · 15 cartuchos · 4 detenidos", "El Diario de Chihuahua y Entre Líneas (2026/11/30); armas por resumen"),
 ("ARG-161-ARM-011", "Puebla", "Guadalupe Victoria", "1 fusil M-4 · 1 rifle .22 · 2 pistolas 9 mm · 17 detenidos en 8 cateos", "FGE Puebla citada por Infobae (2026/11/29) y Diario Cambio; cifras por resumen; mismo operativo"),
 ("visto, sin ficha", "Chiapas", "Ocozocoautla (Lucio Cabañas)", "5 armas largas · 2 cortas · 19 cargadores · 580 cartuchos · 5 detenidos", "El Sol del Soconusco (2026/11/29), nota de la vinculación a proceso; día del aseguramiento no fijado; posible duplicidad con un comunicado de la GN"),
]

TOT = [sum(a["c"][i] for a in ARM if a["integra"]) for i in range(10)]
ARMAS = TOT[0] + TOT[1] + TOT[2]  # los aditamentos lanzagranadas («especial») no se cuentan como armas
ND = [True] * 10 if not any(a["integra"] for a in ARM) else [all(i in a.get("nd", []) for a in ARM if a["integra"]) for i in range(10)]
def tv(i, f=str): return "n/d" if ND[i] else f(TOT[i])
cnt = {k: sum(1 for e in E if e["color"] == k) for k in ("rojo", "amarillo", "verde")}
cnt_rec = {k: sum(1 for r in R if r["col_orig"] == k) for k in ("rojo", "amarillo", "verde")}
ENT = sorted(set(e["estado"] for e in E))
MU = sum(e["mu"] for e in E); HE = sum(e["he"] for e in E); CU = sum(e["cu"] for e in E)
NFR = sum(1 for e in E if "FRONTERA DE VENTANA" in e["hecho"])
NAP = sum(1 for e in E if "DÍA DE APERTURA" in e["hecho"])
NRET = sum(1 for e in E if "SE RETIRA DE ESTE TOTAL" in e["hecho"])
HORAS = 45 + 23 / 60
DENS = f"{len(E) / HORAS:.2f}".replace(".", ",")
RPH = f"{cnt['rojo'] / HORAS:.2f}".replace(".", ",")
ENT_ROJO = sorted(set(e["estado"] for e in E if e["color"] == "rojo"))
RREG = {g: sum(1 for e in E if e["color"] == "rojo" and e["region"] == g) for g in ("Noroeste", "Noreste", "Occidente", "Centro", "Golfo", "Sureste")}
SINA = sum(1 for e in E if e["estado"] == "MX-SIN")
AREG = {}
for a in ARM:
    g = AREG.setdefault(a["region"], [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
assert TOT == [1, 9, 15, 2, 1525, 66, 0, 0, 0, 30] and ARMAS == 25, (TOT, ND)
EAPN = sum(sum(a["c"][:3]) for a in ARM if "EVENTO ANTERIOR" in a["fecha_txt"])
assert EAPN == 6, EAPN
assert AREG == {"Noroeste": [17, 823, 25, 15], "Occidente": [2, 37, 32, 1], "Sureste": [2, 33, 1, 2], "Centro": [4, 55, 4, 10], "Noreste": [0, 577, 4, 2]}, AREG
assert cnt == {"rojo": 6, "amarillo": 5, "verde": 7}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (8, 7, 3), (MU, HE, CU)
assert DENS == "0,40" and RPH == "0,13", (DENS, RPH)
assert (NAP, NFR, NRET) == (8, 5, 8), (NAP, NFR, NRET)
assert len(ENT) == 9 and len(ENT_ROJO) == 5, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 2, "Noreste": 0, "Occidente": 2, "Centro": 1, "Golfo": 0, "Sureste": 1}, RREG
assert SINA == 9, SINA
assert sorted(e["id"] for e in E) == [f"ARG-161-{i+1:03d}" for i in range(len(E))]
for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] == "★★☆☆☆"), x["id"]
    assert "2026-11-28" <= x["fecha"] <= "2026-11-30", x["id"]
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
TIPO_TXT = {"homicidio": "Homicidio", "autoridad": "Agresión a autoridad", "hallazgo": "Hallazgo de cuerpos", "agresion": "Agresión armada", "detencion": "Detención", "rescate": "Localización de víctimas"}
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
    if "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 16:57 del 28, pasa a ARGOS 160")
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
head = head.replace("<title>ARGOS 160 — Reporte Nacional de Seguridad — 2026-11-28</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE SINALOA EL DICTAMEN DE CAUSA DE MUERTE Y LA CARPETA DE DESAPARICIÓN DEL CASO</b> ARG-161-004.
      <br><b>2. SOLICITE A LA FISCALÍA DE GUANAJUATO EL INFORME BALÍSTICO Y SU COTEJO CON</b> ARG-157-007 (ARG-161-001).
      <br><b>3. SOLICITE A LA FISCALÍA DE MICHOACÁN LA IDENTIFICACIÓN FORENSE Y LA HORA DE LOCALIZACIÓN DEL CASO</b> ARG-161-005.
      <br><b>4. SOLICITE A LA FGR EL INVENTARIO DESGLOSADO POR TIPO Y CALIBRE DEL OPERATIVO</b> ARG-161-010.
      <br><b>5. SOLICITE A LAS FISCALÍAS DE SINALOA Y QUINTANA ROO EL PARTE CON HORA OFICIAL DE LAS AGRESIONES A SU PERSONAL E INSTALACIONES</b> (ARG-161-017 y -006).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-11-28", "2026-11-29", "2026-11-30")}
assert DIA == {"2026-11-28": 7, "2026-11-29": 5, "2026-11-30": 6}, DIA
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "homicidio, cuerpos, autoridad"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "homicidio único, agresión"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "detenciones y cateos"),
 ptile("muertos", "Muertos por agresión", MU, "agresor muerto en San Marcos, fuera"),
 ptile("heridos", "Heridos", HE, "cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "sin causa oficial"),
 ptile("armas", "Armas aseguradas", ARMAS, f"{fmt(TOT[4])} cartuchos · {TOT[5]} cargadores · {EAPN} de evento anterior"),
 ptile("detenidos", "Detenidos en aseguramiento", TOT[9], "cifra de autoridad"),
 ptile("sentencia", "Sentencias", NSEN, f"{NPERS} persona · Yucatán"),
 ptile("recup", "Recuperaciones", len(R), "ventana de 160"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>28-nov 16:57 → 30-nov 14:20 CDMX</b> (<b>{DUR}</b>) · sáb 28 (desde 16:57; 7 h 03) · dom 29 (24 h) · lun 30 (hasta 14:20; 14 h 20) · <b>{len(E)} hechos propios</b> en <b>{len(ENT)} entidades</b> ·
    <b>densidad {DENS} hechos/hora</b> · por fecha asignada (verdes por publicación): sáb 28 <b>{DIA["2026-11-28"]}</b> · dom 29 <b>{DIA["2026-11-29"]}</b> · lun 30 <b>{DIA["2026-11-30"]}</b>; duración, densidad y reparto, <b>cálculo propio</b> · <b>ninguna recuperación de la ventana de ARGOS 160</b>
  </p>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Entidad · Municipio</th><th>Hecho</th><th>Nivel de riesgo</th><th>Fuente institucional</th><th>Fuente nacional</th><th>Confianza</th><th>ARG-ID</th></tr></thead>
    <tbody>
{rows_own}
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
    <b>Armamento</b>: cifras <b>leídas</b> en el boletín federal del 27 al 29 (publicado el 30 a las 10:59) y en el comunicado de Mazatlán del 30 (08:26); el agregado no fija el día · <b>cuerpos</b>: sin causa de muerte informada por autoridad
    <br><code>BALANCES, NO SE INTEGRAN</code>: Mazatlán, «Dos asesinados y dos heridos dejan ataques en Mazatlán» (Meganoticias, 28-nov; incluye el bar de la Marina, ARG-160-017) · Guanajuato, «suman 21 víctimas en agresiones similares» (Latinus 2026/11/29; alcance no precisado; N+ da 18 solo en Irapuato).
    <br><b>Vistos, fuera de totales</b>: <b>Zaachila, Oax.</b>, carretera a San Miguel Peras, 1 hombre muerto, dom 29 por la tarde {RES} (ninguna ruta con día) · <b>Xel-Há–Chemuyil, Q. Roo</b>, camioneta baleada e incendiada: día contradicho («este viernes» en nota con ruta del 30) · <b>Cuautla, Mor.</b>, disparos contra un negocio, sin lesionados: sin día · <b>Temixco, Mor.</b>, cateo con 3 armas: sin día · <b>Ventana de 160</b>: Guadalupe Victoria, Pue., cateo con 5 policías heridos (madrugada del 28, Retodiario y Síntesis 2026/11/28; 🟡) · Villanueva, Zac., 3 asaltantes abatidos (27-nov; 🟡) · Oaxaca, puente Valerio Trujano, 1 muerto y 1 herida (madrugada del 28, {RES}) · <b>Posteriores al cierre</b>: FGE Guerrero, detenidos por un homicidio en Iguala (14:54) · aduana de Ciudad Hidalgo, 400 kg de cocaína (SSPC, 15:14).
    <br><code>FE DE ERRATAS — ARGOS 160</code>: <b>Tapanatepec (ARG-160-004)</b>: se resuelve la alternativa publicada «director o exdirector»: <b>exdirector</b> de Protección Civil de Cintalapa, por mayoría de titulares (Tribuna y Sociedad Noticias 2026/11/28; El Sol del Soconusco 2026/11/29); sin efecto en totales · <b>San Antonio de la Cal (ARG-160-014)</b>: boletín 3020 <b>leído</b> en portal.fgeo.gob.mx, publicado el 27; sin armas; día del cateo no fijado en el texto · <b>Coatzacoalcos y Omealca (ARG-160-015)</b>: acciones del miércoles 25 y el jueves 26, {RES}; la cifra «1 corta, 1 larga, 3 detenidos» de «reportado por medios» puede ser de otro boletín: <b>deja de citarse</b> · <b>El Tiro (ARG-160-002)</b>: posible correspondencia con el aseguramiento con cifra de autoridad ARG-161-ARM-002; identidad no confirmada · <b>Chapala (ARG-160-ARM-005)</b>: mismas cifras que el balance federal del 25 (ARG-158-016): duplicidad confirmada; sigue fuera del total · <b>Sentencias de ARGOS 160</b>: 2 → 3; personas 3 → 4; pena acumulada 60 años 3 días → 256 años 3 días (cálculo propio); omitida Querétaro, 196 años (49 por cada uno de cuatro homicidios calificados; sentencia del 25-sep, publicada el 27-nov en fiscaliageneralqro.gob.mx, <b>leído</b>).
    <br><b>Seguimiento, fuera del semáforo</b>: <b>Mazatlán, cerrajería (ARG-159-001)</b>: imputación a un detenido por los cuatro homicidios (Línea Directa 2026-11-30); relación con los detenidos de ARG-161-010 no acreditada.
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-161-{i:03d}"]) for i in (1, 2, 3, 4, 5, 6))
co2 = "\n".join(ficha(byid[f"ARG-161-{i:03d}"]) for i in (17, 7, 8, 9, 16))
co3 = "\n".join(ficha(byid[f"ARG-161-{i:03d}"]) for i in (10, 18, 11, 12, 13, 14, 15))
assert sorted(re.findall(r'id="(ARG-161-0\d\d)"', co1 + co2 + co3)) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
tiles = "\n".join([
 tile(0, "Armas cortas", tv(0), "Iguala"),
 tile(1, "Armas largas", tv(1), "El Tiro · El Rosario · Juventino Rosas · Salvador Alvarado"),
 tile(2, "Sin categoría", tv(2), "Mazatlán 9 · Guadalupe Victoria 4 · Mexicali · Iguala"),
 tile(3, "Cartuchos", tv(4, fmt), "más cartuchos .50 sin cifra (Mazatlán)"),
 tile(4, "Cargadores", tv(5), "más cargadores sin cifra (Mazatlán)"),
 tile(5, "Granadas", tv(6), "ninguna publicada"),
 tile(6, "AEI", tv(7), "ninguno publicado"),
 tile(7, "Explosivos", tv(8), "ninguno publicado"),
 tile(8, "Armamento especial", tv(3), "2 aditamentos lanzagranadas (Mazatlán · Juventino Rosas); fuera de «armas»"),
 tile(9, "Detenidos", tv(9), "en eventos con aseguramiento"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama.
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
    return f'      <tr id="{a["id"]}"{st}><td><code>{a["id"]}</code></td><td>{a["ent"]}</td><td>{a["mun"]}</td><td>{a["fecha_txt"]}</td>{cells}<td>{det}</td><td>{a["corp"]}</td><td><b>{a["conf"]}</b><br><span class="muted-note">{a["nota"]}</span></td></tr>'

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
    <b>Fuente</b>: boletín del Gabinete de Seguridad del 27, 28 y 29-nov, <b>leído en gob.mx/sspc</b> (publicado el 30 a las 10:59), y comunicado de la SSPC sobre Mazatlán (30-nov, 08:26, leído). El agregado no fija el día: las acciones del 27 y del 28 antes de las 16:57 son <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code> · <b>Lectura regional</b> (cálculo propio): {REG}.
  </p>
  <div class="section-head" style="margin-top:10px;">REPORTADO POR MEDIOS — NO SE SUMA AL TOTAL</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Ficha</th><th>Entidad · Municipio</th><th>Cifra publicada</th><th>Quién la publica</th></tr></thead>
    <tbody>
{medrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <br><b>BOLETÍN FEDERAL</b>: __FED17__ · un agregado no fija el día ni la hora de cada acción.
    <br><b>Acciones del mismo agregado sin armamento</b>: Tijuana, 12 kg de cocaína en un autobús · Ciudad Juárez, 1 detenido, más de 5 millones de pesos y droga · Nogales, Son., 6,945 pastillas de fentanilo · Culiacán, El Diez, 8,307 kg de químicos para metanfetamina · Veracruz, orden de aprehensión por trata (pornografía infantil) · Tijuana y Corregidora, red de tráfico de personas: ya es ARG-160-019.
    <br><code>NO INTEGRADOS</code>: <b>Ocozocoautla, Chis.</b>: solo medios; día no fijado · <b>Temixco, Mor.</b>: sin día.
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
sent = f'''  <div class="conteo">
    <div class="tile">{svg("sentencia", 22)}<span class="lbl">Sentencias condenatorias</span><span class="num">{NSEN}</span><span class="sub">procedimiento abreviado</span></div>
    <div class="tile">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">abuso sexual a una menor</span></div>
    <div class="tile">{svg("cuando", 22)}<span class="lbl">Pena acumulada</span><span class="num">8 años</span><span class="sub">una persona</span></div>
    <div class="tile cero">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">n/d</span><span class="sub">ordenada, sin monto publicado</span></div>
    <div class="tile">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">1</span><span class="sub">Yucatán</span></div>
  </div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">ARG-161-SEN-001: comunicado publicado el lunes 30-nov sin hora: {FR} · fecha de la sentencia no publicada · nombre del sentenciado: no se reproduce.</p>
''' + f'''  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Sonora</b><br>Magdalena de Kino</td><td>Homicidio de un agente de la AMIC en el ataque a sus instalaciones (ARG-144-001); procedimiento abreviado (El Imparcial 2026/11/30: «Condenan a 25 años de prisión a cada uno de los dos responsables del homicidio de un agente de la AMIC en Magdalena de Kino»)</td><td>25 años a cada uno de 2, por titular</td><td>Fiscalía de Sonora {RES}</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · portal de la fiscalía sin respuesta · fecha de la sentencia no publicada</td><td>Bajo</td></tr>
      <tr><td><b>Nuevo León</b><br>General Terán</td><td>Detenido con arsenal en enero de 2024 (MVS 2026/11/30: «Condenan a 8 años a hombre detenido con arsenal en General Terán»; General Bravo, una sola arma y juicio oral, {RES}: contradicho)</td><td>8 años, por titular</td><td>No nombrada en el titular</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · fuente periodística única · comunicado no localizado</td><td>Bajo</td></tr>
      <tr><td><b>San Luis Potosí</b></td><td>Portación de armas sin licencia (Potosinoticias 2026/11/29, título por la ruta: «Sentencian a dos hombres a cuatro años de prisión por portar armas sin licencia en SLP»)</td><td>4 años a cada uno de 2, por titular</td><td>FGR {RES}</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · fuente periodística única</td><td>Bajo</td></tr>
      <tr><td><b>Estado de México</b><br>Chicoloapan y Metepec</td><td>Desaparición cometida por particulares, 4 sentenciados (NotiMx, ruta sin día) · feminicidio, conductor de plataforma (Capital México, sin fecha)</td><td>35 años y 40 años, por titular</td><td>FGJEM {RES}</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · portal de la FGJEM sin respuesta · día de publicación no fijado</td><td>No confirmado</td></tr>
      <tr><td><b>Sonora</b><br>Cajeme</td><td>Siete hombres detenidos con fusiles en 2023 (NX Noticias; Hoy Tamaulipas: «Dan hasta 17 años de cárcel a siete por arsenal en Sonora»; sin fecha en la ruta)</td><td>14 años 6 meses a 17 años, por resumen</td><td>FGR {RES}</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · difundida el sábado 28 {RES}, hora no fijada · sin URL propia</td><td>Bajo</td></tr>
      <tr><td colspan="6"><b>Fuera de ventana</b>: Querétaro, 196 años por cuatro homicidios (27-nov, leído): ventana de 160, ver fe de erratas · Guerrero, 40 años por feminicidio en Tlapa (26-nov) · Jiquipilco, Edomex, 181 años (26-nov) · FGR DPE/5420 y 5421, Cancún (27-nov) y Noticaribe, Tulum y Playa del Carmen (2026/11/27): misma pena, posible duplicidad. <b>Retirado de candidatos</b>: Reynosa, 125 años (FGJE-476-2026): segunda edición sin boletín en <code>fgjtam.gob.mx</code> y publicado el 26 o 27-nov.</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, por búsqueda dirigida; <code>fgr.org.mx</code> y <code>cedac.fgr.org.mx</code> sin respuesta directa (código 000 y 503)</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>29 de 32</b>; lectura directa del portal: Yucatán, Guerrero, Oaxaca, Querétaro, CDMX y Coahuila</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Yucatán, comunicado del 30-nov, <b>leído en el portal</b></td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code></td><td><b>5</b>: Guerrero, Oaxaca, Querétaro, CDMX (listados leídos; ninguna sentencia del 28 al 30) · Coahuila (portada leída; último boletín de agosto)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>23</b> fiscalías estatales (Jalisco: portal en Angular, no leído)</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>3</b>: Son (dominio sin páginas y sin respuesta), NL (sin páginas del dominio) · Camp (dominio no localizado, octava edición)</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Semar, Defensa, GN), <code>gabinetedeseguridad.gob.mx</code>, <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>fgjcdmx.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>fiscalia.jalisco.gob.mx</code> (Angular) · <b>sin respuesta</b> (000, 403 o 503): <code>fgr.org.mx</code>, <code>fgjtam.gob.mx</code>, <code>fiscaliatabasco.gob.mx</code>, <code>fiscaliasinaloa.mx</code>, <code>fiscalia.sonora.gob.mx</code>, <code>fiscaliamorelos.gob.mx</code>, <code>fiscalia.puebla.gob.mx</code>, <code>fgjem.edomex.gob.mx</code>, <code>veracruz.gob.mx</code>, <code>fgeqroo.gob.mx</code>, <code>fge.chiapas.gob.mx</code>, <code>fiscalia.durango.gob.mx</code>, <code>fiscalia.chihuahua.gob.mx</code>, <code>fiscalianl.gob.mx</code>: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: <b>consulta propia</b> en 24 entidades; solo consulta amplia en 8 —SLP · Col, Nay, Ags · CDMX, Mor, Tlax, Qro— · <b>armamento: 19 de 32 por dominio oficial</b> más el boletín federal · <code>NO REVISADA</code> por dominio estatal (13; con renglones del boletín federal en BC y Sin): BC, BCS, Son, Sin, Dgo · Coah, NL, Tamps, SLP · CDMX, Edomex · Chis, Camp</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 4 fichas y 12 aseguramientos, sin dos medios nacionales y un regional en ninguna</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Alto impacto</b>: {cnt["rojo"]} eventos en {len(ENT_ROJO)} entidades (ARG-161-001 a -006); {RPH} rojos por hora (cálculo propio).
      <br><b>2.</b> <b>Rojos por región</b>: Noroeste {RREG["Noroeste"]} · Occidente {RREG["Occidente"]} · Centro {RREG["Centro"]} · Sureste {RREG["Sureste"]} · Noreste y Golfo 0 (cálculo propio).
      <br><b>3.</b> <b>Violencia operativa</b>: {cnt["amarillo"]} eventos, todos en Mazatlán y Culiacán (ARG-161-007 a -009, -016 y -017).
      <br><b>4.</b> <b>Respuesta institucional</b>: {cnt["verde"]} acciones, 3 con documento oficial leído; armamento y sentencias en sus páginas.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES SIN MÁS CON LOS DE OTRAS EDICIONES: VENTANA DE 45 H 23 MIN FRENTE A 32 H 54 MIN DE ARGOS 160; OCHO HECHOS DEL DÍA DE APERTURA SIN HORA (TULUM, PROBABLE MADRUGADA DEL 28); ARMAMENTO DE UN AGREGADO DE TRES DÍAS. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. PATRÓN DE ATAQUE DESDE MOTOCICLETA CONTRA BLANCOS EN ESPACIOS ABIERTOS</b> (ARG-161-001 y -002): en Irapuato y Ecatepec, agresores en motocicleta disparan y huyen; vínculo no acreditado. Línea: <b>vigilar el uso de motocicletas en ataques a concentraciones y a vehículos de servicio público</b>.
      <br><b>2. HOMICIDIOS DENTRO DE VIVIENDAS EN CULIACÁN, UNO CON MENSAJE</b> (ARG-161-003 y -007): dos ataques domiciliarios la tarde-noche del domingo 29; vínculo no acreditado. Línea: <b>establecer la atribución del mensaje escrito de la CNOP</b>.
      <br><b>3. PERSONAL DE SEGURIDAD COMO VÍCTIMA Y COMO DETENIDO</b> (ARG-161-004, -015 y -017): Guardia Nacional y Policía de Investigación agredidas o implicadas en dos entidades del corte; vínculo no acreditado. Línea: <b>solicitar a la GN el registro de personal ausente o procesado en Sinaloa y Chihuahua en noviembre</b>.
      <br><b>4. MUNICIÓN ANTIBLINDAJE Y ADITAMENTOS LANZAGRANADAS EN CÉLULAS URBANAS</b> (ARG-161-ARM-001 y -008): cartuchos .50 en cateos domiciliarios de Mazatlán y aditamento lanzagranadas en Juventino Rosas. Línea: <b>rastrear el origen de los cartuchos .50 asegurados en domicilios</b>.
      <br><b>5. FRANJA PERIBÁN–LOS REYES–JILOTLÁN TRAS EL ENFRENTAMIENTO DEL 25-NOV</b> (ARG-161-005; ARG-158-002): cuerpos baleados en la brecha Michoacán–Jalisco tres días después; la pertenencia de una víctima a un cártel, sin confirmar; vínculo no acreditado. Línea: <b>vigilar la recomposición de células en esa franja</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>gabinetedeseguridad.gob.mx</b> — responde (200); cifras preliminares de homicidio de la ventana no extraídas · <b>SESNSP e INEGI</b>: <code>NO REVISADOS</code> en esta edición.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "acciones del 27, 28 y 29-nov: <b>agregado leído en <code>gob.mx/sspc</code></b>, publicado el 30-nov a las 10:59 · comunicado propio de Mazatlán, 30-nov 08:26 (ARG-161-010) · comunicado de la aduana de Ciudad Hidalgo, 30-nov 15:14: posterior al cierre · Defensa: comunicados del 28-nov a las 15:59 y 16:02, anteriores a la apertura · Semar: sin comunicado operativo en la ventana · Guardia Nacional: último comunicado del 25-nov, de proximidad social")
arm2 = arm2.replace("__FED17__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO: IRAPUATO, ECATEPEC, CULIACÁN, PERIBÁN Y TULUM", co1)
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA: MAZATLÁN Y CULIACÁN", co2)
 + page("CRIMEN ORGANIZADO (III) — ACCIONES INSTITUCIONALES: MAZATLÁN (DOS), GUERRERO, NUEVO LEÓN, VERACRUZ Y CHIHUAHUA", co3)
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
# la ventana de 161 toca tres fechas de calendario (28, 29 y 30-nov); la plantilla de 160 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1, "plantilla de 160 con WINDOW_DAYS = 2"
script = script.replace("WINDOW_DAYS = 2;", "WINDOW_DAYS = 3;")
assert script.count("WINDOW_DAYS = 3;") == 1
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
