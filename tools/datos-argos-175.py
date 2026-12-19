# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 175.
Uso: python3 tools/datos-argos-175.py reports/argos-2026-12-18.html reports/argos-2026-12-19.html
Ventana: vie 18-dic 06:19 → sáb 19-dic 08:16 CDMX (25 h 57 min; vie 18 · sáb 19). Archivo: argos-2026-12-19.html.
La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM) desde la primera vuelta."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "175", "2026-12-19", "08:16"
CONSULTA = "2026-12-19, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "25 h 57 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 06:19 DEL 18, ES DE LA VENTANA DE ARGOS 174 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 06:19 DEL 18, ARGOS 174, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 06:19 DEL 18, SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
G17 = "gob.mx/sspc, «Acciones relevantes del 17 de diciembre», 18-dic 09:41 (leído)"
SQ = "gob.mx/sspc, comunicado de Querétaro, 18-dic 07:59 (leído)"
SLR = "gob.mx/sspc, comunicado de la aduana de San Luis Río Colorado, 18-dic 13:53 (leído)"
SMT = "gob.mx/semar, comunicado de Tlalpan, 18-dic 08:57 (leído)"
FG86 = "portal.fgeo.gob.mx, boletín 3,086, 18-dic 09:00 (leído)"
FG87 = "portal.fgeo.gob.mx, boletín 3,087, 18-dic 11:30 (leído)"
APB = "<code>17-DIC, HORA NO PUBLICADA: APERTURA SIN HORA</code>"
F17 = "jue 17-dic (boletín del 17, publicado el 18 a las 09:41) · <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code> · APARTE, SIN SUMAR"
F18P = "publicado vie 18-dic; día no publicado"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

V18 = "VIE 18-DIC, POR RUTA"
E = [
 # ======================= AMARILLOS (ningún rojo con fecha dentro de la ventana)
 ev(1, "amarillo", "MX-PUE", "Centro", "Puebla", "Puebla (col. Reforma Sur, 55 Sur y 3 Poniente)", "2026-12-18",
    "viernes 18, por ruta; ~14:00 (solo por resumen)", V18, "viernes 18-dic, por ruta; hora solo por resumen",
    "PUEBLA · PUEBLA — ASESINAN A UNA MUJER DENTRO DE UN NEGOCIO DE COMIDA FRENTE A UNA SECUNDARIA TÉCNICA",
    "Puebla · <code>COL. REFORMA SUR</code>, 55 Sur y 3 Poniente, frente a la Secundaria Técnica 2 " + PR + " · viernes 18-DIC, por ruta (Diario Puntual 2026/12/18) · ~14:00 " + PR + " · <b>1 mujer muerta</b> dentro de un negocio de comida, por titular de e-consulta («Asesinan a mujer en presunto ataque directo frente a la Técnica 2 en Puebla») · 1 agresor en motocicleta, huyó (otra versión: 2) " + PR + " · un esposo herido solo en un resumen: no se suma · " + NOD,
    "<b>1 mujer muerta</b> en un negocio de comida", ["Diario Puntual (2026/12/18)"], N=1, R=2, mu=1, hk=30,
    nac="N+", campo="hora solo por resumen; ninguna fuente institucional",
    desl="Sin ficha previa (grep: Secundaria Técnica, Reforma Sur → ARG-132-003, Oaxaca, otro hecho)."),
 ev(2, "amarillo", "MX-CMX", "Centro", "Ciudad de México", "Cuauhtémoc (col. Morelos, Tepito, calle Peñón)", "2026-12-18",
    "viernes 18, por ruta; hora no fijada", V18, "viernes 18-dic, por ruta; hora no fijada",
    "CIUDAD DE MÉXICO · CUAUHTÉMOC — MATAN A BALAZOS A UN VELADOR EN UN ESTACIONAMIENTO DE LA COLONIA MORELOS",
    "Cuauhtémoc · <code>COL. MORELOS (TEPITO)</code>, calle Peñón, estacionamiento " + PR + " · viernes 18-DIC, por ruta (Tribuna 2026/12/18; Cúspide México 2026/12/18) · «la mañana de este viernes» " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, velador, ~30 años " + PR + " · agresores armados no identificados · " + NOD,
    "<b>1 muerto</b>, velador de un estacionamiento", ["Tribuna (2026/12/18)", "Cúspide México (2026/12/18)"], N=1, R=2, mu=1, hk=29,
    nac="N+ (forma de cobertura en vivo)", campo="hora no fijada (pudo ser la noche del 17); N+ con forma de cobertura en vivo, solo corrobora",
    desl="Sin ficha previa (grep: Tepito, Peñón → ARG-146-001 y ARG-158-010, otros hechos)."),
 ev(3, "amarillo", "MX-GUA", "Occidente", "Guanajuato", "Pénjamo (gasolinera)", "2026-12-18",
    "viernes 18, por ruta; noche, ~20:30–21:00 (solo por resumen)", V18, "viernes 18-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · PÉNJAMO — MATAN A UN DESPACHADOR DE GASOLINERA",
    "Pénjamo · <code>GASOLINERA</code> · viernes 18-DIC, por ruta (AM 2026/12/18: «Doble ataque armado en Pénjamo: matan a despachador de gasolinera y a un joven»; Infobae 2026/12/19: «Violencia azota Guanajuato: asesinan a … y a un despachador de gasolinera en Pénjamo») · noche " + PR + " · <b>1 hombre muerto</b>, despachador, por titular · " + NOD,
    "<b>1 muerto</b>, despachador de gasolinera", ["AM (2026/12/18)", "Infobae (2026/12/19)"], N=1, R=1, mu=1, hk=28,
    nac="Infobae", desl="Tres homicidios en Pénjamo el mismo día (La Silla Rota 2026/12/19): esta ficha, ARG-175-004 y -020. Grep: Pénjamo → ARG-172-006 y ARG-173-009, otros días."),
 ev(4, "amarillo", "MX-GUA", "Occidente", "Guanajuato", "Pénjamo (col. Las Américas, por resumen)", "2026-12-18",
    "viernes 18, por ruta; hora no fijada (dos versiones por resumen)", V18, "viernes 18-dic, por ruta; hora no fijada",
    "GUANAJUATO · PÉNJAMO — MATAN A UN JOVEN EN LA COLONIA LAS AMÉRICAS",
    "Pénjamo · <code>COL. LAS AMÉRICAS</code> · viernes 18-DIC, por ruta (AM 2026/12/18 e Infobae 2026/12/19, los mismos titulares de ARG-175-003) · hora no fijada (por la noche o por la mañana, según el resumen) · " + RET + " · <b>1 hombre muerto</b>, joven, por titular · " + NOD,
    "<b>1 muerto</b>, joven", ["AM (2026/12/18)", "Infobae (2026/12/19)"], N=1, R=2, mu=1, hk=27,
    nac="Infobae", campo="hora no fijada; lugar solo por resumen",
    desl="Distinto de Corral de Piedra (ARG-175-020): La Silla Rota 2026/12/19 cuenta tres muertos en Pénjamo el mismo día."),
 ev(5, "amarillo", "MX-GUA", "Occidente", "Guanajuato", "Salamanca (col. 1910)", "2026-12-18",
    "viernes 18, por ruta; ~18:40 (solo por resumen)", V18, "viernes 18-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · SALAMANCA — ASESINAN A BALAZOS A UNA MUJER QUE CAMINABA EN LA COLONIA 1910",
    "Salamanca · <code>COL. 1910</code> · viernes 18-DIC, por ruta (Correo 2026/dec/18: «Asesinan a mujer a balazos en la colonia 1910 de Salamanca»; AM 2026/12/18: «Investigan asesinato de mujer en Salamanca; Guardia Nacional resguarda colonia 1910») · ~18:40 " + PR + " · <b>1 mujer muerta</b>, por titular; caminaba " + PR + " · " + NOD,
    "<b>1 mujer muerta</b> en la vía pública", ["Correo (2026/dec/18)", "AM (2026/12/18)"], R=2, mu=1, hk=26,
    campo="hora solo por resumen", desl="Sin ficha previa (grep: colonia 1910)."),
 ev(6, "amarillo", "MX-JAL", "Occidente", "Jalisco", "Zapopan (cerca de Ciudad Bugambilias)", "2026-12-18",
    "viernes 18, por ruta; «a tempranas horas» (titular), hora no fijada", V18, "viernes 18-dic, por ruta; hora no fijada",
    "JALISCO · ZAPOPAN — ASESINAN A BALAZOS A UN GUARDIA DE SEGURIDAD PRIVADA",
    "Zapopan · <code>CIUDAD BUGAMBILIAS</code>, inmediaciones " + PR + " · viernes 18-DIC, por ruta (Tribuna 2026/12/18: «A tempranas horas, asesinan a balazos a guardia de seguridad en Zapopan») · Milenio y Quiero TV 2026/12/18, mismo hecho · «a tempranas horas», posiblemente anterior a la apertura: madrugada del viernes (Telediario) o noche del jueves (Mural) " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, guardia de seguridad privada, por titular · FGE Jalisco investiga " + PR + " · " + NOD,
    "<b>1 muerto</b>, guardia de seguridad privada", ["Tribuna (2026/12/18)", "Quiero TV (2026/12/18)"], N=1, R=2, mu=1, hk=25,
    nac="Milenio", campo="hora no fijada frente a las 06:19", desl="Sin ficha previa (grep: Bugambilias)."),
 ev(7, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (autopista Mazatlán–Culiacán, km 19, El Recreo)", "2026-12-19",
    "noche del viernes 18 (solo por resumen); publicado el sábado 19, por ruta", "PUBL. SÁB 19-DIC", "publicado el 19-dic por ruta; noche del 18 solo por resumen",
    "SINALOA · MAZATLÁN — HALLAN A UN HOMBRE ASESINADO EN EL KILÓMETRO 19 DE LA AUTOPISTA MAZATLÁN–CULIACÁN",
    "Mazatlán · <code>AUTOPISTA MAZATLÁN–CULIACÁN, KM 19</code> · publicado el sábado 19-DIC, por ruta (Los Noticieristas 2026/12/19: «Hallan a hombre asesinado en la autopista Mazatlán-Culiacán, km 19»; Línea Directa 2026-12-19: «Localizan a dos hombres asesinados a balazos en diferentes zonas de Mazatlán») · noche del 18 " + PR + " · " + FR + " · <b>1 hombre asesinado</b>, por titular · " + NOD,
    "<b>1 hombre asesinado</b> en la autopista", ["Los Noticieristas (2026/12/19)", "Línea Directa (2026-12-19)"], R=2, mu=1, hk=24,
    campo="día y hora solo por resumen; publicación del día de cierre sin hora",
    desl="El titular de Línea Directa agrupa este hecho y ARG-175-008: dos fichas. Sin ficha previa (grep: km 19)."),
 ev(8, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (Rincón de Urías)", "2026-12-19",
    "noche del viernes 18 (solo por resumen); publicado el sábado 19, por ruta", "PUBL. SÁB 19-DIC", "publicado el 19-dic por ruta; noche del 18 solo por resumen",
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN HOMBRE EN RINCÓN DE URÍAS",
    "Mazatlán · <code>RINCÓN DE URÍAS</code> " + PR + " · publicado el sábado 19-DIC, por ruta (Línea Directa 2026-12-19, mismo titular de ARG-175-007; Los Noticieristas 2026/12/19: «Hallan a hombre sin vida en Rincón de Urías, al sur de Mazatlán») · ~22:00 del viernes o madrugada del sábado " + PR + " · " + FR + " · <b>1 hombre asesinado a balazos</b>, por titular · " + NOD,
    "<b>1 hombre asesinado</b>", ["Línea Directa (2026-12-19)", "Los Noticieristas (2026/12/19)"], R=2, mu=1, hk=23,
    campo="hora solo por resumen; publicación del día de cierre", desl="Sin ficha previa (grep: Rincón de Urías)."),
 ev(9, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (cuarto de material reciclado; Demetrio Vallejo, por resumen)", "2026-12-18",
    "viernes 18, por ruta; hora no fijada", V18, "viernes 18-dic, por ruta; hora no fijada",
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN HOMBRE EN UN CUARTO DE MATERIAL RECICLADO",
    "Mazatlán · <code>CUARTO DE MATERIAL RECICLADO</code>, col. Demetrio Vallejo " + PR + " · viernes 18-DIC, por ruta (Línea Directa 2026-12-18: «Asesinan a balazos a … en un cuarto de material reciclado en Mazatlán») · " + AP + " · " + RET + " · " + FU + " · <b>1 hombre muerto</b>, por titular; 40 años " + PR + " · " + NOD,
    "<b>1 muerto</b> en un cuarto de material reciclado", ["Línea Directa (2026-12-18)"], R=1, mu=1, hk=22, conf="★★☆☆☆",
    campo="fuente única; hora no fijada", desl="FUENTE ÚNICA. Distinto del vehículo baleado sin víctimas en Demetrio Vallejo que ARGOS 174 dejó en vistos."),
 ev(10, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Montuosa, vivienda)", "2026-12-18",
    "viernes 18, por ruta; hora no fijada", V18, "viernes 18-dic, por ruta; hora no fijada",
    "SINALOA · MAZATLÁN — ASESINAN A UN PESCADOR DE 64 AÑOS DENTRO DE SU DOMICILIO EN LA COLONIA MONTUOSA",
    "Mazatlán · <code>COL. MONTUOSA</code>, vivienda · viernes 18-DIC, por ruta (Línea Directa 2026-12-18: «Asesinan a pescador de 64 años dentro de su domicilio en la colonia Montuosa, Mazatlán»; SinaloaHoy, sin fecha en la ruta, mismo hecho) · ~16:45 " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, pescador de 64 años, por titular · " + NOD,
    "<b>1 muerto</b>, pescador, en su domicilio", ["Línea Directa (2026-12-18)"], R=2, mu=1, hk=21,
    campo="hora solo por resumen", desl="Montuosa en ARG-166-011: otro hecho."),
 ev(11, "amarillo", "MX-NLE", "Noreste", "Nuevo León", "Monterrey (col. Ampliación Municipal)", "2026-12-18",
    "noche del viernes 18, minutos antes de las 21:00 (solo por resumen)", "VIE 18-DIC, POR RESUMEN", "viernes 18-dic; DÍA SOLO POR RESUMEN",
    "NUEVO LEÓN · MONTERREY — MUERE UN HOMBRE ATACADO A BALAZOS EN LA COLONIA AMPLIACIÓN MUNICIPAL",
    "Monterrey · <code>COL. AMPLIACIÓN MUNICIPAL</code> " + PR + " · N+, sin fecha en la ruta: «Muere Hombre al Ser Atacado a Balazos en Colonia Ampliación Municipal en Monterrey»; Enfoque Monterrey 2026/12/19: «Deja ataque armado un hombre sin vida en Monterrey» · ~20:55 del viernes 18 " + PR + " · " + DSR + " · " + RETD + " · <b>1 hombre muerto</b>, por titular · " + NOD,
    "<b>1 muerto</b> atacado a balazos", ["Enfoque Monterrey (2026/12/19)"], N=1, R=1, mu=1, hk=20,
    nac="N+", campo="día y hora solo por resumen", desl="Sin ficha previa (grep: Ampliación Municipal)."),
 ev(12, "amarillo", "MX-VER", "Golfo", "Veracruz", "Coatzacoalcos (col. Fertimex)", "2026-12-18",
    "tarde del viernes 18, por titular; ruta 20261218", V18, "viernes 18-dic por la tarde, por titular",
    "VERACRUZ · COATZACOALCOS — BALEAN A UN HOMBRE DE 40 AÑOS EN LA COLONIA FERTIMEX",
    "Coatzacoalcos · <code>COL. FERTIMEX</code> · tarde del viernes 18-DIC (Diario del Istmo 20261218: «Violencia en Coatzacoalcos: balean a un hombre en calles de la colonia Fertimex») · " + FU + " · <b>1 hombre herido</b>, 40 años, al menos dos disparos " + PR + " · un agresor que esperaba entre la maleza y huyó " + PR + " · " + NOD,
    "<b>1 herido</b>, 40 años", ["Diario del Istmo (20261218)"], R=1, he=1, hk=19, conf="★★☆☆☆",
    campo="fuente única; estado de salud no publicado", desl="FUENTE ÚNICA. No es ARG-165-011 (Fertimex, 5-dic): otro hecho."),
 ev(20, "amarillo", "MX-GUA", "Occidente", "Guanajuato", "Pénjamo (Corral de Piedra, cerca de la secundaria)", "2026-12-18",
    "mañana del viernes 18, al ingreso de alumnos (solo por resumen)", V18, "viernes 18-dic, por ruta; mañana solo por resumen",
    "GUANAJUATO · PÉNJAMO — MATAN A UN HOMBRE EN CORRAL DE PIEDRA, A METROS DE UNA SECUNDARIA",
    "Pénjamo · <code>CORRAL DE PIEDRA</code>, a unos metros de la secundaria · viernes 18-DIC, por ruta (Correo 2026/dec/18: «Ataque armado deja un muerto en Corral de Piedra, Pénjamo, a unos metros de la secundaria»; La Silla Rota 2026/12/19: «Cuatro ataques armados en un sólo día en Pénjamo dejan tres muertos y una lesionada») · por la mañana, al ingreso de alumnos " + PR + " · " + RET + " · <b>1 hombre muerto</b>, por titular · cartulinas contra un grupo rival " + PR + ", una fuente: no acredita ataque coordinado · " + NOD,
    "<b>1 muerto</b> cerca de una secundaria", ["Correo (2026/dec/18)", "La Silla Rota (2026/12/19)"], N=1, R=1, mu=1, hk=27,
    nac="La Silla Rota", campo="hora solo por resumen; móvil por una sola fuente",
    desl="Tercer homicidio de Pénjamo del día (La Silla Rota: tres muertos): distinto de ARG-175-003 y -004."),
 # ======================= VERDES
 ev(13, "verde", "MX-QUE", "Centro", "Querétaro", "Querétaro (zona Centro Sur)", "2026-12-18",
    "comunicado del viernes 18, 07:59; día de la detención no publicado", "PUBL. VIE 18-DIC", "publicado el 18-dic; día de la detención no publicado",
    "QUERÉTARO · QUERÉTARO — DETIENEN A CUATRO PERSONAS VINCULADAS CON LA EXTORSIÓN A UNA EMPRESA TRANSPORTISTA",
    "Querétaro · <code>ZONA CENTRO SUR</code> · comunicado de SSPC, FGR y Policía Estatal, 18-DIC 07:59 (leído) · " + RETP + " · jueves 17 según un medio " + PR + " · denuncia de extorsión a una empresa transportista de El Marqués (cobro mensual de diésel) · <b>4 detenidos</b> por portación ilícita de armas de fuego · 3 armas de fuego, 3 cargadores y 25 cartuchos (ARG-175-ARM-001)",
    "<b>4 detenidos</b> por extorsión a transportistas; 3 armas", [SQ, "Tribuna (2026/12/18)"], I=1, R=2, hk=12,
    inst="SSPC · FGR · Policía Estatal (comunicado leído)", campo="día de la detención no publicado",
    desl="Sin ficha previa (grep: Centro Sur, transportistas). Tribuna y Código QRO 2026/12/18: el mismo comunicado."),
 ev(14, "verde", "MX-CMX", "Centro", "Ciudad de México", "Tlalpan (col. Miguel Hidalgo)", "2026-12-18",
    "comunicado del viernes 18, 08:57; día del cateo no publicado", "PUBL. VIE 18-DIC", "publicado el 18-dic; día del cateo no publicado",
    "CIUDAD DE MÉXICO · TLALPAN — CATEO: DETIENEN A UN PRESUNTO RESPONSABLE DE HOMICIDIO CALIFICADO",
    "Tlalpan · <code>COL. MIGUEL HIDALGO</code> · comunicado de Marina, 18-DIC 08:57 (leído) · " + RETP + " · Marina, SSC y FGJ de la CDMX, orden de cateo · <b>1 detenido</b>, vinculado a un grupo criminal, presunto responsable de homicidio calificado · 1 arma corta, presunta metanfetamina y fentanilo (ARG-175-ARM-003)",
    "<b>1 detenido</b> por homicidio calificado; 1 arma corta", [SMT], I=1, hk=11,
    inst="Marina · SSC · FGJ CDMX (comunicado leído)", campo="comunicado institucional único; día no publicado", desl="Sin ficha previa del caso."),
 ev(15, "verde", "MX-OAX", "Sureste", "Oaxaca", "Ejutla de Crespo (Santa Cruz Nexila)", "2026-12-18",
    "boletín del viernes 18, 09:00; día del cateo no publicado", "PUBL. VIE 18-DIC", "publicado el 18-dic; día del cateo no publicado",
    "OAXACA · EJUTLA DE CRESPO — CATEO CONTRA UNA RED DE DISTRIBUCIÓN DE DROGA: DOS DETENIDOS, PISTOLA 5.7×28 Y ESCOPETA",
    "Ejutla de Crespo · <code>SANTA CRUZ NEXILA</code>, carretera federal 131 · boletín 3,086 de la FGEO, 18-DIC 09:00 (leído) · " + RETP + " · FGEO, Marina, Defensa, GN, Policía Estatal y C5i · <b>2 detenidos</b>, uno señalado como presunto líder de una red de distribución en la Sierra Sur, la Costa y la zona Chatina, con droga traída de Perote, Ver. · pistola 5.7×28 mm, escopeta calibre 20 y «más de 150 cartuchos» (ARG-175-ARM-004)",
    "<b>2 detenidos</b>; pistola 5.7×28 y escopeta", [FG86, "Infobae (2026/12/18)"], I=1, N=1, R=2, hk=10, conf="★★★★☆",
    inst="FGEO (boletín leído)", nac="Infobae", campo="día del cateo no publicado",
    desl="Sin ficha previa (grep: Nexila). Primera Línea y Oaxaca Capital 2026/12/18: reproducen el boletín."),
 ev(16, "verde", "MX-SON", "Noroeste", "Sonora", "San Luis Río Colorado (aduana)", "2026-12-18",
    "comunicado del viernes 18, 13:53; día de la inspección no publicado", "PUBL. VIE 18-DIC", "publicado el 18-dic; día de la inspección no publicado",
    "SONORA · SAN LUIS RÍO COLORADO — ADUANA: UN DETENIDO CON CARTUCHOS Y 12 CARGADORES EN UNA PICK-UP PROCEDENTE DE ARIZONA",
    "San Luis Río Colorado · <code>ADUANA</code>, carril «Nada que declarar» · comunicado de ANAM, GN y SSPC, 18-DIC 13:53 (leído) · " + RETP + " · caja metálica entre enseres domésticos de una pick-up procedente de San Luis, Arizona · <b>1 detenido</b> · «aproximadamente 725 cartuchos» y 12 cargadores (ARG-175-ARM-002)",
    "<b>1 detenido</b>; cartuchos y 12 cargadores desde Arizona", [SLR, "Crónica (2026/12/18)"], I=1, N=1, R=1, hk=9, conf="★★★★☆",
    inst="ANAM · GN · SSPC (comunicado leído)", nac="Crónica", campo="día no publicado; cartuchos en cifra aproximada",
    desl="El Imparcial y El Independiente (2026/12/18-19): republicaciones del mismo comunicado. Sin ficha previa."),
 ev(17, "verde", "MX-OAX", "Sureste", "Oaxaca", "San Juan Bautista Tuxtepec (col. La Piragua)", "2026-12-18",
    "boletín del viernes 18, 11:30; día de la aprehensión no publicado", "PUBL. VIE 18-DIC", "publicado el 18-dic; día de la aprehensión no publicado",
    "OAXACA · TUXTEPEC — APREHENDEN A UN INVESTIGADO POR HOMICIDIO CALIFICADO COMETIDO EN SAN FELIPE USILA",
    "San Juan Bautista Tuxtepec · <code>COL. LA PIRAGUA</code>, calle Matamoros · boletín 3,087 de la FGEO, 18-DIC 11:30 (leído) · " + RETP + " · Agencia Estatal de Investigaciones · <b>1 detenido</b> por orden de aprehensión por homicidio calificado con ventaja: víctima agredida con un palo el 9-dic en un camino de terracería de San Felipe Usila (boletín)",
    "<b>1 aprehendido</b> por homicidio calificado", [FG87], I=1, hk=8,
    inst="FGEO (boletín leído)", campo="comunicado institucional único; día no publicado", desl="Sin ficha previa del caso (homicidio del 9-dic, sin ficha en la serie)."),
 ev(18, "verde", "MX-CHP", "Sureste", "Chiapas", "Tapachula", "2026-12-18",
    "publicado el viernes 18, por ruta; día de la captura no publicado", "PUBL. VIE 18-DIC", "publicado el 18-dic; día de la captura no publicado",
    "CHIAPAS · TAPACHULA — APREHENDEN A TRES POR EL DOBLE HOMICIDIO DEL BAR CLANDESTINO «LOS LAURELES»",
    "Tapachula · <code>BAR CLANDESTINO «LOS LAURELES»</code> · publicado el viernes 18-DIC, por ruta (El Sol del Soconusco 2026/12/18: «Tapachula. Detenidos tres masculinos por homicidio de … en el bar clandestino \"Los Laureles\"») · «Se esclarece doble homicidio en bar clandestino de Tapachula», con declaración del Fiscal General (Diario de Chiapas y Suceso Chiapas, sin fecha en la ruta) · " + RETP + " · <b>3 detenidos</b>, por titular: solo medios, fuera del total · doble homicidio del 8 o 9-dic",
    "<b>3 aprehendidos</b> por un doble homicidio", ["El Sol del Soconusco (2026/12/18)"], R=3, hk=7,
    campo="ningún comunicado leído: fge.chiapas.gob.mx, PORTAL NO DISPONIBLE (403 del proxy); día de la captura no publicado",
    desl="Sin ficha previa (grep: Los Laureles). El doble homicidio es del 8 o 9-dic, sin ficha en la serie."),
 ev(19, "verde", "MX-MEX", "Centro", "Estado de México", "Donato Guerra (Palacio Municipal)", "2026-12-18",
    "viernes 18, por ruta; 10:32 (solo por resumen)", V18, "viernes 18-dic, por ruta; hora solo por resumen",
    "ESTADO DE MÉXICO · DONATO GUERRA — LA FGR DETIENE A LA ALCALDESA POR PRESUNTO PECULADO (OPERACIÓN ENJAMBRE)",
    "Donato Guerra · <code>PALACIO MUNICIPAL</code> " + PR + " · viernes 18-DIC, por ruta (El Financiero 2026/12/18: «Operativo Enjambre en Edomex: detienen a alcaldesa de Donato Guerra por posible peculado») · 10:32 " + PR + " · FGR · <b>1 detenida</b>, presidenta municipal, por titular: solo medios, fuera del total · destino contradicho (penal femenil de Morelos o Altiplano)",
    "<b>1 alcaldesa detenida</b> por presunto peculado", ["El Financiero (2026/12/18)"], N=2, R=1, hk=6,
    nac="El Financiero · El Universal", campo="ningún comunicado de la FGR leído; hora solo por resumen",
    desl="Sin ficha previa del hecho (grep: Donato Guerra; Enjambre → ARG-164-007, ARG-158-018 y ARG-125-014, otros hechos)."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
AF = "Arma de fuego; calibre no publicado"
F = {
 "001": dict(tipo="homicidio", lug="Negocio de comida en 55 Sur y 3 Poniente, col. Reforma Sur, frente a la Secundaria Técnica 2 (resumen)", cuando="Vie 18-dic (ruta) · ~14:00 (resumen)", vic="<b>1 mujer muerta</b> (titular); ~60 o 67 años (resumen)", agr="1 hombre en motocicleta, huyó; otra versión: 2 (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos dentro de un local</b> (titular de Diario Puntual)", armas=AF, rsv="hora por resumen; esposo herido en un solo resumen"),
 "002": dict(tipo="homicidio", lug="Estacionamiento de la calle Peñón, col. Morelos (Tepito) (resumen)", cuando="Vie 18-dic (ruta) · «la mañana de este viernes» (resumen)", vic="<b>1 hombre muerto</b>, velador, ~30 años (titular de N+; edad por resumen)", agr="Hombres armados no identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos en un estacionamiento</b> (titulares)", armas=AF, rsv="hallazgo; cuerpo encobijado; «la mañana de este viernes» (resumen)"),
 "003": dict(tipo="homicidio", lug="Gasolinera, Pénjamo (titular)", cuando="Vie 18-dic (ruta) · noche, ~20:30–21:00 (resumen)", vic="<b>1 hombre muerto</b>, despachador (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado contra un trabajador en su puesto</b> (titular)", armas=AF, rsv="hora por resumen; distinto de -004 y -020"),
 "004": dict(tipo="homicidio", lug="Vivienda de la calle Nuevo México, col. Las Américas, Pénjamo (resumen)", cuando="Vie 18-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b>, joven (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado</b> (titulares)", armas=AF, rsv="distinto de -020; noche o mañana (resumen)"),
 "005": dict(tipo="homicidio", lug="Col. 1910, Salamanca (titular)", cuando="Vie 18-dic (ruta) · ~18:40 (resumen)", vic="<b>1 mujer muerta</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Disparos contra una peatona</b> (titular; «caminaba» por resumen)", armas=AF, aut="Guardia Nacional resguarda la colonia (titular de AM)", rsv="hora por resumen"),
 "006": dict(tipo="homicidio", lug="Inmediaciones de Ciudad Bugambilias, Zapopan (resumen)", cuando="Vie 18-dic (ruta) · «a tempranas horas» (titular)", vic="<b>1 hombre muerto</b>, guardia de seguridad privada (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> (titular)", armas=AF, aut="FGE Jalisco (resumen)", rsv="madrugada del vie (Telediario) o noche del jue (Mural), resumen"),
 "007": dict(tipo="homicidio", lug="Autopista Mazatlán–Culiacán, km 19, a la altura de El Recreo (titular; resumen)", cuando="Noche del vie 18 (resumen) · publicado el sáb 19 (ruta)", vic="<b>1 hombre asesinado</b> (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Cuerpo abandonado en la autopista</b> (titulares)", armas="Arma de fuego (titular de Línea Directa); calibre no publicado", rsv="publicado el día de cierre sin hora"),
 "008": dict(tipo="homicidio", lug="Rincón de Urías, Mazatlán (titular de Los Noticieristas)", cuando="~22:00 del vie 18 o madrugada del sáb 19 (resumen) · publicado el sáb 19 (ruta)", vic="<b>1 hombre hallado sin vida</b> (titular de Los Noticieristas); asesinado a balazos según titular de Línea Directa", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> (titular de Línea Directa)", armas=AF, rsv="hora por resumen, dos versiones"),
 "009": dict(tipo="homicidio", lug="Cuarto de material reciclado; col. Demetrio Vallejo, Mazatlán (resumen)", cuando="Vie 18-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b> (titular); 40 años (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos en un local de trabajo</b> (titular)", armas=AF, rsv="fuente única; hora no fijada"),
 "010": dict(tipo="homicidio", lug="Vivienda de la col. Montuosa, Mazatlán (titular)", cuando="Vie 18-dic (ruta) · ~16:45 (resumen, SinaloaHoy)", vic="<b>1 hombre muerto</b>, pescador de 64 años (titular)", agr="Hombres armados ingresaron al domicilio (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos dentro de su domicilio</b> (titular)", armas="Arma de fuego (resumen); calibre no publicado", rsv="hora por resumen"),
 "011": dict(tipo="homicidio", lug="Col. Ampliación Municipal, calles Jesús Arreola y Antonio Ayala, Monterrey (resumen)", cuando="Noche del vie 18, ~20:55 (resumen)", vic="<b>1 hombre muerto</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> (titular)", armas=AF, rsv="día por resumen; ¿segundo hecho en la colonia? (vistos)"),
 "012": dict(tipo="agresion", lug="Calles de la col. Fertimex, Coatzacoalcos (fragmento de Diario del Istmo)", cuando="Tarde del vie 18-dic (fragmento de Diario del Istmo)", vic="<b>1 hombre herido</b>, 40 años; al menos dos impactos (resumen)", agr="Un agresor que esperaba entre la maleza y huyó (resumen) · <b>0 detenidos</b>", modus="<b>Emboscada a pie</b> (resumen)", armas=AF, rsv="fuente única; estado de salud no publicado"),
 "013": dict(tipo="detencion", lug="Zona Centro Sur de la ciudad de Querétaro; empresa víctima en El Marqués (comunicado)", cuando="Publicado vie 18-dic 07:59 · día no publicado (jueves 17 según un medio, por resumen)", vic="Empresa transportista extorsionada con cobro mensual de diésel (comunicado)", agr="<b>4 detenidos</b> por portación ilícita de armas de fuego (comunicado)", modus="<b>Extorsión a transportistas</b> con cobro periódico (comunicado)", armas="<b>3 armas de fuego</b> sin categoría, 3 cargadores y 25 cartuchos (comunicado)", aut="SSPC · FGR · Policía Estatal (comunicado)", rsv="día no publicado"),
 "014": dict(tipo="detencion", lug="Inmueble de la col. Miguel Hidalgo, Tlalpan (comunicado)", cuando="Publicado vie 18-dic 08:57 · día no publicado", agr="<b>1 detenido</b>, presunto responsable de homicidio calificado, vinculado a un grupo criminal (comunicado)", modus="<b>Cateo con orden judicial</b>; presunta metanfetamina y fentanilo (comunicado)", armas="<b>1 arma corta</b> (comunicado)", aut="Marina · SSC · FGJ CDMX (comunicado)", rsv="día no publicado"),
 "015": dict(tipo="detencion", lug="Inmueble sobre la carretera federal 131 Puerto Escondido–Oaxaca, Santa Cruz Nexila, Ejutla de Crespo (boletín)", cuando="Publicado vie 18-dic 09:00 · día no publicado", agr="<b>2 detenidos</b>; uno, presunto líder de una red de narcomenudeo en la Sierra Sur, la Costa y la zona Chatina (boletín)", modus="<b>Distribución de metanfetamina y cannabis traídos de Perote, Ver.</b> (boletín)", armas="<b>Pistola Smith &amp; Wesson 5.7×28 mm</b> y <b>escopeta Stevens calibre 20</b>; «más de 150 cartuchos» (boletín)", aut="FGEO · Marina · Defensa · GN · Policía Estatal · C5i (boletín)", rsv="día no publicado; cartuchos sin cifra exacta"),
 "016": dict(tipo="municion", lug="Aduana de San Luis Río Colorado, carril «Nada que declarar» (comunicado)", cuando="Publicado vie 18-dic 13:53 · día no publicado", agr="<b>1 detenido</b>, conductor de una pick-up procedente de San Luis, Arizona (comunicado)", modus="<b>Tráfico de munición oculta</b> en una caja metálica entre enseres domésticos (comunicado)", armas="«Aproximadamente 725 cartuchos» de diversos calibres y <b>12 cargadores</b> (comunicado)", aut="ANAM · GN · SSPC (comunicado)", rsv="slug institucional «más de 700», cuerpo «aproximadamente 725»"),
 "017": dict(tipo="detencion", lug="Calle Matamoros, col. La Piragua, Tuxtepec (boletín)", cuando="Publicado vie 18-dic 11:30 · día no publicado", vic="Hombre agredido con un palo el 9-dic en un camino de terracería a Emiliano Zapata, San Felipe Usila (boletín)", agr="<b>1 detenido</b> por orden de aprehensión (boletín)", modus="<b>Homicidio calificado con ventaja</b> (boletín)", armas="Palo (boletín)", aut="FGEO · Agencia Estatal de Investigaciones (boletín)", rsv="día no publicado"),
 "018": dict(tipo="detencion", lug="Tapachula (titulares)", cuando="Publicado vie 18-dic (ruta) · día de la captura no publicado", vic="Doble homicidio en el bar clandestino «Los Laureles», 8 o 9-dic (titulares; día por resumen)", agr="<b>3 detenidos</b> (titular de El Sol del Soconusco; solo medios, fuera del total)", aut="Fiscalía General de Chiapas (titulares)", rsv="boletines indexados; portal no disponible (403)"),
 "019": dict(tipo="detencion", lug="Palacio Municipal de Donato Guerra (resumen)", cuando="Vie 18-dic (ruta) · 10:32 (resumen)", agr="<b>1 detenida</b>, presidenta municipal (titular; solo medios, fuera del total)", modus="<b>Presunto peculado</b>; Operación Enjambre (titular)", aut="FGR (titular)", rsv="comunicado de la FGR solo por resumen; Enjambre contradicha"),
 "020": dict(tipo="homicidio", lug="Corral de Piedra, Pénjamo, a unos metros de la secundaria (titular de Correo)", cuando="Vie 18-dic (ruta) · por la mañana, al ingreso de alumnos (resumen)", vic="<b>1 hombre muerto</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado en la vía pública junto a un plantel</b> (titular); cartulinas contra un grupo rival (resumen, una fuente)", armas=AF, rsv="tercero del día, cotejo por resumen; no rojo"),
 "REC-001": dict(tipo="homicidio", lug="Vivienda de la col. Presas de Guanajuato, capital del estado (titular)", cuando="Noche del mié 16 o madrugada del jue 17 (resumen; dos versiones) · ventana de ARGOS 173", vic="<b>2 muertos</b> y <b>2 heridos</b>, dentro de una casa (titulares)", agr="Varios hombres armados, casquillos de distintas armas (resumen) · <b>0 detenidos</b>", modus="<b>Irrupción armada en una vivienda</b> (resumen)", armas="Armas de fuego de distintos calibres (resumen); calibres no publicados", aut="FGE Guanajuato (titular de AM: «investiga la Fiscalía»)", rsv="día y hora por resumen; en 173: +1 rojo, +2 muertos, +2 heridos (cálculo propio)"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana.
SEN = []
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (0, 0)
PENA_M = 0
# Reportadas por medios o sin comunicado leído: NO se integran.
SENMED = []  # Morelos 11756, Colima 5018 y Aguascalientes: anteriores a la apertura, arrastres; pasan a _pendientes.md

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = [
 dict(id="ARG-175-REC-001", estado="MX-GUA", region="Occidente", fecha="2026-12-17", hora="noche del miércoles 16 o madrugada del jueves 17 (solo por resumen; dos versiones)", orig="ARGOS 173", col_orig="rojo", mu=0, he=0, cu=0,
  ent="Guanajuato", mun="Guanajuato (col. Presas de Guanajuato, vivienda)", dia="16 O 17-DIC, POR RESUMEN",
  fecha_txt="noche del miércoles 16 o madrugada del jueves 17, solo por resumen: ventana de ARGOS 173",
  title="GUANAJUATO · GUANAJUATO — ATAQUE ARMADO DENTRO DE UNA VIVIENDA EN LA COLONIA PRESAS DE GUANAJUATO: DOS MUERTOS Y DOS HERIDOS",
  hecho="<code>VENTANA DE ORIGEN: ARGOS 173</code> (noche del miércoles 16 o madrugada del jueves 17 " + PR + "; las dos versiones caen antes de las 11:25 del 17, cierre de ARGOS 173, que no publicó este hecho) · " + DSR + " · Guanajuato · <code>COL. PRESAS DE GUANAJUATO</code>, vivienda · AM 2026/12/17: «Ataque armado deja dos muertos y dos heridos en colonia Presas de Guanajuato; investiga la Fiscalía»; Portal Guanajuato 2026/12/18: «Mueren dos y otros dos más heridos, en agresión con arma de fuego en la capital» · <b>2 muertos y 2 heridos</b>, por titular (🔴 homicidio múltiple) · " + NOD + " · no entra en los totales de este corte",
  panel="<b>2 muertos y 2 heridos</b> en una vivienda", inst=SB, nac="—",
  conf="★★★☆☆", campo="día y hora solo por resumen, con dos versiones; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["AM (2026/12/17)", "Portal Guanajuato (2026/12/18)"], estatus="Parcialmente corroborado",
  desl="No figura en ARGOS 173 ni en 174 (grep: Presas de Guanajuato, sin coincidencia). Notus, sin fecha en la ruta: mismo hecho."),
]
for r in R:
    r["F"] = F["REC-001"]
    r["color"] = "rec"; r["impacto"] = "grande"

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
def A(i, est, reg, ent, mun, c, corp, nota, fecha, ftxt, nd=None, ficha=None, fuentes=None, color="verde", conf="Medio", integra=True):
    d = dict(id=f"ARG-{NUM}-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf=conf, nota=nota, integra=integra, ficha=ficha or f"ARG-{NUM}-ARM-{i:03d}", fuentes=fuentes)
    if nd: d["nd"] = nd
    return d
def aparte(a): return "EVENTO ANTERIOR" in a["fecha_txt"] or "SIN SUMAR" in a["fecha_txt"]
ARM = [
 # ventana: comunicados publicados el 18 (día de la acción no publicado; cláusula RETP)
 A(1, "MX-QUE", "Centro", "Querétaro", "Querétaro (zona Centro Sur)", [0, 0, 3, 0, 25, 3, 0, 0, 0, 4], "SSPC, FGR y Policía Estatal",
   "comunicado leído; detenidos por portación ilícita de armas, vinculados a extorsión a transportistas (El Marqués); 3 «armas de fuego» sin categoría", "2026-12-18", "vie 18-dic 07:59 (publicación) · " + F18P, ficha="ARG-175-013", fuentes=[SQ]),
 A(2, "MX-SON", "Noroeste", "Sonora", "San Luis Río Colorado (aduana)", [0, 0, 0, 0, 0, 12, 0, 0, 0, 1], "ANAM, GN y SSPC",
   "comunicado leído; caja metálica en una pick-up procedente de Arizona; «aproximadamente 725 cartuchos»: cifra aproximada, no se integra", "2026-12-18", "vie 18-dic 13:53 (publicación) · " + F18P, nd=[4], ficha="ARG-175-016", fuentes=[SLR]),
 A(3, "MX-CMX", "Centro", "Ciudad de México", "Tlalpan (col. Miguel Hidalgo)", [1, 0, 0, 0, 0, 0, 0, 0, 0, 1], "Marina, SSC y FGJ CDMX",
   "comunicado leído; cateo; detenido presunto responsable de homicidio calificado; metanfetamina y fentanilo", "2026-12-18", "vie 18-dic 08:57 (publicación) · " + F18P, nd=[4, 5], ficha="ARG-175-014", fuentes=[SMT]),
 A(4, "MX-OAX", "Sureste", "Oaxaca", "Ejutla de Crespo (Santa Cruz Nexila)", [1, 1, 0, 0, 0, 0, 0, 0, 0, 2], "FGEO, Semar, Defensa, GN y Policía Estatal",
   "boletín leído; pistola 5.7×28 y escopeta calibre 20; «más de 150 cartuchos»: no se integra; red de distribución de droga", "2026-12-18", "vie 18-dic 09:00 (publicación) · " + F18P, nd=[4, 5], ficha="ARG-175-015", fuentes=[FG86], conf="Medio"),
 # boletín federal del 17 (APB): hechos anteriores a la apertura, aparte y sin sumar a la ventana
 A(5, "MX-BCN", "Noroeste", "Baja California", "Tecate (col. California)", [1, 5, 0, 0, 80, 16, 0, 0, 0, 0], "GN, Ejército y Fiscalía Estatal",
   "boletín federal leído; cateo; chaleco táctico; sin detenidos", "2026-12-17", F17, fuentes=[G17]),
 A(6, "MX-SIN", "Noroeste", "Sinaloa", "Concordia (poblado Zavala)", [0, 0, 0, 0, 1130, 12, 0, 0, 0, 0], "Ejército",
   "boletín federal leído; 4 chalecos y 4 placas balísticas; sin detenidos", "2026-12-17", F17, fuentes=[G17]),
 A(7, "MX-VER", "Golfo", "Veracruz", "Ignacio de la Llave y Medellín de Bravo (2 cateos)", [3, 10, 0, 0, 11, 3, 0, 0, 0, 1], "Marina, FGR y Policía Estatal",
   "boletín federal leído; 43 tanques, 4 pipas, 4 camiones, 23 remolques, 9 grúas, 16 vehículos y 10 motocicletas", "2026-12-17", F17, fuentes=[G17]),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-175-018", "Chiapas", "Tapachula", "3 detenidos", "El Sol del Soconusco 2026/12/18 (titular) · Fiscalía General citada por medios; ningún comunicado leído"),
 ("ARG-175-019", "Estado de México", "Donato Guerra", "1 detenida (alcaldesa)", "El Financiero 2026/12/18 (titular) · FGR; ningún comunicado leído"),
 ("SSP Veracruz", "Veracruz", "municipio no identificado", "7 aprehendidos por portación; 5 armas cortas y 1 larga", "veracruz.gob.mx 2026/12/18, solo por resumen · cifras contradichas en el mismo resumen (1 federal, 8 estatales, 7 por portación), sin arbitrar · operaciones del 16 al 17-dic, anteriores a la apertura"),
]


TOT = [sum(a["c"][i] for a in ARM if a["integra"]) for i in range(10)]
ARMAS = TOT[0] + TOT[1] + TOT[2]  # el armamento especial no se cuenta como arma
ND = [True] * 10 if not any(a["integra"] for a in ARM) else [all(i in a.get("nd", []) for a in ARM if a["integra"]) for i in range(10)]
def tv(i, f=str): return "n/d" if ND[i] else f(TOT[i])
cnt = {k: sum(1 for e in E if e["color"] == k) for k in ("rojo", "amarillo", "verde")}
cnt_rec = {k: sum(1 for r in R if r["col_orig"] == k) for k in ("rojo", "amarillo", "verde")}
ENT = sorted(set(e["estado"] for e in E))
MU = sum(e["mu"] for e in E); HE = sum(e["he"] for e in E); CU = sum(e["cu"] for e in E)
NFR = sum(1 for e in E if "FRONTERA DE VENTANA" in e["hecho"])
NAP = sum(1 for e in E if "DÍA DE APERTURA" in e["hecho"])
NRET = sum(1 for e in E if "SE RETIRA DE ESTE TOTAL" in e["hecho"])
HORAS = 25 + 57 / 60
DENS = f"{len(E) / HORAS:.2f}".replace(".", ",")
RPH = f"{cnt['rojo'] / HORAS:.2f}".replace(".", ",")
ENT_ROJO = sorted(set(e["estado"] for e in E if e["color"] == "rojo"))
RREG = {g: sum(1 for e in E if e["color"] == "rojo" and e["region"] == g) for g in ("Noroeste", "Noreste", "Occidente", "Centro", "Golfo", "Sureste")}
AREG = {}
for a in [a for a in ARM if a["integra"]]:
    g = AREG.setdefault(a["region"], [0, 0, 0, 0])  # regiones del radar (validador)
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
EAPN = sum(sum(a["c"][:3]) for a in ARM if a["integra"] and aparte(a))
# ventana (V) y eventos anteriores publicados durante el corte (P) nunca se suman entre sí
TOTP = [sum(a["c"][i] for a in ARM if a["integra"] and aparte(a)) for i in range(10)]
TOTV = [TOT[i] - TOTP[i] for i in range(10)]
ARMASV = sum(TOTV[:3])
assert TOTV == [2, 1, 3, 0, 25, 15, 0, 0, 0, 8] and TOTP == [4, 15, 0, 0, 1221, 31, 0, 0, 0, 1] and ARMASV == 6, (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if aparte(a) else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert TOT == [6, 16, 3, 0, 1246, 46, 0, 0, 0, 9] and ARMAS == 25 and not any(ND), (TOT, ND)
assert EAPN == 19, EAPN
EAPC = [sum(a["c"][i] for a in ARM if a["integra"] and aparte(a)) for i in (4, 5, 9)]
assert EAPC == [1221, 31, 1], EAPC
assert AREG == {"Centro": [4, 25, 3, 5], "Noroeste": [6, 1210, 40, 1], "Sureste": [2, 0, 0, 2], "Golfo": [13, 11, 3, 1]}, AREG
assert cnt == {"rojo": 0, "amarillo": 13, "verde": 7}, cnt
assert cnt_rec == {"rojo": 1, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (12, 1, 0), (MU, HE, CU)
assert DENS == "0,77" and RPH == "0,00", (DENS, RPH)
assert (NAP, NFR, NRET) == (4, 2, 13), (NAP, NFR, NRET)
assert len(ENT) == 12 and len(ENT_ROJO) == 0, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 0, "Noreste": 0, "Occidente": 0, "Centro": 0, "Golfo": 0, "Sureste": 0}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-18" <= x["fecha"] <= "2026-12-19", x["id"]
    assert x["conf"] != "★★★☆☆" or len(x["fechadas"]) + (x["I"] + x["N"] + x["R"]) >= 2, x["id"]
    assert x["conf"] != "★★★★☆" or (x["I"] >= 1 and x["N"] >= 1), x["id"]  # ★★★★☆ = institucional + medio nacional
    assert x["conf"] != "★★☆☆☆" or "FUENTE ÚNICA" in x["desl"] or x["N"] + x["R"] <= 1, x["id"]
    assert x["conf"] != "★★★☆☆" or x["I"] == 0 or x["N"] == 0, x["id"]  # institucional sin medio nacional = ★★★☆☆
    assert "__" not in x["hecho"] + x["title"] + x["panel"], x["id"]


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
 "aseguramiento": '<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
 "sentencia": '<path d="M5 21h14M12 3v14M6 8l6-5 6 5M4 13l2-5 2 5a2 2 0 0 1-4 0zM16 13l2-5 2 5a2 2 0 0 1-4 0z"/>',
}
_P["municion"] = _P["aseguramiento"]
def svg(k, w=14):
    return f'<svg class="ico" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-2px;flex:none;">{_P[k]}</svg>'
TIPO_TXT = {"homicidio": "Homicidio", "autoridad": "Agresión a autoridad", "hallazgo": "Hallazgo de cuerpos", "agresion": "Agresión armada", "detencion": "Detención", "rescate": "Localización de víctimas", "explosivo": "Ataque con explosivos", "laboratorio": "Laboratorio clandestino", "aseguramiento": "Aseguramiento de droga", "municion": "Aseguramiento de munición"}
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 06:19 del 18; si se confirma, pasa a ARGOS 174")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 06:19 del 18, pasa a ARGOS 174")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 06:19 del 18, pasa a ARGOS 174")
    if "VENTANA DE ORIGEN" in e["hecho"]: marcas.append("ventana de origen: " + e["orig"] + "; fuera de los totales")
    if "DÍA SOLO POR RESUMEN" in e["hecho"]: marcas.append("día solo por resumen")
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
    <span>Fecha: {FECHA} · Hora de corte: {HORA} · Última consulta: {CONSULTA[-5:]} (CDMX)</span>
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
            "hecho": f'{a["mun"]}, {a["ent"]}: {c[0]} cortas, {c[1]} largas, {c[2]} sin categoría, {c[3]} especial, {c[4]} cartuchos, {c[5]} cargadores, {c[6]} granadas, {c[7]} AEI, {c[8]} explosivos, {c[9]} detenidos. {a["corp"]}. {a["nota"]}.{"" if a["ficha"] == a["id"] else " Ficha: " + a["ficha"] + "."} Confianza {a["conf"]}',
            "fuentes": a["fuentes"], "confianza": a["conf"], **(dict(fecha=a["fecha"], hora="publicación; día del hecho no publicado") if "día no publicado" in a["fecha_txt"] else dict(fecha=a["fecha"], hora=a["hora"]))}




# ================================================================= PÁGINAS
tpl = open(sys.argv[1], encoding="utf-8").read()
head = tpl[:tpl.index("<body>") + len("<body>")] + "\n"
head = head.replace("<title>ARGOS 174 — Reporte Nacional de Seguridad — 2026-12-18</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE SINALOA LOS PARTES DE LOS HOMICIDIOS DE MAZATLÁN Y LA HORA DE CADA HALLAZGO</b> (ARG-175-007 a -010).
      <br><b>2. SOLICITE A LA FISCALÍA DE GUANAJUATO LOS PARTES DE PÉNJAMO, SALAMANCA Y PRESAS DE GUANAJUATO, CON SU COTEJO BALÍSTICO</b> (ARG-175-003 a -005, -020; ARG-175-REC-001).
      <br><b>3. SOLICITE A LA ANAM Y A LA FGR EL CONTEO EXACTO Y EL RASTREO DE ORIGEN DE LA MUNICIÓN DE LA ADUANA DE SAN LUIS RÍO COLORADO</b> (ARG-175-016).
      <br><b>4. SOLICITE A LA FISCALÍA DE OAXACA Y A LA FGR EL RASTREO DE LA PISTOLA 5.7×28 ASEGURADA EN EJUTLA</b> (ARG-175-015).
      <br><b>5. SOLICITE A LA FISCALÍA DE PUEBLA Y A LA FGJ DE LA CIUDAD DE MÉXICO LA HORA Y EL MÓVIL DE LOS HOMICIDIOS DE REFORMA SUR Y TEPITO</b> (ARG-175-001, -002).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-18", "2026-12-19")}
assert DIA == {"2026-12-18": 18, "2026-12-19": 2}, DIA
DETF = {"017": 1}  # detenidos con boletín leído en fichas sin renglón de armamento; Tapachula 3 y Donato Guerra 1: solo por medios, aparte
NDETF = sum(DETF.values())
assert NDETF == 1
DETVENT = TOTV[9] + NDETF
assert DETVENT == 9, DETVENT
# sensibilidad: hechos con cláusula de retiro (cálculo propio)
SR_AP = ("002", "004", "006", "009", "010", "020")  # publicados el 18 sin hora fijada frente a las 06:19 (020: mañana solo por resumen)
SR_D = ("011",)  # día solo por resumen
SR_FR = ("007", "008")  # publicados el 19 sin hora fijada frente a las 08:16
SR_P = ("013", "014", "015", "016", "017", "018")  # día de la acción no publicado, sin víctimas
def sm(ids, k): return sum(byid0[f"ARG-{NUM}-{i}"][k] for i in ids)
byid0 = {e["id"]: e for e in E}
assert (sm(SR_AP, "mu"), sm(SR_AP, "he"), sm(SR_D, "mu"), sm(SR_D, "cu"), sm(SR_P, "mu") + sm(SR_P, "he")) == (6, 0, 1, 0, 0) and sm(SR_FR, "mu") == 2
RAP = sum(1 for i in SR_AP if byid0[f"ARG-{NUM}-{i}"]["color"] == "rojo")
RD = sum(1 for i in SR_D if byid0[f"ARG-{NUM}-{i}"]["color"] == "rojo")
assert (RAP, RD) == (0, 0)
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora · cálculo propio"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "ninguno con fecha en la ventana · 1 recuperado de la ventana de 173, fuera de totales"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (4) · Guanajuato (4) · Ciudad de México · Jalisco · Nuevo León · Puebla · Veracruz"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "Oaxaca (2) · Chiapas · Ciudad de México · Estado de México · Querétaro · Sonora"),
 ptile("muertos", "Muertos por agresión", MU, "12 hechos con 1 muerto cada uno: Mazatlán 4, Pénjamo 3, Salamanca, Zapopan, Monterrey, Puebla y Tepito; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Coatzacoalcos 1; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "ninguno con fecha en la ventana"),
 ptile("armas", "Armas aseguradas", ARMASV, f"Querétaro 3 · Ejutla 2 · Tlalpan 1 · aparte, sin sumar, hechos del 17 del boletín federal: {sum(TOTP[:3])} · cálculo propio"),
 ptile("detenidos", "Detenidos", DETVENT, f"{TOTV[9]} en aseguramientos con comunicado leído (Querétaro 4, Ejutla 2, Tlalpan 1, San Luis Río Colorado 1) y {NDETF} con boletín leído (Tuxtepec) · aparte, solo por medios: Tapachula 3, Donato Guerra 1 · cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, "ninguna con comunicado leído en la ventana"),
 ptile("recup", "Recuperaciones", len(R), "Presas de Guanajuato, ventana de 173 · 🔴 · fuera de totales"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>18-dic 06:19 → 19-dic 08:16 CDMX</b> (<b>{DUR}</b>) · vie 18 (desde 06:19; 17 h 41) · sáb 19 (hasta 08:16; 8 h 16) · por fecha asignada: vie 18 <b>{DIA["2026-12-18"]}</b> · sáb 19 <b>{DIA["2026-12-19"]}</b>; reparto, <b>cálculo propio</b> · {len(R)} recuperación de la ventana de 173, fuera de totales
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
    <b>Sensibilidad de los totales</b> (cálculo propio): si se retiran los publicados el vie 18 sin hora fijada frente a las 06:19 (ARG-175-002, -004, -006, -009, -010, -020): muertos {MU} → {MU - sm(SR_AP, "mu")} · si además Monterrey (ARG-175-011, día solo por resumen): muertos → {MU - sm(SR_AP, "mu") - sm(SR_D, "mu")} · si los publicados el sáb 19 resultan posteriores a las 08:16 (ARG-175-007, -008, frontera de ventana): muertos → {MU - sm(SR_AP, "mu") - sm(SR_D, "mu") - sm(SR_FR, "mu")} · los verdes con día no publicado (ARG-175-013 a -018) no tienen víctimas en la ventana; si ARG-175-013 a -016 resultan anteriores: armas {ARMASV} → 0, detenidos {DETVENT} → {DETVENT - TOTV[9]}; si solo Querétaro es del jueves 17 (un medio, por resumen): armas → {ARMASV - 3}, detenidos → {DETVENT - 4}; ARG-175-017: detenidos −1 · sin rojos en la ventana. ninguna cláusula mueve el semáforo.
    <br><b>Vistos, fuera de totales</b>: <b>Pénjamo</b>, una mujer lesionada en uno de los cuatro ataques del día (La Silla Rota 2026/12/19, por titular; lugar por resumen; hora no fijada; sin relación determinada con los homicidios) · <b>Monterrey</b>, Ampliación Municipal: hombre de 24 años muerto a balazos dentro de su casa, madrugada del sábado 19 (Milenio y Zócalo, sin fecha en la ruta; día solo por resumen); <code>POSIBLE DUPLICIDAD</code> con ARG-175-011, no se ficha · <b>Tihuatlán</b>, col. Dirección de Caminos, mujer de ~45 años atacada, 2 detenidos extraoficiales (La Opinión, sin fecha en la ruta; día solo por resumen) · <b>Poza Rica</b>, sector Empalme, mujer muerta y 2 detenidos (El Piñero, sin fecha en la ruta; día solo por resumen) · <b>Hermosillo</b>, col. La Matanza, hombre muerto en un puesto de tacos (N+, sin fecha en la ruta; día no fijado) · <b>Guasave</b>, cuerpo parcialmente enterrado (solo en un agregado de Línea Directa 2026-12-18, por resumen) · <b>Tlajomulco</b>, Los Silos, restos humanos en descomposición en una vivienda (Informador 20261217), jue 17 sin hora; causa no informada; versión vecinal de que serían del morador · <b>Zamora</b>, col. El Valle, comerciante muerto tras el robo de su motocicleta, un detenido herido (Contramuro, sin fecha en la ruta) · <b>Mazatlán</b>, FGR: 3 funcionarios detenidos por la desaparición de turistas (Meganoticias, 18-dic, solo por resumen; día no fijado) · <b>Puebla</b>: acción penal contra 4 en el Triángulo Rojo (La Jornada 2026/12/18; vinculación) · <b>boletín federal del 17</b>: Culiacán (Las Habas y La Puerta) y Xalapa, droga y químicos sin armas; 1 detenido en Xalapa, anterior a la apertura · <b>Guardia Nacional, 17-dic 18:28</b>: fija el 12-dic, en patrullaje, para ARG-172-ARM-007 (Tuxtuac); no se ficha de nuevo.
    <br><b>Seguimientos</b>: <b>Cuautlancingo</b> (ARG-173-015): herido el 15-dic; muerte reportada el 18-dic (AM y El Financiero 2026/12/18, sin comunicado leído); sin efecto sobre los totales de 173 ni de 175 · <b>Oteapan</b> (ARG-173-001): la SSP sostiene 2 heridos; la versión de 3, sin arbitrar; sin detenidos · <b>La Salada</b> (ARG-173-006): 11 o 12 cuerpos por titulares (Informador 20261218; Infobae 2026/12/17), sin cifra de autoridad · <b>Villa Unión</b> (ARG-173-005): «ocho» por un colectivo, sin autoridad · <b>Villanueva</b> (ARG-174-001): «poco antes de las 11:00» en dos resúmenes; si se fija por titular o comunicado, pasa a la ventana de 173 · <b>Tala</b> (ARG-174-015): hallazgo del miércoles 16 atribuido a la fiscal especial por un medio, solo por resumen · <b>Nuevo Imperio</b> (ARG-174-017): tercera versión de lugar (Ecatepec, Tecámac y Coacalco; Reporte Índigo 20261218) · <b>Juárez</b> (ARG-174-004): detención solo por medios · <b>Zamora</b>, anexo: 3 muertos según la SSP (RED Michoacán 2026/12/18); causa no informada · <b>Valle de Santiago</b>: ARG-173-016 y ARG-174-005 comparten patrón (colonias limítrofes, motociclistas, 1 muerto y 1 herido) en calles y días distintos; duplicidad no acreditada · <b>Naranjos</b> (ARG-173-024): una ruta del 12-dic habla de otra captura con el mismo alias, no abierta.
    <br><code>FE DE ERRATAS — ARGOS 174</code>: <b>ARG-174-007</b> deja de ser fuente única (Correo 2026/dec/17: «Ataque armado deja motociclista muerto en carretera de San Miguel de Allende»); municipio contradicho, Dolores Hidalgo o San Miguel de Allende · <b>ARG-174-014</b>: el titular dice «un menor»; el sexo no está publicado por titular · <b>vistos de 174, Zamora</b>: el «posible motín» no tiene sustento en las fuentes halladas; se retira · <b>sentencias de 174, Morelos 11756</b>: es Cuautla, extorsión; el «posible caso de junio (Jiutepec)» no tiene sustento (la de Jiutepec es la 11747, otro caso) · <b>Dolores Hidalgo en 174</b>: la Conclusión 2 («dos ataques el mismo día»), las líneas 1 y 2 de la Valoración y el conteo «Dolores Hidalgo 2» de muertos citan ARG-174-007 en ese municipio; si es San Miguel de Allende, la Conclusión 2 de 174 no se sostiene · ningún total de 174 cambia.
  </p>
'''

byid = {e["id"]: e for e in E}
GRUPOS = [(1, 2, 3), (4, 20, 5, 6, 7), (8, 9, 10, 11, 12), (13, 14, 15, 16), (17, 18, 19)]
COS = ["\n".join(ficha(byid[f"ARG-{NUM}-{i:03d}"]) for i in g) for g in GRUPOS]
COS[0] = "\n".join(ficha(r, True) for r in R) + "\n" + COS[0]
assert re.findall(r'id="(ARG-175-REC-\d\d\d)"', COS[0]) == [r["id"] for r in R]
assert sorted(re.findall(r'id="(ARG-175-0\d\d)"', "".join(COS))) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), f"Tlalpan 1 · Ejutla 1 · aparte: {TOTP[0]}"),
 tile(1, "Armas largas", tvp(1), f"Ejutla 1, escopeta · aparte: {TOTP[1]}"),
 tile(2, "Sin categoría", tvp(2), "Querétaro 3"),
 tile(3, "Cartuchos", fmt(TOTV[4]), f"Querétaro 25 · San Luis Río Colorado y Ejutla sin cifra exacta; Tlalpan no publicado · aparte: {fmt(TOTP[4])}"),
 tile(4, "Cargadores", tvp(5), f"San Luis Río Colorado 12 · Querétaro 3 · aparte: {TOTP[5]}"),
 tile(5, "Granadas", tvp(6), "ninguna"),
 tile(6, "AEI", tvp(7), "ninguno"),
 tile(7, "Explosivos", tvp(8), "ninguno"),
 tile(8, "Armamento especial", tvp(3), "ninguno"),
 tile(9, "Detenidos", tvp(9), f"en evento con aseguramiento · aparte: {TOTP[9]}"),
])

assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · <b>4 renglones de ventana</b> con comunicado leído, día de la acción no publicado (cláusula de retiro) · <b>3 renglones del boletín federal del 17</b> (nota al pie): <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>, aparte, sin sumar · cifras aproximadas («aproximadamente», «más de»): <code>CANTIDAD NO DETERMINADA</code>, no se integran · cifras de medios, en la tabla aparte · <b>estados con aseguramientos</b>: 4 · <b>eventos contabilizados</b>: 4 (+3 aparte) · <b>cualitativos sin cantidad</b>: 0 · drones armados: 0 · cálculo propio.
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
    fl = "" if a["ficha"] == a["id"] else (f'<br><a href="#{a["ficha"]}"><code>{a["ficha"]}</code></a>' if a["ficha"].startswith(f"ARG-{NUM}-") else f'<br><code>{a["ficha"]}</code>')
    return f'      <tr id="{a["id"]}"{st}><td><code>{a["id"]}</code>{fl}</td><td>{a["ent"]}</td><td>{a["mun"]}</td><td>{a["fecha_txt"]}</td>{cells}<td>{det}</td><td>{a["corp"]}</td><td><b>{a["conf"]}</b><br><span class="muted-note">{a["nota"]}</span></td></tr>'

def mlink(x): return x if not x.startswith("ARG-") else (f'<a href="#{x}"><code>{x}</code></a>' if x.startswith(f"ARG-{NUM}-") else f'<code>{x}</code>')
medrows = "\n".join(f'      <tr><td>{mlink(m[0])}</td><td><b>{m[1]}</b><br>{m[2]}</td><td>{m[3]}</td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in MED) or '      <tr><td colspan="4"><code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ninguna cifra de medios sostenida por titular o fragmento en la ventana</td></tr>'
armrows = "\n".join(armrow(a) for a in ARM) or '      <tr><td colspan="16"><code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ninguna cifra de armamento de autoridad leída en su portal dentro de la ventana</td></tr>'
def pl(n, s, p): return f"{fmt(n)} {s if n == 1 else p}"
def regtxt(D): return " · ".join(f"{g} {pl(v[0], 'arma', 'armas')}, {pl(v[3], 'detenido', 'detenidos')}" for g, v in D.items())
REG = "<b>ventana</b>: " + regtxt(AREGV) + " · <b>hechos anteriores, aparte</b>: " + regtxt(AREGP) + " · cartuchos y cargadores, sin cantidad en ambos"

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
    <b>Fuente</b>: SSPC (Querétaro, 18-dic 07:59; aduana de San Luis Río Colorado, 13:53), Marina (Tlalpan, 08:57), FGEO 3,086 (Ejutla, 09:00) y boletín federal del 17 (nota al pie) · FGEO 3,087, FGE Guerrero, FGE Yucatán, SSP Zacatecas y FGE Coahuila: sin aseguramientos con cifra · Defensa: sin comunicado en ventana · <b>lectura regional</b> (cálculo propio): {REG}.
  </p>
  <div class="section-head" style="margin-top:10px;">REPORTADO POR MEDIOS — NO SE SUMA AL TOTAL</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Ficha</th><th>Entidad · Municipio</th><th>Cifra publicada</th><th>Quién la publica</th></tr></thead>
    <tbody>
{medrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <b>BOLETÍN FEDERAL</b>: __FED17__.
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
senmed = "\n".join(f'      <tr><td>{m[0]}</td><td>{m[1]}</td><td>{m[2]}</td><td><b>{m[3]}</b></td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in SENMED)
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ninguna sentencia con comunicado leído y publicado dentro de la ventana.</p>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows or '      <tr><td colspan="12"><code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: FGEO, FGE Guerrero, FGE Yucatán y FGE Coahuila leídas sin sentencia en la ventana</td></tr>'}
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Entidad · Autoridad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Quién la publica</th></tr></thead>
    <tbody>
{senmed or '      <tr><td colspan="5"><code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ninguna con fecha en la ventana · Morelos, Colima y Aguascalientes, anteriores a la apertura: al archivo de pendientes</td></tr>'}
    </tbody>
  </table></div>
    <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>No</b>: el listado de <code>gob.mx/fgr</code> sirve comunicados de 2023</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>23 de 32</b>: <b>4 por lectura directa</b> del portal (Oaxaca, Guerrero, Yucatán, Coahuila) y <b>19 por buscador</b> (Sin, NL, Tamps, Ver, Tab, QRoo, Camp, Chis, Edomex, Hgo, Tlax, Pue, Qro, Mor, Jal, Col, Nay, Ags, Mich)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>0</b></td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>4</b>: Oaxaca · Guerrero · Yucatán · Coahuila</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>19</b>, las revisadas por buscador · Mor, Col y Ags: solo resultados anteriores a la apertura</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>9</b>: BC, BCS, Son, Chih, Dgo · Zac, SLP · Gto · CDMX</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — lectura directa</td><td>Morelos, Colima, Tamaulipas, Aguascalientes, Nuevo León, API de SSP Michoacán, CDMX y Chihuahua: fallaron en ARGOS 174 y no se reintentan sin ampliación de la red · Mor, Col, Tamps, Ags y NL, revisadas por buscador (cuentan entre las 23)</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Defensa, Semar, Guardia Nacional, FGR), <code>gabinetedeseguridad.gob.mx</code>, <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code> · error nuevo: <code>fge.chiapas.gob.mx</code>, 403 del proxy, <code>PORTAL NO DISPONIBLE</code>, no se rodea</td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: barrido por día (vie 18 desde las 06:19 y sáb 19 hasta las 08:16) de los seis equipos y verificación de la recuperación por el coordinador · <b>armamento</b>: <b>19 de 32</b>: <b>5 por lectura directa</b> (Oax, Gro, Yuc, Coah, Zac) y <b>14 por buscador</b> (BC, Sin, NL, Tamps, SLP, QRoo, Ver, Tab, Edomex, Hgo, Tlax, Jal, Col, Nay) · <code>NO REVISADA</code> (13): BCS, Son, Chih, Dgo, Chis, Camp, CDMX, Mor, Pue, Qro, Gto, Ags, Mich; los comunicados federales leídos cubren Son, CDMX y Qro</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 5 fichas (20 en total); ninguna sentencia</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel moderado</b>: 0 rojos con fecha en la ventana.
      <br><b>2.</b> <b>Violencia operativa de homicidio único</b>: ningún hecho con víctimas múltiples, autoridad, explosivos o ataque coordinado acreditado.
      <br><b>3.</b> <b>Ningún amarillo tiene detenido ni comunicado leído</b> (ARG-175-001 a -012 y -020).
      <br><b>4.</b> <b>Las acciones verdes se cuentan como capacidad institucional y no bajan el nivel</b>: ningún comunicado leído publica el día de la acción.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES CON 174: VENTANA DE 25 H 57 MIN FRENTE A 18 H 54 MIN, CON HECHOS DE HORA NO FIJADA EN AMBOS EXTREMOS. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. MAZATLÁN: HOMICIDIOS DISPERSOS EN VIVIENDA, LOCAL DE TRABAJO Y AUTOPISTA, SIN DETENIDOS</b> (ARG-175-007 a -010). Línea: <b>vigilar el km 19 de la autopista Mazatlán–Culiacán y Rincón de Urías</b>.
      <br><b>2. PÉNJAMO: TRES HOMICIDIOS EN UN DÍA EN TRES PUNTOS DEL MUNICIPIO, UNO A METROS DE UNA SECUNDARIA (TITULAR DE CORREO; HORA POR RESUMEN)</b> (ARG-175-003, -004, -020). Línea: <b>vigilar entornos escolares y comercios de turno nocturno de Pénjamo</b>.
      <br><b>3. MUNICIÓN DESDE ARIZONA OCULTA ENTRE ENSERES DOMÉSTICOS EN UN VEHÍCULO PARTICULAR POR EL CARRIL «NADA QUE DECLARAR»</b> (ARG-175-016). Línea: <b>vigilar el patrón de ocultamiento en vehículos particulares de cruce terrestre</b>.
      <br><b>4. PISTOLA 5.7×28 EN UNA RED DE NARCOMENUDEO DE LA SIERRA SUR, LA COSTA Y LA ZONA CHATINA; DROGA TRAÍDA DE PEROTE, VER.</b> (ARG-175-015). Línea: <b>vigilar la carretera federal 131 Puerto Escondido–Oaxaca como eje de distribución</b>.
      <br><b>5. EXTORSIÓN A TRANSPORTISTAS CON COBRO EN DIÉSEL EN EL CORREDOR QUERÉTARO–EL MARQUÉS</b> (ARG-175-013). Línea: <b>vigilar el cobro en especie a empresas de carga</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>SESNSP, SSPC e INEGI</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code> en lo leído: el listado de <code>gob.mx/sspc</code> no trae informe de indicadores en la ventana.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''


FED17 = os.environ.get("ARGOS_FED17", "__FED17__")
arm2 = arm2.replace("__FED17__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — RECUPERACIÓN DE LA VENTANA DE 173 · VIOLENCIA OPERATIVA", COS[0])
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA", COS[1])
 + page("CRIMEN ORGANIZADO (III) — VIOLENCIA OPERATIVA", COS[2])
 + page("CRIMEN ORGANIZADO (IV) — ACCIONES INSTITUCIONALES", COS[3])
 + page("CRIMEN ORGANIZADO (V) — ACCIONES INSTITUCIONALES", COS[4])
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
# la ventana de 175 toca dos fechas de calendario (18 y 19-dic); la plantilla de 174 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1  # sin cambio: dos fechas, como en 174
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
