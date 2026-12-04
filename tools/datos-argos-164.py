# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 164.
Uso: python3 tools/datos-argos-164.py reports/argos-2026-12-03.html reports/argos-2026-12-04.html
Ventana: 3-dic 06:28 → 4-dic 08:00 CDMX (25 h 32 min; jue 3 · vie 4). Archivo: argos-2026-12-04.html.
La hora de «Consulta» se fija al cierre de procedencia-cifras R2 con la variable ARGOS_CONSULTA (HH:MM)."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "164", "2026-12-04", "08:00"
CONSULTA = "2026-12-04, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "25 h 32 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 06:28 DEL 3, ES DE LA VENTANA DE ARGOS 163 Y SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CTX = "<code>PATRULLAJE U OPERATIVO NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
E = [
 # ======================= AMARILLOS (ningún hecho rojo fichable en la ventana)
 dict(id="ARG-164-001", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-12-03", hora="~15:30 o ~15:50, huso no dicho (solo por resumen, contradicho)", mu=1, he=0, cu=0, hk=15,
  ent="Sinaloa", mun="Culiacán (fracc. Centenario, sector Barrancos)", dia="JUE 3-DIC, POR RUTA",
  fecha_txt="jueves 3-dic, por ruta; ~15:30 o ~15:50, solo por resumen",
  title="SINALOA · CULIACÁN — ASESINAN A UN CHOFER DE PLATAFORMA AL LLEGAR A SU DOMICILIO EN EL SECTOR BARRANCOS",
  hecho="Culiacán · <code>FRACC. CENTENARIO, SECTOR BARRANCOS</code> · jueves 3-DIC, por ruta (Línea Directa 2026-12-03: «Al llegar a domicilio asesinan a balazos a Mario Armando en el sector Barrancos, al sur de Culiacán»; Los Noticieristas 2026/12/3) · ~15:30 o ~15:50, " + RES + " · <b>1 hombre muerto</b>, 31 años, chofer de plataforma " + PR + " (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto</b> al llegar a su domicilio", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora, edad y oficio solo por resumen; ninguna fuente institucional", I=0, N=0, R=2, A=0,
  fechadas=["Línea Directa (2026-12-03)", "Los Noticieristas (2026/12/3)"], estatus="Parcialmente corroborado", arm=None,
  desl="ARG-134-013 (Infonavit Barrancos, 15-oct) y ARG-162-005 (col. Francisco Villa, conductor de plataforma, 30-nov/1-dic): otras colonias, fechas y víctimas. Identidad: no se reproduce."),
 dict(id="ARG-164-002", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-12-03", hora="tarde (solo por resumen)", mu=1, he=0, cu=0, hk=17,
  ent="Sinaloa", mun="Mazatlán (col. Constitución u Olímpica, contradicho)", dia="JUE 3-DIC, POR RUTA",
  fecha_txt="jueves 3-dic, por ruta; tarde, solo por resumen",
  title="SINALOA · MAZATLÁN — ASESINAN A UN HOMBRE EN SU DOMICILIO EN LA COLONIA CONSTITUCIÓN U OLÍMPICA",
  hecho="Mazatlán · <code>COL. CONSTITUCIÓN</code> (Línea Directa 2026-12-03: «Asesinan a Arturo en la Colonia Constitución; suman dos muertos a balazos en dos horas en Mazatlán») u <code>OLÍMPICA</code> (Los Noticieristas 2026/12/3: «Asesinan a balazos a hombre en su domicilio en la Olímpica de Mazatlán»; Luz Noticias 2026-12-03): colonia contradicha · jueves 3-DIC, por ruta · por la tarde, " + RES + " · <b>1 hombre muerto en su domicilio</b>, por titular (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto</b> en su domicilio", inst=SB, nac="—", conf="★★★☆☆",
  campo="colonia contradicha; hora por resumen; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Línea Directa (2026-12-03)", "Los Noticieristas (2026/12/3)", "Luz Noticias (2026-12-03)"], estatus="Parcialmente corroborado", arm=None,
  desl="Distinto de ARG-164-003 (otra colonia). Constitución (Línea Directa) u Olímpica (Los Noticieristas, Luz Noticias): se trata como un solo hecho; un tercer homicidio no queda descartado. Identidad: no se reproduce."),
 dict(id="ARG-164-003", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-12-03", hora="tarde, ~2 h antes o después de ARG-164-002 (solo por resumen)", mu=1, he=0, cu=0, hk=16,
  ent="Sinaloa", mun="Mazatlán (col. Shimizu)", dia="JUE 3-DIC, POR RUTA",
  fecha_txt="jueves 3-dic, por ruta; tarde, solo por resumen",
  title="SINALOA · MAZATLÁN — BALEAN A UN HOMBRE AFUERA DE UNA PANADERÍA EN LA COLONIA SHIMIZU; MUERE EN EL HOSPITAL",
  hecho="Mazatlán · <code>COL. SHIMIZU</code>, afuera de una panadería, por titular · jueves 3-DIC, por ruta (Línea Directa 2026-12-03: «Afuera de una panadería balean a Raúl Antonio en la colonia Shimizu en Mazatlán»; «…suman dos muertos a balazos en dos horas en Mazatlán») · <b>1 hombre muerto</b>, 44 o 42 años, en el hospital cerca de una hora después del ataque " + PR + ", edad contradicha (🟡 homicidio doloso único) · " + FU + " · " + NOD,
  panel="<b>1 muerto</b> tras ser baleado afuera de una panadería", inst=SB, nac="—", conf="★★☆☆☆",
  campo="fuente única; víctima, lugar y hora por resumen", I=0, N=0, R=1, A=0,
  fechadas=["Línea Directa (2026-12-03)"], estatus="Pendiente de corroboración", arm=None,
  desl="FUENTE ÚNICA. Taquería de la col. Shimizu (atentado del 27-nov; el herido murió, Línea Directa 2026-12-03__1747873): otro hecho, de otra ventana. Distinto de ARG-164-002."),
 dict(id="ARG-164-004", estado="MX-OAX", region="Sureste", color="amarillo", impacto="mediano", fecha="2026-12-03", hora="mañana, sin hora (solo por resumen)", mu=1, he=0, cu=0, hk=9,
  ent="Oaxaca", mun="Santa Catarina Juquila (barrio La Asunción)", dia="JUE 3-DIC, POR RUTA; APERTURA",
  fecha_txt="jueves 3-dic, por ruta; mañana, sin hora",
  title="OAXACA · JUQUILA — ASESINAN A BALAZOS AL SECRETARIO DE BIENES COMUNALES EN SU CAMIONETA",
  hecho="Santa Catarina Juquila · <code>BARRIO LA ASUNCIÓN</code> · jueves 3-DIC, por ruta (Infobae 2026/12/03: «Asesinan a balazos al Secretario de Bienes Comunales de Santa Catarina Juquila, Oaxaca…»; MVS 2026/12/3; La Silla Rota 2026/12/3) · por la mañana, " + RES + " · " + AP + " · " + RET + " · <b>1 hombre muerto: el secretario del Comisariado de Bienes Comunales</b>, por titular; en una camioneta " + PR + " (🟡 homicidio doloso único: autoridad agraria, no servidor público) · carpeta por homicidio calificado " + PR + " · " + NOD,
  panel="<b>1 muerto</b>: secretario de Bienes Comunales", inst=SB, nac="Infobae · MVS · La Silla Rota · Aristegui · Excélsior", conf="★★★☆☆",
  campo="hora no fijada; Fiscalía citada por medios, sin boletín", I=0, N=5, R=2, A=0,
  fechadas=["Infobae (2026/12/03)", "MVS (2026/12/3)"], estatus="Parcialmente corroborado", arm=None,
  desl="Sin ficha previa de Juquila. «A días de la fiesta de la Virgen de Juquila, ejecutan a funcionario comunal» (NVI Noticias, titular sin fecha en la ruta). Excélsior, sin fecha en la ruta. Color con el criterio de ARG-134-006 (Patamban, representante de bienes comunales, 🟡). Señalamientos de amenazas contra el edil por el paraje El Pedimento (La Silla Rota): no acreditados. Identidad: no se reproduce."),
 dict(id="ARG-164-005", estado="MX-ROO", region="Sureste", color="amarillo", impacto="mediano", fecha="2026-12-03", hora="media tarde (por titular)", mu=1, he=1, cu=0, hk=16,
  ent="Quintana Roo", mun="Cancún, Benito Juárez (col. Valle Verde)", dia="JUE 3-DIC, POR RUTA",
  fecha_txt="jueves 3-dic, por ruta; media tarde, por titular; ~12:50 a ~13:00, solo por resumen",
  title="QUINTANA ROO · CANCÚN — ATAQUE A BALAZOS CONTRA UNA VIVIENDA EN VALLE VERDE: UNA MUERTA Y AL MENOS UNA HERIDA",
  hecho="Cancún · <code>COL. VALLE VERDE</code> · jueves 3-DIC, por ruta · <b>a media tarde</b>, por titular (Noticaribe 2026/12/03: «BALAZOS A MEDIA TARDE: Ejecutan a mujer en la colonia Valle Verde de Cancún; hay dos heridos y sin detenidos»); ~12:50 a ~13:00, " + RES + " · <b>1 muerta y 1 o 2 heridos</b>: una mujer muerta y dos heridos (Noticaribe, titular) o una adolescente muerta y una mujer herida (Grupo Animal y Quinta Fuerza, titulares sin fecha; investigado como feminicidio, Grupo Animal): contradicho; se integran 1 y 1 · atacantes en motocicleta; ~18 disparos contra una vivienda " + PR + " (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerta y al menos 1 herida</b> en una vivienda", inst=SB, nac="—", conf="★★★☆☆",
  campo="saldo, edad de la víctima y hora contradichos; ninguna fuente institucional", I=0, N=0, R=4, A=0,
  fechadas=["Noticaribe (2026/12/03)"], estatus="Parcialmente corroborado", arm=None,
  desl="Sin ficha previa de Valle Verde en Cancún (el «Valle Verde» de ARG-150-REC-003 es Monterrey)."),
 dict(id="ARG-164-006", estado="MX-VER", region="Golfo", color="amarillo", impacto="mediano", fecha="2026-12-03", hora="noche (solo por resumen)", mu=1, he=0, cu=0, hk=22,
  ent="Veracruz", mun="Tuxpan (col. Centro, inmediaciones del rastro municipal)", dia="JUE 3-DIC, NOCHE, SOLO POR RESUMEN",
  fecha_txt="jueves 3-dic, noche, solo por resumen; ruta del 4-dic; DÍA SOLO POR RESUMEN",
  title="VERACRUZ · TUXPAN — ASESINAN A UN HOMBRE A BALAZOS EN LA VÍA PÚBLICA, CERCA DEL RASTRO MUNICIPAL",
  hecho="Tuxpan · <code>PROLONGACIÓN CUITLÁHUAC, COL. CENTRO</code>, cerca del rastro municipal " + PR + " · " + DSR + " (noche del jueves 3; ruta del 4: Imagen del Golfo 20261204: «Ataque armado deja un hombre sin vida cerca del rastro municipal de Tuxpan») · <code>SI UNA FUENTE LO SITÚA FUERA DE LA VENTANA, SE RETIRA DE ESTE TOTAL</code> · <b>1 hombre muerto</b> en la vía pública, por titular (🟡 homicidio doloso único) · un vehículo huyó tras las detonaciones " + PR + " · " + FU + " · " + NOD,
  panel="<b>1 muerto</b> en la vía pública", inst=SB, nac="—", conf="★★☆☆☆",
  campo="fuente única; día solo por resumen", I=0, N=0, R=1, A=0,
  fechadas=["Imagen del Golfo (20261204)"], estatus="Pendiente de corroboración", arm=None,
  desl="FUENTE ÚNICA. Ataque en el hospital de Tuxpan (12-nov): otro hecho. Tuxpan, Nayarit (narcomanta de ARG-163-001): otra entidad."),
 dict(id="ARG-164-013", estado="MX-MIC", region="Occidente", color="amarillo", impacto="mediano", fecha="2026-12-03", hora="no publicada; día solo por resumen", mu=0, he=0, cu=0, hk=12,
  ent="Michoacán", mun="Apatzingán", dia="JUE 3-DIC, SOLO POR RESUMEN; APERTURA",
  fecha_txt="jueves 3-dic, solo por resumen; ninguna ruta fechada; hora no publicada",
  title="MICHOACÁN · APATZINGÁN — AGREDEN A BALAZOS A FUERZAS DE SEGURIDAD; DOS DETENIDOS CON ARMAS DE FUEGO",
  hecho="Apatzingán · " + DSR + " (jueves 3) · " + AP + " · " + RET + " · <code>SI UNA FUENTE LO SITÚA FUERA DE LA VENTANA, SE RETIRA DE ESTE TOTAL</code> · ataque a balazos contra fuerzas de seguridad, por titular (contramuro: «Ataque a balazos contra fuerzas de seguridad deja dos detenidos en Apatzingán»; La Voz de Michoacán: «Tras repeler ataque, fuerzas del orden detienen a 2 personas con armas de fuego en Apatzingán»); Guardia Civil, Ejército, Guardia Nacional y Policía Municipal " + PR + " · <b>2 detenidos</b> (titulares) · sin personal herido " + PR + " · " + CTX + " (🟡 hasta que se fije si el ataque fue a un patrullaje)",
  panel="<b>Agresión a fuerzas de seguridad</b>; 2 detenidos", inst=SB, nac="—", conf="★★★☆☆",
  campo="día solo por resumen; ninguna ruta fechada; contexto del ataque no publicado; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=[], estatus="Pendiente de corroboración", arm=None,
  desl="Sin ficha previa de este hecho en ARGOS 161 a 163. Fichas anteriores en Apatzingán (ARG-135-003, -004, ARG-137-016, ARG-142-007): otros hechos. RED Michoacán 2026/12/03, «Detienen a presunto integrante de grupo delictivo con armamento en Apatzingán» (1 detenido): relación no determinada. Hecho de mayo de 2025 con cifras parecidas (Grupo Marmor 2025/05/03): otro año. Portal de la SSP Michoacán leído el 4-dic: último comunicado del 1-dic."),
 # ======================= VERDES
 dict(id="ARG-164-007", estado="MX-MEX", region="Centro", color="verde", impacto="grande", fecha="2026-12-03", hora="comunicado del 3-dic a las 07:17; día de las detenciones no publicado", mu=0, he=0, cu=0, hk=7,
  ent="Estado de México", mun="Valle de Bravo, Jilotzingo, Villa Guerrero, Texcaltitlán, Malinalco, Zumpahuacán, Tenango del Valle, Tezoyuca, Calimaya, San Mateo Atenco y Cocotitlán", dia="PUBL. JUE 3-DIC 07:17; APERTURA",
  fecha_txt="publicado el jueves 3-dic a las 07:17; día de las detenciones no publicado",
  title="ESTADO DE MÉXICO · OPERACIÓN ENJAMBRE — DETENIDOS CUATRO ALCALDES EN FUNCIONES Y OTROS NUEVE SERVIDORES Y EXSERVIDORES PÚBLICOS",
  hecho="Estado de México, 11 municipios · comunicado SSPC del jueves 3-DIC, 07:17 (leído); día de las detenciones no publicado · " + AP + " · " + RET + " · SSPC y FGJEM, Operación Enjambre · <b>13 detenidos</b> (comunicado): <b>4 presidentes municipales en funciones</b> (Valle de Bravo, Jilotzingo, Villa Guerrero, Texcaltitlán), 1 expresidente y 1 extesorero (Malinalco), 1 síndico (Zumpahuacán), 4 regidores (Zumpahuacán, Tenango del Valle, Tezoyuca, Calimaya) y <b>2 comisarios de policía municipal</b> (San Mateo Atenco, Cocotitlán) · investigados por extorsión, secuestro, secuestro exprés y abuso de autoridad, y por posibles vínculos con organizaciones criminales (comunicado) · la presidenta de Valle de Bravo, detenida el miércoles 2 por la noche (El Financiero 2026/12/02, titular): ventana de 163; <b>12 en el total</b>",
  panel="<b>13 servidores y exservidores detenidos</b>: 4 alcaldes en funciones", inst="SSPC (comunicado leído)", nac="El Financiero · La Jornada · La Razón", conf="★★★★☆",
  campo="día de 12 de las 13 detenciones no publicado", I=1, N=3, R=1, A=0,
  fechadas=["gob.mx/sspc (3-dic 07:17)", "La Jornada (2026/12/03)"], estatus="Confirmado", arm=None,
  desl="Operación Enjambre en ediciones previas: ARG-118-003 (Esperanza, Pue.), ARG-125-014 (Suchiapa, Chis.), ARG-158-018 (Atzitzintla, Pue.): otros municipios y detenidos. La detención de Valle de Bravo es del 2-dic por la noche (El Financiero, titular): ventana de 163, que no la publicó; se nombra aquí y no entra en el total. El resto, «entre la tarde del miércoles y la madrugada del jueves» (Quadratín, resumen): de ahí la cláusula."),
 dict(id="ARG-164-008", estado="MX-MEX", region="Centro", color="verde", impacto="mediano", fecha="2026-12-03", hora="comunicado del 3-dic a las 11:17; día de los cateos no publicado", mu=0, he=0, cu=0, hk=11,
  ent="Estado de México", mun="Coacalco, Tultitlán y Nextlalpan (célula de Ecatepec)", dia="PUBL. JUE 3-DIC 11:17; APERTURA",
  fecha_txt="publicado el jueves 3-dic a las 11:17; día de los cateos no publicado",
  title="ESTADO DE MÉXICO · ECATEPEC — CINCO CATEOS CONTRA UNA CÉLULA QUE EXTORSIONABA A TRANSPORTISTAS: CINCO DETENIDOS, ENTRE ELLOS «EL GOLDEN»",
  hecho="Coacalco de Berriozábal, Tultitlán y Nextlalpan · comunicado SSPC/Semar del jueves 3-DIC, 11:17 (leído); día de los cateos no publicado · " + AP + " · " + RET + " · Marina, SSPC, CNI y FGR (AIC, FEMDO) · <b>5 órdenes de cateo</b> · <b>5 detenidos</b>, entre ellos Luis Alberto «N», <b>«El Golden»</b>, operador de la célula (comunicado) · extorsión a transportistas en centros comerciales y bases de transporte de Ecatepec desde diciembre de 2025 (comunicado) · <b>2 armas de fuego</b>, cargadores y cartuchos sin cifra, 5 celulares, 2 vehículos (comunicado) · ARG-164-ARM-005",
  panel="<b>5 detenidos</b>, «El Golden»; 2 armas de fuego", inst="SSPC · Semar (comunicado leído)", nac="Infobae · Radio Fórmula · La Jornada", conf="★★★★☆",
  campo="día de los cateos no publicado", I=1, N=3, R=0, A=0,
  fechadas=["gob.mx/sspc (3-dic 11:17)", "Infobae (2026/12/03)"], estatus="Confirmado", arm="ARG-164-ARM-005",
  desl="Sin ficha previa de este detenido ni de esta célula."),
 dict(id="ARG-164-009", estado="MX-OAX", region="Sureste", color="verde", impacto="mediano", fecha="2026-12-03", hora="boletín del 3-dic a las 08:39; día de la detención no publicado", mu=0, he=0, cu=0, hk=8,
  ent="Oaxaca", mun="Oaxaca de Juárez (inmediaciones de Plaza Oaxaca)", dia="PUBL. JUE 3-DIC 08:39; APERTURA",
  fecha_txt="publicado el jueves 3-dic a las 08:39; día de la detención no publicado",
  title="OAXACA · OAXACA DE JUÁREZ — CAE UNA CÉLULA DE ROBO CON VIOLENCIA EN MOTOCICLETA: CINCO DETENIDOS CON DOS ARMAS",
  hecho="Oaxaca de Juárez · <code>INMEDIACIONES DE PLAZA OAXACA</code> · boletín 3,037 de la FGEO, jueves 3-DIC 08:39 (leído); día no publicado · " + AP + " · " + RET + " · AEI · <b>5 detenidos</b>, hombres de 29 a 40 años; al menos 3 con antecedentes penitenciarios (boletín) · robos con violencia a cuentahabientes, transeúntes y motociclistas, amagados desde motocicletas (boletín) · <b>2 armas de fuego, 3 cargadores</b>, cartuchos sin cifra, 1 motocicleta y 2 autos (boletín) · ARG-164-ARM-004",
  panel="<b>5 detenidos</b>; 2 armas de fuego y 3 cargadores", inst="FGE Oaxaca (boletín leído)", nac="—", conf="★★★★☆",
  campo="día de la detención no publicado", I=1, N=0, R=0, A=0,
  fechadas=["portal.fgeo.gob.mx (3-dic 08:39)"], estatus="Confirmado", arm="ARG-164-ARM-004",
  desl="Sin ficha previa de esta célula."),
 dict(id="ARG-164-010", estado="MX-CHP", region="Sureste", color="verde", impacto="mediano", fecha="2026-12-03", hora="informado el 3-dic; día de las capturas no publicado", mu=0, he=0, cu=0, hk=12,
  ent="Chiapas", mun="Chenalhó y Pantelhó", dia="PUBL. JUE 3-DIC; APERTURA",
  fecha_txt="informado el jueves 3-dic por el fiscal; día de las capturas no publicado",
  title="CHIAPAS · CHENALHÓ Y PANTELHÓ — TRES DETENIDOS DE «LOS SIRINES»; SUMAN OCHO EN EL OPERATIVO",
  hecho="Chenalhó y Pantelhó · informado por el fiscal de Chiapas el jueves 3-DIC, por ruta (Infobae 2026/12/03: «Chiapas: operativo en Chenalhó y Pantelhó suma ocho detenidos, nuevo golpe fue contra “Los Sirines”»; Diario de Yucatán 2026/12/03: «Detienen a tres presuntos homicidas y secuestradores en Chiapas»; La Razón 2026/12/04: «Van 8 capturados en Chenalhó y Pantelhó») · " + AP + " · " + RET + " · <b>3 detenidos</b>, presuntos integrantes de «Los Sirines» " + PR + " · el operativo <b>«suma ocho detenidos»</b>, por titular (Infobae) · " + PD + ": 163 ya citó 3 funcionarios municipales entre 8 detenidos · uno con orden por secuestro agravado (2021), otro por homicidio calificado y el tercero con un arma de fuego, a la FGR " + PR,
  panel="<b>3 detenidos</b> de «Los Sirines»", inst=SB, nac="Infobae · El Universal · La Razón · Diario de Yucatán", conf="★★★☆☆",
  campo="día no publicado; sin comunicado leído", I=0, N=4, R=1, A=0,
  fechadas=["Infobae (2026/12/03)", "La Razón (2026/12/04)"], estatus="Parcialmente corroborado", arm=None,
  desl="Desarrollo de ARG-163-002 y -012: hecho nuevo, las 3 capturas. La Jornada 2026/12/04 informa de 3 funcionarios del concejo de Pantelhó detenidos en el operativo: identidad con estos 3 no determinada. ARG-163-012 ya citaba «8 detenidos, 5 civiles y 3 funcionarios municipales» (resumen, no integrados): " + PD + " para los 3 hasta cotejar. Fuerza Pakal, 2 detenidos por el homicidio del policía estatal (Meganoticias, sin fecha): solape no determinado; no se integran."),
 dict(id="ARG-164-011", estado="MX-SIN", region="Noroeste", color="verde", impacto="pequeno", fecha="2026-12-03", hora="publicado el 3-dic; día de la captura no publicado", mu=0, he=0, cu=0, hk=13,
  ent="Sinaloa", mun="Mazatlán", dia="PUBL. JUE 3-DIC; APERTURA",
  fecha_txt="publicado el jueves 3-dic; día de la captura no publicado",
  title="SINALOA · MAZATLÁN — MARINA DETIENE A OTRO PRESUNTO IMPLICADO EN EL ATAQUE A AGENTES DE LA FISCALÍA EN SAN MARCOS",
  hecho="Mazatlán · jueves 3-DIC, por ruta (Línea Directa 2026-12-03; Revista Espejo 2026/12/03; Los Noticieristas 2026/12/3) · " + AP + " · " + RET + " · Marina · <b>1 detenido</b>, «otro presunto implicado» en el ataque a agentes de la FGE en el fracc. San Marcos, por titular (Línea Directa: «Marina detiene a otro presunto implicado en ataque a policías de la FGE en Mazatlán») · arma con cargador y munición, sin cifra " + PR + " · " + PD + ": coincide con ARG-163-ARM-010 (Marina, San Marcos, 1 detenido, arma y munición); el día de la captura no está publicado",
  panel="<b>1 detenido</b> por el ataque a agentes de la FGE", inst=SB, nac="—", conf="★★★☆☆",
  campo="posible duplicidad con ARG-163-ARM-010; comunicado de Marina citado por medios, no leído", I=0, N=0, R=3, A=0,
  fechadas=["Línea Directa (2026-12-03)", "Revista Espejo (2026/12/03)"], estatus="Parcialmente corroborado", arm=None,
  desl="Seguimiento de ARG-161-018 (1 detenida, 30-nov). " + PD + ": coincide con ARG-163-ARM-010 (Marina, col. San Marcos, 1 detenido, arma y 7 cartuchos, boletín del 30-nov) en municipio, colonia, corporación, detenidos y bien asegurado; solo difiere la fecha de publicación (3-dic). Cotejo pendiente con el comunicado de Marina."),
 dict(id="ARG-164-012", estado="MX-MIC", region="Occidente", color="verde", impacto="mediano", fecha="2026-12-03", hora="anunciado el 3-dic; día de la detención no fijado", mu=0, he=0, cu=0, hk=10,
  ent="Michoacán", mun="Morelia (tenencia de Tiripetío); policía de Acuitzio", dia="PUBL. JUE 3-DIC; APERTURA",
  fecha_txt="anunciado el jueves 3-dic por la FGE (resumen); día de la detención no fijado",
  title="MICHOACÁN · TIRIPETÍO — DETIENEN A CINCO CON UNIFORME DE LA POLICÍA DE ACUITZIO, LIGADOS AL HOMICIDIO DE UN JEFE DE TENENCIA",
  hecho="Tiripetío, Morelia · jueves 3-DIC, por ruta (Línea Directa 2026-12-03: «Michoacán: Detienen a 5 policías por presunta implicación en homicidio y vínculos con el CJNG»; Grupo Marmor 2026/12/03: «Los policías de Acuitzio detenidos están ligados a doble homicidio como el del jefe de tenencia de Santiago Undameo: FGE»; La Razón 2026/12/04: «Caen 5 policías municipales por ligas con el CJNG») · " + AP + " · " + RET + " · día de la detención no fijado: 2 o 3-dic según medios, " + RES + " · FGE Michoacán · <b>5 detenidos</b>, por titular; cuatro con uniforme de policía (La Voz de Michoacán, titular: «4 usaban uniformes de policía»); sin alta en el Sistema Nacional de Seguridad Pública " + PR + "; ligados a un «doble homicidio» (RED Michoacán 2026/12/03, titular) · al menos 2 ligados al homicidio del jefe de tenencia de Santiago Undameo " + PR + " · vínculos con el CJNG, por titular de medios, no en el comunicado citado · armas contradichas entre medios (tabla «no se suma»)",
  panel="<b>5 detenidos</b> con uniforme de policía municipal", inst=SB, nac="La Razón · TV Azteca", conf="★★★☆☆",
  campo="día de la detención no fijado; registro en el SNSP solo por resumen; FGE citada por medios", I=0, N=2, R=5, A=0,
  fechadas=["RED Michoacán (2026/12/03)", "Línea Directa (2026-12-03)", "Grupo Marmor (2026/12/03)"], estatus="Parcialmente corroborado", arm=None,
  desl="Sin ficha previa de estos detenidos. Posible relación con ARG-92-001 (La Maiza, Santiago Undameo, 9-ago): no cotejada. Si el 2-dic se fija por titular o comunicado, es de la ventana de 163 y se retira."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
F = {
 "001": dict(tipo="homicidio", lug="Afuera de su domicilio, fracc. Centenario, sector Barrancos, sur de Culiacán (resumen)", cuando="Jue 3-dic · ~15:30 o ~15:50 (resumen, contradicho; huso no dicho)", vic="<b>1 hombre muerto</b> (titular), 31 años, chofer de plataforma (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos al llegar a su domicilio</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora y edad por resumen"),
 "002": dict(tipo="homicidio", lug="Domicilio en la col. Constitución (Línea Directa) u Olímpica (Los Noticieristas, Luz Noticias), Mazatlán", cuando="Jue 3-dic · tarde (resumen)", vic="<b>1 hombre muerto</b> en su domicilio (titular)", agr="No identificados · <b>0 detenidos</b>", modus="Ataque a balazos en su domicilio (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="colonia contradicha"),
 "003": dict(tipo="homicidio", lug="Afuera de una panadería, col. Shimizu, Mazatlán (resumen)", cuando="Jue 3-dic · tarde (resumen)", vic="<b>1 hombre muerto</b> en el hospital; 44 o 42 años (resumen, contradicho)", agr="No identificados · <b>0 detenidos</b>", modus="Ataque a balazos en la calle; muere cerca de una hora después (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="fuente única"),
 "004": dict(tipo="homicidio", lug="Barrio La Asunción, Santa Catarina Juquila; dentro de una camioneta (resumen)", cuando="Jue 3-dic · mañana (resumen); hora no fijada", vic="<b>1 hombre muerto: secretario del Comisariado de Bienes Comunales</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> al salir de su domicilio o en su camioneta (resumen, contradicho); amenazas denunciadas días antes por la disputa del paraje El Pedimento (titular de La Silla Rota)", armas="Arma de fuego; calibre no publicado", aut="Fiscalía de Oaxaca: carpeta por homicidio calificado (resumen)", rsv="hora no fijada"),
 "005": dict(tipo="homicidio", lug="Vivienda en la col. Valle Verde, Cancún (titular)", cuando="Jue 3-dic · media tarde (titular); ~12:50 a ~13:00 (resumen)", vic="<b>1 muerta</b>: una mujer (Noticaribe) o una adolescente (Grupo Animal, Quinta Fuerza) · <b>1 o 2 heridos</b> (titulares, contradicho)", agr="<b>Atacantes en motocicleta</b> (resumen) · <b>0 detenidos</b> (titular)", modus="<b>~18 disparos contra una vivienda</b> (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="saldo contradicho"),
 "006": dict(tipo="homicidio", lug="Prolongación Cuitláhuac, col. Centro, cerca del rastro municipal de Tuxpan (resumen)", cuando="Jue 3-dic · noche (resumen); <b>día solo por resumen</b>", vic="<b>1 hombre muerto</b> en la vía pública (titular); no identificado (resumen)", agr="Huyen en un vehículo (resumen) · <b>0 detenidos</b>", modus="<b>Varias detonaciones</b> en la vía pública (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="fuente única"),
 "013": dict(tipo="autoridad", lug="Apatzingán (titulares); punto no publicado", cuando="Jue 3-dic (resumen); hora no publicada", vic="Personal de Guardia Civil, Ejército, GN y Policía Municipal (resumen); <b>sin heridos</b> (resumen)", agr="<b>2 detenidos</b> con armas de fuego (titulares); demás agresores, sin dato", modus="<b>Ataque a balazos contra fuerzas de seguridad</b>, repelido (titulares); si fue patrullaje u operativo, no publicado", armas="<b>2 fusiles 7.62×39, 418 cartuchos, 14 cargadores</b> (resumen) · cifras de medios, no integradas", aut="—", rsv="día por resumen; contexto indeterminado"),
 "007": dict(tipo="detencion", lug="11 municipios del Estado de México (comunicado)", cuando="Comunicado jue 3-dic · 07:17 · día de las detenciones no publicado", vic="Víctimas de extorsión, secuestro y secuestro exprés (comunicado); número no publicado", agr="<b>13 detenidos</b> (comunicado): <b>4 alcaldes en funciones</b>, 1 expresidente, 1 extesorero, 1 síndico, 4 regidores y <b>2 comisarios de policía municipal</b>; 12 en el total (Valle de Bravo, 2-dic)", modus="<b>Red de complicidad entre autoridades municipales y grupos criminales</b>: protección desde el cargo y estructuras con fachada sindical (comunicado)", armas="No publicadas", aut="SSPC · FGJEM", rsv="día de las detenciones no publicado"),
 "008": dict(tipo="detencion", lug="Inmuebles en Coacalco de Berriozábal, Tultitlán y Nextlalpan; la célula operaba en Ecatepec (comunicado)", cuando="Comunicado jue 3-dic · 11:17 · día de los cateos no publicado", vic="<b>Transportistas</b> extorsionados en centros comerciales y bases de transporte desde diciembre de 2025 (comunicado)", agr="<b>5 detenidos</b>, entre ellos <b>Luis Alberto «N», «El Golden»</b>, operador de la célula (comunicado)", modus="<b>Cobro de cuotas a transportistas</b>; 5 cateos tras denuncia ciudadana (comunicado)", armas="<b>2 armas de fuego</b>; cargadores y cartuchos sin cifra (comunicado)", aut="Marina · SSPC · CNI · FGR (AIC, FEMDO)", rsv="día no publicado"),
 "009": dict(tipo="detencion", lug="Inmediaciones de Plaza Oaxaca, Oaxaca de Juárez (boletín)", cuando="Boletín jue 3-dic · 08:39 · día de la detención no publicado", vic="Cuentahabientes, transeúntes y motociclistas asaltados en la zona centro (boletín)", agr="<b>5 detenidos</b>, hombres de 29, 34, 38, 39 y 40 años; al menos 3 con antecedentes penitenciarios (boletín)", modus="<b>Robo con violencia desde motocicletas</b>: interceptan y amagan con armas de fuego (boletín)", armas="<b>2 armas de fuego, 3 cargadores</b>; cartuchos sin cifra (boletín)", aut="FGE Oaxaca (AEI)", rsv="día no publicado"),
 "010": dict(tipo="detencion", lug="Chenalhó y Pantelhó, Altos de Chiapas", cuando="Informado jue 3-dic · día de las capturas no publicado", vic="—", agr="<b>3 detenidos</b>, presuntos integrantes de «Los Sirines» (titular); el operativo «suma ocho detenidos» (titular)", modus="Órdenes por secuestro agravado (2021) y homicidio calificado; un detenido con arma de fuego, a la FGR (resumen)", armas="1 arma de fuego, sin tipo (resumen)", aut="FGE Chiapas (fiscal citado por medios)", rsv="posible duplicidad con 163-012"),
 "012": dict(tipo="detencion", lug="Tenencia de Tiripetío, Morelia; portaban uniforme de la policía de Acuitzio (titulares)", cuando="Anunciado jue 3-dic · día de la detención no fijado (2 o 3-dic según medios, resumen)", vic="Jefe de tenencia de Santiago Undameo asesinado (resumen; homicidio anterior)", agr="<b>5 detenidos</b> (titular), entre ellos una mujer (resumen); 4 con uniforme de policía (titular de La Voz); sin alta en el SNSP (resumen)", modus="<b>Uso de uniformes y funciones de policía municipal</b> sin registro; investigados por homicidio, usurpación de funciones y delitos contra la salud (resumen)", armas="Armas largas y cortas; cifra contradicha entre medios", aut="FGE Michoacán (vicefiscal citado por medios)", rsv="día por resumen"),
 "011": dict(tipo="detencion", lug="Mazatlán", cuando="Publicado jue 3-dic · día no publicado", vic="Agentes de la FGE atacados en el fracc. San Marcos (ARG-161-018)", agr="<b>1 detenido</b>, «otro presunto implicado» (titular)", modus="Captura por Marina (titular)", armas="Arma con cargador y munición, sin cifra (resumen)", aut="Marina", rsv="posible duplicidad (ARM-010)"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

SEN = [
 dict(id="ARG-164-SEN-001", fis="FGE Oaxaca · boletín 3,038 del 3-dic 11:46 (leído)", ent="Oaxaca · Candelaria Loxicha (calle Independencia)", delito="Homicidio calificado (hecho del 3-feb-2020)", n=1, pena="30 años (boletín)", multa="no publicada", rep="434,400 pesos (boletín)", tipo="Sentencia condenatoria dictada por el juez de la causa; tipo de procedimiento no publicado", firme="no informada"),
 dict(id="ARG-164-SEN-002", fis="FGJCDMX · comunicado CS2026-426, publicado el 3-dic (leído)", ent="Ciudad de México · Álvaro Obregón", delito="Feminicidio agravado de su pareja (hecho del 2 al 3-jun-2015)", n=1, pena="37 años 6 meses (comunicado)", multa="no publicada", rep="350,500 pesos de indemnización y 4,206 de gastos funerarios (comunicado)", tipo="Sentencia condenatoria en juicio; pena impuesta el 17-nov-2026; beneficios y sustitutivos negados", firme="no informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (2, 2)

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
BF2 = "gob.mx/sspc, «El Gabinete de Seguridad del Gobierno de México informa acciones relevantes del 02 de diciembre de 2026», publicado el 3-dic 10:43 (leído)"
D2 = "2-dic, boletín · " + EAP
D3 = "publicado jue 3-dic · día no publicado · <code>APERTURA — SI ES ANTERIOR A LAS 06:28 DEL 3, PASA A ARGOS 163</code>"
def A(i, est, reg, ent, mun, c, corp, nota, fecha="2026-12-02", ftxt=D2, nd=None, ficha=None, fuentes=None, color="verde"):
    d = dict(id=f"ARG-164-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf="Medio", nota=nota, integra=True, ficha=ficha or f"ARG-164-ARM-{i:03d}", fuentes=fuentes or [BF2])
    if nd: d["nd"] = nd
    return d
ARM = [
 A(1, "MX-MIC", "Occidente", "Michoacán", "Queréndaro (El Tren)", [0, 4, 0, 0, 404, 35, 0, 0, 0, 0], "Ejército y Policía Estatal",
   "fuente oficial única; 3 chalecos tácticos y 1 vehículo"),
 A(2, "MX-VER", "Golfo", "Veracruz", "Acayucan (localidad Marte)", [3, 2, 0, 0, 0, 15, 0, 0, 0, 0], "Marina y Policía Estatal",
   "fuente oficial única; «diversos cartuchos»: " + CND + "; 2 vehículos", nd=[4]),
 A(3, "MX-VER", "Golfo", "Veracruz", "Zongolica (localidad Almolonga)", [3, 8, 0, 0, 985, 44, 0, 0, 0, 3], "Marina y Policía Estatal",
   "fuente oficial única; 4 motocicletas, 1 vehículo con reporte de robo, equipo táctico"),
 A(4, "MX-OAX", "Sureste", "Oaxaca", "Oaxaca de Juárez (Plaza Oaxaca)", [0, 0, 2, 0, 0, 3, 0, 0, 0, 5], "FGE Oaxaca (AEI)",
   "boletín 3,037 (3-dic 08:39, leído); «dos armas de fuego», sin tipo: sin categoría; «cartuchos útiles»: " + CND, fecha="2026-12-03", ftxt=D3, nd=[4], ficha="ARG-164-009",
   fuentes=["portal.fgeo.gob.mx, boletín 3,037, 3-dic 08:39 (leído)"]),
 A(5, "MX-MEX", "Centro", "Estado de México", "Coacalco, Tultitlán y Nextlalpan", [0, 0, 2, 0, 0, 0, 0, 0, 0, 5], "Marina, SSPC, CNI y FGR (5 cateos)",
   "comunicado del 3-dic 11:17 (leído); «dos armas de fuego», sin tipo: sin categoría; cargadores y cartuchos: " + CND, fecha="2026-12-03", ftxt=D3, nd=[4, 5], ficha="ARG-164-008",
   fuentes=["gob.mx/sspc, «Marina, SSPC y FGR detienen a cinco presuntos extorsionadores de transportistas en el Estado de México», 3-dic 11:17 (leído)"]),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-164-010", "Chiapas", "Chenalhó y Pantelhó", "1 arma de fuego · 3 detenidos", "Fiscal de Chiapas citado por Infobae (2026/12/03) y Diario de Yucatán (2026/12/03); arma y número de detenidos por resumen · " + PD),
 ("ARG-164-011", "Sinaloa", "Mazatlán", "1 arma con cargador y munición, sin cifra · 1 detenido", "Comunicado de Marina citado por Línea Directa (2026-12-03) y Revista Espejo (2026/12/03); por resumen · " + PD + " con ARG-163-ARM-010"),
 ("ARG-164-013", "Michoacán", "Apatzingán", "2 fusiles 7.62×39 · 418 cartuchos · 14 cargadores (resumen) · 2 detenidos (titulares)", "Medios regionales sin fecha en la ruta (contramuro, A Tiempo, La Voz de Michoacán); sin comunicado oficial; hecho 🟡, no de aseguramiento verde"),
 ("ARG-164-012", "Michoacán", "Tiripetío, Morelia (uniforme de policía de Acuitzio)", "5 detenidos · 4 largas y 4 cortas (Videa) · 3 rifles .223 y 4 pistolas .38 Súper (Línea Directa 2026-12-03) · «ocho armas de fuego» (FGE, citada; resumen)", "Medios; cifras contradichas entre sí; comunicado de la FGE no leído (portal sin respuesta); los 5 detenidos sí cuentan en el total del panorama"),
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
HORAS = 25 + 32 / 60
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
assert TOT == [6, 14, 4, 0, 1389, 97, 0, 0, 0, 13] and ARMAS == 24, (TOT, ND)
assert EAPN == 20, EAPN
assert AREG == {"Occidente": [4, 404, 35, 0], "Golfo": [16, 985, 59, 3], "Sureste": [2, 0, 3, 5], "Centro": [2, 0, 0, 5]}, AREG
assert cnt == {"rojo": 0, "amarillo": 7, "verde": 6}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (6, 1, 0), (MU, HE, CU)
assert DENS == "0,51" and RPH == "0,00", (DENS, RPH)
assert (NAP, NFR, NRET) == (8, 0, 9), (NAP, NFR, NRET)
assert len(ENT) == 7 and len(ENT_ROJO) == 0, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 0, "Noreste": 0, "Occidente": 0, "Centro": 0, "Golfo": 0, "Sureste": 0}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-164-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-03" <= x["fecha"] <= "2026-12-04", x["id"]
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
    if RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 06:28 del 3, pasa a ARGOS 163")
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
head = head.replace("<title>ARGOS 163 — Reporte Nacional de Seguridad — 2026-12-03</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE OAXACA EL BOLETÍN DEL HOMICIDIO DE JUQUILA CON HORA, Y LA LÍNEA DE INVESTIGACIÓN SOBRE LAS AMENAZAS DENUNCIADAS POR LA DISPUTA DEL PARAJE EL PEDIMENTO</b> (ARG-164-004).
      <br><b>2. SOLICITE A LA FISCALÍA DEL ESTADO DE MÉXICO EL DÍA Y LA HORA DE CADA DETENCIÓN DE LA OPERACIÓN ENJAMBRE Y LA SITUACIÓN JURÍDICA DE CADA DETENIDO</b> (ARG-164-007).
      <br><b>3. SOLICITE A LA FISCALÍA DE CHIAPAS EL COMUNICADO DE LAS CAPTURAS DE «LOS SIRINES» Y SU DESLINDE CON LAS DETENCIONES DE LA FUERZA PAKAL EN CHENALHÓ</b> (ARG-164-010).
      <br><b>4. SOLICITE A LA FISCALÍA DE SINALOA EL PARTE CON HORA Y CALIBRE DE LOS HOMICIDIOS DE CULIACÁN Y MAZATLÁN, Y SU COTEJO BALÍSTICO</b> (ARG-164-001 A -003).
      <br><b>5. SOLICITE A LA FISCALÍA DE QUINTANA ROO EL SALDO OFICIAL DE VALLE VERDE, Y A LA SSP DE MICHOACÁN EL PARTE DE LA AGRESIÓN DE APATZINGÁN: PATRULLAJE U OPERATIVO, HORA Y ARMAMENTO ASEGURADO</b> (ARG-164-005 y -013).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-03", "2026-12-04")}
assert DIA == {"2026-12-03": 13, "2026-12-04": 0}, DIA
DETF = {"007": 12, "008": 5, "009": 5, "012": 5}
NDETF = sum(DETF.values())
assert NDETF == 27 and all({e["id"]: e for e in E}[f"ARG-164-{k}"]["color"] == "verde" for k in DETF)
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "ningún hecho rojo fichable en la ventana"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "homicidio único y agresión a fuerzas de seguridad"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "detenciones y capturas de seguimiento"),
 ptile("muertos", "Muertos por agresión", MU, "cálculo propio"),
 ptile("heridos", "Heridos", HE, "Cancún; 2 según un titular; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "ninguno con ficha en la ventana"),
 ptile("armas", "Armas aseguradas", ARMAS, f"cifra de autoridad; {EAPN} de hechos del 2-dic"),
 ptile("detenidos", "Detenidos", NDETF, "en fichas verdes; 5 de ellos por medios; sin las dos fichas en posible duplicidad; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, f"{NPERS} personas · Oaxaca y CDMX"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>3-dic 06:28 → 4-dic 08:00 CDMX</b> (<b>{DUR}</b>) · jue 3 (desde 06:28; 17 h 32) · vie 4 (hasta 08:00; 8 h) · <b>{len(E)} hechos propios</b> en <b>{len(ENT)} entidades</b> ·
    <b>densidad {DENS} hechos/hora</b> · por fecha asignada (verdes sin día publicado, por publicación): jue 3 <b>{DIA["2026-12-03"]}</b> · vie 4 <b>{DIA["2026-12-04"]}</b>; duración, densidad y reparto, <b>cálculo propio</b> · <b>ninguna recuperación</b>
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
    <b>Detenidos</b>: suma de las fichas verdes (Enjambre, 12 de los 13 del comunicado: la alcaldesa de Valle de Bravo fue detenida el 2-dic; sin ARG-164-010 ni -011, en posible duplicidad, ni los 2 de ARG-164-013, ficha amarilla solo de medios) · <b>armas</b>: total de la página de armamento · <b>heridos</b>: Cancún, cifra menor de dos titulares contradichos
    <br><b>Vistos, fuera de totales</b>: <b>Cochoapa El Grande, Gro.</b>, matrimonio asesinado e hija sustraída, miércoles 2, ~21:30 o ~21:33 ({RES}; Quadratín y Milenio, sin fecha en la ruta): ventana de 163; sin titular ni comunicado que fije la hora, no se recupera · <b>Ciudad del Carmen</b>, hombre asesinado en una gasolinera de la Periférica Norte (PorEsto 2026/12/3); miércoles 2 ({RES}): ventana de 163 · <b>Tlacotepec de Benito Juárez, Pue.</b>, hombre asesinado en su casa por un comando (retodiario 2026/12/03; {FU}; 40 años, {RES}); «madrugada» ({RES}): hora no fijada, probable ventana de 163 · <b>Culiacán</b>, bebé sin vida en el basurón (Línea Directa 2026-12-03); causa no informada · <b>Bahía de Banderas</b>, presidente del ejido de La Cruz de Huanacaxtle asesinado (SDP; sin fecha en la ruta).
    <br><code>FE DE ERRATAS — ARGOS 163</code>: <b>Villanueva (ARG-163-021)</b>: 163 publicó «1 o 2 lesionados» en El Chique y la comunidad en el municipio de Villanueva; el comunicado de la SSP de Zacatecas del 3-dic, 13:43 (leído) da <b>5 personas con lesiones menores en los dos hechos</b>, sin reparto por punto, ninguna muerte y 11 inmuebles afectados en Villanueva (4 con daños de consideración), y ubica <b>la comunidad de El Chique en el municipio de Tabasco</b>; el detenido, de 23 años, quedó a disposición de la FGR. <b>163 neto</b>: heridos de 5 a 9 como máximo, sin reparto entre ARG-163-021 y -REC-001 (cálculo propio).
    <br><b>Seguimiento, fuera del semáforo</b>: <b>Nayarit (ARG-163-001 y -011)</b>: 31 vehículos calcinados, por titular (La Silla Rota 2026/12/3: «Un chofer asesinado y 31 autos quemados…»); 31 calcinados, 7 dañados, 8 robados y 2 abandonados, 48, según la Fiscalía ({RES}); detenidos 3 o 7, por titulares de El Sol de Nayarit, y 4 sin verificar; hora de la intercepción no fijada · <b>Chenalhó (ARG-163-002)</b>: 2 policías heridos «fuera de peligro», corporación contradicha ({RES}) · <b>Cualác (-004)</b> e <b>Irapuato (-003)</b>: sin titular nuevo; día, hora y edades siguen por resumen · <b>Ixtapaluca (-007)</b>: víctima policía de franco solo en El Universal; sigue 🟡 · <b>Texhuacán (ARG-161-014)</b>: cuatro imputados en prisión preventiva desde el 1-dic; proceso 696/2026 y día de la detención (30 o 20-nov) {RES}: sigue contradicho · <b>Zapopan (ARG-160-016)</b>: vinculación a proceso de un segundo implicado (El Financiero 2026/12/03, titular); audiencia del 2-dic {RES} · <b>Tecpan (ARG-162-003)</b>, <b>Vista Hermosa (-008)</b> y <b>Tecoanapa</b> (tabla de medios de 163): sin ruta con día.
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-164-{i:03d}"]) for i in (1, 2, 3, 4, 5, 6, 13))
co2 = "\n".join(ficha(byid[f"ARG-164-{i:03d}"]) for i in (7, 8, 9, 12, 10, 11))
assert sorted(re.findall(r'id="(ARG-164-0\d\d)"', co1 + co2)) == sorted(byid)
assert not R

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
tiles = "\n".join([
 tile(0, "Armas cortas", tv(0), "Acayucan 3 · Zongolica 3"),
 tile(1, "Armas largas", tv(1), "Zongolica 8 · Queréndaro 4 · Acayucan 2"),
 tile(2, "Sin categoría", tv(2), "«armas de fuego» sin tipo: Oaxaca 2 · Edomex 2"),
 tile(3, "Cartuchos", tv(4, fmt), "más «diversos» sin cifra (Acayucan, Oaxaca, Edomex)"),
 tile(4, "Cargadores", tv(5), "Zongolica 44 · Queréndaro 35 · Acayucan 15 · Oaxaca 3"),
 tile(5, "Granadas", tv(6), "ninguna publicada"),
 tile(6, "AEI", tv(7), "ninguno con cifra de autoridad"),
 tile(7, "Explosivos", tv(8), "ninguno con cifra de autoridad"),
 tile(8, "Armamento especial", tv(3), "ninguno publicado"),
 tile(9, "Detenidos", tv(9), "en eventos con aseguramiento de armas"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · {EAPN} de las {ARMAS} armas son de hechos del 2-dic publicados en la ventana (<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>).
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
    <b>Fuente</b>: boletín del Gabinete de Seguridad del 2-dic, <b>leído en gob.mx/sspc</b> (publicado el 3-dic 10:43), comunicado SSPC/Semar del 3-dic 11:17 y boletín 3,037 de la FGE Oaxaca (leídos) · <b>Lectura regional</b> (cálculo propio): {REG}.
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
    <br><b>Acciones de los mismos boletines sin armamento</b> (2-dic, <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>): Iztapalapa, 1 detenido y droga · Juchitán, Gro., orden de aprehensión por homicidio calificado · Jala, Nay., Coapan, 12 detenidos (entre ellos «El Cachorro», señalado operador financiero del CJNG: Infobae 2026/12/03), 16 vehículos y 2 motocicletas · Nuevo Laredo, 50 ponchallantas y 3 radios · Bucerías, Juchitán, Oax., y Mazatlán: ya en ARGOS 163 · <b>Leída en la ventana, sin armas</b>: San Agustín Etla, Oax., «Juan Diablo», narcomenudeo (boletín 3,039, 3-dic 17:30).
    <br><code>NO INTEGRADOS</code>: <b>ARG-163-ARM-010</b> (San Marcos, Mazatlán): sigue en {PD} con ARG-161-018; ARG-164-011 queda en posible duplicidad con ambos: el mismo detenido podría ser el de ARM-010.
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
sent = f'''  <div class="conteo">
    <div class="tile">{svg("sentencia", 22)}<span class="lbl">Sentencias condenatorias</span><span class="num">{NSEN}</span><span class="sub">comunicados leídos · firmeza no informada</span></div>
    <div class="tile">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">homicidio calificado · feminicidio agravado</span></div>
    <div class="tile">{svg("cuando", 22)}<span class="lbl">Pena acumulada</span><span class="num">67 años 6 meses</span><span class="sub">30 + 37 años 6 meses; personas y casos distintos; cálculo propio</span></div>
    <div class="tile">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">789,106</span><span class="sub">pesos: 434,400 + 350,500 + 4,206 de gastos funerarios; cálculo propio</span></div>
    <div class="tile">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">2</span><span class="sub">Oaxaca · CDMX</span></div>
  </div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">ARG-164-SEN-001: boletín del jueves 3-dic a las 11:46 · ARG-164-SEN-002: publicado el 3-dic, sin hora en el portal; el listado leído por ARGOS 163 terminaba en CS2026-425 · nombres: iniciales y «N», como en los comunicados.</p>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Morelos</b><br>Atlatlahucan</td><td>Comunicado 11716 en <code>fiscaliamorelos.gob.mx</code>: feminicidio y robo de vehículo; publicado el 3-dic ({RES})</td><td>55 años, por titular del portal localizado por el buscador; 40 + 15, {RES}: <code>PENA COMPUESTA — REQUIERE REVISIÓN JURÍDICA</code></td><td>FGE Morelos</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · cuerpo no leído: portal con acceso denegado (403)</td><td>Titular oficial, cuerpo no leído</td></tr>
      <tr><td><b>Morelos</b><br>Cuernavaca</td><td>Comunicado 11712 en el mismo portal: homicidio, procedimiento abreviado ({RES})</td><td>16 años 8 meses, por titular del portal localizado por el buscador</td><td>FGE Morelos</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · cuerpo no leído (403); fecha de publicación no fijada</td><td>Titular oficial, cuerpo no leído</td></tr>
      <tr><td><b>Zacatecas</b><br>Tabasco</td><td>«Condenan a dos personas por portar explosivo y cartuchos en Tabasco, Zacatecas» (Imagen Zacatecas; sin fecha en la ruta)</td><td>no publicada en el titular</td><td>FGR, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · solo medio; día 3-dic {RES}</td><td>Bajo</td></tr>
      <tr><td><b>Yucatán</b><br>Mérida</td><td>«Sentenciado a 10 años por violencia familiar», listado del 2-dic</td><td>10 años, por titular</td><td>FGE Yucatán</td><td>Sigue <code>POSIBLE CASO HOMÓNIMO — NO INTEGRAR HASTA VALIDACIÓN</code>; además, publicado antes de la ventana</td><td>Bajo</td></tr>
      <tr><td colspan="6"><b>Ya consignadas, fuera de ventana o sin comunicado leído</b>: Tabasco, masacre del D'Bar, <code>PENA COMPUESTA — REQUIERE REVISIÓN JURÍDICA</code>, sin boletín de la FGET ni del Poder Judicial; rutas del 1-dic o anteriores · General Bravo, NL (no General Terán), FGR, juicio oral, portación de arma de uso exclusivo (MVS 2026/11/30) · FGJE Tamaulipas 498-2026 (2-dic) · Chicoloapan (28-nov) y Metepec (30-nov), FGJEM · PGJE BCS 1051-2026: sin fecha de publicación indexada · Durango, abuso sexual agravado, 2-dic ({RES}; portal sin respuesta).</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, por búsqueda dirigida y por los comunicados conjuntos leídos en <code>gob.mx</code></td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>29 de 32</b>; lectura directa del portal: Oaxaca, CDMX, Guerrero, Yucatán y Coahuila</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>2</b>: Oaxaca y CDMX, <b>leídas en el portal</b></td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code></td><td><b>3</b>: Guerrero (API leída) · Yucatán (listado leído; un titular del 2-dic, caso homónimo) · Coahuila (último boletín de agosto)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>24</b>: BC, BCS, Son, Chih, Dgo · NL, Tamps, SLP, Zac (candidato de medios no integrado) · Jal, Col, Ags, Gto · Edomex, Pue, Qro, Tlax, Hgo, Mor (dos candidatos no integrados) — Dgo y Mor con portal no disponible: búsqueda dirigida · Ver, Tab, Camp · Chis, QRoo</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>3</b>: Sin · Nay, Mich</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Semar, Defensa, GN), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>fgjcdmx.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code>, <code>ssp.michoacan.gob.mx</code> (último comunicado del 1-dic) · <b>sin respuesta o denegado</b>: <code>fiscaliamorelos.gob.mx</code> y <code>fgenay.gob.mx</code> (403), <code>comunicacion.fiscaliamichoacan.gob.mx</code> y <code>fiscalia.durango.gob.mx</code> (sin respuesta): <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: <b>consulta propia</b> en 26 entidades; solo consulta amplia en 6 —CDMX, Hgo, Qro, Tlax, BCS, Dgo— · <b>armamento: 26 de 32 por dominio oficial</b> más los boletines federales · <code>NO REVISADA</code> por dominio (6): BCS, Son, Sin · Mor, Qro · Gro</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 3 fichas (13 en total), 5 renglones de armamento integrados y 2 sentencias, sin fotografía ni documento íntegro verificado, o con un campo sin publicar, en todas</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Sin hecho de alto impacto acreditado en la ventana</b>: el corte se lee en violencia operativa, no en escalamiento estratégico.
      <br><b>2.</b> <b>Amarillos</b>: homicidios únicos con arma de fuego y una agresión a fuerzas de seguridad sin contexto publicado; ninguno con agravante de la lista roja acreditada.
      <br><b>3.</b> <b>Respuesta institucional</b> concentrada en el Estado de México, Oaxaca y Michoacán: capturas contra extorsión, robo con violencia y uso indebido de uniforme policial.
      <br><b>4.</b> <b>La ausencia de rojo no es descenso del riesgo</b>: los rojos de 163 en Nayarit, Chiapas y Zacatecas siguen sin saldo oficial cerrado.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES SIN MÁS CON LOS DE OTRAS EDICIONES: VENTANA DE 25 H 32 MIN FRENTE A 46 H 17 MIN DE ARGOS 163; OCHO HECHOS DEL DÍA DE APERTURA SIN HORA FIJADA (DOS AMARILLOS Y SEIS VERDES); DOS CON EL DÍA SOLO POR RESUMEN (TUXPAN, Y APATZINGÁN, QUE ESTÁ ENTRE LOS OCHO); NUEVE CON CLÁUSULA DE RETIRO; DOS VERDES EN POSIBLE DUPLICIDAD. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. AUTORIDADES MUNICIPALES COMO NODO DE EXTORSIÓN Y SECUESTRO</b> (ARG-164-007): la captura alcanza a mandos de policía municipal, no solo a cargos electos. Línea: <b>solicitar a la FGJEM el cruce de los comisarios detenidos con las carpetas de extorsión y secuestro de sus municipios, y vigilar el relevo de mando en esas corporaciones</b>.
      <br><b>2. EXTORSIÓN AL TRANSPORTE EN EL NORTE DEL VALLE DE MÉXICO</b> (ARG-164-008): cobro sostenido en bases y centros comerciales, con logística en municipios vecinos. Línea: <b>solicitar a la FGR las bases y rutas afectadas para medir si la cuota se desplaza tras la captura</b>.
      <br><b>3. HOMICIDIO EN DOMICILIO Y VÍA PÚBLICA EN SINALOA</b> (ARG-164-001 a -003): ataques contra víctimas en su domicilio o a su llegada, concentrados en una tarde. Línea: <b>vigilar el eje Culiacán–Mazatlán y las colonias Constitución, Olímpica y Shimizu en los días siguientes</b>.
      <br><b>4. CONFLICTO AGRARIO COMO MÓVIL DE HOMICIDIO</b> (ARG-164-004): autoridad comunal asesinada tras amenazas denunciadas por la disputa de un paraje. Línea: <b>vigilar Juquila durante su fiesta patronal y cotejar toda nueva agresión contra autoridades agrarias de la Costa</b>.
      <br><b>5. SUPLANTACIÓN DE POLICÍA MUNICIPAL</b> (ARG-164-012): personas con uniforme de una corporación municipal, sin alta en el sistema nacional según medios, investigadas por homicidio. Línea: <b>solicitar a la FGE Michoacán y al Ayuntamiento de Acuitzio el padrón de su policía frente al Registro Nacional de Seguridad Pública</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>gabinetedeseguridad.gob.mx</b> — cifras preliminares de homicidio no extraídas en esta edición · <b>SESNSP e INEGI</b>: <code>NO REVISADOS</code> en esta edición.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "«acciones relevantes del 02 de diciembre» (publicado el 3-dic 10:43), leído en <code>gob.mx/sspc</code>; el de las acciones del 3-dic no figuraba en el listado releído a las 08:20 del 4-dic · Semar y SSPC: comunicados de Enjambre (3-dic 07:17) y de Ecatepec (3-dic 11:17); balance de Colima (3-dic 05:58) y Operación Salvavidas (4-dic 06:03), no son hechos · Defensa: sin hecho nuevo (3-dic 20:56, del 2-dic, ya en el agregado) · Guardia Nacional: sin comunicado operativo en la ventana")
arm2 = arm2.replace("__FED17__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — VIOLENCIA OPERATIVA: CULIACÁN, MAZATLÁN, JUQUILA, CANCÚN, TUXPAN Y APATZINGÁN", co1)
 + page("CRIMEN ORGANIZADO (II) — ACCIONES INSTITUCIONALES: OPERACIÓN ENJAMBRE, EXTORSIÓN A TRANSPORTISTAS, ROBO CON VIOLENCIA, POLICÍAS SIN REGISTRO EN MICHOACÁN Y CAPTURAS EN CHIAPAS Y SINALOA", co2)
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
# la ventana de 164 toca dos fechas de calendario (3 y 4-dic); la plantilla de 163 trae 3
assert script.count("WINDOW_DAYS = 3;") == 1, "plantilla de 163 con WINDOW_DAYS = 3"
script = script.replace("WINDOW_DAYS = 3;", "WINDOW_DAYS = 2;")
assert script.count("WINDOW_DAYS = 2;") == 1 and "WINDOW_DAYS = 3;" not in script
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
