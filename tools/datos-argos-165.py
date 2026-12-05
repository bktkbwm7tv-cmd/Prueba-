# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 165.
Uso: python3 tools/datos-argos-165.py reports/argos-2026-12-04.html reports/argos-2026-12-05.html
Ventana: 4-dic 08:00 → 5-dic 13:22 CDMX (29 h 22 min; vie 4 · sáb 5). Archivo: argos-2026-12-05.html.
La hora de «Consulta» se fija al cierre de procedencia-cifras R2 con la variable ARGOS_CONSULTA (HH:MM)."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "165", "2026-12-05", "13:22"
CONSULTA = "2026-12-05, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "29 h 22 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 08:00 DEL 4, ES DE LA VENTANA DE ARGOS 164 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 08:00 DEL 4, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CTX = "<code>PATRULLAJE U OPERATIVO NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
SSPZ = "ssp.zacatecas.gob.mx, «Repelen Fuerzas de Seguridad agresión armada y aseguran arsenal en Tlaltenango», 5-dic 10:13 (leído)"
MAR = "gob.mx/semar, «Marina, en coordinación con autoridades federales, inhabilita dos laboratorios clandestinos de metanfetamina en Sinaloa y Durango», 5-dic 12:27 (leído)"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
E = [
 # ======================= ROJOS
 dict(id="ARG-165-001", estado="MX-ZAC", region="Noreste", color="rojo", impacto="grande", fecha="2026-12-04", hora="viernes 4, por titular; hora no fijada («antes de las 16:00», solo por resumen)", mu=0, he=0, cu=0, hk=16,
  ent="Zacatecas", mun="Tlaltenango de Sánchez Román; bloqueos en Momax y Mezquital del Oro", dia="VIE 4-DIC, POR TITULAR",
  fecha_txt="viernes 4-dic, por titular; hora no fijada",
  title="ZACATECAS · TLALTENANGO — CÉLULA DEL CJNG AGREDE A FUERZAS FEDERALES EN PATRULLAJE; UN AGRESOR ABATIDO, LANZAGRANADAS ASEGURADO Y NARCOBLOQUEOS EN MOMAX Y MEZQUITAL DEL ORO",
  hecho="Tlaltenango · viernes 4-DIC, por titular (Maya Comunicación: «Defensa reporta enfrentamiento con el CJNG en Tlaltenango el viernes 4»; El Financiero 2026/12/04: «Violencia en Zacatecas: Reportan nueva agresión contra fuerzas de seguridad en Tlaltenango») · " + AP + " · " + RET + " · SSP Zacatecas, comunicado del 5-dic 10:13 (leído): «durante patrullajes de vigilancia y reconocimientos terrestres… personal de las Fuerzas de Seguridad fue agredido con armas de fuego» · <b>1 presunto delincuente «reducido»</b> (comunicado); <b>abatido</b>, por titular (La Razón 2026/12/05) · <b>5 fusiles de asalto, 1 arma corta, 1 aditamento lanzagranadas, 2 granadas de 40 mm, 13 granadas de humo, 51 cargadores, «más de mil cartuchos»</b> (" + CND + "), 3 vehículos (2 con reporte de robo), equipo táctico con siglas CJNG (comunicado) · <b>bloqueos en Momax y Mezquital del Oro</b> (comunicado); vehículos incendiados en la federal 23, número no determinado (titular de La Razón 2026/12/04: «…queman un auto») · Plan Antibloqueo, operativo terrestre y aéreo (comunicado) · " + NOD + " · ARG-165-ARM-001",
  panel="<b>Agresión a patrullaje</b>: 1 agresor abatido; lanzagranadas y 15 granadas; bloqueos en 2 municipios", inst="SSP Zacatecas (comunicado leído)", nac="El Financiero · La Razón · Excélsior · Heraldo", conf="★★★★☆",
  campo="hora del ataque no fijada; vehículos incendiados sin cifra", I=1, N=6, R=3, A=0,
  fechadas=["ssp.zacatecas.gob.mx (5-dic 10:13)", "El Financiero (2026/12/04)", "La Razón (2026/12/05)"], estatus="Confirmado", arm="ARG-165-ARM-001",
  desl="Sin ficha previa en Tlaltenango, Momax o Mezquital del Oro. Explosiones de Villanueva y Tabasco, Zac. (ARG-163-021 y -REC-001): otros municipios y otro día. Defensa citada por medios con cifras distintas (4 largas, 1 corta, 1 lanzagranadas, 1 granada de 40 mm, 4 de humo; " + RES + "): tabla «no se suma». Identidad del abatido: no publicada."),
 dict(id="ARG-165-002", estado="MX-SIN", region="Noroeste", color="rojo", impacto="mediano", fecha="2026-12-04", hora="~16:00 local, ~17:00 CDMX (solo por resumen)", mu=1, he=0, cu=0, hk=17,
  ent="Sinaloa", mun="Mazatlán (col. Francisco I. Madero, zona de tolerancia)", dia="VIE 4-DIC, POR RUTA",
  fecha_txt="viernes 4-dic, por ruta; ~16:00 local, solo por resumen",
  title="SINALOA · MAZATLÁN — LANZAN UN ARTEFACTO EXPLOSIVO DENTRO DE UN BAR DE LA ZONA DE TOLERANCIA: UN MUERTO",
  hecho="Mazatlán · <code>COL. FRANCISCO I. MADERO, ZONA DE TOLERANCIA</code>, bar «El Famoso» " + PR + " · viernes 4-DIC, por ruta (Los Noticieristas 2026/12/4: «Fallece una persona en explosión de artefacto en bar de Mazatlán»; Luz Noticias 2026-12-04: «Atacan con explosivo un bar en Mazatlán; un hombre perdió la vida») · ~16:00 local, " + RES + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, por titular; 45 a 50 o 50 a 55 años " + PR + " · sujetos entran al bar y <b>arrojan el artefacto</b> " + PR + "; composición no informada por autoridad (🔴 uso de explosivo) · FGE Sinaloa en la escena; sin comunicado " + PR + " · " + NOD,
  panel="<b>1 muerto</b> por artefacto explosivo lanzado en un bar", inst=SB, nac="Infobae", conf="★★★☆☆",
  campo="hora y modus solo por resumen; tipo de artefacto no informado por autoridad", I=0, N=1, R=4, A=0,
  fechadas=["Los Noticieristas (2026/12/4)", "Luz Noticias (2026-12-04)", "Infobae (2026/12/05)"], estatus="Parcialmente corroborado", arm=None,
  desl="Sin ficha previa de este bar. Distinto de ARG-165-005 a -009 (otros puntos de Mazatlán y Culiacán, otro modus). Nombre del bar contradicho («El Famoso» o «El Famosos»); edad contradicha: 45 a 50 (Noroeste, Meganoticias) frente a 50 a 55 (Sinaloa Hoy), todas por resumen."),
 dict(id="ARG-165-003", estado="MX-SIN", region="Noroeste", color="rojo", impacto="mediano", fecha="2026-12-05", hora="mañana del sábado; reporte ~07:10 local, ~08:10 CDMX (solo por resumen)", mu=2, he=0, cu=0, hk=8,
  ent="Sinaloa", mun="El Rosario (carretera a Cacalotán)", dia="SÁB 5-DIC, POR RUTA",
  fecha_txt="sábado 5-dic, por ruta; mañana, solo por resumen",
  title="SINALOA · EL ROSARIO — DOS HOMBRES ASESINADOS A BALAZOS TRAS UNA BALACERA EN LA CARRETERA A CACALOTÁN",
  hecho="El Rosario · <code>CARRETERA A CACALOTÁN</code> · sábado 5-DIC, por ruta (Los Noticieristas 2026/12/5: «Reportan dos hombres ejecutados tras fuerte balacera en carretera a Cacalotán, El Rosario, Sinaloa»; Luz Noticias 2026-12-05: «Hallan a dos hombres asesinados a balazos en carretera a Cacalotán, en El Rosario») · disparos desde las 23:30 del viernes 4 y reporte ~07:10 local del sábado " + PR + " · " + FR + " · <b>2 hombres muertos</b>, por titular (🔴 homicidio múltiple) · perseguidos por armados en dos vehículos " + PR + " · «tras enfrentamiento a balazos» (Viva la Noticia, titular): ninguna fuente atribuye el choque a fuerza pública · FGE Sinaloa en diligencias " + PR + " · " + NOD,
  panel="<b>2 muertos</b> en la carretera tras una balacera", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora y persecución solo por resumen; ninguna fuente institucional", I=0, N=0, R=4, A=0,
  fechadas=["Los Noticieristas (2026/12/5)", "Luz Noticias (2026-12-05)", "Línea Directa (2026-12-05)"], estatus="Parcialmente corroborado", arm=None,
  desl="Línea Directa 2026-12-05: «En menos de una hora localizan a tres hombres asesinados: dos en Rosario y uno en Concordia»: el de Concordia es ARG-165-010. Camioneta chocada con dos hombres en El Rosario de noviembre de 2025: otro hecho. Identidad: no publicada."),
 dict(id="ARG-165-004", estado="MX-CAM", region="Sureste", color="rojo", impacto="mediano", fecha="2026-12-04", hora="madrugada; reporte ~05:30 (resumen de PorEsto); sin hora en titular ni comunicado", mu=2, he=0, cu=0, hk=6,
  ent="Campeche", mun="Ciudad del Carmen (col. Electricistas)", dia="VIE 4-DIC, POR RUTA",
  fecha_txt="viernes 4-dic, por ruta; reporte ~05:30, solo por resumen",
  title="CAMPECHE · CIUDAD DEL CARMEN — DOBLE HOMICIDIO EN LA COLONIA ELECTRICISTAS: UNA MUJER EN LA VÍA PÚBLICA Y UN HOMBRE DENTRO DE UNA VIVIENDA",
  hecho="Ciudad del Carmen · <code>COL. ELECTRICISTAS</code>, calle 26-B entre 55 y 57 " + PR + " · viernes 4-DIC, por ruta (PorEsto 2026/12/4: «Investigan doble homicidio en la colonia Electricistas de Ciudad del Carmen») · reporte ~05:30 " + PR + ": si se acredita, es de la ventana de 164, que no lo publicó · " + AP + " · " + RET + " · <b>2 muertos: 1 mujer y 1 hombre</b>, por titular (Tribuna Campeche: «Fueron 2 las personas ejecutadas a balazos en la colonia Electricistas, una mujer y un hombre: SPSC») (🔴 homicidio múltiple) · la mujer en la vía pública y el hombre dentro de una vivienda " + PR + " · SPSC citada por medios; FGE procesa la escena " + PR + " · " + NOD,
  panel="<b>2 muertos</b>, una mujer y un hombre, a balazos", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen; SPSC citada por medios, comunicado no leído (portal sin respuesta)", I=0, N=0, R=4, A=0,
  fechadas=["PorEsto (2026/12/4)"], estatus="Parcialmente corroborado", arm=None,
  desl="Sin ficha previa en la col. Electricistas. ARGOS 164 vio un homicidio en una gasolinera de la Periférica Norte (2-dic): otro hecho. Móvil e identidades: no publicados."),
 # ======================= AMARILLOS
 dict(id="ARG-165-005", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-12-04", hora="~17:30 local, ~18:30 CDMX (solo por resumen)", mu=1, he=1, cu=0, hk=18,
  ent="Sinaloa", mun="Culiacán (col. San Juan)", dia="VIE 4-DIC, POR RUTA",
  fecha_txt="viernes 4-dic, por ruta; ~17:30 local, solo por resumen",
  title="SINALOA · CULIACÁN — ATACAN A BALAZOS A DOS HOMBRES QUE CONVIVÍAN AFUERA DE UNA VIVIENDA EN LA COLONIA SAN JUAN: UN MUERTO Y UN HERIDO",
  hecho="Culiacán · <code>COL. SAN JUAN</code>, oriente · viernes 4-DIC, por ruta (Los Noticieristas 2026/12/4: «Un muerto y un herido deja ataque a balazos en la colonia San Juan al oriente de Culiacán, Sinaloa») · ~17:30 local " + PR + " · " + AP + " · " + RET + " · <b>1 muerto y 1 herido</b>, por titular (🟡 homicidio doloso único) · atacados mientras convivían afuera de una vivienda " + PR + " · " + NOD,
  panel="<b>1 muerto y 1 herido</b> afuera de una vivienda", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Los Noticieristas (2026/12/4)"], estatus="Parcialmente corroborado", arm=None,
  desl="Noroeste y Quadratín, sin fecha en la ruta: mismo hecho. Debate cita el 5-dic «ataques contra dos hombres en la colonia San Juan» " + PR + ": se trata como el mismo hecho."),
 dict(id="ARG-165-006", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="pequeno", fecha="2026-12-04", hora="no publicada", mu=1, he=0, cu=0, hk=14,
  ent="Sinaloa", mun="Mazatlán (col. Libertad o Juan Carrasco)", dia="VIE 4-DIC, POR RUTA",
  fecha_txt="viernes 4-dic, por ruta; hora no publicada",
  title="SINALOA · MAZATLÁN — ASESINAN A UN HOMBRE AFUERA DE SU CASA EN LA COLONIA LIBERTAD O JUAN CARRASCO",
  hecho="Mazatlán · <code>COL. LIBERTAD O JUAN CARRASCO</code>, colonia contradicha entre titulares · viernes 4-DIC, por ruta (Línea Directa 2026-12-04: «Hombres armados asesinan a José Luis afuera de su casa en la colonia Libertad, Mazatlán»; Luz Noticias 2026-12-04: «Ejecutan a hombre en calles de la colonia Juan Carrasco, en Mazatlán»; Los Noticieristas 2026/12/4: «Ejecutan a balazos a hombre afuera de su domicilio en Mazatlán, Sinaloa», sin colonia) · " + AP + " · " + RET + " · <b>1 hombre muerto</b> afuera de su casa, por titular; 48 años " + PR + " (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto</b> afuera de su casa", inst=SB, nac="—", conf="★★★☆☆",
  campo="colonia contradicha entre titulares; edad solo por resumen; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Línea Directa (2026-12-04)", "Luz Noticias (2026-12-04)"], estatus="Parcialmente corroborado", arm=None,
  desl="Quadratín, «Asesinan a 2 hombres en diferentes sectores de Mazatlán» (Canaco y Libertad; sin fecha en la ruta): este y ARG-165-007. La nota de Los Noticieristas, sin colonia, se atribuye a este hecho; podría ser la de Canaco. Colonia contradicha: Libertad (Línea Directa) frente a Juan Carrasco (Luz Noticias 2026-12-04; Noroeste y Sinaloa Hoy sin fecha); mismo cruce y misma víctima según resumen: un solo hecho. Balance preliminar de Línea Directa 2026-12-05: agregado, no fuente del hecho."),
 dict(id="ARG-165-007", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="pequeno", fecha="2026-12-04", hora="no publicada", mu=1, he=0, cu=0, hk=14,
  ent="Sinaloa", mun="Mazatlán (invasión Canaco)", dia="VIE 4-DIC, POR RUTA",
  fecha_txt="viernes 4-dic, por ruta; hora no publicada",
  title="SINALOA · MAZATLÁN — EJECUTAN A UN JOVEN ALBAÑIL AFUERA DE UNA VIVIENDA EN LA INVASIÓN CANACO",
  hecho="Mazatlán · <code>INVASIÓN CANACO</code>, por titular · viernes 4-DIC, por ruta (Luz Noticias 2026-12-04: «Ejecutan a joven albañil afuera de una vivienda en la invasión Canaco en Mazatlán») · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, joven albañil, por titular; 24 años " + PR + " (🟡 homicidio doloso único) · " + FU + " · " + NOD,
  panel="<b>1 muerto</b>, albañil, afuera de una vivienda", inst=SB, nac="—", conf="★★☆☆☆",
  campo="fuente única con ruta; edad solo por resumen", I=0, N=0, R=1, A=0,
  fechadas=["Luz Noticias (2026-12-04)"], estatus="Pendiente de corroboración", arm=None,
  desl="FUENTE ÚNICA con ruta; Quadratín (sin fecha) cita Canaco y Libertad como dos hechos. Distinto de ARG-165-006 (otra colonia y otra víctima). Con este, cuatro muertos en Mazatlán el 4-dic, como titula Meganoticias («Cuatro asesinados y tres heridos dejaron ayer ataques en Mazatlán»)."),
 dict(id="ARG-165-008", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="pequeno", fecha="2026-12-04", hora="no publicada", mu=1, he=1, cu=0, hk=13,
  ent="Sinaloa", mun="Mazatlán (Loma Bonita)", dia="VIE 4-DIC, POR RUTA",
  fecha_txt="viernes 4-dic, por ruta; hora no publicada",
  title="SINALOA · MAZATLÁN — ATAQUE A BALAZOS CONTRA DOS MOTOCICLISTAS EN LOMA BONITA: UN MUERTO Y UN HERIDO",
  hecho="Mazatlán · <code>COL. LOMA BONITA</code>, por titular (Luz Noticias 2026-12-04: «Asesinan a balazos a motociclista en la colonia Loma Bonita en Mazatlán») · viernes 4-DIC, por ruta (Los Noticieristas 2026/12/4: «Ataque a balazos deja un motociclista muerto y otro herido en Mazatlán») · " + AP + " · " + RET + " · <b>1 muerto y 1 herido</b>, motociclistas, por titular (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto y 1 herido</b>, motociclistas", inst=SB, nac="—", conf="★★★☆☆",
  campo="el herido solo en un titular; ninguna fuente institucional", I=0, N=0, R=2, A=0,
  fechadas=["Luz Noticias (2026-12-04)", "Los Noticieristas (2026/12/4)"], estatus="Parcialmente corroborado", arm=None,
  desl="Distinto de ARG-165-006 y -007 (otras colonias)."),
 dict(id="ARG-165-009", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="pequeno", fecha="2026-12-04", hora="no publicada", mu=0, he=2, cu=0, hk=12,
  ent="Sinaloa", mun="Mazatlán (Montebello)", dia="VIE 4-DIC, POR RUTA",
  fecha_txt="viernes 4-dic, por ruta; hora no publicada",
  title="SINALOA · MAZATLÁN — ATACAN A BALAZOS UN TALLER MECÁNICO: DOS HERIDOS",
  hecho="Mazatlán · <code>MONTEBELLO</code>, taller mecánico " + PR + " · viernes 4-DIC, por ruta (Línea Directa 2026-12-04: «Dos mecánicos quedan heridos durante ataque a balazos en taller de Mazatlán»; Los Noticieristas 2026/12/4: «Atacan a balazos a un hombre y un menor en un taller en Mazatlán») · " + AP + " · " + RET + " · <b>2 heridos</b>, por titular: «dos mecánicos», uno de ellos menor de edad («un hombre y un menor»; titulares compatibles) (🟡 agresión armada focalizada) · " + NOD,
  panel="<b>2 heridos</b> en un taller, uno menor de edad", inst=SB, nac="—", conf="★★★☆☆",
  campo="edades no publicadas por titular; ninguna fuente institucional", I=0, N=0, R=2, A=0,
  fechadas=["Línea Directa (2026-12-04)", "Los Noticieristas (2026/12/4)"], estatus="Parcialmente corroborado", arm=None,
  desl="Dos titulares del mismo día y el mismo tipo de lugar: se trata como un solo hecho. Montebello de Culiacán (ataque a policías de investigación del 27-nov): otra ciudad."),
 dict(id="ARG-165-010", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="pequeno", fecha="2026-12-05", hora="mañana del sábado (solo por resumen)", mu=1, he=0, cu=0, hk=9,
  ent="Sinaloa", mun="Concordia (Mesillas, junto al panteón)", dia="SÁB 5-DIC, POR RUTA",
  fecha_txt="sábado 5-dic, por ruta; mañana, solo por resumen",
  title="SINALOA · CONCORDIA — LOCALIZAN A UN HOMBRE EJECUTADO JUNTO AL PANTEÓN DE MESILLAS",
  hecho="Concordia · <code>MESILLAS, JUNTO AL PANTEÓN</code>, por titular · sábado 5-DIC, por ruta (Los Noticieristas 2026/12/5: «Localizan a hombre ejecutado junto al panteón de Mesillas, Concordia»; Línea Directa 2026-12-05: «…dos en Rosario y uno en Concordia») · " + FR + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · camioneta con impactos de bala en el lugar " + PR + " · " + NOD,
  panel="<b>1 muerto</b> junto al panteón", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora no fijada; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Los Noticieristas (2026/12/5)", "Línea Directa (2026-12-05)"], estatus="Parcialmente corroborado", arm=None,
  desl="Aseguramiento del Ejército en Mesillas del 3-dic (ARG-165-ARM-006): mismo poblado, otro día y otro hecho; no se atan. Distinto de ARG-165-003."),
 dict(id="ARG-165-011", estado="MX-VER", region="Golfo", color="amarillo", impacto="pequeno", fecha="2026-12-05", hora="disparos la noche del viernes; hallazgo la mañana del sábado (solo por resumen)", mu=1, he=0, cu=0, hk=10,
  ent="Veracruz", mun="Coatzacoalcos (col. Fertimex)", dia="SÁB 5-DIC, POR RUTA",
  fecha_txt="hallazgo publicado el sábado 5-dic, por ruta; disparos la noche del viernes 4, solo por resumen",
  title="VERACRUZ · COATZACOALCOS — HALLAN A UN HOMBRE ASESINADO A BALAZOS DENTRO DE UN INMUEBLE DE LA COLONIA FERTIMEX",
  hecho="Coatzacoalcos · <code>COL. FERTIMEX</code>, dentro de un inmueble · sábado 5-DIC, por ruta (Diario del Istmo 2026-12-05: «Asesinan a balazos a hombre dentro de inmueble en zona baja de Coatzacoalcos»; municipiosur 2026/12/05) · «el homicidio habría ocurrido durante la noche del viernes», por titular (municipiosur 2026/12/05) · " + FR + " · <b>1 hombre muerto</b> con impactos de bala, por titular (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto</b> dentro de un inmueble", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora del ataque no publicada; ninguna fuente institucional", I=0, N=0, R=2, A=0,
  fechadas=["Diario del Istmo (2026-12-05)", "municipiosur (2026/12/05)"], estatus="Parcialmente corroborado", arm=None,
  desl="e-veracruz, hombre asesinado en un taller de Coatzacoalcos (sin fecha en la ruta): relación no determinada; no se ata."),
 # ======================= VERDES
 dict(id="ARG-165-012", estado="MX-CMX", region="Centro", color="verde", impacto="pequeno", fecha="2026-12-04", hora="«la mañana de este viernes 4» (comunicado); hora no publicada", mu=0, he=0, cu=0, hk=9,
  ent="Ciudad de México", mun="Venustiano Carranza (captura); feminicidio en la col. Guerrero, Cuauhtémoc", dia="VIE 4-DIC, POR COMUNICADO",
  fecha_txt="mañana del viernes 4-dic, por comunicado; hora no publicada",
  title="CIUDAD DE MÉXICO · CUAUHTÉMOC — APREHENDEN AL PROBABLE RESPONSABLE DE UN FEMINICIDIO COMETIDO EN 2019 EN LA COLONIA GUERRERO",
  hecho="Venustiano Carranza · comunicado CS2026-430 de la FGJCDMX, 4-dic (leído): aprehensión «la mañana de este viernes 4 de diciembre» · " + AP + " · " + RET + " · <b>1 detenido</b>, Fernando «N» (comunicado) · feminicidio calificado del 9-jun-2019 en la col. Guerrero, Cuauhtémoc (comunicado)",
  panel="<b>1 detenido</b> por un feminicidio de 2019", inst="FGJCDMX (comunicado leído)", nac="MVS", conf="★★★★☆",
  campo="hora de la captura no publicada", I=1, N=1, R=0, A=0,
  fechadas=["fgjcdmx.gob.mx (CS2026-430, 4-dic)", "MVS (2026/12/4)"], estatus="Confirmado", arm=None,
  desl="Sin ficha previa de este caso."),
 dict(id="ARG-165-013", estado="MX-SIN", region="Noroeste", color="verde", impacto="pequeno", fecha="2026-12-04", hora="mañana (solo por resumen)", mu=0, he=0, cu=0, hk=10,
  ent="Sinaloa", mun="Culiacán (El Quemadito, sindicatura de Costa Rica)", dia="VIE 4-DIC, POR RUTA",
  fecha_txt="viernes 4-dic, por ruta; mañana, solo por resumen",
  title="SINALOA · CULIACÁN — POLICÍAS MUNICIPALES RESCATAN CON VIDA A UN HOMBRE DESAPARECIDO EN UN CANAL DE RIEGO",
  hecho="Culiacán · <code>EL QUEMADITO, COSTA RICA</code> " + PR + " · viernes 4-DIC, por ruta (Línea Directa 2026-12-04: «Con vida y en un canal de riego, policías municipales de Culiacán rescatan a un hombre desaparecido») · " + AP + " · " + RET + " · Policía Municipal de Culiacán · <b>1 hombre localizado con vida</b>, reportado como desaparecido, por titular; adulto mayor " + PR + " · " + FU,
  panel="<b>1 persona desaparecida</b> localizada con vida", inst=SB, nac="—", conf="★★☆☆☆",
  campo="fuente única; circunstancias de la desaparición no publicadas", I=0, N=0, R=1, A=0,
  fechadas=["Línea Directa (2026-12-04)"], estatus="Pendiente de corroboración", arm=None,
  desl="FUENTE ÚNICA. Causa de la desaparición no publicada."),
 dict(id="ARG-165-014", estado="MX-SIN", region="Noroeste", color="verde", impacto="grande", fecha="2026-12-05", hora="comunicado del 5-dic a las 12:27; día de la acción no publicado", mu=0, he=0, cu=0, hk=12,
  ent="Sinaloa", mun="Culiacán (poblado de Bacatá)", dia="PUBL. SÁB 5-DIC 12:27",
  fecha_txt="publicado el sábado 5-dic a las 12:27; día de la acción no publicado",
  title="SINALOA · BACATÁ — MARINA INHABILITA UN LABORATORIO CLANDESTINO CON ~300 LITROS DE METANFETAMINA",
  hecho="Poblado de Bacatá, Sinaloa · comunicado de Marina del sábado 5-DIC 12:27 (leído); día de la acción no publicado · " + RETP + " · Marina, con autoridades federales · <b>1 laboratorio clandestino</b> inhabilitado · <b>~300 l de metanfetamina, 2,400 l de precursores, 400 l de químicos esenciales, 160 kg y 500 l de sustancias de uso dual</b>, 1 reactor y 1 mezcladora (comunicado) · " + NOD,
  panel="<b>1 laboratorio</b>: ~300 l de metanfetamina", inst="Marina (comunicado leído)", nac="Heraldo", conf="★★★★☆",
  campo="día de la acción no publicado", I=1, N=1, R=3, A=0,
  fechadas=["gob.mx/semar (5-dic 12:27)", "Heraldo (2026/12/5)"], estatus="Confirmado", arm=None,
  desl="Áreas de concentración de Corral Viejo y Arroyo de la Higuera, Culiacán (agregado federal del 3-dic): otro punto y otra corporación (Ejército). Bacatá, municipio de Culiacán " + PR + "."),
 dict(id="ARG-165-015", estado="MX-DUR", region="Noroeste", color="verde", impacto="grande", fecha="2026-12-05", hora="comunicado del 5-dic a las 12:27; día de la acción no publicado", mu=0, he=0, cu=0, hk=11,
  ent="Durango", mun="Poblado de Bayosa (Tamazula, solo por resumen)", dia="PUBL. SÁB 5-DIC 12:27",
  fecha_txt="publicado el sábado 5-dic a las 12:27; día de la acción no publicado",
  title="DURANGO · BAYOSA — MARINA INHABILITA UN LABORATORIO CLANDESTINO CON ~1,500 LITROS DE METANFETAMINA Y 23 MIL LITROS DE QUÍMICOS",
  hecho="Poblado de Bayosa, Durango · comunicado de Marina del sábado 5-DIC 12:27 (leído); día de la acción no publicado · " + RETP + " · Marina, con autoridades federales · <b>1 laboratorio clandestino</b> inhabilitado · <b>~1,500 l de metanfetamina, 2,850 l de precursores, 23,000 l de químicos esenciales, 3,050 l y 100 kg de sustancias de uso dual</b>, 1 centrifugadora, 3 recolectores, 2 reactores y 9 destiladores (comunicado) · " + NOD,
  panel="<b>1 laboratorio</b>: ~1,500 l de metanfetamina", inst="Marina (comunicado leído)", nac="Heraldo", conf="★★★★☆",
  campo="día de la acción no publicado; municipio no publicado en el comunicado", I=1, N=1, R=3, A=0,
  fechadas=["gob.mx/semar (5-dic 12:27)", "Novedades de Tabasco (2026/12/05)"], estatus="Confirmado", arm=None,
  desl="Sin ficha previa en Bayosa. Heraldo titula «Marina desmantela en Sinaloa un laboratorio con 2 mil 800 litros de insumos químicos»: cifra de medio, no del comunicado."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
F = {
 "001": dict(tipo="autoridad", lug="Tlaltenango, carretera federal 23 rumbo a Momax " + PR + "; bloqueos en Momax y Mezquital del Oro (comunicado)", cuando="Vie 4-dic (titular) · hora no fijada; «antes de las 16:00» (resumen)", vic="<b>Fuerzas de Seguridad en patrullaje</b> (comunicado): Ejército y GN (titulares) · sin heridos publicados", agr="<b>Célula con equipo táctico «CJNG»</b> (comunicado) · <b>1 abatido</b> (titular) · <b>0 detenidos</b> · huyen y bloquean carreteras con vehículos incendiados (comunicado y titular)", modus="<b>Agresión armada a un patrullaje</b> y, tras el choque, <b>narcobloqueos en dos municipios</b> para cubrir el repliegue (comunicado)", armas="<b>5 fusiles de asalto, 1 corta, 1 aditamento lanzagranadas, 2 granadas de 40 mm, 13 de humo, 51 cargadores</b>; «más de mil cartuchos», sin cifra exacta (comunicado)", aut="SSP Zacatecas · Ejército · GN; Plan Antibloqueo con apoyo aéreo", rsv="hora no fijada"),
 "002": dict(tipo="explosivo", lug="Bar de la zona de tolerancia, col. Francisco I. Madero, Mazatlán (titular de Noroeste)", cuando="Vie 4-dic · ~16:00 local (resumen)", vic="<b>1 hombre muerto</b> (titular), 45 a 50 o 50 a 55 años (resumen, contradicho)", agr="Sujetos que entran al bar (resumen) · <b>0 detenidos</b>", modus="<b>Artefacto explosivo arrojado dentro del establecimiento</b> (titulares); casero según medios, sin dictamen", armas="<b>Artefacto explosivo</b>; composición no informada por autoridad", aut="FGE Sinaloa en la escena (resumen)", rsv="hora por resumen"),
 "003": dict(tipo="homicidio", lug="Carretera a Cacalotán, El Rosario (titular)", cuando="Sáb 5-dic · mañana; reporte ~07:10 local (resumen)", vic="<b>2 hombres muertos</b> (titular)", agr="Armados en dos vehículos (resumen) · <b>0 detenidos</b>", modus="<b>Persecución y ataque a balazos en carretera</b> tras una balacera (titular y resumen)", armas="Arma de fuego; calibre no publicado", aut="FGE Sinaloa (resumen)", rsv="hora por resumen"),
 "004": dict(tipo="homicidio", lug="Calle 26-B entre 55 y 57, col. Electricistas, Ciudad del Carmen (resumen)", cuando="Vie 4-dic · madrugada; reporte ~05:30 (resumen)", vic="<b>2 muertos: 1 mujer</b> en la vía pública y <b>1 hombre</b> dentro de una vivienda (titular y resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> contra dos personas, una en la calle y otra en su casa (titular)", armas="Arma de fuego; calibre no publicado", aut="SPSC (citada por medios) · FGE Campeche", rsv="hora por resumen"),
 "005": dict(tipo="homicidio", lug="Afuera de una vivienda, col. San Juan, oriente de Culiacán (titular)", cuando="Vie 4-dic · ~17:30 local (resumen)", vic="<b>1 muerto y 1 herido</b>, hombres (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra personas que convivían en la calle</b> (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "006": dict(tipo="homicidio", lug="Afuera de su casa, col. Libertad o Juan Carrasco, Mazatlán (titulares contradictorios)", cuando="Vie 4-dic · hora no publicada", vic="<b>1 hombre muerto</b>, José Luis (titular), 48 años (resumen)", agr="«Hombres armados» (titular) · <b>0 detenidos</b>", modus="<b>Ataque a balazos afuera de su casa</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="colonia contradicha"),
 "007": dict(tipo="homicidio", lug="Afuera de una vivienda, invasión Canaco, Mazatlán (titular)", cuando="Vie 4-dic · hora no publicada", vic="<b>1 hombre muerto</b>, joven albañil (titular), 24 años (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ejecución afuera de una vivienda</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="fuente única"),
 "008": dict(tipo="homicidio", lug="Col. Loma Bonita, Mazatlán (titular)", cuando="Vie 4-dic · hora no publicada", vic="<b>1 motociclista muerto y 1 herido</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra motociclistas</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="herido solo por titular"),
 "009": dict(tipo="agresion", lug="Taller mecánico, Montebello, Mazatlán (resumen)", cuando="Vie 4-dic · hora no publicada", vic="<b>2 heridos</b>: dos mecánicos, uno de ellos <b>menor de edad</b> (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra un taller</b> (titulares)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="edades no publicadas"),
 "010": dict(tipo="homicidio", lug="Junto al panteón de Mesillas, Concordia (titular)", cuando="Sáb 5-dic · mañana (resumen)", vic="<b>1 hombre muerto</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ejecución a balazos</b>; camioneta baleada en el lugar (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora no fijada"),
 "011": dict(tipo="homicidio", lug="Interior de un inmueble, col. Fertimex, Coatzacoalcos (titular)", cuando="Noche del vie 4 (titular); hallazgo sáb 5 (titular)", vic="<b>1 hombre muerto</b> con impactos de bala (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos dentro de un inmueble</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora no publicada"),
 "012": dict(tipo="detencion", lug="Alcaldía Venustiano Carranza (comunicado)", cuando="Vie 4-dic · mañana (comunicado); hora no publicada", vic="Mujer víctima de feminicidio el 9-jun-2019 en la col. Guerrero, Cuauhtémoc (comunicado)", agr="<b>1 detenido</b>, Fernando «N» (comunicado)", modus="Feminicidio calificado (comunicado); captura <b>siete años después del hecho</b>", armas="No publicadas", aut="FGJCDMX · PDI", rsv="hora no publicada"),
 "013": dict(tipo="rescate", lug="Canal de riego en El Quemadito, Costa Rica, Culiacán (resumen)", cuando="Vie 4-dic · mañana (resumen)", vic="<b>1 hombre localizado con vida</b>, reportado como desaparecido (titular); adulto mayor (resumen)", agr="—", modus="Localización en un canal de riego (titular)", armas="—", aut="Policía Municipal de Culiacán", rsv="fuente única"),
 "014": dict(tipo="laboratorio", lug="Poblado de Bacatá, Sinaloa (comunicado)", cuando="Comunicado sáb 5-dic · 12:27 · día de la acción no publicado", vic="—", agr="<b>0 detenidos</b> publicados", modus="<b>Laboratorio de metanfetamina con reactor y mezcladora</b> (comunicado)", armas="No publicadas", aut="Marina", rsv="día no publicado"),
 "015": dict(tipo="laboratorio", lug="Poblado de Bayosa, Durango (comunicado); Tamazula (resumen)", cuando="Comunicado sáb 5-dic · 12:27 · día de la acción no publicado", vic="—", agr="<b>0 detenidos</b> publicados", modus="<b>Laboratorio de escala industrial</b>: centrifugadora, 3 recolectores, 2 reactores y 9 destiladores (comunicado)", armas="No publicadas", aut="Marina", rsv="día no publicado"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

SEN = [
 dict(id="ARG-165-SEN-001", fis="FGE Oaxaca · boletín 3,040 del 4-dic 08:30 (leído)", ent="Oaxaca · San Juan Lachao (Pueblo Viejo)", delito="Violación agravada contra una adolescente (hecho del 14 de agosto, año no dicho en el boletín)", n=1, pena="21 años (boletín)", multa="impuesta; monto no publicado", rep="ordenada; monto no publicado", tipo="Sentencia condenatoria; tipo de procedimiento no publicado", firme="no informada"),
 dict(id="ARG-165-SEN-002", fis="FGJCDMX · comunicado CS2026-428, publicado el 4-dic (leído)", ent="Ciudad de México · Miguel Hidalgo (col. Observatorio)", delito="Robo agravado en pandilla, con arma de fuego, a dos compradores de un vehículo anunciado en redes (hecho del 22-jun-2023)", n=1, pena="17 años 9 meses (comunicado)", multa="70,024 pesos (comunicado)", rep="tenida por satisfecha: bienes recuperados (comunicado)", tipo="Sentencia condenatoria de tribunal de enjuiciamiento; segunda condena del mismo sentenciado (10 años 3 meses, 9-oct-2024, por otro robo)", firme="no informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (2, 2)

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
BF3 = "gob.mx/sspc, «El Gabinete de Seguridad del Gobierno de México informa acciones relevantes del 03 de diciembre de 2026», publicado el 4-dic 10:59 (leído)"
D3 = "3-dic, boletín · " + EAP
def A(i, est, reg, ent, mun, c, corp, nota, fecha="2026-12-03", ftxt=D3, nd=None, ficha=None, fuentes=None, color="verde"):
    d = dict(id=f"ARG-165-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf="Medio", nota=nota, integra=True, ficha=ficha or f"ARG-165-ARM-{i:03d}", fuentes=fuentes or [BF3])
    if nd: d["nd"] = nd
    return d
ARM = [
 A(1, "MX-ZAC", "Noreste", "Zacatecas", "Tlaltenango", [1, 5, 0, 1, 0, 51, 15, 0, 0, 0], "Fuerzas de Seguridad (Ejército, GN y SSP Zacatecas)",
   "comunicado SSP del 5-dic 10:13 (leído); especial: 1 aditamento lanzagranadas; granadas: 2 de 40 mm y 13 de humo; «más de mil cartuchos»: " + CND + "; 1 agresor abatido, ningún detenido; 3 vehículos",
   fecha="2026-12-04", ftxt="vie 4-dic, por titular; hora no fijada · <code>APERTURA</code>", nd=[4], ficha="ARG-165-001", fuentes=[SSPZ], color="rojo"),
 A(2, "MX-MIC", "Occidente", "Michoacán", "Apatzingán (Loma de los Hoyos)", [0, 2, 0, 0, 423, 14, 0, 0, 0, 2], "Ejército",
   "fuente oficial única; 2 chalecos tácticos, 4 placas balísticas, 2 fornituras; probable mismo hecho que la agresión de ARG-164-013, cuyas cifras de medios (418 cartuchos) 164 no integró: se cuenta una sola vez, con la cifra federal"),
 A(3, "MX-BCN", "Noroeste", "Baja California", "Tijuana (col. Girasoles)", [1, 0, 0, 0, 26, 0, 0, 0, 0, 3], "Marina, SSPC y Fiscalía Estatal (cateo)",
   "fuente oficial única; 4 kg de metanfetamina"),
 A(4, "MX-MEX", "Centro", "Estado de México", "Nopaltepec", [1, 0, 0, 0, 1, 0, 1, 0, 0, 1], "SSPC, Ejército y FGR (cateo)",
   "fuente oficial única; granada sin tipo; 4 motocicletas, 7 celulares, dosis de droga"),
 A(5, "MX-SIN", "Noroeste", "Sinaloa", "Angostura (Santa Rita)", [0, 0, 0, 0, 50, 0, 0, 0, 0, 0], "Ejército",
   "fuente oficial única; 1 chaleco y 2 uniformes tácticos; 1 vehículo con blindaje artesanal y reporte de robo (sin armamento montado: no es especial)"),
 A(6, "MX-SIN", "Noroeste", "Sinaloa", "Concordia (Mesillas)", [0, 1, 0, 0, 3560, 22, 0, 0, 0, 0], "Ejército",
   "fuente oficial única; 5 placas balísticas y 1 fornitura"),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-165-001", "Zacatecas", "Tlaltenango", "4 largas · 1 corta · 1 lanzagranadas · 1 granada de 40 mm · 4 de humo (Defensa, citada)", "Ovaciones y Página Nueve, sin fecha en la ruta; " + RES + "; difiere del comunicado leído de la SSP, que es el que se integra"),
 ("—", "Veracruz", "Poza Rica y otros municipios", "34 detenidos · 275 dosis (titular oficial) · 1 arma corta en Poza Rica, cargadores y cartuchos sin cifra (" + RES + ")", "SSP Veracruz, titular en <code>veracruz.gob.mx</code> (ruta 2026/12/04) e Imagen del Golfo 20261204; operativos del 30-nov al 1-dic " + RES + ", " + EAP + "; cuerpo no leído: portal sin respuesta al <code>curl</code>"),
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
HORAS = 29 + 22 / 60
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
assert TOT == [3, 8, 0, 1, 4060, 87, 16, 0, 0, 6] and ARMAS == 11, (TOT, ND)
assert EAPN == 5, EAPN
assert AREG == {"Noreste": [6, 0, 51, 0], "Occidente": [2, 423, 14, 2], "Noroeste": [2, 3636, 22, 3], "Centro": [1, 1, 0, 1]}, AREG
assert cnt == {"rojo": 4, "amarillo": 7, "verde": 4}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (11, 4, 0), (MU, HE, CU)
assert DENS == "0,51" and RPH == "0,14", (DENS, RPH)
assert (NAP, NFR, NRET) == (10, 3, 12), (NAP, NFR, NRET)
assert len(ENT) == 6 and len(ENT_ROJO) == 3, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 2, "Noreste": 1, "Occidente": 0, "Centro": 0, "Golfo": 0, "Sureste": 1}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-165-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-04" <= x["fecha"] <= "2026-12-05", x["id"]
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
 "laboratorio": '<path d="M9 3h6M10 3v6L4 19a1.5 1.5 0 0 0 1.3 2h13.4a1.5 1.5 0 0 0 1.3-2L14 9V3"/><path d="M7 15h10"/>',
 "sentencia": '<path d="M5 21h14M12 3v14M6 8l6-5 6 5M4 13l2-5 2 5a2 2 0 0 1-4 0zM16 13l2-5 2 5a2 2 0 0 1-4 0z"/>',
}
def svg(k, w=14):
    return f'<svg class="ico" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-2px;flex:none;">{_P[k]}</svg>'
TIPO_TXT = {"homicidio": "Homicidio", "autoridad": "Agresión a autoridad", "hallazgo": "Hallazgo de cuerpos", "agresion": "Agresión armada", "detencion": "Detención", "rescate": "Localización de víctimas", "explosivo": "Ataque con explosivos", "laboratorio": "Laboratorio clandestino"}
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
    if RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 08:00 del 4, pasa a ARGOS 164")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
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
head = head.replace("<title>ARGOS 164 — Reporte Nacional de Seguridad — 2026-12-04</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA SSP Y A LA FISCALÍA DE ZACATECAS LA HORA DE LA AGRESIÓN DE TLALTENANGO, EL SALDO DE VEHÍCULOS INCENDIADOS EN LOS BLOQUEOS DE MOMAX Y MEZQUITAL DEL ORO Y LA CIFRA EXACTA DE CARTUCHOS ASEGURADOS</b> (ARG-165-001).
      <br><b>2. SOLICITE A LA FISCALÍA DE SINALOA EL DICTAMEN DEL ARTEFACTO LANZADO AL BAR DE MAZATLÁN: COMPOSICIÓN, FORMA DE INICIACIÓN Y COTEJO CON OTROS ARTEFACTOS ASEGURADOS EN EL ESTADO</b> (ARG-165-002).
      <br><b>3. SOLICITE A LA FISCALÍA DE SINALOA EL PARTE DE EL ROSARIO Y CONCORDIA: HORA, VEHÍCULOS DE LOS AGRESORES, SI INTERVINO FUERZA PÚBLICA EN LA BALACERA Y COTEJO BALÍSTICO ENTRE AMBOS PUNTOS</b> (ARG-165-003 y -010).
      <br><b>4. SOLICITE A LA SPSC Y A LA FISCALÍA DE CAMPECHE EL COMUNICADO DEL DOBLE HOMICIDIO DE LA COLONIA ELECTRICISTAS CON LA HORA DEL REPORTE Y LA LÍNEA DE INVESTIGACIÓN</b> (ARG-165-004).
      <br><b>5. SOLICITE A LA MARINA EL DÍA DE LAS ACCIONES EN BACATÁ Y BAYOSA Y EL ORIGEN DE LOS PRECURSORES, Y VIGILE LAS RUTAS DE ABASTO QUÍMICO HACIA BACATÁ Y BAYOSA</b> (ARG-165-014 y -015).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-04", "2026-12-05")}
assert DIA == {"2026-12-04": 10, "2026-12-05": 5}, DIA
DETF = {"012": 1}
NDETF = sum(DETF.values())
assert NDETF == 1 and all({e["id"]: e for e in E}[f"ARG-165-{k}"]["color"] == "verde" for k in DETF)
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Zacatecas · Sinaloa (2) · Campeche"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "homicidio único y agresión armada focalizada"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "capturas, localización y laboratorios"),
 ptile("muertos", "Muertos por agresión", MU, "sin el agresor abatido; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Culiacán · Mazatlán; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "ninguno sin causa informada con ficha"),
 ptile("armas", "Armas aseguradas", ARMAS, f"cifra de autoridad; {EAPN} de hechos del 3-dic"),
 ptile("detenidos", "Detenidos", NDETF, "CDMX; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, f"{NPERS} personas · Oaxaca y CDMX"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>4-dic 08:00 → 5-dic 13:22 CDMX</b> (<b>{DUR}</b>) · vie 4 (desde 08:00; 16 h) · sáb 5 (hasta 13:22; 13 h 22) · <b>{len(E)} hechos propios</b> en <b>{len(ENT)} entidades</b> ·
    <b>densidad {DENS} hechos/hora</b> · por fecha asignada (verdes sin día publicado, por publicación): vie 4 <b>{DIA["2026-12-04"]}</b> · sáb 5 <b>{DIA["2026-12-05"]}</b>; duración, densidad y reparto, <b>cálculo propio</b> · <b>ninguna recuperación</b>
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
    <b>Detenidos</b>: suma de las fichas verdes (CDMX); los 6 detenidos de armamento son de hechos del 3-dic · <b>muertos</b>: sin el agresor abatido en Tlaltenango · <b>armas</b>: total de la página de armamento
    <br><b>Vistos, fuera de totales</b>: <b>Mazatlán</b>, restaurante del bulevar La Marina baleado en la madrugada del viernes 4, sin heridos (Línea Directa 2026-12-04): hora no fijada, probable ventana de 164; 🟡 · <b>Ixhuatlancillo, Ver.</b>, mujer, gerente regional del Infonavit, asesinada en su vivienda por su pareja, que se quitó la vida (Imagen de Veracruz 2026-12-04); noche del jueves 3 ({RES}): ventana de 164, 🟡, no se recupera · <b>Poza Rica</b>, hombre asesinado y otro privado de la libertad, jueves 3 (Imagen del Golfo 2026-12-03): ventana de 164 · <b>Acapulco, col. Vicente Guerrero</b>, restos humanos arrojados desde un automóvil (Azteca Guerrero, sin fecha en la ruta; «viernes», {RES}): 🔴 si se fija el día · <b>Huitzuco, Gro.</b>, restos humanos (suracapulco, titular agregado sin fecha) · <b>Puebla–Veracruz</b>, transportista privado de la libertad a disparos (misionpolitica 2026/12/05; hora no fijada) · <b>El Parotal, Gro.</b>, ataque con drones contra la casa de un sacerdote, 29-nov (Publimetro 2026/12/04): hecho anterior · <b>Juchitán, Gro.</b>: la FGE (comunicado 4-dic 17:13, leído) detalla la captura de Eduardo «N» por el homicidio calificado de Alejandrina «N» y Kenia «N» (Zacualpan, Ometepec, 9-sep-2026); coincide con la aprehensión del 2-dic del boletín federal: hecho anterior, fuera de totales.
    <br><code>FE DE ERRATAS — ARGOS 163/164</code>: <b>Valle Verde (ARG-164-005)</b>: «1 o 2 heridos» queda en <b>1 herida, sobreviviente</b> (PorEsto 2026/12/4: «Confirman como sobreviviente a la adolescente lesionada…»); total de 164 sin cambio · <b>Shimizu (-003)</b>: edad <b>42 años</b>, por titular (Debate 20261203); deja de ser fuente única (Luz Noticias 2026-12-03) · <b>Tuxpan (-006)</b>: tres emisores con ruta del 4-dic; deja de ser fuente única; día sigue por resumen · <b>San Marcos, Mazatlán (-011)</b>: es <b>otra captura</b>, del 3-dic (Luz Noticias 2026-12-03, titular); la de <b>ARG-163-ARM-010</b> es la del 30-nov/1-dic (Los Noticieristas 2026/12/1, titular), ya contada en ARG-161-018: <b>ARG-163-ARM-010 queda excluida definitivamente</b>: nunca integró un total publicado; identidad con ARG-161-018 por resumen; se levanta la posible duplicidad de -011 · <b>Apatzingán (-013)</b>: cifra de medios 418 frente a <b>423 cartuchos</b> del boletín federal del 3-dic; mismo hecho solo probable; 164 no integró cifras; se integra la federal una sola vez (ARG-165-ARM-002) · <b>164 neto</b>: detenidos de 27 a 28 (cálculo propio) · cláusulas de retiro de 164: ninguna hora publicada antes de las 06:28 del 3; siguen vigentes.
    <br><b>Seguimiento, fuera del semáforo</b>: <b>Nayarit (ARG-163-001 y -011)</b>: «31 vehículos calcinados, siete detenidos y tres muertos», por titular (NTV 2026/12/02): dos abatidos y un chofer · <b>Irapuato (ARG-163-003)</b>: «niña, madre y abuela muertas», por titular (AM 2026/12/02, actualización); la fiscalía estatal no descarta ligas con el crimen organizado (Portal Guanajuato 2026/12/04, titular) · <b>Operación Enjambre (ARG-164-007)</b>: «Operativo Enjambre suma 28 detenidos», por titular (El Financiero 2026/12/05) · <b>Culiacán</b>: vinculación a proceso del expolicía que atacó a agentes de investigación el 27-nov (Los Noticieristas 2026/12/4) · <b>Texhuacán (ARG-161-014)</b>: prisión preventiva de cuatro imputados; vinculación no publicada · <b>Chenalhó (ARG-163-002)</b>: vinculación de los cinco detenidos no publicada.
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-165-{i:03d}"]) for i in (1, 2, 3, 4, 5, 6, 7))
co2 = "\n".join(ficha(byid[f"ARG-165-{i:03d}"]) for i in (8, 9, 10, 11, 12, 13, 14, 15))
assert sorted(re.findall(r'id="(ARG-165-0\d\d)"', co1 + co2)) == sorted(byid)
assert not R

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
tiles = "\n".join([
 tile(0, "Armas cortas", tv(0), "Tlaltenango 1 · Tijuana 1 · Nopaltepec 1"),
 tile(1, "Armas largas", tv(1), "Tlaltenango 5 · Apatzingán 2 · Concordia 1"),
 tile(2, "Sin categoría", tv(2), "ninguna"),
 tile(3, "Cartuchos", tv(4, fmt), "más «más de mil» sin cifra exacta (Tlaltenango)"),
 tile(4, "Cargadores", tv(5), "Tlaltenango 51 · Concordia 22 · Apatzingán 14"),
 tile(5, "Granadas", tv(6), "Tlaltenango 2 de 40 mm y 13 de humo · Nopaltepec 1"),
 tile(6, "AEI", tv(7), "ninguno con cifra de autoridad"),
 tile(7, "Explosivos", tv(8), "ninguno con cifra de autoridad"),
 tile(8, "Armamento especial", tv(3), "aditamento lanzagranadas, Tlaltenango"),
 tile(9, "Detenidos", tv(9), "en eventos con aseguramiento de armas"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · {EAPN} de las {ARMAS} armas son de hechos del 3-dic publicados en la ventana (<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>).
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
    <b>Fuente</b>: comunicado de la SSP Zacatecas del 5-dic 10:13 y boletín del Gabinete de Seguridad del 3-dic (publicado el 4-dic 10:59), <b>leídos en el portal</b> · <b>Lectura regional</b> (cálculo propio): {REG}; los cartuchos de Tlaltenango, sin cifra exacta, fuera de la suma.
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
    <br><b>Acciones del mismo boletín sin armamento</b> (3-dic, <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>): Culiacán, Corral Viejo y Arroyo de la Higuera, 3 áreas de concentración inhabilitadas, 3,870 l y 425 kg de sustancias químicas (Ejército) · <b>Leídas en la ventana, sin armas</b>: FGE Oaxaca 3,041 (narcomenudeo, detención del 24-nov), 3,042 (aprehensión por abuso sexual) y 3,043 (fraude); FGJCDMX CS2026-429 y -431 (vinculaciones).
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
sent = f'''  <div class="conteo">
    <div class="tile">{svg("sentencia", 22)}<span class="lbl">Sentencias condenatorias</span><span class="num">{NSEN}</span><span class="sub">comunicados leídos · firmeza no informada</span></div>
    <div class="tile">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">violación agravada · robo agravado en pandilla</span></div>
    <div class="tile">{svg("cuando", 22)}<span class="lbl">Pena acumulada</span><span class="num">38 años 9 meses</span><span class="sub">21 + 17 años 9 meses; personas y casos distintos; cálculo propio</span></div>
    <div class="tile cero">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">n/d</span><span class="sub">Oaxaca: ordenada sin monto · CDMX: satisfecha</span></div>
    <div class="tile">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">2</span><span class="sub">Oaxaca · CDMX</span></div>
  </div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">ARG-165-SEN-001: boletín del viernes 4-dic a las 08:30 · ARG-165-SEN-002: publicado el 4-dic, sin hora en el portal; el listado leído por ARGOS 164 terminaba en CS2026-427 · multa de CDMX: 70 mil 24 pesos, en letra en el comunicado · nombres: iniciales y «N», como en los comunicados.</p>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Yucatán</b><br>Kanasín</td><td>«Hallado culpable por robo de motocicleta», juicio oral, causa 04/2025, listado del 4-dic (leído)</td><td>ninguna: «en breve se conocerá su sentencia»</td><td>FGE Yucatán</td><td>Fallo de culpabilidad sin pena impuesta</td><td>Oficial, sin pena</td></tr>
      <tr><td><b>Durango</b><br>Gómez Palacio</td><td>Abuso sexual agravado contra un niño (Milenio y Telediario, sin fecha en la ruta)</td><td>8 años 9 meses, por titular; multa de 107 mil pesos ({RES})</td><td>FGE Durango, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · portal con fallo TLS; notas de ~2-dic, fecha no fijada · <code>POSIBLE CASO HOMÓNIMO</code>: otros casos de Gómez Palacio con 8 años 9 meses y multas de 65,356 y 68,399 pesos</td><td>Bajo</td></tr>
      <tr><td><b>Zacatecas</b><br>Tabasco</td><td>Dos personas por portar explosivo y cartuchos (NTR, ruta de mes sin día)</td><td>11 años 8 meses y 3 años 11 meses ({RES})</td><td>FGR, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · solo medio; día no fijado; posible confusión con un caso de agosto (NTR 2026/08)</td><td>Bajo</td></tr>
      <tr><td><b>Morelos</b><br>Atlatlahucan y Cuernavaca</td><td>Comunicados 11716 y 11712 (ARGOS 164)</td><td>55 años y 16 años 8 meses, por titular del portal</td><td>FGE Morelos</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · portal sin respuesta; fecha de publicación no fijada</td><td>Titular oficial, cuerpo no leído</td></tr>
      <tr><td colspan="6"><b>Ya consignadas, fuera de ventana o sin comunicado leído</b>: Tabasco, masacre del D'Bar, 121 años 6 meses, <code>PENA COMPUESTA — REQUIERE REVISIÓN JURÍDICA</code>, publicada el 1-dic (La Silla Rota 2026/12/1), sin boletín de la FGET ni del Poder Judicial · FGR Nayarit, secuestro, 60 años (Nayarit Noticias 2026/12/02): fuera de ventana · Yucatán, 10 años por violencia familiar: sigue <code>POSIBLE CASO HOMÓNIMO — NO INTEGRAR HASTA VALIDACIÓN</code> · PGJE BCS 1051-2026: sin fecha de publicación indexada.</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, por búsqueda dirigida y por los comunicados conjuntos leídos en <code>gob.mx</code></td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>25 de 32</b>; lectura directa del portal: Oaxaca, CDMX, Guerrero, Yucatán y Coahuila</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>2</b>: Oaxaca y CDMX, <b>leídas en el portal</b></td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code></td><td><b>3</b>: Guerrero (API leída) · Yucatán (listado leído; un fallo sin pena) · Coahuila (último boletín de agosto)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>20</b>: Sin, BCS, Dgo · NL, Tamps, SLP, Zac · Mich, Jal, Gto, Col, Ags · Edomex, Pue, Qro, Mor · Ver, Tab · Chis, QRoo — Dgo, Mor, Mich y Sin con portal no disponible: búsqueda dirigida</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>7</b>: BC, Son, Chih · Nay · Tlax, Hgo · Camp</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Semar, Defensa, GN), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>fgjcdmx.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code>, <code>ssp.michoacan.gob.mx</code> (último comunicado del 1-dic) · <b>sin respuesta o denegado</b>: <code>fgenay.gob.mx</code> y <code>fiscaliasinaloa.mx</code> (403), <code>fiscaliamorelos.gob.mx</code>, <code>comunicacion.fiscaliamichoacan.gob.mx</code>, <code>veracruz.gob.mx</code> y <code>spsc.campeche.gob.mx</code> (sin respuesta), <code>fiscalia.durango.gob.mx</code> (fallo TLS): <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: <b>consulta propia</b> en 25 entidades; solo consulta amplia en 7 —BC, BCS, Son, Chih, Dgo, Gto, Ags— · <b>armamento</b>: lectura directa de SSP Zacatecas, SSP Michoacán, FGEO, FGE Guerrero, FGJCDMX y boletines federales; <b>21 de 32 por dominio oficial</b> en búsqueda dirigida · <code>NO REVISADA</code> por dominio (11): BC, Son, Chih, Sin, Dgo · NL · Nay · Edomex, Pue, Tlax, Hgo</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 4 fichas (15 en total), 6 renglones de armamento integrados y 2 sentencias, sin fotografía ni documento íntegro verificado, o con un campo sin publicar, en todas</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Alto impacto acreditado en tres entidades</b>: agresión a un patrullaje con narcobloqueos en Zacatecas, uso de explosivo y homicidio múltiple en Sinaloa, y homicidio múltiple en Campeche.
      <br><b>2.</b> <b>El rojo de mayor peso es Zacatecas</b>: el grupo criminal inició la agresión contra un patrullaje y respondió con bloqueos; es ataque contra autoridades, no confrontación de operativo.
      <br><b>3.</b> <b>Sinaloa suma dos rojos y seis amarillos</b>: los hechos de Sinaloa se concentran en el sur (Mazatlán, El Rosario, Concordia); Culiacán aporta un solo amarillo.
      <br><b>4.</b> <b>Respuesta institucional sin captura ligada a los rojos</b>: aprehensión por un feminicidio de 2019 y dos laboratorios en Bacatá, Sin., y Bayosa, Dgo..
      <br><b>5.</b> <code>TOTALES NO COMPARABLES: VENTANA DE 29 H 22 MIN FRENTE A 25 H 32 MIN DE 164; HECHOS DEL VIERNES SIN HORA, CON CLÁUSULA DE RETIRO. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. CAPACIDAD DE FUEGO DEL CJNG EN EL SUR DE ZACATECAS</b> (ARG-165-001): aditamento lanzagranadas, granadas de 40 mm y de humo, y bloqueos posteriores a la agresión (función de repliegue: hipótesis, no confirmada). Línea: <b>solicitar a la Defensa el rastreo de lotes de las granadas y vigilar la federal 23 entre Tlaltenango, Momax y Mezquital del Oro</b>.
      <br><b>2. EXPLOSIVO CONTRA ESTABLECIMIENTO NOCTURNO</b> (ARG-165-002): artefacto lanzado dentro de un bar de zona de tolerancia, firma compatible con castigo o cobro de piso, no confirmada. Línea: <b>vigilar bares de la zona de tolerancia de Mazatlán y solicitar el cruce con denuncias de extorsión al giro</b>.
      <br><b>3. CORREDOR ROSARIO–CONCORDIA</b> (ARG-165-003 y -010): tres hombres asesinados la mañana del sábado 5, dos en la carretera a Cacalotán, El Rosario, y uno junto al panteón de Mesillas, Concordia, donde el Ejército aseguró 3,560 cartuchos el 3-dic (ARG-165-ARM-006). Línea: <b>solicitar el cotejo balístico entre ambos puntos y vigilar la carretera a Cacalotán</b>.
      <br><b>4. PRODUCCIÓN SINTÉTICA A ESCALA INDUSTRIAL EN BACATÁ Y BAYOSA</b> (ARG-165-014 y -015): reactores, centrifugadora y destiladores, con decenas de miles de litros de químicos. Línea: <b>solicitar a la Marina el origen de los precursores y vigilar las rutas de abasto a Bacatá y Bayosa</b>.
      <br><b>5. HOMICIDIO MÚLTIPLE EN ZONA HABITACIONAL DE CIUDAD DEL CARMEN</b> (ARG-165-004): mujer en la calle y hombre en su vivienda, en la madrugada (resumen). Línea: <b>solicitar a la FGE Campeche la línea de investigación y vigilar la colonia Electricistas</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>gabinetedeseguridad.gob.mx</b> — cifras preliminares de homicidio no extraídas en esta edición · <b>SESNSP e INEGI</b>: <code>NO REVISADOS</code> en esta edición.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "«acciones relevantes del 03 de diciembre» (publicado el 4-dic 10:59), leído en <code>gob.mx/sspc</code>; el de las acciones del 4-dic no figuraba en el listado releído a las 13:30 del 5-dic, ni por día, ni por agregado, ni por título sin dominio (<code>SIN RESULTADO INDEXADO EN VENTANA</code>) · Marina: laboratorios de Bacatá y Bayosa (5-dic 12:27) · Defensa: sin comunicado operativo en la ventana (último, 3-dic, Nayarit) · Guardia Nacional: sin comunicado operativo en la ventana")
arm2 = arm2.replace("__FED17__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO: AGRESIÓN A PATRULLAJE Y NARCOBLOQUEOS EN TLALTENANGO, EXPLOSIVO EN UN BAR DE MAZATLÁN, DOBLES HOMICIDIOS EN EL ROSARIO Y CIUDAD DEL CARMEN; VIOLENCIA OPERATIVA EN CULIACÁN Y MAZATLÁN", co1)
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA EN MAZATLÁN, CONCORDIA Y COATZACOALCOS; CAPTURA POR FEMINICIDIO, LOCALIZACIÓN EN CULIACÁN Y LABORATORIOS EN BACATÁ Y BAYOSA", co2)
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
# la ventana de 165 toca dos fechas de calendario (4 y 5-dic); la plantilla de 164 ya trae 2
assert script.count("WINDOW_DAYS = 2;") == 1 and "WINDOW_DAYS = 3;" not in script, "plantilla de 164 con WINDOW_DAYS = 2"
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
