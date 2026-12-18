# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 174.
Uso: python3 tools/datos-argos-174.py reports/argos-2026-12-17.html reports/argos-2026-12-18.html
Ventana: jue 17-dic 11:25 → vie 18-dic 06:19 CDMX (18 h 54 min; jue 17 · vie 18). Archivo: argos-2026-12-18.html.
La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM) desde la primera vuelta."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "174", "2026-12-18", "06:19"
CONSULTA = "2026-12-18, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "18 h 54 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 11:25 DEL 17, ES DE LA VENTANA DE ARGOS 173 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 11:25 DEL 17, ARGOS 173, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 11:25 DEL 17, SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
G14 = "gob.mx/sspc, «Acciones relevantes del 14 de diciembre», 15-dic 08:47 (leído)"
G15 = "gob.mx/sspc, «Acciones relevantes del 15 de diciembre», 16-dic 10:15 (leído)"
G16 = "gob.mx/sspc, «Acciones relevantes del 16 de diciembre», 17-dic 10:14 (leído)"
DEF15 = "gob.mx/defensa, comunicado sobre El Rosario, 15-dic 17:26 (leído)"
DEF16 = "gob.mx/defensa, comunicado sobre Zapopan, 16-dic 17:55 (leído)"
FG79 = "portal.fgeo.gob.mx, boletín 3,079, 16-dic 08:29 (leído)"
SPC16 = "gob.mx/sspc, comunicado Plan Cuautla, 16-dic 17:19 (leído)"
APB = "<code>17-DIC, HORA NO PUBLICADA: APERTURA SIN HORA</code>"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

E = [
 # ======================= ROJOS
 ev(1, "rojo", "MX-ZAC", "Noreste", "Zacatecas", "Villanueva (comunidad de Tuxtuac)", "2026-12-17",
    "jueves 17, por ruta; hora no fijada; operativo posterior hasta ~17:00 (solo por resumen)", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora no fijada",
    "ZACATECAS · VILLANUEVA — AGREDEN A BALAZOS A POLICÍAS ESTATALES QUE PATRULLABAN TUXTUAC; OPERATIVO CON EJÉRCITO Y GN",
    "Villanueva · <code>TUXTUAC</code> · jueves 17-DIC, por ruta (Informador 20261217: «Zacatecas: Ataque armado contra policías desata fuerte operativo en Villanueva»; Tribuna 2026/12/17: «Agresión armada contra policías estatales deja dos criminales detenidos en Villanueva, Zacatecas»; La Prensa de Coahuila 2026/12/17: «Registran ataque a balazos contra policías en Villanueva, Zacatecas; hay detenidos») · " + AP + " · " + RET + " · <b>agresión armada contra policías estatales (FRIZ) en patrullaje</b>, por titular; patrullaje " + PR + " (🔴 ataque contra autoridades) · ningún policía herido (Mesa Estatal, citada por medios) · <b>2 detenidos, uno lesionado, solo por medios</b>: aparte, fuera del total · refuerzo del Ejército y la GN " + PR,
    "<b>Ataque a policías estatales en patrullaje</b>; sin heridos; 2 detenidos solo por medios", ["Informador (20261217)", "Tribuna (2026/12/17)", "La Prensa de Coahuila (2026/12/17)"], N=3, R=4, hk=40, impacto="grande",
    nac="Informador · El Universal · Quinto Poder", campo="hora no fijada; patrullaje solo por resumen; Mesa Estatal citada por medios, sin comunicado leído (la API de la SSP Zacatecas no lo trae)",
    desl="Sin ficha previa del hecho (grep: Tuxtuac → ARG-167-001, otro ataque en el mismo municipio, y ARG-172-ARM-007)."),
 ev(2, "rojo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (col. Burócrata, límite con Tierra Blanca)", "2026-12-17",
    "jueves 17, por ruta; ~17:30 hora de Sinaloa, ~18:30 CDMX (solo por resumen)", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora solo por resumen",
    "SINALOA · CULIACÁN — ATACAN A BALAZOS A LOS OCUPANTES DE UN AUTOMÓVIL EN LA COLONIA BURÓCRATA: UN MUERTO Y UN HERIDO",
    "Culiacán · <code>COL. BURÓCRATA</code>, avenida Juan de la Barrera y bulevar Universitarios " + PR + " · jueves 17-DIC, por ruta (Luz Noticias 2026-12-17: «Ataque a balazos deja un muerto y un herido en la colonia Burócrata de Culiacán»; Línea Directa 2026-12-17: «Ataque a tripulantes de un automóvil deja un muerto y un herido en Tierra Blanca, Culiacán»; Los Noticieristas 2026/12/17: «Atacan a balazos a dos hombres en Culiacán; uno muere») · ~17:30 hora local " + PR + " · <b>1 hombre muerto y 1 herido</b>, por titular (🔴 víctimas múltiples) · " + NOD,
    "<b>1 muerto y 1 herido</b> en un automóvil", ["Luz Noticias (2026-12-17)", "Línea Directa (2026-12-17)", "Los Noticieristas (2026/12/17)"], N=2, R=7, mu=1, he=1, hk=39, impacto="mediano",
    nac="Quadratín · N+", campo="hora solo por resumen; ninguna fuente institucional",
    desl="Burócrata (Luz Noticias, Los Noticieristas) y Tierra Blanca (Línea Directa): un solo hecho, contado una vez; Línea Directa lo sitúa en el límite de ambas colonias, misma calle y mismo saldo. Sin ficha previa (grep: Burócrata → edición del 12-dic, otro hecho)."),
 ev(3, "rojo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (col. Miguel Hidalgo, avenida Fray Andrés Tello)", "2026-12-17",
    "jueves 17, por ruta; por la noche (solo por resumen)", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora solo por resumen",
    "SINALOA · CULIACÁN — HOMBRES ARMADOS SE LLEVAN A DOS EMPLEADOS DE UNA TAQUERÍA EN LA COLONIA MIGUEL HIDALGO",
    "Culiacán · <code>COL. MIGUEL HIDALGO</code>, avenida Fray Andrés Tello " + PR + " · jueves 17-DIC, por ruta (Línea Directa 2026-12-17: «Privan de la libertad a dos empleados de un negocio de tacos en Culiacán»; Luz Noticias 2026-12-17: «Privan de la libertad a dos empleados de una taquería en la colonia Miguel Hidalgo, en Culiacán»; Los Noticieristas 2026/12/17) · por la noche " + PR + " · <b>2 hombres privados de la libertad</b>, por titular; paradero no conocido al publicar " + PR + " (🔴 privación múltiple de la libertad) · hombres armados en dos vehículos " + PR + " · " + NOD,
    "<b>2 empleados privados de la libertad</b> en una taquería", ["Línea Directa (2026-12-17)", "Luz Noticias (2026-12-17)", "Los Noticieristas (2026/12/17)"], R=6, hk=38, impacto="mediano",
    campo="hora solo por resumen, con dos versiones; ninguna fuente institucional",
    desl="Sin ficha previa (grep: Fray Andrés Tello). ARG-173-004 (policía asesinado en la misma colonia, 16-dic): otro hecho."),
 ev(4, "rojo", "MX-CHH", "Noroeste", "Chihuahua", "Ciudad Juárez (av. Tecnológico y Ejército Nacional, plaza comercial)", "2026-12-17",
    "jueves 17, por ruta; hora no fijada", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora no fijada",
    "CHIHUAHUA · CIUDAD JUÁREZ — MATAN A UN HOMBRE Y HIEREN A UNA MUJER EN EL ESTACIONAMIENTO DE UNA PLAZA COMERCIAL",
    "Ciudad Juárez · <code>AV. TECNOLÓGICO Y EJÉRCITO NACIONAL</code>, estacionamiento de una plaza comercial · jueves 17-DIC, por ruta (El Diario de Chihuahua 2026/dec/17 y diario.mx 2026/dec/17: «Asesinan a hombre y lesionan a mujer en estacionamiento», una sola casa editorial; En Blanco y Negro 2026/12/17: «Ataque en plaza comercial de Ciudad Juárez deja un hombre sin vida y una mujer herida») · " + AP + " · " + RET + " · <b>1 hombre muerto y 1 mujer herida</b>, por titular (🔴 víctimas múltiples) · parentesco de la herida contradicho: madre (titular sin fecha en la ruta) o pareja (titular de N+) · <b>1 presunto agresor detenido</b>, solo por medios sin fecha en la ruta: aparte",
    "<b>1 muerto y 1 herida</b> en una plaza comercial", ["El Diario de Chihuahua (2026/dec/17)", "En Blanco y Negro (2026/12/17)"], N=1, R=4, mu=1, he=1, hk=37, impacto="mediano",
    nac="N+", campo="hora no fijada; detención solo por medios sin fecha en la ruta",
    desl="Sin ficha previa (grep: Ejército Nacional, Tecnológico). El Diario de Chihuahua y diario.mx: una sola casa editorial, una fuente."),
 ev(5, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Valle de Santiago (col. Lindavista, calle Jalisco)", "2026-12-17",
    "jueves 17, por ruta; ~16:00 (solo por resumen)", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · VALLE DE SANTIAGO — DISPARAN CONTRA DOS MOTOCICLISTAS EN LA COLONIA LINDAVISTA: UN MUERTO Y UN HERIDO",
    "Valle de Santiago · <code>COL. LINDAVISTA</code>, calle Jalisco " + PR + " · jueves 17-DIC, por ruta (AM 2026/12/17: «Ataque armado deja un hombre muerto y otro herido en la colonia Lindavista en Valle de Santiago»; Correo 2026/dec/17: «Disparan contra dos motociclistas en colonia Lindavista, en Valle de Santiago; uno muere») · ~16:00 " + PR + " · <b>1 hombre muerto y 1 herido</b>, por titular; gravedad " + PR + " (🔴 víctimas múltiples) · GN, Ejército y Policía Municipal acordonaron " + PR + " · " + NOD,
    "<b>1 muerto y 1 herido</b>, motociclistas", ["AM (2026/12/17)", "Correo (2026/dec/17)"], R=3, mu=1, he=1, hk=36, impacto="mediano",
    campo="hora solo por resumen; ninguna fuente institucional",
    desl="Distinto de ARG-173-016 (col. Emiliano Zapata, cerca de La Lindavista, lun 14): otro día y otra calle. Grep: Lindavista → solo ARG-173-016."),
 ev(6, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Dolores Hidalgo (Avenida Sur)", "2026-12-17",
    "jueves 17, por ruta; alrededor de las 15:00 (solo por resumen)", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · DOLORES HIDALGO — DISPARAN CONTRA DOS HOMBRES EN UN CALLEJÓN DE LA AVENIDA SUR: UN MUERTO Y UN HERIDO",
    "Dolores Hidalgo · <code>AVENIDA SUR</code>, callejón junto a la Primaria Insurgentes " + PR + " · jueves 17-DIC, por ruta (Correo 2026/dec/17: «Balacera en Avenida Sur de Dolores Hidalgo deja un muerto y un herido»; AM 2026/12/17: «Matan a dos hombres en sendos ataques en Dolores Hidalgo») · alrededor de las 15:00 " + PR + " · <b>1 hombre muerto y 1 herido</b>, por titular (🔴 víctimas múltiples) · " + NOD,
    "<b>1 muerto y 1 herido</b> en la Avenida Sur", ["Correo (2026/dec/17)", "AM (2026/12/17)"], N=1, R=2, mu=1, he=1, hk=35, impacto="mediano",
    nac="N+", campo="hora solo por resumen; ninguna fuente institucional",
    desl="Sin ficha previa del hecho (grep: Avenida Sur → ediciones de octubre y del 7-dic, otros hechos). El segundo ataque del titular de AM es ARG-174-007."),
 # ======================= AMARILLOS
 ev(7, "amarillo", "MX-GUA", "Occidente", "Guanajuato", "Dolores Hidalgo (camino a El Llanito)", "2026-12-17",
    "jueves 17, por ruta; hora no fijada", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora no fijada",
    "GUANAJUATO · DOLORES HIDALGO — MATAN A UN HOMBRE EN EL CAMINO A EL LLANITO",
    "Dolores Hidalgo · <code>CAMINO A EL LLANITO</code> " + PR + " · jueves 17-DIC, por ruta (AM 2026/12/17: «Matan a dos hombres en sendos ataques en Dolores Hidalgo») · " + AP + " · " + RET + " · " + FU + " · <b>1 hombre muerto</b>, por titular: el segundo de los dos muertos del día · " + NOD,
    "<b>1 muerto</b> en el camino a El Llanito", ["AM (2026/12/17)"], R=1, mu=1, hk=30, conf="★★☆☆☆",
    campo="fuente única; hora no fijada", desl="FUENTE ÚNICA. Mismo titular que ARG-174-006: el otro ataque del día."),
 ev(8, "amarillo", "MX-GUA", "Occidente", "Guanajuato", "Salamanca (bulevar Hidalgo, col. San Juan de la Presa)", "2026-12-17",
    "jueves 17, por ruta; 12:33 o 12:50 (solo por resumen)", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · SALAMANCA — ASESINAN AL CONDUCTOR DE UNA CAMIONETA EN EL BULEVAR HIDALGO",
    "Salamanca · <code>BULEVAR HIDALGO</code>, col. San Juan de la Presa " + PR + " · jueves 17-DIC, por ruta (Correo 2026/dec/17: «Asesinan a conductor de camioneta en el bulevar Hidalgo de Salamanca»; AM 2026/12/17: «Matan a conductor de camioneta en bulevar Hidalgo, en Salamanca») · 12:33 o 12:50 " + PR + " · <b>1 hombre muerto</b>, conductor de una camioneta, por titular · " + NOD,
    "<b>1 muerto</b>, conductor de una camioneta", ["Correo (2026/dec/17)", "AM (2026/12/17)"], R=5, mu=1, hk=29,
    desl="Sin ficha previa (grep: bulevar Hidalgo)."),
 ev(9, "amarillo", "MX-VER", "Golfo", "Veracruz", "Acayucan (barrio San Diego)", "2026-12-17",
    "jueves 17, por ruta; mediodía o tarde (solo por resumen; dos versiones)", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora no fijada",
    "VERACRUZ · ACAYUCAN — ASESINAN A BALAZOS A UN COMERCIANTE EN EL BARRIO SAN DIEGO",
    "Acayucan · <code>BARRIO SAN DIEGO</code> " + PR + " · jueves 17-DIC, por ruta (Imagen de Veracruz 20261217: «Asesinan a balazos a comerciante en Acayucan, Veracruz, HOY jueves 17 de diciembre; esto se sabe»; Diario del Istmo 20261217: «Asesinan a balazos a comerciante … en Acayucan») · mediodía o tarde " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, comerciante, por titular · " + NOD,
    "<b>1 muerto</b>, comerciante", ["Imagen de Veracruz (20261217)", "Diario del Istmo (20261217)"], R=5, mu=1, hk=28,
    campo="hora con dos versiones; la ruta de Imagen de Veracruz tiene forma de liveblog: el día lo sostiene Diario del Istmo; ninguna fuente institucional",
    desl="Sin ficha previa (grep: San Diego; Acayucan → ARG-169 y ARG-172, otros hechos)."),
 ev(10, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (Villa Bonita)", "2026-12-17",
    "jueves 17, por ruta; poco antes de las 16:30 hora de Sinaloa (solo por resumen)", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora solo por resumen",
    "SINALOA · CULIACÁN — ASESINAN A BALAZOS A UN HOMBRE CUANDO IBA EN SU VEHÍCULO EN VILLA BONITA",
    "Culiacán · <code>VILLA BONITA</code> · jueves 17-DIC, por ruta (Línea Directa 2026-12-17: «Asesinan a balazos a … cuando iba en su vehículo en Villa Bonita, Culiacán») · ~16:30 hora local " + PR + " · <b>1 hombre muerto</b> en su vehículo, por titular · " + NOD,
    "<b>1 muerto</b> en su vehículo", ["Línea Directa (2026-12-17)"], R=2, mu=1, hk=27,
    desl="Sin ficha previa (grep: Villa Bonita → ARG-97-001 y ARG-140-004, otros hechos)."),
 ev(11, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (col. Toledo Corro, taquería)", "2026-12-17",
    "jueves 17, por ruta; mediodía o mañana, hora de Sinaloa (solo por resumen)", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora no fijada",
    "SINALOA · CULIACÁN — ATAQUE A BALAZOS EN UNA TAQUERÍA DE LA COLONIA TOLEDO CORRO: TRES HERIDOS",
    "Culiacán · <code>COL. TOLEDO CORRO</code>, taquería · jueves 17-DIC, por ruta (Los Noticieristas 2026/12/17: «Ataque a balazos en taquería de la Toledo Corro de Culiacán deja dos hombres y una mujer lesionados»; Línea Directa 2026-12-17: «Balacera en taquería deja a dos hombres y una trabajadora heridos en la Toledo Corro en Culiacán») · mediodía o mañana, hora local " + PR + ", posiblemente anterior a la apertura · " + AP + " · " + RET + " · <b>3 heridos</b>: 2 hombres y 1 trabajadora, por titular · " + NOD,
    "<b>3 heridos</b> en una taquería", ["Los Noticieristas (2026/12/17)", "Línea Directa (2026-12-17)"], R=2, he=3, hk=26,
    desl="Sin ficha previa (grep: Toledo Corro → ARG-132-REC-002, Villa Unión, octubre, otro hecho)."),
 ev(12, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Universo)", "2026-12-17",
    "noche del jueves 17 (solo por resumen); publicado el 17, por ruta", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora solo por resumen",
    "SINALOA · MAZATLÁN — BALEAN A UNA MUJER EN LA HABITACIÓN DE SU CASA EN LA COLONIA UNIVERSO; MUERE EN EL HOSPITAL",
    "Mazatlán · <code>COL. UNIVERSO</code>, vivienda · jueves 17-DIC, por ruta (Luz Noticias 2026-12-17: «Atacan a balazos a mujer en la habitación de su casa en la colonia Universo, en Mazatlán»; Línea Directa 2026-12-17: «Muere … en un hospital tras ser baleada dentro de su vivienda en la colonia Universo, Mazatlán»; Los Noticieristas 2026/12/17: «Balean a mujer en vivienda de la colonia Universo de Mazatlán») · noche " + PR + " · <b>1 mujer muerta</b> en el hospital, por titular · " + NOD,
    "<b>1 mujer muerta</b>, baleada en su vivienda", ["Luz Noticias (2026-12-17)", "Línea Directa (2026-12-17)", "Los Noticieristas (2026/12/17)"], R=3, mu=1, hk=25,
    desl="Sin ficha previa (grep: Universo)."),
 ev(13, "amarillo", "MX-CHH", "Noroeste", "Chihuahua", "Ciudad Juárez (Urbivilla del Cedro)", "2026-12-17",
    "jueves 17, ~22:50 (solo por resumen); publicado el 17, por ruta", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora solo por resumen",
    "CHIHUAHUA · CIUDAD JUÁREZ — ASESINAN A UN HOMBRE DENTRO DE SU VIVIENDA EN URBIVILLA DEL CEDRO",
    "Ciudad Juárez · <code>URBIVILLA DEL CEDRO</code> " + PR + " · jueves 17-DIC, por ruta (El Diario de Chihuahua 2026/dec/17: «Asesinan a hombre dentro de su vivienda en Juárez»; diario.mx 2026/dec/17, misma casa editorial; Calibre 800 2026/12/17) · ~22:50 " + PR + " · <b>1 hombre muerto</b> en su vivienda, por titular · " + NOD,
    "<b>1 muerto</b> en su vivienda", ["El Diario de Chihuahua (2026/dec/17)", "Calibre 800 (2026/12/17)"], R=2, mu=1, hk=24,
    campo="hora solo por resumen; ninguna fuente institucional", desl="Sin ficha previa (grep: Urbivilla). El Diario de Chihuahua y diario.mx: una sola casa editorial."),
 ev(14, "amarillo", "MX-PUE", "Centro", "Puebla", "Puebla (col. San Ramón, tianguis)", "2026-12-17",
    "jueves 17, por ruta; ~15:00 o ~16:00 (solo por resumen)", "JUE 17-DIC, POR RUTA", "jueves 17-dic, por ruta; hora solo por resumen",
    "PUEBLA · PUEBLA — BALACERA EN UN TIANGUIS DE LA COLONIA SAN RAMÓN: UNA MUJER Y UNA MENOR DE EDAD, HERIDAS",
    "Puebla · <code>COL. SAN RAMÓN</code>, tianguis " + PR + " · jueves 17-DIC, por ruta (abcnoticias 2026/12/17: «Balacera en tianguis de Puebla deja a una mujer y un menor heridos»; diariopuntual 2026/12/17: «Balacera moviliza policías y paramédicos en tianguis de San Ramón») · ~15:00 o ~16:00 " + PR + " · <b>2 heridos</b>: una mujer y una persona menor de edad, por titular · " + NOD,
    "<b>2 heridos</b> en un tianguis, una menor de edad", ["abcnoticias (2026/12/17)", "diariopuntual (2026/12/17)"], R=6, he=2, hk=23,
    desl="Sin ficha previa (grep: San Ramón)."),
 ev(15, "amarillo", "MX-JAL", "Occidente", "Jalisco", "Tala (brecha del Macrolibramiento)", "2026-12-17",
    "hallazgo del miércoles 16 (solo por resumen); publicado el 17, por ruta", "PUBL. JUE 17-DIC", "publicado el 17-dic por ruta; DÍA SOLO POR RESUMEN",
    "JALISCO · TALA — HALLAN SIN VIDA EN UNA BRECHA A UN EMPRESARIO DESAPARECIDO SEIS DÍAS EN TLAJOMULCO",
    "Tala · <code>BRECHA DEL MACROLIBRAMIENTO</code> " + PR + " · publicado el jueves 17-DIC, por ruta (Radio Fórmula 20261217: «Fiscalía de Jalisco confirma localización sin vida de empresario inmobiliario desaparecido en Tlajomulco»; Infobae, El Financiero, La Silla Rota y Quinto Poder 2026/12/17) · hallazgo del miércoles 16 " + PR + " · " + DSR + " · " + RETD + " · visto por ARGOS 173 fuera de sus totales · <b>1 hombre hallado sin vida</b>, empresario, privado de la libertad el 10-dic en Tlajomulco " + PR + " · causa de muerte no informada por autoridad",
    "<b>1 cuerpo</b>: empresario desaparecido seis días (titular)", ["Radio Fórmula (20261217)", "Infobae (2026/12/17)"], N=5, cu=1, hk=22,
    nac="Radio Fórmula · Infobae · El Financiero · La Silla Rota · Quinto Poder", campo="día del hallazgo solo por resumen; confirmación de la FGE Jalisco por titular, sin comunicado leído",
    desl="Visto por ARGOS 173 sin integrar (hora no fijada frente a las 11:25); el hallazgo es del 16 solo por resumen: se integra con cláusula. Grep: Tala → solo vistos de 173."),
 # ======================= VERDES
 ev(16, "verde", "MX-SIN", "Noroeste", "Sinaloa", "Cosalá (laboratorio clandestino)", "2026-12-17",
    "comunicado del jueves 17, 14:13; día de la acción no publicado", "PUBL. JUE 17-DIC", "publicado el 17-dic; día de la acción no publicado",
    "SINALOA · COSALÁ — MARINA, SSPC Y FGR INHABILITAN UN LABORATORIO CON MÁS DE DOS TONELADAS DE METANFETAMINA",
    "Cosalá · <code>LABORATORIO CLANDESTINO</code> · comunicado de Marina, SSPC y FGR, 17-DIC 14:13 (leído) · " + RETP + " · Cuarta Región Naval · <b>2.5 t de presunta metanfetamina en purificación y 2,000 L en cocción</b>; en tres puntos más, 7 vehículos, 20 kg de marihuana y 800 L de ácido clorhídrico; valor estimado 558.5 millones de pesos (comunicado) · sin armas · " + NOD,
    "<b>Laboratorio</b>: 2.5 t de metanfetamina y 2,000 L en cocción", ["gob.mx/sspc (17-dic 14:13)", "Infobae (2026/12/17)"], I=1, N=2, R=1, hk=12, conf="★★★★☆",
    inst="Marina · SSPC · FGR (comunicado leído)", nac="Infobae · Heraldo de México", campo="día de la acción no publicado",
    desl="Distinto de las áreas con químicos de Cosalá del 14 al 16-dic que ARGOS 173 dejó fuera de los totales: otro sitio y otra acción. Sin ficha previa de este laboratorio."),
 ev(17, "verde", "MX-MEX", "Centro", "Estado de México", "Tlalnepantla o autopista México–Querétaro (lugar con dos versiones)", "2026-12-17",
    "noche del miércoles 16 (solo por resumen); publicado el 17, por ruta", "PUBL. JUE 17-DIC", "publicado el 17-dic por ruta; DÍA SOLO POR RESUMEN",
    "ESTADO DE MÉXICO — DETIENEN A CUATRO PRESUNTOS INTEGRANTES DEL CÁRTEL NUEVO IMPERIO EN UN OPERATIVO CONJUNTO",
    "Estado de México · <code>TLALNEPANTLA O AUTOPISTA MÉXICO–QUERÉTARO</code> " + PR + " · publicado el jueves 17-DIC, por ruta (Infobae 2026/12/17: «Golpe al Cártel Nuevo Imperio: detienen a … junto con 3 integrantes más en el Edomex»; El Monitor Edomex 2026/12/17: «Caen cuatro presuntos integrantes de grupos criminales en operativo conjunto en Edomex») · noche del miércoles 16 " + PR + " · " + DSR + " · " + RETD + " · GN, FGJEM y SSPC " + PR + " · <b>4 detenidos</b>, por titular: solo medios, fuera del total",
    "<b>4 detenidos</b> del Cártel Nuevo Imperio", ["Infobae (2026/12/17)", "El Monitor Edomex (2026/12/17)"], N=1, R=1, hk=11,
    nac="Infobae", campo="día y lugar solo por resumen; ninguna fuente institucional leída",
    desl="Sin ficha previa del hecho (grep: Nuevo Imperio → ARG-148-004, noviembre, otro hecho)."),
 ev(18, "verde", "MX-OAX", "Sureste", "Oaxaca", "Santo Domingo Tehuantepec (barrio Santa Cruz, calle del Trabajo)", "2026-12-17",
    "boletín del jueves 17, 11:42; día de la aprehensión no publicado", "PUBL. JUE 17-DIC", "publicado el 17-dic; día de la aprehensión no publicado",
    "OAXACA · TEHUANTEPEC — LA FISCALÍA APREHENDE A UN INVESTIGADO POR ROBO DE MOTOCICLETA CON AMAGO DE ARMAS DE FUEGO",
    "Santo Domingo Tehuantepec · <code>BARRIO SANTA CRUZ</code>, calle del Trabajo · boletín 3,084 de la FGEO, 17-DIC 11:42 (leído) · " + RETP + " · Agencia Estatal de Investigaciones, Vicefiscalía Regional del Istmo · <b>1 detenido</b> por orden de aprehensión por robo específico: el 4-ene-2026, dos hombres amagaron con armas de fuego a la víctima y se llevaron su motocicleta (boletín)",
    "<b>1 aprehendido</b> por robo con armas de fuego", ["portal.fgeo.gob.mx, 3,084 (17-dic 11:42)"], I=1, hk=9,
    inst="FGEO (boletín leído)", campo="comunicado institucional único; día de la aprehensión no publicado", desl="Sin ficha previa del caso."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
AF = "Arma de fuego; calibre no publicado"
F = {
 "001": dict(tipo="autoridad", lug="Comunidad de Tuxtuac, Villanueva (titulares; resumen)", cuando="Jue 17-dic (ruta) · hora no fijada · operativo hasta ~17:00 (resumen)", vic="Policías estatales de la FRIZ; <b>ninguno herido</b> (Mesa Estatal, citada por medios)", agr="Civiles armados que huyeron hacia la sierra (resumen) · <b>2 detenidos, uno lesionado</b> (titular de Tribuna; solo medios, fuera del total)", modus="<b>Agresión a balazos contra policías en recorrido</b> (titulares; patrullaje por resumen)", armas=AF, aut="Policía Estatal (FRIZ) · Ejército · GN · Mesa Estatal de Construcción de Paz (resumen)", rsv="patrullaje por resumen; detenidos solo medios y contradichos (un resumen: ninguno)"),
 "002": dict(tipo="homicidio", lug="Automóvil en avenida Juan de la Barrera y bulevar Universitarios, col. Burócrata, límite con Tierra Blanca (resumen)", cuando="Jue 17-dic (ruta) · ~17:30 hora de Sinaloa (resumen)", vic="<b>1 hombre muerto</b> y <b>1 herido</b>, tripulantes del automóvil (titulares)", agr="Grupo armado (titular de ADN, sin fecha en la ruta) · <b>0 detenidos</b>", modus="<b>Disparos contra los tripulantes de un automóvil</b> (titular de Línea Directa)", armas=AF, aut="Ejército y Cruz Roja auxiliaron al herido · FGE Sinaloa (resumen)", rsv="hora por resumen"),
 "003": dict(tipo="agresion", lug="Taquería sobre la avenida Fray Andrés Tello, col. Miguel Hidalgo, oriente de Culiacán (resumen)", cuando="Jue 17-dic (ruta) · por la noche (resumen)", vic="<b>2 hombres</b>, empleados de la taquería, privados de la libertad; paradero no conocido al publicar (titulares; resumen)", agr="Hombres armados en dos vehículos (resumen) · <b>0 detenidos</b>", modus="<b>Irrupción armada en un negocio abierto y sustracción de dos trabajadores</b> (titulares; resumen)", armas="Armas de fuego (resumen)", aut="Policía de Investigación; búsqueda sin resultado (resumen)", rsv="hora no fijada"),
 "004": dict(tipo="homicidio", lug="Estacionamiento de una plaza comercial, av. Tecnológico y Ejército Nacional, Ciudad Juárez (titulares; resumen)", cuando="Jue 17-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b> afuera de una tienda · <b>1 mujer herida</b> (titulares); madre o pareja de la víctima, sin arbitrar; edad y herida solo por resumen", agr="Hombres armados · <b>1 presunto responsable detenido</b>, solo por medios sin fecha en la ruta; se busca a otro (resumen)", modus="<b>Disparos frente a clientes que salían de la plaza</b> (resumen)", armas=AF, aut="Policía Municipal · Fiscalía Zona Norte (resumen)", rsv="hora no fijada; detenido solo medios; parentesco contradicho"),
 "005": dict(tipo="homicidio", lug="Calle Jalisco, col. Lindavista, Valle de Santiago (resumen)", cuando="Jue 17-dic (ruta) · ~16:00 (resumen)", vic="<b>1 hombre muerto</b> y <b>1 herido</b>, los dos en motocicleta (titulares; gravedad por resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Disparos contra dos motociclistas</b> (titular de Correo)", armas=AF, aut="GN · Ejército · Policía Municipal (resumen)", rsv="hora por resumen"),
 "006": dict(tipo="homicidio", lug="Callejón de la Avenida Sur, junto a la Primaria Insurgentes (resumen)", cuando="Jue 17-dic (ruta) · alrededor de las 15:00 (resumen)", vic="<b>1 hombre muerto</b> y <b>1 herido</b>, trasladado a un hospital (titular; traslado por resumen)", agr="Hombres armados (resumen) · <b>0 detenidos</b>", modus="<b>Disparos contra dos hombres en un callejón</b>; unas diez detonaciones (resumen)", armas=AF, aut="Presidencia Municipal confirmó los muertos del día (resumen)", rsv="hora por resumen"),
 "007": dict(tipo="homicidio", lug="Camino a la comunidad El Llanito, Dolores Hidalgo (resumen)", cuando="Jue 17-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b> en el lugar (titular; resumen)", agr="<b>0 detenidos</b>", modus="<b>Ataque a balazos</b> (titular)", armas=AF, aut="Presidencia Municipal (resumen)", rsv="fuente única; hora no fijada"),
 "008": dict(tipo="homicidio", lug="Bulevar Hidalgo, col. San Juan de la Presa, Salamanca (resumen)", cuando="Jue 17-dic (ruta) · 12:33 o 12:50 (resumen)", vic="<b>1 hombre muerto</b>, conductor de una camioneta (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra un conductor</b> (titulares)", armas=AF, rsv="hora por resumen"),
 "009": dict(tipo="homicidio", lug="Barrio San Diego, Acayucan (titulares; resumen)", cuando="Jue 17-dic (ruta) · mediodía o tarde (resumen)", vic="<b>1 hombre muerto</b>, comerciante (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra un comerciante</b> (titulares)", armas=AF, rsv="hora con dos versiones"),
 "010": dict(tipo="homicidio", lug="Villa Bonita, Culiacán; en su vehículo (titular)", cuando="Jue 17-dic (ruta) · poco antes de las 16:30 hora de Sinaloa (resumen)", vic="<b>1 hombre muerto</b> en su vehículo (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Disparos contra un conductor</b> (titular)", armas=AF, rsv="hora por resumen"),
 "011": dict(tipo="agresion", lug="Taquería de la col. Toledo Corro, Culiacán (titulares)", cuando="Jue 17-dic (ruta) · mediodía o mañana, hora de Sinaloa (resumen)", vic="<b>3 heridos</b>: 2 hombres y 1 trabajadora del negocio (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Disparos dentro de un negocio de comida</b> (titulares)", armas=AF, rsv="hora no fijada frente a la apertura"),
 "012": dict(tipo="homicidio", lug="Vivienda de la col. Universo, Mazatlán (titulares)", cuando="Jue 17-dic (ruta) · noche (resumen)", vic="<b>1 mujer muerta</b> en el hospital tras ser baleada en su habitación (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Irrupción armada en una vivienda</b>: disparos en la habitación (titular de Luz Noticias)", armas=AF, rsv="hora por resumen"),
 "013": dict(tipo="homicidio", lug="Vivienda en Urbivilla del Cedro, Ciudad Juárez (titular; resumen)", cuando="Jue 17-dic (ruta) · ~22:50 (resumen)", vic="<b>1 hombre muerto</b> dentro de su vivienda (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque dentro de una vivienda</b> (titular)", armas=AF, rsv="hora por resumen"),
 "014": dict(tipo="agresion", lug="Tianguis de la col. San Ramón, Puebla (titulares)", cuando="Jue 17-dic (ruta) · ~15:00 o ~16:00 (resumen)", vic="<b>2 heridos</b>: una mujer y una persona menor de edad (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Disparos en un tianguis</b> (titulares)", armas=AF, aut="Policía Estatal y Municipal (resumen)", rsv="hora por resumen"),
 "015": dict(tipo="hallazgo", lug="Brecha del Macrolibramiento, Tala (resumen)", cuando="Hallazgo del mié 16 (resumen) · publicado el jue 17 (ruta)", vic="<b>1 hombre sin vida</b>, empresario inmobiliario (titular; oficio por resumen)", agr="Desaparecido seis días (titular de Infobae); privado de la libertad el 10-dic en un rancho de Tlajomulco (resumen) · <b>0 detenidos</b>", modus="<b>Privación de la libertad seguida de abandono del cuerpo</b> (resumen)", aut="FGE Jalisco confirmó la localización (titular de Radio Fórmula)", rsv="día por resumen; visto por ARGOS 173 fuera de sus totales"),
 "016": dict(tipo="laboratorio", lug="Cosalá, Sinaloa (comunicado)", cuando="Publicado jue 17-dic 14:13 · día de la acción no publicado", agr="<b>0 detenidos</b> (comunicado)", modus="<b>Laboratorio en operación</b>: 2.5 t de metanfetamina en purificación y 2,000 L en cocción; en tres puntos más, 7 vehículos, 20 kg de marihuana y 800 L de ácido clorhídrico (comunicado)", aut="Marina, Cuarta Región Naval · SSPC · FGR (comunicado)", rsv="día no publicado"),
 "017": dict(tipo="detencion", lug="Tlalnepantla o autopista México–Querétaro (resumen; dos versiones)", cuando="Noche del mié 16 (resumen) · publicado el jue 17 (ruta)", agr="<b>4 detenidos</b>, uno señalado como líder de la célula del Cártel Nuevo Imperio (titular de Infobae; solo medios, fuera del total)", modus="<b>Operativo conjunto</b> (titular de El Monitor Edomex)", aut="GN · FGJEM · SSPC (resumen)", rsv="día (16 o 17) y lugar contradichos; detenidos solo medios"),
 "018": dict(tipo="detencion", lug="Calle del Trabajo, barrio Santa Cruz, Santo Domingo Tehuantepec (boletín)", cuando="Publicado jue 17-dic 11:42 · día de la aprehensión no publicado", agr="<b>1 detenido</b> por orden de aprehensión (boletín)", modus="<b>Robo de motocicleta con amago de armas de fuego</b> el 4-ene-2026 y amenazas de muerte a testigos si denunciaban (boletín)", armas="Armas de fuego en el robo de origen; ninguna asegurada (boletín)", aut="FGEO · AEI · Vicefiscalía Regional del Istmo (boletín)", rsv="día no publicado"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana.
SEN = [
 dict(id="ARG-174-SEN-001", fis="FGE Oaxaca · boletín 3,083 del 17-dic 11:32 (leído)", ent="Oaxaca · Villa de Tututepec (comunidad La Luz, Costa)", delito="Violación equiparada contra un menor de 10 años (hechos del 22-ago-2022)", n=1, pena="22 años (boletín)", multa="178,000 pesos (boletín)", rep="no informada", tipo="Sentencia condenatoria", firme="no informada"),
 dict(id="ARG-174-SEN-002", fis="FGE Yucatán · comunicado del 17-dic, sin hora (leído) · <code>17-DIC, HORA NO PUBLICADA: APERTURA SIN HORA</code>; el listado leído por 173 no la traía", ent="Yucatán · Kanasín (pozo de agua potable, fracc. San Pedro Noh Pat)", delito="Robo calificado (hechos del 10-ene-2026); causa penal 02/2026", n=2, pena="6 años cada uno (comunicado: «condenados a 6 años de prisión»)", multa="133 días de multa (comunicado)", rep="no informada", tipo="Procedimiento abreviado con fallo condenatorio", firme="no informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (2, 3)
PENA_M = 22 * 12 + 2 * (6 * 12)  # personas distintas, sin penas concurrentes: cálculo propio
assert PENA_M == 408 and divmod(PENA_M, 12) == (34, 0)
# Reportadas por medios o sin comunicado leído: NO se integran.
SENMED = [
 ("Nuevo León · Fiscalía (por medio)", "Homicidio calificado, Monterrey (hecho del 6-abr-2025)", "1", "25 años (titular)", "MVS 2026/12/17: «Condenan a 25 años a joven por homicidio en Monterrey» · ya listada por ARGOS 173 · hora no fijada frente a las 11:25 · fiscalianl.gob.mx: <code>PORTAL NO DISPONIBLE</code> (403 del sitio)"),
 ("Morelos · FGE", "Extorsión (noticia 11756)", "1", "16 años 8 meses (resumen de un medio)", "fiscaliamorelos.gob.mx, sin fecha en la ruta: posible caso de junio (Jiutepec), por resumen · <code>POSIBLE CASO HOMÓNIMO — NO INTEGRAR HASTA VALIDACIÓN</code> · <code>PORTAL NO DISPONIBLE</code> (403 del proxy)"),
 ("Colima · FGE", "Homicidio culposo y daño culposo, Tecomán (boletín 5018)", "1", "3 años 9 meses (resumen)", "fgecolima.mx, rutas sin fecha: 16-dic solo por resumen, anterior a la apertura · <code>PORTAL NO DISPONIBLE</code> (403 del proxy)"),
 ("Aguascalientes · FGE (índice por buscador)", "no fijado", "n/d", "60 años (resumen)", "índice del dominio con entradas del 16-dic, anteriores a la apertura · <code>PORTAL NO DISPONIBLE</code> (403 del proxy)"),
]

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
def A(i, est, reg, ent, mun, c, corp, nota, fecha, ftxt, nd=None, ficha=None, fuentes=None, color="verde", conf="Medio", integra=True):
    d = dict(id=f"ARG-{NUM}-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf=conf, nota=nota, integra=integra, ficha=ficha or f"ARG-{NUM}-ARM-{i:03d}", fuentes=fuentes)
    if nd: d["nd"] = nd
    return d
def aparte(a): return "EVENTO ANTERIOR" in a["fecha_txt"] or "SIN SUMAR" in a["fecha_txt"]
# Ningún comunicado leído dentro de la ventana trae armamento con cifra.
ARM = []
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-174-017", "Estado de México", "Tlalnepantla o autopista México–Querétaro", "4 detenidos", "Infobae 2026/12/17 y El Monitor Edomex 2026/12/17 (titulares) · día solo por resumen"),
 ("ARG-174-004", "Chihuahua", "Ciudad Juárez", "1 detenido", "medios sin fecha en la ruta (Norte Digital, Puente Libre) · solo por resumen"),
 ("ARG-174-001", "Zacatecas", "Villanueva (Tuxtuac)", "2 detenidos, uno lesionado", "Tribuna 2026/12/17 (titular)"),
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
HORAS = 18 + 54 / 60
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
assert TOTV == [0] * 10 and TOTP == [0] * 10 and ARMASV == 0, (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if aparte(a) else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert TOT == [0] * 10 and ARMAS == 0, (TOT, ND)
assert EAPN == 0, EAPN
EAPC = [sum(a["c"][i] for a in ARM if a["integra"] and aparte(a)) for i in (4, 5, 9)]
assert EAPC == [0, 0, 0], EAPC
assert AREG == {}, AREG
assert cnt == {"rojo": 6, "amarillo": 9, "verde": 3}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (10, 9, 1), (MU, HE, CU)
assert DENS == "0,95" and RPH == "0,32", (DENS, RPH)
assert (NAP, NFR, NRET) == (5, 0, 9), (NAP, NFR, NRET)
assert len(ENT) == 9 and len(ENT_ROJO) == 4, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 3, "Noreste": 1, "Occidente": 2, "Centro": 0, "Golfo": 0, "Sureste": 0}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-17" <= x["fecha"] <= "2026-12-18", x["id"]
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
def svg(k, w=14):
    return f'<svg class="ico" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-2px;flex:none;">{_P[k]}</svg>'
TIPO_TXT = {"homicidio": "Homicidio", "autoridad": "Agresión a autoridad", "hallazgo": "Hallazgo de cuerpos", "agresion": "Agresión armada", "detencion": "Detención", "rescate": "Localización de víctimas", "explosivo": "Ataque con explosivos", "laboratorio": "Laboratorio clandestino", "aseguramiento": "Aseguramiento de droga"}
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 11:25 del 17; si se confirma, pasa a ARGOS 173")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 11:25 del 17, pasa a ARGOS 173")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 11:25 del 17, pasa a ARGOS 173")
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
            "hecho": f'{a["mun"]}, {a["ent"]}: {c[0]} cortas, {c[1]} largas, {c[2]} sin categoría, {c[3]} especial, {c[4]} cartuchos, {c[5]} cargadores, {c[6]} granadas, {c[7]} AEI, {c[8]} explosivos, {c[9]} detenidos. {a["corp"]}. {a["nota"]}. Ficha: {a["ficha"]}. Confianza {a["conf"]}',
            "fuentes": a["fuentes"], "confianza": a["conf"], **(dict(fecha=a["fecha"], hora="publicación; día del hecho no publicado") if "día no publicado" in a["fecha_txt"] else dict(fecha=a["fecha"], hora=a["hora"]))}




# ================================================================= PÁGINAS
tpl = open(sys.argv[1], encoding="utf-8").read()
head = tpl[:tpl.index("<body>") + len("<body>")] + "\n"
head = head.replace("<title>ARGOS 173 — Reporte Nacional de Seguridad — 2026-12-17</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA SSP Y A LA MESA ESTATAL DE ZACATECAS EL PARTE OFICIAL DE LA AGRESIÓN Y LA SITUACIÓN JURÍDICA DE LOS DETENIDOS</b> (ARG-174-001).
      <br><b>2. SOLICITE A LA FISCALÍA DE SINALOA EL ESTATUS DE BÚSQUEDA DE LAS PERSONAS PRIVADAS DE LA LIBERTAD</b> (ARG-174-003).
      <br><b>3. SOLICITE A LA FISCALÍA DE GUANAJUATO LOS PARTES Y EL ESTADO DE LOS HERIDOS</b> (ARG-174-005, -006).
      <br><b>4. SOLICITE A LA FISCALÍA DE CHIHUAHUA LA HORA DEL ATAQUE Y LA CONFIRMACIÓN DE LA DETENCIÓN</b> (ARG-174-004).
      <br><b>5. SOLICITE A LA MARINA Y A LA FGR EL DÍA DE LA ACCIÓN Y LA CARPETA DEL LABORATORIO</b> (ARG-174-016).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-17", "2026-12-18")}
assert DIA == {"2026-12-17": 18, "2026-12-18": 0}, DIA
DETF = {"018": 1}  # detenidos con boletín leído en fichas sin renglón de armamento; Villanueva 2, Juárez 1 y Edomex 4: solo por medios, aparte
NDETF = sum(DETF.values())
assert NDETF == 1
DETVENT = TOTV[9] + NDETF
assert DETVENT == 1, DETVENT
# sensibilidad: hechos con cláusula de retiro (cálculo propio)
SR_AP = ("001", "004", "007", "009", "011")  # publicados el 17 sin hora fijada frente a las 11:25
SR_D = ("015", "017")  # día solo por resumen
SR_P = ("016", "018")  # día de la acción no publicado, sin víctimas
def sm(ids, k): return sum(byid0[f"ARG-{NUM}-{i}"][k] for i in ids)
byid0 = {e["id"]: e for e in E}
assert (sm(SR_AP, "mu"), sm(SR_AP, "he"), sm(SR_D, "mu"), sm(SR_D, "cu"), sm(SR_P, "mu") + sm(SR_P, "he")) == (3, 4, 0, 1, 0)
RAP = sum(1 for i in SR_AP if byid0[f"ARG-{NUM}-{i}"]["color"] == "rojo")
RD = sum(1 for i in SR_D if byid0[f"ARG-{NUM}-{i}"]["color"] == "rojo")
assert (RAP, RD) == (2, 0)
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Guanajuato (2) · Sinaloa (2) · Chihuahua · Zacatecas"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (3) · Guanajuato (2) · Chihuahua · Jalisco · Puebla · Veracruz"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "Estado de México · Oaxaca · Sinaloa"),
 ptile("muertos", "Muertos por agresión", MU, "10 hechos con 1 muerto cada uno: Culiacán 2, Juárez 2, Dolores Hidalgo 2, Valle de Santiago, Salamanca, Acayucan y Mazatlán; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Toledo Corro 3 · San Ramón 2 · Burócrata, plaza de Juárez, Lindavista y Avenida Sur, 1 cada uno; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Tala 1, hallazgo del 16 solo por resumen"),
 ptile("armas", "Armas aseguradas", ARMASV, "ninguna cifra de autoridad leída en ventana"),
 ptile("detenidos", "Detenidos", DETVENT, f"{NDETF} con boletín leído (Tehuantepec) · aparte, sin sumar, solo por medios: Estado de México 4, Villanueva 2, Juárez 1 · cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, f"Oaxaca 1 · Yucatán 1, con comunicado leído · {NPERS} personas"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>17-dic 11:25 → 18-dic 06:19 CDMX</b> (<b>{DUR}</b>) · jue 17 (desde 11:25; 12 h 35) · vie 18 (hasta 06:19; 6 h 19) · por fecha asignada: jue 17 <b>{DIA["2026-12-17"]}</b> · vie 18 <b>{DIA["2026-12-18"]}</b>; reparto, <b>cálculo propio</b> · sin recuperaciones de la ventana de 173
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
    <b>Sensibilidad de los totales</b> (cálculo propio): si se retiran los publicados el jue 17 sin hora fijada frente a las 11:25 (ARG-174-001, -004, -007, -009, -011): rojos {cnt["rojo"]} → {cnt["rojo"] - RAP}, muertos {MU} → {MU - sm(SR_AP, "mu")}, heridos {HE} → {HE - sm(SR_AP, "he")} · si además el hallazgo de Tala (ARG-174-015, día solo por resumen): cuerpos {CU} → {CU - sm(SR_D, "cu")} · los verdes con día no publicado o por resumen (ARG-174-016 a -018) no tienen víctimas · si el ataque de Villanueva no fue en patrullaje (ARG-174-001, por sí solo): rojos {cnt["rojo"]} → {cnt["rojo"] - 1}, y el hecho pasa a 🟡.
    <br><b>Vistos, fuera de totales</b>: <b>Zamora</b>, incendio en un anexo, 2 muertos y luego 3 (Marmor y Changoonga 2026/12/17), ~08:45 del 17 solo por resumen, ventana de 173; causa no informada por autoridad (la Fiscalía investiga un posible motín y su relación con el ataque al dueño del 16) · <b>Mazatlán</b>, Santa Teresa, 1 mujer muerta (sin fecha en la ruta) · <b>Mazatlán</b>, Playa Azul, 2 armados detenidos por militares tras disparar contra una casa y un auto (fuente única; mañana del 17 por resumen) · <b>Mazatlán</b>, Demetrio Vallejo, vehículo baleado sin víctimas · <b>Mexicali</b>, joven junto a una camioneta incendiada (Proyecto Puente 2026/12/17; día no fijado) · <b>Valle de Santiago</b>, Ranchos Unidos (hecho del 16) · <b>Guadalajara</b>, Villa Guerrero (16 o antes, sin ruta) · <b>Cancún</b>, Las Pencas (16-dic, ventana de 173) · <b>Barra de Copalita</b> y <b>Pinotepa</b> (16 o antes) · <b>Tecolutla</b>, 1 detenido (veracruz.gob.mx 2026/12/17; armas contradichas por resumen) · <b>Chetumal</b>, detención sin hora, posible duplicado · <b>Valle de Santiago</b>, Cahuageo: boletín estatal del 17 sobre 9 detenidos y 12 armas, ya publicado como ARG-170-ARM-006 · <b>Operación Gusano Blanco</b>: 3 órdenes de aprehensión cumplimentadas en prisión contra dos presuntos líderes (Semar, 17-dic 15:09, leído; día no publicado; sin ficha previa).
    <br><b>Seguimientos</b>: <b>Oteapan</b> (ARG-173-001): 3 muertos confirmados; heridos 2 o 3, sin arbitrar · <b>Villa Unión</b> (ARG-173-005): un medio eleva el hallazgo a 8 restos (Línea Directa 2026-12-17), sin cifra de autoridad · <b>La Salada</b> (ARG-173-006): sin cifra oficial de cuerpos · <b>carretera 307</b> (ARG-173-013): el herido queda sostenido por ruta fechada (Noticias Playa del Carmen 2026/12/16); la reserva se cierra · <b>Naranjos</b> (ARG-173-024): captura no posterior al 16 · <b>Villa Juárez</b> y <b>Los Cromos</b>: sin novedad.
    <br><code>FE DE ERRATAS — ARGOS 173</code>: ninguna. Las cláusulas de 173 siguen abiertas sin ancla horaria por titular o comunicado; las horas que ahora da el resumen van al archivo de fuentes.
  </p>
'''

byid = {e["id"]: e for e in E}
GRUPOS = [(1, 2, 3), (4, 5, 6), (7, 8, 9, 10, 11), (12, 13, 14, 15), (16, 17, 18)]
COS = ["\n".join(ficha(byid[f"ARG-{NUM}-{i:03d}"]) for i in g) for g in GRUPOS]
assert sorted(re.findall(r'id="(ARG-174-0\d\d)"', "".join(COS))) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
assert TOTP == [0] * 10  # ningún renglón aparte en este corte
tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), "ninguna con cifra de autoridad"),
 tile(1, "Armas largas", tvp(1), "ninguna con cifra de autoridad"),
 tile(2, "Sin categoría", tvp(2), "ninguna"),
 tile(3, "Cartuchos", fmt(TOTV[4]), "ninguno"),
 tile(4, "Cargadores", tvp(5), "ninguno"),
 tile(5, "Granadas", tvp(6), "ninguna"),
 tile(6, "AEI", tvp(7), "ninguno"),
 tile(7, "Explosivos", tvp(8), "ninguno"),
 tile(8, "Armamento especial", tvp(3), "ninguno"),
 tile(9, "Detenidos", tvp(9), "en evento con aseguramiento"),
])

assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · <b>ningún renglón integrable</b>: ninguna cifra de armamento de autoridad leída en su portal dentro de la ventana · <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code> en lo leído · cifras de medios, en la tabla aparte.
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
    <b>Fuente</b>: comunicados leídos en ventana sin armamento con cifra: Cosalá (Marina, SSPC y FGR, 17-dic 14:13) y Operación Gusano Blanco (Semar, 17-dic 15:09) · FGEO 3,083 a 3,085, FGE Guerrero, FGE Yucatán, SSP Zacatecas y FGE Coahuila: sin aseguramientos con cifra · Defensa: sin comunicado en ventana.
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
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · <b>pena acumulada</b>: {PENA_M // 12} años, {NPERS} personas distintas, sin penas concurrentes (cálculo propio) · multa con monto: 178,000 pesos (ARG-174-SEN-001) · reparación con monto: ninguna publicada.</p>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Entidad · Autoridad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Quién la publica</th></tr></thead>
    <tbody>
{senmed}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;"><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code> · nombres: no se reproducen.</p>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>No</b>: sin consulta documentada al portal de la FGR</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>18 de 32</b>: <b>4 por lectura directa</b> del portal (Oaxaca, Guerrero, Yucatán, Coahuila) y <b>14 por buscador</b> (BC, BCS, Son, Dgo, NL, Tamps, SLP, Zac, Ags, Gto, Ver, Tab, QRoo, Chis); Sonora y Nuevo León sin boletines legibles en el dominio</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>2</b> con comunicado leído: Oaxaca (1) · Yucatán (1, con 2 sentenciados)</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>2</b>: Guerrero · Coahuila</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>14</b>, las revisadas por buscador · NL y Ags dieron resultado no integrable (tabla de arriba)</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>10</b>: Sin · Jal, Nay, Mich · Edomex, Hgo, Pue, Qro, Tlax · Camp</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — sentencias</td><td><b>4</b>: Chih (sin respuesta) · CDMX, Mor y Col (403 del proxy del entorno)</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Defensa, Semar), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code> · <b>403 del proxy del entorno</b>: Morelos, Colima, Tamaulipas, Aguascalientes, CDMX, <code>boletines.guanajuato.gob.mx</code> · <b>403 del propio sitio</b>: <code>fiscalianl.gob.mx</code>, API de <code>ssp.michoacan.gob.mx</code> · <b>sin respuesta</b>: <code>fiscalia.chihuahua.gob.mx</code> · Nuevo León, Tamaulipas y Aguascalientes, revisadas por buscador (cuentan entre las 18)</td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: barrido por día (jue 17 desde las 11:25 y vie 18 hasta las 06:19) de los seis equipos y verificación de cada rojo por el coordinador · <b>armamento</b>: <b>17 de 32</b>: <b>5 por lectura directa</b> (Oax, Gro, Yuc, Coah, Zac) y <b>12 por buscador</b> (BCS, SLP, Ags, Mich, CDMX, Pue, Qro, Mor, Ver, Tab, Chis, Camp), de ellas Ags y Mor solo por medios · <code>NO REVISADA</code> (13): BC, Son, Sin, Dgo, NL, Tamps, Jal, Col, Nay, Edomex, Hgo, Tlax, QRoo; los comunicados federales leídos cubren Sinaloa · <code>PORTAL NO DISPONIBLE</code> (2): Chih; Gto (<code>boletines.guanajuato.gob.mx</code>, 403 del proxy)</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 2 fichas (18 en total) y en las 2 sentencias</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel elevado</b>, con el alto impacto concentrado en Culiacán y en el eje Valle de Santiago–Dolores Hidalgo: agresión a policías en patrullaje (ARG-174-001), privación de la libertad (-003) y ataques con muerto y herido (-002, -004, -005, -006).
      <br><b>2.</b> <b>Presión continua en las mismas plazas</b>: la violencia operativa se superpone al alto impacto en Culiacán, Juárez y Dolores Hidalgo (ARG-174-007, -010, -011, -013).
      <br><b>3.</b> <b>Ningún rojo tiene detenido con fuente institucional</b>; la respuesta institucional leída no se vincula con los rojos (ARG-174-016, -018).
      <br><b>4.</b> <b>Tuxtuac, punto de reincidencia</b>: la agresión a policías sigue a un hallazgo de restos en camionetas calcinadas y a un aseguramiento con granadas en la misma comunidad entre el 6 y el 17-dic (ARG-174-001; ARG-167-001, edición del 6-dic; ARG-172-ARM-007, día no publicado).
      <br><b>5.</b> <code>TOTALES NO COMPARABLES CON 173: VENTANA DE 18 H 54 MIN FRENTE A 70 H 53 MIN. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. CULIACÁN: OCUPANTES DE VEHÍCULOS Y NEGOCIOS DE COMIDA COMO BLANCO, CON SUSTRACCIÓN DE TRABAJADORES</b> (ARG-174-002, -003, -010). Línea: <b>vigilar taquerías y comercios de horario nocturno en el oriente de la ciudad</b>.
      <br><b>2. DOLORES HIDALGO: DOS ATAQUES A BALAZOS EL MISMO DÍA</b> (ARG-174-006, -007). Línea: <b>solicitar a la Fiscalía de Guanajuato el cotejo balístico entre los dos ataques</b>.
      <br><b>3. HERIDOS EN ESPACIOS CON AFLUENCIA: TIANGUIS, PLAZA COMERCIAL Y TAQUERÍA</b> (ARG-174-004, -011, -014). Línea: <b>reforzar la vigilancia de espacios comerciales durante la temporada decembrina</b>.
      <br><b>4. LABORATORIO CON TONELADAS DE METANFETAMINA EN PROCESO EN COSALÁ, SIN DETENIDOS</b> (ARG-174-016). Línea: <b>solicitar el rastreo del origen del ácido clorhídrico asegurado</b>.
      <br><b>5. LAS SENTENCIAS LEÍDAS SON POR VIOLACIÓN Y ROBO; NINGUNA POR HOMICIDIO NI DELINCUENCIA ORGANIZADA</b> (ARG-174-SEN-001, -002). Línea: <b>vigilar la brecha entre las detenciones de alto impacto y su llegada a sentencia</b>.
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
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO", COS[0])
 + page("CRIMEN ORGANIZADO (II) — ALTO IMPACTO", COS[1])
 + page("CRIMEN ORGANIZADO (III) — VIOLENCIA OPERATIVA", COS[2])
 + page("CRIMEN ORGANIZADO (IV) — VIOLENCIA OPERATIVA", COS[3])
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
# la ventana de 174 toca dos fechas de calendario (17 y 18-dic); la plantilla de 173 trae 4
assert script.count("WINDOW_DAYS = 4;") == 1
script = script.replace("WINDOW_DAYS = 4;", "WINDOW_DAYS = 2;")
assert script.count("WINDOW_DAYS = 2;") == 1 and "WINDOW_DAYS = 4;" not in script
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
