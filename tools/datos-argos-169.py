# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 169.
Uso: python3 tools/datos-argos-169.py reports/argos-2026-12-09.html reports/argos-2026-12-10.html
Ventana: mié 9-dic 06:29 → jue 10-dic 06:22 CDMX (23 h 53 min; mié 9 · jue 10). Archivo: argos-2026-12-10.html.
La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM) desde la primera vuelta."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "169", "2026-12-10", "06:22"
CONSULTA = "2026-12-10, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "23 h 53 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 06:29 DEL 9, ES DE LA VENTANA DE ARGOS 168 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 06:29 DEL 9, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 06:29 DEL 9, SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
BF8 = "gob.mx/sspc, «El Gabinete de Seguridad… informa acciones relevantes del 8 de diciembre de 2026», publicado el 9-dic 10:28 (leído)"
DEFA = "gob.mx/defensa, «La Guardia Nacional y el Ejército Mexicano detuvieron a 10 integrantes del “Cártel Jalisco Nueva Generación”…» (Apatzingán), 9-dic 10:22 (leído)"
SEMA = "gob.mx/semar, «Marina, SSPC y FGR detienen a tres personas posiblemente vinculadas con operaciones financieras irregulares», 9-dic 16:52 (leído)"
FG57 = "portal.fgeo.gob.mx, boletín 3,057 («Los Santos»), 9-dic 12:11 (leído)"
FG56 = "portal.fgeo.gob.mx, boletín 3,056 («El Alacrán», Tlaxiaco), 9-dic 08:00 (leído)"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None):
    return dict(id=f"ARG-169-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=0, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

E = [
 # ======================= ROJOS
 ev(1, "rojo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (campo El Diez, inmediaciones del Piggy Back)", "2026-12-09",
    "miércoles 9, por ruta; «noche del miércoles» (solo por resumen)", "MIÉ 9-DIC, POR RUTA",
    "miércoles 9-dic, por ruta; hora solo por resumen",
    "SINALOA · CULIACÁN — AGREDEN A BALAZOS A MILITARES; UN MENOR DE SEIS AÑOS ENTRE LOS HERIDOS",
    "Culiacán · <code>CAMPO EL DIEZ / PIGGY BACK</code> · miércoles 9-DIC, por ruta (Los Noticieristas 2026/12/9: «Agresión a militares desató enfrentamiento en Culiacán: SSPE»; Línea Directa 2026-12-09: «Enfrentamiento entre militares y armados deja dos agresores heridos en el Piggy Back, Culiacán»); Luz Noticias 2026-12-10: «…deja cinco heridos…» · noche " + PR + " · " + AP + " · " + RET + " · militares agredidos (titular, SSPE citada); en recorrido preventivo, desde una camioneta " + PR + " (🔴 ataque contra autoridades con civiles heridos) · <b>al menos 2 civiles heridos</b>, entre ellos un menor de seis años: 4 o 5 heridos por titular, 2 de ellos agresores (cálculo propio) · <b>2 detenidos</b> (titular de Línea Directa) · armas y vehículo asegurados " + CND,
    "<b>Militares agredidos</b>; menor de 6 años herido", ["Los Noticieristas (2026/12/9)", "Línea Directa (2026-12-09)"], R=5, he=2, hk=30, impacto="grande",
    campo="cifra de heridos y detenidos contradicha; SSPE solo citada por medios",
    desl="Sin ficha previa en el campo El Diez; Extraoficial («Confirma SSP 20 rescatados en un taller del Piggy Back») es de 2025. Cafenegro, Sinaloa Hoy y Extraoficial, sin fecha en la ruta: mismo hecho. La detención en flagrancia (2, por un titular) no abre ficha verde: son agresores heridos del mismo hecho y la cifra no tiene segunda fuente. «1 arma larga y 1 motocicleta» es de otro hecho (Los Noticieristas, julio de 2026): no se usa."),
 ev(2, "rojo", "MX-GRO", "Sureste", "Guerrero", "Cuajinicuilapa (El Terrero)", "2026-12-09",
    "publicado el miércoles 9, por ruta; ~06:00 (solo por resumen)", "PUBL. MIÉ 9-DIC, POR RUTA",
    "publicado el miércoles 9-dic, por ruta; hora solo por resumen",
    "GUERRERO · CUAJINICUILAPA — ASESINAN A UN EXDIRECTOR DE SEGURIDAD PÚBLICA Y A OTRO HOMBRE DENTRO DE UNA CAMIONETA",
    "Cuajinicuilapa · <code>EL TERRERO</code> · publicado el miércoles 9-DIC, por ruta (Heraldo de México 2026/12/9: «Asesinan a exmando policiaco y a otros cinco hombres en Guerrero») · «Asesinan a exdirector de Policía de Cuajinicuilapa y a otro hombre en Guerrero» (Azteca Guerrero, titular) · ~06:00 " + PR + " · " + AP + " · " + RET + " · <b>2 hombres muertos</b>, uno de ellos exdirector de Seguridad Pública municipal, por titular (🔴 homicidio múltiple) · " + NOD,
    "<b>2 muertos</b>, entre ellos un exmando policial", ["Heraldo de México (2026/12/9)"], N=1, R=4, mu=2, hk=29, impacto="mediano",
    nac="Heraldo de México", campo="hora solo por resumen, cercana a la apertura; ninguna fuente institucional",
    desl="ARG-138-REC-001 (Cuajinicuilapa, octubre): otro hecho. Quadratín Guerrero, Meganoticias y El Sol de Acapulco, sin fecha en la ruta: mismo hecho. El titular del Heraldo agrupa este hecho y ARG-169-003."),
 ev(3, "rojo", "MX-GRO", "Sureste", "Guerrero", "Benito Juárez (Costa Grande; San Jerónimo, Llano Real o Paso Real)", "2026-12-09",
    "publicado el miércoles 9, por ruta; ~12:30 (solo por resumen)", "PUBL. MIÉ 9-DIC, POR RUTA",
    "publicado el miércoles 9-dic, por ruta; día del hallazgo no fijado",
    "GUERRERO · BENITO JUÁREZ — HALLAN CUATRO CUERPOS CALCINADOS DENTRO DE UN VEHÍCULO BALEADO EN LA COSTA GRANDE",
    "Benito Juárez · <code>COSTA GRANDE</code>, localidad contradicha: San Jerónimo (Azteca Guerrero y SurAcapulco, titular), Llano Real (Meganoticias, titular) o Paso Real (resumen del Heraldo) · publicado el miércoles 9-DIC, por ruta (Heraldo de México 2026/12/9, «…y a otros cinco hombres en Guerrero») · «Hallan cuatro cuerpos calcinados dentro de un vehículo baleado en la Costa Grande de Guerrero» (Bajo Palabra, titular) · ~12:30 " + PR + " · " + AP + " · " + RET + " · <b>4 cuerpos calcinados</b>, por titular (🔴 hallazgo múltiple con signos de violencia) · " + NOD,
    "<b>4 cuerpos</b> calcinados en un vehículo baleado", ["Heraldo de México (2026/12/9)"], N=2, R=3, cu=4, hk=28, impacto="grande",
    nac="Heraldo de México", campo="día del hallazgo y localidad no fijados; ninguna fuente institucional",
    desl="Sin ficha previa en San Jerónimo, Llano Real ni Paso Real; el titular de Bajo Palabra no nombra localidad; las fichas con «calcinados» del índice (ARG-125-003, ARG-133-REC-006) son otros hechos. SurAcapulco, sin fecha en la ruta: mismo hecho."),
 ev(4, "rojo", "MX-JAL", "Occidente", "Jalisco", "Zapopan (col. Brisas de la Primavera)", "2026-12-09",
    "miércoles 9, por ruta; «esta mañana» (solo por resumen)", "MIÉ 9-DIC, POR RUTA",
    "miércoles 9-dic, por ruta; hora solo por resumen",
    "JALISCO · ZAPOPAN — HALLAN DOS CUERPOS EMBOLSADOS Y CON HUELLAS DE VIOLENCIA EN BRISAS DE LA PRIMAVERA",
    "Zapopan · <code>BRISAS DE LA PRIMAVERA</code> · miércoles 9-DIC, por ruta (Informador 20261209: «Seguridad en Jalisco: Hallan dos cuerpos embolsados y con huellas de violencia en Brisas de la Primavera, Zapopan») · «Localizan dos cuerpos embolsados en Zapopan» (Milenio, titular) · mañana " + PR + " · " + AP + " · " + RET + " · <b>2 hombres hallados</b>, embolsados y con huellas de violencia, por titular (🔴 hallazgo múltiple con signos de violencia) · " + NOD,
    "<b>2 cuerpos</b> embolsados con huellas de violencia", ["Informador (20261209)"], N=2, R=1, cu=2, hk=27, impacto="mediano",
    nac="Milenio · N+", campo="hora solo por resumen; ninguna fuente institucional",
    desl="Sin ficha previa en Brisas de la Primavera en la serie reciente; las fosas de 2023 en la misma colonia (Informador 20231130) son otro hecho. N+ («…en las faldas del bosque La Primavera»), sin fecha en la ruta: mismo hecho."),
 # ======================= AMARILLOS
 ev(5, "amarillo", "MX-OAX", "Sureste", "Oaxaca", "San Andrés Niño, San Juan Lachigalla (Sierra Sur)", "2026-12-09",
    "«este 9 de diciembre» (comunicado); hora no publicada", "MIÉ 9-DIC, COMUNICADO",
    "miércoles 9-dic, por comunicado; hora no publicada",
    "OAXACA · SAN JUAN LACHIGALLA — UN IMPLICADO ABRE FUEGO CONTRA LOS AGENTES DURANTE LOS CATEOS CONTRA «LOS SANTOS»",
    "San Andrés Niño, San Juan Lachigalla · <code>CINCO CATEOS</code> · miércoles 9-DIC, boletín FGEO 3,057 («este 9 de diciembre», leído) · " + AP + " · " + RET + " · uno de los implicados «abrió fuego contra los elementos aprehensores» (comunicado) (🟡 resistencia armada a una acción de la autoridad) · sin agentes lesionados " + PR + " · detenciones en ARG-169-012",
    "<b>Fuego contra agentes</b> en un cateo; sin lesionados", [FG57.split(",")[0] + " 3,057 (9-dic 12:11)", "Rioaxaca (2026/12/09)"], I=1, N=1, R=2, hk=20,
    conf="★★★★☆", inst="FGEO (boletín leído)", nac="SDP Noticias", campo="hora no publicada; lesionados solo por resumen",
    desl="Sin ficha previa del operativo. El Imparcial de Oaxaca («¡A balazos enfrentaron a las autoridades!…») y La Nigua, sin fecha en la ruta: mismo hecho. «Cateo y balacera en Ejutla, tres detenidos» (El Imparcial): otro caso, anterior."),
 ev(6, "amarillo", "MX-VER", "Golfo", "Veracruz", "Acayucan (col. Villalta)", "2026-12-09",
    "miércoles 9, por ruta; tarde (solo por resumen)", "MIÉ 9-DIC, POR RUTA", "miércoles 9-dic, por ruta; hora solo por resumen",
    "VERACRUZ · ACAYUCAN — ASESINAN A UN MOTOREPARTIDOR EN LA COLONIA VILLALTA",
    "Acayucan · <code>COL. VILLALTA</code> · miércoles 9-DIC, por ruta (Diario del Istmo 20261209: «Continúa la violencia en Acayucan; sicarios asesinan a motorepartidor en la colonia Villalta»; Golpe Político 2026/12/09) · tarde " + PR + " · " + AP + " · " + RET + " · <b>1 repartidor muerto</b>, por titular (🟡 homicidio doloso único) · dos agresores en motocicleta " + PR + " · " + NOD,
    "<b>1 muerto</b>, repartidor en motocicleta", ["Diario del Istmo (20261209)", "Golpe Político (2026/12/09)"], R=2, mu=1, hk=14,
    desl="Sin ficha previa en la col. Villalta; ARG-164-ARM-002 (Acayucan, Marte): otro hecho."),
 ev(7, "amarillo", "MX-CMX", "Centro", "Ciudad de México", "Azcapotzalco (San Miguel Amantla)", "2026-12-09",
    "miércoles 9, por ruta; poco antes de las 17:00 (solo por resumen)", "MIÉ 9-DIC, POR RUTA", "miércoles 9-dic, por ruta; hora solo por resumen",
    "CIUDAD DE MÉXICO · AZCAPOTZALCO — BALACERA FRENTE A UNA ESCUELA PRIMARIA EN SAN MIGUEL AMANTLA",
    "Azcapotzalco · <code>SAN MIGUEL AMANTLA</code>, frente a una primaria · miércoles 9-DIC, por ruta (Heraldo de México 2026/12/9: «…deja a un joven de 20 años herido»; N+ «hoy miércoles 9 de diciembre»); Infobae 2026/12/10: «El saldo que dejó la balacera frente a una escuela primaria en Azcapotzalco» · poco antes de las 17:00 " + PR + " · " + AP + " · " + RET + " · <b>1 joven herido</b>, 20 años, por titular; «al menos 2 lesionados» (Diario de México, solo en la ruta) (🟡 incidente armado focalizado) · 7 casquillos " + PR + " · " + NOD,
    "<b>1 herido</b> en una balacera frente a una primaria", ["Heraldo de México (2026/12/9)", "Infobae (2026/12/10)"], N=5, R=1, he=1, hk=13, nac="Heraldo de México · Infobae · N+ · Excélsior",
    campo="hora solo por resumen; número de heridos contradicho; ninguna fuente institucional",
    desl="Sin ficha previa en San Miguel Amantla. TV Azteca, sin fecha en la ruta: mismo hecho."),
 ev(8, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Francisco Villa; colonia contradicha)", "2026-12-09",
    "miércoles 9, por ruta; tarde (solo por resumen)", "MIÉ 9-DIC, POR RUTA", "miércoles 9-dic, por ruta; hora solo por resumen",
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UNA MUJER EN UNA BODEGA ABANDONADA DE LA COLONIA FRANCISCO VILLA",
    "Mazatlán · <code>COL. FRANCISCO VILLA</code> (Línea Directa; fracc. Reforma según Noroeste, Jardines del Toreo según Sinaloa Hoy) · miércoles 9-DIC, por ruta (Línea Directa 2026-12-09: «María es asesinada a balazos en una bodega abandonada en la colonia Francisco Villa en Mazatlán») · «Matan a mujer en comercio abandonado de Mazatlán» (Quadratín Sinaloa, titular) · tarde " + PR + " · " + AP + " · " + RET + " · <b>1 mujer muerta</b>, por titular; 42 años " + PR + " (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerta</b>, mujer, en una bodega abandonada", ["Línea Directa (2026-12-09)"], N=1, R=2, mu=1, hk=12, nac="El Universal",
    desl="ARG-162-005 (Francisco Villa de Culiacán): otro municipio. El Universal, sin fecha en la ruta: mismo hecho."),
 ev(9, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (Pradera Dorada Dos y col. San Antonio)", "2026-12-09",
    "miércoles 9, por ruta; tarde (solo por resumen)", "MIÉ 9-DIC, POR RUTA", "miércoles 9-dic, por ruta; hora solo por resumen",
    "SINALOA · MAZATLÁN — DOS ATAQUES A BALAZOS EN COLONIAS DISTINTAS DEJAN UNA MUJER Y UN HOMBRE HERIDOS",
    "Mazatlán · <code>PRADERA DORADA DOS · SAN ANTONIO</code> " + PR + " · miércoles 9-DIC, por ruta (Línea Directa 2026-12-09: «… quedan heridos en ataques a balazos en diferentes colonias de Mazatlán»); Noroeste, sin fecha en la ruta: «…dos personas resultan heridas» · tarde " + PR + " · " + AP + " · " + RET + " · <b>2 heridos</b>, por titular, uno en cada ataque " + PR + " (🟡 incidentes armados focalizados) · " + NOD,
    "<b>2 heridos</b> en dos ataques", ["Línea Directa (2026-12-09)"], R=2, he=2, hk=11,
    campo="colonias y sexo de las víctimas solo por resumen; ninguna fuente institucional", desl="Una sola fuente con fecha; Noroeste coincide sin fecha en la ruta. Los dos ataques van en una ficha porque la única fuente los publica juntos. No es ARG-169-011: otro medio, otras colonias (resumen), tarde frente a noche, y aquí una mujer y un hombre."),
 ev(10, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (Infonavit Jabalíes, av. Santa Rosa)", "2026-12-10",
    "publicado el jueves 10, por ruta; «noche del miércoles» (solo por resumen)", "PUBL. JUE 10-DIC, POR RUTA", "publicado el jueves 10-dic, por ruta; hora no fijada",
    "SINALOA · MAZATLÁN — BALEAN UNA VIVIENDA DURANTE LA NOCHE EN EL INFONAVIT JABALÍES",
    "Mazatlán · <code>INFONAVIT JABALÍES</code>, av. Santa Rosa " + PR + " · publicado el jueves 10-DIC, por ruta (Los Noticieristas 2026/12/10: «Balean vivienda durante la noche en el Infonavit Jabalíes de Mazatlán») · noche del miércoles 9 " + PR + " · " + FR + " · vivienda baleada, sin lesionados " + PR + " (🟡 incidente armado focalizado) · " + FU + " · " + NOD,
    "<b>Vivienda baleada</b>; sin lesionados", ["Los Noticieristas (2026/12/10)"], R=1, hk=9, conf="★★☆☆☆",
    campo="fuente única; día solo por resumen",
    desl="FUENTE ÚNICA con fecha. No es ARG-168-019 (artefacto explosivo, av. Insurgentes, 8-dic). Los Noticieristas publica en la misma ruta ARG-169-011: otro sector y otro hecho."),
 ev(11, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (jurisdicción de la col. Jesús Osuna)", "2026-12-10",
    "publicado el jueves 10, por ruta; «noche del miércoles» (solo por resumen)", "PUBL. JUE 10-DIC, POR RUTA", "publicado el jueves 10-dic, por ruta; hora no fijada",
    "SINALOA · MAZATLÁN — BALEAN A UNA MUJER DE 21 AÑOS AL NORTE DEL PUERTO",
    "Mazatlán · <code>COL. JESÚS OSUNA</code> " + PR + " · publicado el jueves 10-DIC, por ruta (Los Noticieristas 2026/12/10: «Balean a mujer de 21 años al norte de Mazatlán») · noche del miércoles 9 " + PR + " · " + FR + " · <b>1 mujer herida</b>, 21 años, por titular (🟡 incidente armado focalizado) · " + FU + " · " + NOD,
    "<b>1 herida</b>, mujer de 21 años", ["Los Noticieristas (2026/12/10)"], R=1, he=1, hk=8, conf="★★☆☆☆",
    campo="fuente única; día solo por resumen",
    desl="FUENTE ÚNICA con fecha. No es ARG-168-012 (mujer de 21 años asesinada en la madrugada del 8): otra víctima, herida, en otro sector. Tampoco ARG-169-009 (Línea Directa, Pradera Dorada Dos y San Antonio, tarde): otro medio, otra colonia y otra franja, ambas solo por resumen."),
 # ======================= VERDES
 ev(12, "verde", "MX-OAX", "Sureste", "Oaxaca", "San Andrés Niño, San Juan Lachigalla (Sierra Sur)", "2026-12-09",
    "«este 9 de diciembre» (comunicado); hora no publicada", "MIÉ 9-DIC, COMUNICADO",
    "miércoles 9-dic, por comunicado; hora no publicada",
    "OAXACA · SAN JUAN LACHIGALLA — FGEO Y FUERZAS FEDERALES DETIENEN A SEIS PRESUNTOS INTEGRANTES DE «LOS SANTOS» Y ASEGURAN OCHO ARMAS",
    "San Andrés Niño, San Juan Lachigalla · boletín FGEO 3,057 («este 9 de diciembre», leído) · " + AP + " · " + RET + " · FGEO, Defensa, Marina, GN y Policía Estatal, cinco cateos · <b>6 hombres detenidos</b>, entre ellos «Compa Maro» (comunicado) · <b>3 armas largas y 5 cortas</b>; cargadores y cartuchos " + CND + " · cobro de piso; la FGEO investiga su participación en el homicidio del agente municipal (ARG-152-004) · agresión del operativo en ARG-169-005",
    "<b>6 detenidos</b>; 8 armas aseguradas", [FG57.split(",")[0] + " 3,057 (9-dic 12:11)", "Rioaxaca (2026/12/09)"], I=1, N=1, R=3, hk=12, impacto="mediano",
    conf="★★★★☆", inst="FGEO (boletín leído)", nac="SDP Noticias", campo="hora no publicada",
    desl="Sin ficha previa del operativo. La Nigua y NVI Noticias repiten el boletín: no son fuentes independientes. Blog del Narco: NO OFICIAL, no se usa."),
 ev(13, "verde", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Santa Teresa)", "2026-12-09",
    "miércoles 9, por ruta; hora no fijada", "MIÉ 9-DIC, POR RUTA", "miércoles 9-dic, por ruta; hora no fijada",
    "SINALOA · MAZATLÁN — DETIENEN A CINCO PERSONAS CON ARMA DE FUEGO EN SANTA TERESA; DOS SON MENORES DE EDAD",
    "Mazatlán · <code>COL. SANTA TERESA</code> · miércoles 9-DIC, por ruta (Luz Noticias 2026-12-09: «En Mazatlán detienen a cinco personas con arma de fuego; hay dos menores de edad entre los detenidos»; Los Noticieristas 2026/12/9: «Detienen a cinco personas por portación de arma de fuego en Mazatlán») · " + AP + " · " + RET + " · <b>5 detenidos</b>, 2 menores de edad, por titular · arma de fuego " + CND + " · Policía de Investigación y Policía Municipal tras aviso al C4 " + PR,
    "<b>5 detenidos</b>, 2 de ellos menores", ["Luz Noticias (2026-12-09)", "Los Noticieristas (2026/12/9)"], R=4, hk=10,
    campo="cantidad de armas no publicada; ninguna fuente institucional",
    desl="ARG-154-005 (Santa Teresa, 17-nov): otro hecho. Noroeste («Detienen a grupo armado en Santa Teresa en Mazatlán») y Meganoticias, sin fecha en la ruta: mismo hecho."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
F = {
 "001": dict(tipo="autoridad", lug="Campo El Diez, inmediaciones del Piggy Back, calles Hidalgo y Costilla y Roberto Laviaga, Culiacán (resumen)", cuando="Mié 9-dic (ruta) · noche (resumen); Luz Noticias publica el 10", vic="Militares sin bajas publicadas · <b>al menos 2 civiles heridos</b>: 4 (Línea Directa) o 5 (Luz Noticias) heridos por titular, menos 2 agresores (cálculo propio) · entre ellos <b>un menor de seis años</b> (titulares; niña o niño, contradicho) · <b>2 agresores heridos</b> (titular)", agr="Civiles armados en una camioneta blanca (resumen) · <b>2 detenidos</b> (titular de Línea Directa)", modus="<b>Disparos contra militares</b> en zona habitada, repelidos (titular: «Agresión a militares desató enfrentamiento»); en recorrido preventivo (resumen)", armas="Armas y un vehículo asegurados (resumen); " + CND, aut="Ejército · SSPE Sinaloa (citada por titular)", rsv="heridos y detenidos sin arbitrar"),
 "002": dict(tipo="homicidio", lug="El Terrero, Cuajinicuilapa, Costa Chica; dentro de una camioneta (resumen)", cuando="Publicado mié 9-dic (ruta) · ~06:00 (resumen): si se confirma, pasa a ARGOS 168", vic="<b>2 hombres muertos</b>: un exdirector de Seguridad Pública de Cuajinicuilapa y su acompañante (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra un exmando policial</b> y su acompañante en un vehículo (titulares y resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora ~06:00 por resumen"),
 "003": dict(tipo="hallazgo", lug="Benito Juárez, Costa Grande; San Jerónimo (titulares de Azteca Guerrero y SurAcapulco), Llano Real (titular de Meganoticias) o Paso Real (resumen del Heraldo)", cuando="Publicado mié 9-dic (ruta) · ~12:30 (resumen); día del hallazgo no fijado", vic="<b>4 hombres calcinados</b> dentro de un vehículo (titulares); sin identificar", agr="No identificados · <b>0 detenidos</b>", modus="<b>Víctimas quemadas dentro de un vehículo con impactos de bala</b> (titular de Bajo Palabra)", armas="Arma de fuego (vehículo baleado, titular); calibre no publicado", aut="FGE Guerrero (resumen)", rsv="localidad contradicha"),
 "004": dict(tipo="hallazgo", lug="Col. Brisas de la Primavera, Zapopan, en el borde del bosque La Primavera (titulares)", cuando="Mié 9-dic (ruta) · mañana; ~8 h de muerte según peritos (resumen)", vic="<b>2 hombres</b>, embolsados y con huellas de violencia (titular); 40 a 45 años (resumen); sin identificar", agr="No identificados · <b>0 detenidos</b>", modus="<b>Cuerpos envueltos en plástico y abandonados</b> en el borde urbano (titulares)", armas="—", aut="Comisaría de Zapopan · FGE Jalisco · IJCF (resumen)", rsv="hora por resumen"),
 "005": dict(tipo="autoridad", lug="San Andrés Niño, San Juan Lachigalla, distrito de Ejutla, Sierra Sur (comunicado)", cuando="Mié 9-dic, «este 9 de diciembre» (comunicado) · hora no publicada", vic="Sin agentes lesionados (resumen)", agr="Uno de los implicados «abrió fuego contra los elementos aprehensores» (comunicado)", modus="<b>Disparos contra los agentes durante un cateo</b> (comunicado)", armas="Ver ARG-169-012", aut="FGEO · Defensa · Marina · GN · Policía Estatal", rsv="hora no publicada"),
 "006": dict(tipo="homicidio", lug="Col. Villalta, Acayucan (titular)", cuando="Mié 9-dic (ruta) · tarde (resumen)", vic="<b>1 motorepartidor muerto</b> (titular); 37 años (resumen)", agr="«Sicarios» (titular); dos en motocicleta (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra un repartidor</b> en la vía pública (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "007": dict(tipo="agresion", lug="San Miguel Amantla, frente a una escuela primaria, Azcapotzalco (titulares)", cuando="Mié 9-dic (ruta) · poco antes de las 17:00 (resumen)", vic="<b>1 joven herido</b>, 20 años (titular); «al menos 2 lesionados» (ruta de Diario de México)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Disparos en la vía pública frente a una escuela</b> (titulares)", armas="Arma de fuego; 7 casquillos (resumen); calibre no publicado", aut="—", rsv="hora por resumen"),
 "008": dict(tipo="homicidio", lug="Bodega abandonada, Rafael Buelna y La Marina, col. Francisco Villa, Mazatlán (resumen)", cuando="Mié 9-dic (ruta) · tarde (resumen)", vic="<b>1 mujer muerta</b>, «María» (titular); 42 años, en situación de calle (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos en un inmueble abandonado</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="colonia contradicha"),
 "009": dict(tipo="agresion", lug="Fracc. Pradera Dorada Dos y col. San Antonio, Mazatlán (resumen)", cuando="Mié 9-dic (ruta) · tarde (resumen)", vic="<b>2 heridos</b> (titular); una mujer y un hombre, uno en cada ataque (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Dos ataques a balazos en colonias distintas</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="colonias por resumen"),
 "010": dict(tipo="agresion", lug="Av. Santa Rosa, Infonavit Jabalíes, Mazatlán (resumen)", cuando="Publicado jue 10-dic (ruta) · noche del mié 9 (resumen)", vic="Sin lesionados (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Disparos contra una vivienda</b> de noche (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="fuente única"),
 "011": dict(tipo="agresion", lug="Jurisdicción de la col. Jesús Osuna, norte de Mazatlán (resumen)", cuando="Publicado jue 10-dic (ruta) · noche del mié 9 (resumen)", vic="<b>1 mujer herida</b>, 21 años (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="fuente única"),
 "012": dict(tipo="detencion", lug="San Andrés Niño, San Juan Lachigalla, distrito de Ejutla, Sierra Sur (comunicado)", cuando="Mié 9-dic, «este 9 de diciembre» (comunicado de las 12:11) · hora no publicada", vic="—", agr="<b>6 hombres detenidos</b> de «Los Santos», entre ellos F. G. S. C., «Compa Maro» (comunicado); cobro de piso (comunicado); marcaban casas con calcomanías de la Santa Muerte (titular de NVI Noticias)", modus="<b>Cinco cateos simultáneos</b> (comunicado)", armas="<b>3 armas largas</b> (2 AR-15, 1 AK-47) y <b>5 cortas</b> (dos de 9 mm, .380, .38 Súper y .22); cargadores y cartuchos " + CND + " (comunicado)", aut="FGEO · Defensa · Marina · GN · Policía Estatal; la FGEO investiga su participación en el homicidio del agente municipal (ARG-152-004)", rsv="hora no publicada"),
 "013": dict(tipo="detencion", lug="Col. Santa Teresa, Mazatlán (titulares)", cuando="Mié 9-dic (ruta) · hora no fijada", vic="—", agr="<b>5 detenidos</b>: 2 menores de edad (titular), 2 hombres y 1 mujer adultos (resumen)", modus="<b>Detención tras aviso al C4</b> (resumen)", armas="Arma de fuego (titular); " + CND, aut="Policía de Investigación Zona Sur · Policía Municipal de Mazatlán (resumen)", rsv="armas sin cantidad"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

# Ninguna sentencia con comunicado leído en el portal de la fiscalía durante la ventana.
SEN = []
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (0, 0)
PENA_M = 0

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
D8 = "mar 8-dic (agregado o comunicado) · " + EAP
D9 = "mié 9-dic (comunicado); hora no publicada · <code>APERTURA</code>"
def A(i, est, reg, ent, mun, c, corp, nota, fecha="2026-12-08", ftxt=D8, nd=None, ficha=None, fuentes=None, color="verde", conf="Medio"):
    d = dict(id=f"ARG-169-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf=conf, nota=nota, integra=True, ficha=ficha or f"ARG-169-ARM-{i:03d}", fuentes=fuentes or [BF8])
    if nd: d["nd"] = nd
    return d
ARM = [
 # --- del corte
 A(1, "MX-OAX", "Sureste", "Oaxaca", "San Juan Lachigalla (San Andrés Niño, 5 cateos)", [5, 3, 0, 0, 0, 0, 0, 0, 0, 6], "FGEO, Defensa, Marina, GN y PE",
   "boletín leído; cargadores y cartuchos sin cantidad (n/d); aseguramiento con disparos contra los agentes (ARG-169-005)", fecha="2026-12-09", ftxt=D9, nd=[4, 5], ficha="ARG-169-012", fuentes=[FG57], color="amarillo"),
 # --- agregado del 8-dic y comunicados del 9-dic (dentro de la ventana): EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE
 A(2, "MX-MIC", "Occidente", "Michoacán", "Apatzingán (El Mirador, campamento)", [0, 10, 0, 0, 1260, 52, 0, 9, 0, 10], "GN, Ejército, Fiscalía y Policía Estatal",
   "agregado y comunicado de la Defensa leídos: se cuenta una vez; 9 AEI y equipo táctico solo en el comunicado; 9 chalecos; sin enfrentamiento publicado", fuentes=[BF8, DEFA], conf="Alto"),
 A(3, "MX-GRO", "Sureste", "Guerrero", "Arcelia y San Miguel Totolapan", [6, 9, 0, 0, 430, 8, 0, 0, 0, 0], "GN, Ejército, SSPC y FGE Guerrero",
   "agregado leído; es el aseguramiento de ARG-168-018, que ARGOS 168 publicó sin cantidad; sus 6 detenidos ya figuran en 168 (0 en el renglón); el agregado añade 1 menor de edad, dato nuevo que no se cuenta"),
 A(4, "MX-CMX", "Centro", "Ciudad de México y Estado de México", "Iztacalco, Venustiano Carranza y Nezahualcóyotl (4 cateos)", [0, 0, 0, 0, 21, 1, 0, 0, 0, 3], "Marina, SSPC y FGR",
   "agregado y comunicado de Marina leídos: se cuenta una vez; sin armas; 42 dosis de metanfetamina", fuentes=[BF8, SEMA]),
 A(5, "MX-OAX", "Sureste", "Oaxaca", "Tlaxiaco", [1, 0, 0, 0, 0, 1, 0, 0, 0, 1], "FGEO",
   "boletín leído; «El Alacrán», orden de aprehensión por homicidio; pistola .40 con un cargador; cartuchos sin cantidad (0 en el renglón)", fuentes=[FG56]),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-169-001", "Sinaloa", "Culiacán (Piggy Back)", "armas y vehículo sin cantidad (" + RES + ") · 2 detenidos (titular)", "SSPE Sinaloa citada por Los Noticieristas, Línea Directa y Luz Noticias; sin comunicado leído"),
 ("ARG-169-013", "Sinaloa", "Mazatlán (Santa Teresa)", "5 detenidos, 2 menores (titulares) · armas: «cinco pistolas» (El Universal, solo en la ruta, sin fecha) o sin cantidad (Meganoticias, resumen), sin arbitrar", "Luz Noticias 2026-12-09 y Los Noticieristas 2026/12/9; sin comunicado de autoridad"),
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
HORAS = 23 + 53 / 60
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
assert TOT == [12, 22, 0, 0, 1711, 62, 0, 9, 0, 20] and ARMAS == 34, (TOT, ND)
assert EAPN == 26, EAPN
assert AREG == {"Sureste": [24, 430, 9, 7], "Occidente": [10, 1260, 52, 10], "Centro": [0, 21, 1, 3]}, AREG
assert cnt == {"rojo": 4, "amarillo": 7, "verde": 2}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (4, 6, 6), (MU, HE, CU)
assert DENS == "0,54" and RPH == "0,17", (DENS, RPH)
assert (NAP, NFR, NRET) == (11, 2, 11), (NAP, NFR, NRET)
assert len(ENT) == 6 and len(ENT_ROJO) == 3, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 1, "Noreste": 0, "Occidente": 1, "Centro": 0, "Golfo": 0, "Sureste": 2}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-169-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-09" <= x["fecha"] <= "2026-12-10", x["id"]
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
    if RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 06:29 del 9, pasa a ARGOS 168")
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
head = head.replace("<title>ARGOS 168 — Reporte Nacional de Seguridad — 2026-12-09</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA DEFENSA Y A LA FISCALÍA DE SINALOA EL PARTE DE LA AGRESIÓN DEL PIGGY BACK: HERIDOS CIVILES, ESTADO DEL MENOR, IDENTIDAD DE LOS DETENIDOS Y ARMAS ASEGURADAS</b> (ARG-169-001).
      <br><b>2. SOLICITE A LA FISCALÍA DE GUERRERO LA HORA DEL ATAQUE DE EL TERRERO Y LA LOCALIDAD E IDENTIDAD DE LAS VÍCTIMAS CALCINADAS DE BENITO JUÁREZ</b> (ARG-169-002, -003).
      <br><b>3. SOLICITE A LA FISCALÍA DE JALISCO Y AL IJCF LA IDENTIFICACIÓN Y LA CAUSA DE MUERTE DE LAS VÍCTIMAS DE BRISAS DE LA PRIMAVERA, Y COTÉJELAS CON EL REGISTRO DE PERSONAS DESAPARECIDAS</b> (ARG-169-004).
      <br><b>4. SOLICITE A LA FISCALÍA DE OAXACA EL COTEJO BALÍSTICO DE LAS ARMAS DE «LOS SANTOS» CON EL HOMICIDIO DEL AGENTE MUNICIPAL DE SAN JUAN LACHIGALLA</b> (ARG-169-012; ARG-152-004).
      <br><b>5. SOLICITE A LA DEFENSA EL PERITAJE DE LOS ARTEFACTOS EXPLOSIVOS DEL CAMPAMENTO DE EL MIRADOR, EN APATZINGÁN: COMPOSICIÓN, INICIACIÓN Y ORIGEN</b> (ARG-169-ARM-002).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-09", "2026-12-10")}
assert DIA == {"2026-12-09": 11, "2026-12-10": 2}, DIA
DETF = {"012": 6, "013": 5}
NDETF = sum(DETF.values())
assert NDETF == 11 and all({e["id"]: e for e in E}[f"ARG-169-{k}"]["color"] == "verde" for k in DETF)
DARM_OTROS = TOT[9] - DETF["012"]  # los 6 de Los Santos están en ficha y en armamento: el resto no tiene ficha
assert DARM_OTROS == 14, DARM_OTROS
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Guerrero (2) · Sinaloa · Jalisco"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (4) · Oaxaca · Veracruz · CDMX"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "capturas en Oaxaca y Mazatlán"),
 ptile("muertos", "Muertos por agresión", MU, "Cuajinicuilapa 2 · Acayucan 1 · Mazatlán 1; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Mazatlán 3 · Culiacán 2, uno menor · Azcapotzalco 1; sin agresores"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Benito Juárez 4 · Zapopan 2; sin causa informada"),
 ptile("armas", "Armas aseguradas", ARMAS, f"cifra de autoridad; {EAPN} de hechos anteriores publicados en la ventana"),
 ptile("detenidos", "Detenidos", NDETF, f"fichas verdes (5 por titulares de medios); {DARM_OTROS} más en armamento; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, "ninguna con comunicado leído"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>9-dic 06:29 → 10-dic 06:22 CDMX</b> (<b>{DUR}</b>) · mié 9 (desde 06:29; 17 h 31) · jue 10 (hasta 06:22; 6 h 22) · por fecha asignada: mié 9 <b>{DIA["2026-12-09"]}</b> · jue 10 <b>{DIA["2026-12-10"]}</b>; reparto, <b>cálculo propio</b> · <b>ninguna recuperación</b>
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
    <b>Detenidos</b>: 6 de ARG-169-012 y 5 de ARG-169-013; los 14 de Apatzingán, Iztacalco–Neza y Tlaxiaco están en armamento, sin ficha · <b>muertos</b>: víctimas que los titulares dan por asesinadas; <b>cuerpos</b>: hallados sin causa de muerte informada · <b>armas</b>: total de la página de armamento
    <br><b>Vistos, fuera de totales</b>: <b>Soteapan, Ver.</b>, dirigente regional de Antorcha Campesina asesinado (Latinus 2026/12/9; «noche del martes» solo por resumen: ventana de 168, sin hora fijada) · <b>Nezahualcóyotl</b>, Ampliación Las Águilas, 4 lesionados, 2 de ellos niños (sin fecha en la ruta) · <b>Puebla</b>, Bosques de San Sebastián, 2 jóvenes muertos en un departamento (sin fecha en la ruta) · <b>Acapulco</b>, 3 muertos en un taller (solo titular, sin nota) · <b>Mazatlán</b>, col. Colosio Sí, 2 heridos y 3 detenidos, y <b>Culiacán</b>, col. Buenos Aires, un hombre sin vida con golpes (rutas del martes 8: ventana de 168) · <b>Culiacán</b>, mujer detenida por extorsión (solo titular) · <b>Tijuana</b>, captura de «El Chocorrol» por desaparición de personas, con cuerpo enterrado en un inmueble (FGE BC citada; fecha de la captura contradicha) · <b>Tarímbaro</b>, El Trébol, comerciante herido y 2 detenidos (sin fecha en la ruta) · <b>Ensenada</b>, «otro cuerpo» en el arroyo El Gallo (El Vigía 2026/12/9): no hallado; {PD} con ARG-168-004.
    <br><code>FE DE ERRATAS — ARGOS 167</code>: <b>se retira ARG-167-001</b> (Villanueva, Zac., Tuxtuac; restos de 3 personas en camionetas calcinadas): <code>DÍA SOLO POR RESUMEN EN TRES EDICIONES</code> · totales de 167 corregidos: hechos 9 → 8, rojos 2 → 1, cuerpos 3 → 0, entidades 5 → 4. <code>FE DE ERRATAS — ARGOS 168</code>: <b>ARG-168-016</b> (Culiacán, Las Glorias): la víctima tenía <b>21 años</b>, por titular (Línea Directa 2026-12-09), no ~25 como se publicó por resumen · <b>Navolato</b> (FGR, tabla de sentencias no integradas de ARGOS 167 y 168): se retira la pena «9 años 9 meses 10 días», solo por resumen en tres ediciones.
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-169-{i:03d}"]) for i in (1, 2, 3, 4, 5, 6, 7))
co2 = "\n".join(ficha(byid[f"ARG-169-{i:03d}"]) for i in (8, 9, 10, 11, 12, 13))
assert sorted(re.findall(r'id="(ARG-169-0\d\d)"', co1 + co2)) == sorted(byid)
assert not R

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
tiles = "\n".join([
 tile(0, "Armas cortas", tv(0), "Arcelia–Totolapan 6 · Los Santos 5 · Tlaxiaco 1"),
 tile(1, "Armas largas", tv(1), "Apatzingán 10 · Arcelia–Totolapan 9 · Los Santos 3"),
 tile(2, "Sin categoría", tv(2), "ninguna"),
 tile(3, "Cartuchos", tv(4, fmt), "mínimo publicado: Los Santos y Tlaxiaco sin cantidad"),
 tile(4, "Cargadores", tv(5), "Apatzingán 52 · Arcelia–Totolapan 8; mínimo publicado"),
 tile(5, "Granadas", tv(6), "ninguna con cifra de autoridad"),
 tile(6, "AEI", tv(7), "Apatzingán: comunicado de la Defensa"),
 tile(7, "Explosivos", tv(8), "ninguno con cifra de autoridad"),
 tile(8, "Armamento especial", tv(3), "ninguno con cifra de autoridad"),
 tile(9, "Detenidos", tv(9), "en eventos con aseguramiento; los de ARG-168-018 no se repiten"),
])

assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · cinco renglones con cifra de autoridad; cuatro son hechos anteriores publicados en la ventana; uno con disparos contra los agentes (Los Santos).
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
    <b>Fuente</b>: agregado del Gabinete de Seguridad publicado el 9-dic 10:28 (acciones del 8), comunicados de la Defensa (9-dic 10:22) y de Marina (9-dic 16:52) y boletines FGEO 3,056 y 3,057, <b>leídos en el portal</b> · <b>Lectura regional</b> (cálculo propio): {REG}.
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
    <br><b>Ya contados en ediciones anteriores, no se suman</b>: Tlaltenango, Tocatic (ARG-165-ARM-001): el agregado federal publica 4 largas y 1,104 cartuchos; se mantiene la cifra de la SSP Zacatecas (5 fusiles, 51 cargadores, «más de mil cartuchos»), leída en su portal · Mazatlán, carretera México 15 (ARG-168-ARM-012): Línea Directa 2026-12-08, mismo hecho · <b>Sin armas</b>: Reynosa 50 kg de marihuana y Culiacán 5,890 l de químicos (agregado del 8) · AICM, más de 48 kg de metanfetamina (SSPC, 9-dic, título).
  </p>
'''

sent = f'''  <div class="conteo">
    <div class="tile cero">{svg("sentencia", 22)}<span class="lbl">Sentencias condenatorias</span><span class="num">{NSEN}</span><span class="sub">ninguna con comunicado leído</span></div>
    <div class="tile cero">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">—</span></div>
    <div class="tile cero">{svg("cuando", 22)}<span class="lbl">Pena acumulada</span><span class="num">0 años</span><span class="sub">sin sentencia integrable</span></div>
    <div class="tile cero">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">n/d</span><span class="sub">sin sentencia integrable</span></div>
    <div class="tile cero">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">0</span><span class="sub">—</span></div>
  </div>
  <p class="muted-note" style="margin:6px 0 0 0;"><code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ninguna fiscalía cuyo portal se leyó publicó sentencia en la ventana (Guerrero, Oaxaca, Yucatán, CDMX y Coahuila).</p>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Tamaulipas</b><br>Ciudad Victoria</td><td>Extorsión agravada, 3 personas · boletín FGJE-508-2026 (9-dic, {RES})</td><td>18 años cada uno (titular de La Verdad, ruta 2026/12; Milenio)</td><td>FGJE Tamaulipas, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code> · <code>fgjtam.gob.mx</code> denegado por el proxy</td><td>No confirmado</td></tr>
      <tr><td><b>Colima</b></td><td>Francisco «N», homicidio en grado de tentativa, abreviado · boletín 4983 («07/12/2026», {RES})</td><td>7 años 9 meses 10 días ({RES})</td><td>FGE Colima, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code> · portal sin respuesta · nota del 7-dic, anterior a la ventana · <code>POSIBLE CASO HOMÓNIMO</code>: la misma pena consta en otros casos de Colima</td><td>No confirmado</td></tr>
      <tr><td><b>Zacatecas</b><br>Tabasco</td><td>Portación de explosivo y cartuchos, 2 personas (NTR, ruta 2026/12; Imagen Zacatecas, sin fecha)</td><td>11 años 8 meses y 3 años 11 meses ({RES})</td><td>FGR, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code> · fecha no fijada</td><td>No confirmado</td></tr>
      <tr><td><b>Jalisco</b><br>Zapopan</td><td>Robo de vehículo (9-dic, {RES}; sin URL)</td><td>no publicada</td><td>FE Jalisco, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code></td><td>No confirmado</td></tr>
      <tr><td colspan="6"><code>HEREDADO — NO REVERIFICADO</code>, sin novedad: Sinaloa, Navolato (FGR; pena <code>CANTIDAD NO DETERMINADA — NO SE INTEGRA AL TOTAL NUMÉRICO</code>; publicada el 6-dic, sin comunicado) · Tabasco, D'Bar (<code>PENA COMPUESTA — REQUIERE REVISIÓN JURÍDICA</code>; sin boletín) · Yucatán, Kanasín (fallo sin pena) · Morelos, boletines 11716 y 11712 (portal denegado; cuerpo no leído) · Durango, Gómez Palacio (<code>POSIBLE CASO HOMÓNIMO — NO INTEGRAR HASTA VALIDACIÓN</code>).</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, por búsqueda dirigida; <code>fgr.org.mx</code> con fallo TLS y <code>gob.mx/fgr</code> sin comunicados recientes: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>24 de 32</b>; lectura directa del portal: Guerrero, Oaxaca, Yucatán, CDMX y Coahuila</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>0</b> con comunicado leído · 4 casos citados sin comunicado leído: Tamaulipas, Colima, Jalisco (solo por resumen) y FGR en Tabasco, Zac. (Zacatecas, sin dominio revisado)</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>5</b>: Guerrero · Oaxaca · Yucatán · CDMX · Coahuila</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>19</b>: BC, BCS, Son · NL, Tamps · Jal, Col, Nay, Mich, Gto, Ags · Pue, Qro, Tlax, Hgo · Ver, Tab · Chis, QRoo — Col y Tamps: portal no disponible, revisadas solo por buscador · Tamps y Jal: caso citado sin comunicado leído (ver tabla de no integradas)</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>7</b>: Sin, Chih, Dgo · SLP, Zac · Edomex · Camp</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — sentencias</td><td><b>1</b>: Morelos (<code>www.fiscaliamorelos.gob.mx</code> denegado por el proxy) · las demás fiscalías con portal caído se revisaron por buscador o figuran como <code>NO REVISADA</code></td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Semar, Defensa, GN), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>fgjcdmx.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code>, <code>ssp.michoacan.gob.mx</code> · <b>denegado por el proxy</b> (403): <code>fgenay.gob.mx</code>, <code>fiscaliasinaloa.mx</code>, <code>veracruz.gob.mx</code>, <code>www.fiscaliamorelos.gob.mx</code>, <code>www.fgjtam.gob.mx</code> · <b>fallo TLS</b>: <code>fiscalia.durango.gob.mx</code>, <code>fgr.org.mx</code>, <code>spsc.campeche.gob.mx</code>, <code>www.veracruz.gob.mx</code> · <b>conexión fallida</b>: <code>comunicacion.fiscaliamichoacan.gob.mx</code>, <code>fgecolima.mx</code>: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: barrido por día (mié 9 y madrugada del 10) de los seis equipos; Sinaloa por cuatro medios; BCS, Son, Chih y Dgo solo con consulta amplia · <b>armamento</b>: lectura directa del agregado federal, Defensa, Semar, FGEO, FGE Guerrero, FGJCDMX, FGE Yucatán, FGE Coahuila, SSP Zacatecas y SSP Michoacán; <b>23 de 32 por dominio oficial o búsqueda dirigida</b> · <code>NO REVISADA</code> por dominio (9): BC, BCS, Son, Sin, Dgo · Pue, Tlax, Hgo, Mor</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 2 fichas (13 en total) y en los 5 renglones de armamento; ningún rojo con comunicado de fiscalía</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Alto impacto en tres entidades</b>: Culiacán, la costa de Guerrero y la zona metropolitana de Guadalajara; ningún rojo en Noreste, Centro ni Golfo.
      <br><b>2.</b> <b>El riesgo se sostiene en hechos consumados sin detención publicada</b>: de los cuatro rojos, solo el de Culiacán registra capturas (2, por titular, sin segunda fuente).
      <br><b>3.</b> <b>Mazatlán reúne la mayor parte de la violencia operativa del corte</b>: la mayoría de los ataques dejó heridos, no muertos.
      <br><b>4.</b> <b>Los cuatro rojos descansan en medios</b>; la respuesta institucional leída en portal es una captura estatal con apoyo federal en Oaxaca y aseguramientos federales de días previos.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES: VENTANA DE 23 H 53 MIN, DOS FECHAS DE CALENDARIO, FRENTE A 51 H 19 MIN DE 168. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. TRES DE LAS CUATRO PERSONAS ATACADAS A BALAZOS EN MAZATLÁN EN EL CORTE SON MUJERES, EN COLONIAS DISTINTAS Y POR LA TARDE O LA NOCHE (RESUMEN)</b> (ARG-169-008, -009, -011); sin vínculo publicado entre los ataques, requiere validación. Línea: <b>solicitar a la Fiscalía de Sinaloa si las víctimas tenían denuncias o antecedentes comunes y vigilar las colonias Francisco Villa, Pradera Dorada Dos, San Antonio y Jesús Osuna</b>.
      <br><b>2. MENORES DE EDAD EN OPERATIVOS CON ARMAS: DOS ENTRE LOS CINCO DETENIDOS EN SANTA TERESA, MAZATLÁN (TITULAR), Y UNO REFERIDO JUNTO A LOS SEIS DETENIDOS DE ARCELIA–TOTOLAPAN (AGREGADO FEDERAL)</b> (ARG-169-013, ARG-169-ARM-003); es consistente con reclutamiento de menores, no confirmado. Línea: <b>solicitar a las fiscalías de Sinaloa y Guerrero la edad y la situación jurídica de los menores</b>.
      <br><b>3. DISPAROS EN LA VÍA PÚBLICA CON TRÁNSITO CIVIL: FRENTE A UNA PRIMARIA EN AZCAPOTZALCO Y CONTRA UN REPARTIDOR EN ACAYUCAN</b> (ARG-169-007, -006). Línea: <b>solicitar a la Fiscalía de la Ciudad de México el peritaje de los casquillos y vigilar el entorno escolar de San Miguel Amantla</b>.
      <br><b>4. CÉLULA DE COBRO DE PISO DE LA SIERRA SUR DE OAXACA: UN IMPLICADO ABRIÓ FUEGO CONTRA LOS AGENTES EN EL CATEO Y SE ASEGURARON DOS FUSILES AR-15 Y UN AK-47</b> (ARG-169-005, -012). Línea: <b>prever la posibilidad de resistencia armada en nuevos cateos contra esta célula</b>.
      <br><b>5. CATEOS DE MARINA, SSPC Y FGR EN IZTACALCO, VENUSTIANO CARRANZA Y NEZAHUALCÓYOTL: TRES DETENIDOS POSIBLEMENTE VINCULADOS A OPERACIONES FINANCIERAS IRREGULARES, CON DOMICILIOS A AMBOS LADOS DEL LÍMITE CDMX–EDOMEX; VÍNCULO ENTRE LOS DOMICILIOS NO PUBLICADO</b> (ARG-169-ARM-004). Línea: <b>solicitar a la FGR el cruce de domicilios y de detenidos con carpetas de las dos fiscalías locales</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>SSPC y SESNSP</b>, comunicado del 9-dic 12:27 (leído): promedio diario de homicidio doloso <b>42.2 en noviembre de 2026</b> frente a 86.9 en septiembre de 2024 (−51 %); delitos de alto impacto <b>404 diarios</b> en noviembre de 2026 frente a 636.6 en octubre de 2024 (−37 %); robo de vehículo con violencia <b>70.7 diarios</b> frente a 149.1 (−53 %) · <b>INEGI</b>: <code>NO REVISADO</code> en esta edición.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "__FED17__")
arm2 = arm2.replace("__FED17__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO Y VIOLENCIA OPERATIVA", co1)
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA Y ACCIONES INSTITUCIONALES", co2)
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
# la ventana de 169 toca dos fechas de calendario (9 y 10-dic); la plantilla de 168 trae 3
assert script.count("WINDOW_DAYS = 3;") == 1, "plantilla de 168 con WINDOW_DAYS = 3"
script = script.replace("WINDOW_DAYS = 3;", "WINDOW_DAYS = 2;")
assert script.count("WINDOW_DAYS = 2;") == 1 and "WINDOW_DAYS = 3;" not in script
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
