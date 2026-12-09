# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 168.
Uso: python3 tools/datos-argos-168.py reports/argos-2026-12-07.html reports/argos-2026-12-09.html
Ventana: lun 7-dic 03:10 → mié 9-dic 06:29 CDMX (51 h 19 min; lun 7 · mar 8 · mié 9). Archivo: argos-2026-12-09.html.
La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM) desde la primera vuelta."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "168", "2026-12-09", "06:29"
CONSULTA = "2026-12-09, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "51 h 19 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 03:10 DEL 7, ES DE LA VENTANA DE ARGOS 167 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 03:10 DEL 7, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 03:10 DEL 7, SE RETIRA DE ESTE TOTAL</code>"
RETC = "<code>SI EL PRIMER HALLAZGO RESULTA ANTERIOR A LAS 03:10 DEL 7, SUS 4 MUERTOS SON DE LA VENTANA DE ARGOS 167: ESA PARTE SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
DEF = "gob.mx/defensa, comunicado «a 8 de diciembre de 2026» sobre seis detenidos de La Nueva Familia Michoacana en Arcelia y San Miguel Totolapan, 8-dic 21:49 (leído)"
BF46 = "gob.mx/sspc, «El Gabinete de Seguridad… informa acciones relevantes del 4, 5 y 6 de diciembre de 2026», publicado el 7-dic 09:20 (leído)"
BF7 = "gob.mx/sspc, «El Gabinete de Seguridad… informa acciones relevantes del 7 de diciembre 2026», publicado el 8-dic 09:24 (leído)"
SEMA = "gob.mx/semar, «Marina, SSPC y FGR aseguran siete aeronaves…» (Arroyo Hondo, Culiacán), 7-dic 18:08 (leído)"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None):
    return dict(id=f"ARG-168-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=0, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

E = [
 # ======================= ROJOS
 ev(1, "rojo", "MX-GRO", "Sureste", "Guerrero", "Copalillo (San Francisco Oztutla, camino a San Miguel Oztutla)", "2026-12-07",
    "lunes 7, por titular; primer hallazgo de madrugada y segundo ~mediodía (solo por resumen)", "LUN 7-DIC, POR TITULAR",
    "lunes 7-dic, por titular («suman ocho víctimas este lunes», Azteca Guerrero); horas solo por resumen",
    "GUERRERO · COPALILLO — HALLAN A OCHO HOMBRES ASESINADOS, MANIATADOS Y CON DISPAROS, EN DOS PUNTOS DE SAN FRANCISCO OZTUTLA",
    "Copalillo · <code>SAN FRANCISCO OZTUTLA</code> · lunes 7-DIC, por titular (Azteca Guerrero: «Hallan a cuatro hombres asesinados en Copalillo, Guerrero; suman ocho víctimas este lunes»; Diario de Yucatán 2026/12/07: «Ocho personas son halladas sin vida en Copalillo, Guerrero; presentaban huellas de tortura») · primer punto, camino de terracería, de madrugada; segundo, puente hacia San Miguel Oztutla, ~mediodía " + PR + " · " + AP + " · " + RETC + " · <b>8 hombres muertos</b>, por titular (🔴 homicidio múltiple) · maniatados y con disparos (titular de Infobae) · Fiscalía de Guerrero sin informe " + PR + " · " + NOD,
    "<b>8 muertos</b>, maniatados, en dos puntos", ["Diario de Yucatán (2026/12/07)", "Infobae (2026/12/08)"], N=4, R=3, mu=8, hk=30, impacto="grande",
    nac="Infobae · Diario de Yucatán · La Silla Rota · El Universal", campo="hora del primer hallazgo solo por resumen; ninguna fuente institucional",
    desl="Sin ficha previa en Oztutla; ARG-141-007 (Copalillo, «Los Tlacos», 25-oct): otro hecho. La Silla Rota 2026/12/7 sostiene solo los 4 del primer punto. Tribuna 2026/12/07 y El Diario de Chihuahua 2026/dec/07: misma noticia, no regionales de Guerrero. Quadratín Guerrero y SurAcapulco, sin fecha en la ruta: mismo hecho. Los dos puntos se cuentan como un solo hecho (titulares «suman ocho»)."),
 ev(2, "rojo", "MX-SIN", "Noroeste", "Sinaloa", "Escuinapa (centro, Sexta Jurisdicción Sanitaria)", "2026-12-07",
    "mañana del lunes, durante el acto cívico de una primaria vecina (solo por resumen)", "LUN 7-DIC, POR RUTA",
    "lunes 7-dic, por ruta; mañana, solo por resumen",
    "SINALOA · ESCUINAPA — ASESINAN A UN TRABAJADOR DE SALUD DENTRO DE LA SEXTA JURISDICCIÓN SANITARIA",
    "Escuinapa · <code>SEXTA JURISDICCIÓN SANITARIA</code>, frente a una primaria " + PR + " · lunes 7-DIC, por ruta (Luz Noticias 2026-12-07: «Ejecutan a empleado de la jurisdicción sanitaria en Escuinapa; armados ingresan a oficinas y le disparan»; Los Noticieristas 2026/12/7: «Asesinan a trabajador de Vectores y Zoonosis dentro de la Sexta Jurisdicción Sanitaria de Escuinapa») · mañana, durante el acto cívico de la escuela " + PR + " · " + AP + " · " + RETD + " · <b>1 trabajador de la Secretaría de Salud muerto</b>, por titular (🔴 víctima servidor público) · agresores huyeron " + PR + " · " + NOD,
    "<b>1 muerto</b>, trabajador de Salud, en su oficina", ["Luz Noticias (2026-12-07)", "Los Noticieristas (2026/12/7)"], N=1, R=5, mu=1, hk=29,
    nac="El Universal", campo="hora solo por resumen; nombre de la víctima contradicho; ninguna fuente institucional",
    desl="Sin ficha previa en la Jurisdicción Sanitaria. El Universal («Dos hombres son asesinados a balazos en Escuinapa…», sin fecha): este y ARG-168-020. Noroeste, Quadratín Sinaloa y Meganoticias, sin fecha en la ruta: mismo hecho."),
 ev(3, "rojo", "MX-MEX", "Centro", "Estado de México", "Axapusco–Nopaltepec (jagüey de Acozac)", "2026-12-07",
    "noche del lunes 7 o madrugada del martes 8 (solo por resumen)", "LUN 7 / MAR 8, SOLO POR RESUMEN",
    "noche del lunes 7 o madrugada del martes 8, " + DSR,
    "ESTADO DE MÉXICO · AXAPUSCO — HALLAN SIN VIDA A TRES JÓVENES DE ZEMPOALA, HIDALGO, DESAPARECIDOS DESDE EL 5-DIC",
    "Límite Axapusco–Nopaltepec · <code>JAGÜEY DE ACOZAC</code> " + PR + " · «Hallan sin vida a tres jóvenes hidalguenses, se reportaron como desaparecidos en el Estado de México», por titular (El Universal, sin fecha en la ruta) · noche del lunes 7 o madrugada del martes 8 " + PR + "; ambas dentro de la ventana · " + DSR + " · <b>3 jóvenes hallados sin vida</b>, por titular (🔴 desaparición múltiple con hallazgo de cuerpos); «con huellas de violencia» (Criterio Hidalgo, titular) · desaparecidos desde el 5-dic " + PR + " · " + NOD,
    "<b>3 cuerpos</b> de jóvenes desaparecidos", [], N=1, R=3, cu=3, hk=28, impacto="mediano",
    nac="El Universal", campo="día solo por resumen; ninguna ruta con día; ninguna fuente institucional",
    desl="Sin ficha previa en Acozac. Criterio Hidalgo y News Hidalgo: medios del estado de las víctimas. Info7 y Expreso, sin fecha en la ruta: mismo hecho."),
 ev(4, "rojo", "MX-BCN", "Noroeste", "Baja California", "Ensenada (Valle Dorado, arroyo El Gallo)", "2026-12-08",
    "martes 8, por ruta; hora no publicada", "MAR 8-DIC, POR RUTA", "martes 8-dic, por ruta; hora no publicada",
    "BAJA CALIFORNIA · ENSENADA — COLECTIVO Y AUTORIDADES HALLAN UN CUERPO ENTERRADO EN EL ARROYO EL GALLO, VALLE DORADO",
    "Ensenada · <code>VALLE DORADO, ARROYO EL GALLO</code> · martes 8-DIC, por ruta (El Imparcial 2026/12/08: «Localizan a hombre enterrado en el arroyo El Gallo, en Valle Dorado») · «Hallan cuerpo semienterrado en Valle Dorado, Ensenada» (Zeta, ruta 2026/12, de mes) · <b>1 cuerpo de hombre enterrado</b>, por titular (🔴 hallazgo de restos en búsqueda) · jornada de un colectivo con célula de búsqueda municipal, Comisión Local de Búsqueda, FESC y FGE " + PR + " · " + NOD,
    "<b>1 cuerpo</b> enterrado, en jornada de búsqueda", ["El Imparcial (2026/12/08)"], R=4, cu=1, hk=27,
    campo="causa de muerte e identidad no publicadas; ninguna fuente institucional",
    desl="Sin ficha previa en el arroyo El Gallo. El Vigía 2026/12/9, «Localizan otro cuerpo en Arroyo El Gallo»: publicado el 9, posible segundo hallazgo; no se integra sin cuerpo leído. Blanco y Negro y El Congresista, sin fecha en la ruta: mismo hecho."),
 # ======================= AMARILLOS
 ev(5, "amarillo", "MX-GRO", "Sureste", "Guerrero", "San Miguel Totolapan", "2026-12-08",
    "«esta fecha», 8-dic (comunicado); madrugada, 3–4 h (solo por resumen)", "MAR 8-DIC, COMUNICADO",
    "martes 8-dic, por comunicado; hora solo por resumen",
    "GUERRERO · SAN MIGUEL TOTOLAPAN — AGREDEN A BALAZOS A GN Y EJÉRCITO DURANTE UN OPERATIVO CONTRA LA NUEVA FAMILIA MICHOACANA",
    "San Miguel Totolapan · <code>OPERATIVO FEDERAL</code> · martes 8-DIC, comunicado de la Defensa («esta fecha», leído) · madrugada " + PR + " · personal de la GN y del Ejército «fue agredido con disparos de arma de fuego» durante la acción y repelió la agresión (comunicado) (🟡 agresión durante un operativo) · <b>1 agresor muerto y 1 agresor lesionado</b> (comunicado); Azteca Guerrero lo titula «emboscada» · detenciones en ARG-168-018",
    "<b>1 agresor abatido</b>; personal federal sin bajas", ["gob.mx/defensa (8-dic 21:49)", "Latinus (2026/12/8)"], I=1, N=4, R=2, hk=20,
    conf="★★★★☆", inst="Defensa (comunicado leído)", nac="Latinus · El Universal · López-Dóriga", campo="hora solo por resumen; versión de emboscada en medios",
    desl="Sin ficha previa del operativo; ARG con «Totolapan» de ago–oct: otros hechos. Línea Directa 2026-12-08 («…deja 5 detenidos y un presunto agresor abatido») e Informador 20261208: misma noticia. N+ («…hoy-8-diciembre…»): forma de <i>liveblog</i>, no se usa."),
 ev(6, "amarillo", "MX-MIC", "Occidente", "Michoacán", "Zinapécuaro (carretera Zinapécuaro–Acámbaro)", "2026-12-08",
    "publicado el martes 8, por ruta; hora no fijada", "PUBL. MAR 8-DIC, POR RUTA", "publicado el martes 8-dic, por ruta; hora no fijada",
    "MICHOACÁN · ZINAPÉCUARO — TIROTEO EN LA CARRETERA ZINAPÉCUARO–ACÁMBARO DEJA CUATRO VEHÍCULOS BALEADOS",
    "Carretera Zinapécuaro–Acámbaro · martes 8-DIC, por ruta (RED Michoacán 2026/12/08: «Tiroteo deja cuatro vehículos baleados sobre la carretera Zinapécuaro-Acámbaro»; Correo 2026/dec/08: «Ataque armado obliga a cerrar parcialmente carretera entre Acámbaro y Zinapécuaro») · <b>4 vehículos baleados</b>, por titular · víctimas no publicadas (🟡 incidente armado focalizado) · cierre parcial de la carretera (titular) · " + NOD,
    "<b>4 vehículos</b> baleados; cierre parcial", ["RED Michoacán (2026/12/08)", "Correo (2026/dec/08)"], R=2, hk=12,
    campo="hora y víctimas no publicadas; ninguna fuente institucional",
    desl="Sin ficha previa en esa carretera. Correo es medio de Guanajuato (Acámbaro): regional del hecho, en el límite de los dos estados."),
 ev(7, "amarillo", "MX-GUA", "Occidente", "Guanajuato", "Dolores Hidalgo (florería)", "2026-12-07",
    "publicado el lunes 7, por ruta; «noche del lunes» (solo por resumen)", "PUBL. LUN 7-DIC, POR RUTA", "publicado el lunes 7-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · DOLORES HIDALGO — ASESINAN A UNA PERSONA EN UN ATAQUE ARMADO EN UNA FLORERÍA",
    "Dolores Hidalgo · <code>FLORERÍA</code> · publicado el lunes 7-DIC, por ruta (La Silla Rota 2026/12/7: «Asesinan a una persona en ataque armado en florería de Dolores Hidalgo») · " + AP + " · " + RET + " · <b>1 muerto</b>, por titular (🟡 homicidio doloso único) · " + FU + " · " + NOD,
    "<b>1 muerto</b> en una florería", ["La Silla Rota (2026/12/7)"], N=1, mu=1, hk=11, conf="★★☆☆☆", nac="La Silla Rota",
    campo="fuente única; día del hecho no fijado", desl="FUENTE ÚNICA con fecha. Sin ficha previa en la florería."),
 ev(8, "amarillo", "MX-VER", "Golfo", "Veracruz", "Jáltipan (col. San Miguel, obra en construcción)", "2026-12-07",
    "«noche del lunes» (solo por resumen); publicado el martes 8", "LUN 7-DIC, SOLO POR RESUMEN", "noche del lunes 7-dic, " + DSR,
    "VERACRUZ · JÁLTIPAN — ASESINAN A BALAZOS A UN JOVEN EN UNA OBRA EN CONSTRUCCIÓN",
    "Jáltipan · <code>COL. SAN MIGUEL</code> · «Asesinan a balazos a joven de 20 años en una obra en construcción de Jáltipan», por titular (Diario del Istmo 20261208, publicación del martes 8; municipiosur 2026/12/08) · noche del lunes 7 " + PR + " · " + DSR + " · " + RETD + " · <b>1 joven muerto</b>, 20 años (titular; 18 según otra versión, resumen) (🟡 homicidio doloso único) · atacantes en motocicleta " + PR + " · " + NOD,
    "<b>1 muerto</b>, joven, en una obra", ["Diario del Istmo (20261208)", "municipiosur (2026/12/08)"], R=3, mu=1, hk=10,
    campo="día solo por resumen; ninguna fuente institucional", desl="Sin ficha previa en la col. San Miguel. e-veracruz, El Pinero y La Opinión, sin fecha en la ruta: mismo hecho."),
 ev(9, "amarillo", "MX-MOR", "Centro", "Morelos", "Cuautla (carretera Cuautla–Anenecuilco, solo por resumen)", "2026-12-07",
    "lunes 7, por titular; hora no fijada", "LUN 7-DIC, POR TITULAR", "lunes 7-dic, por titular; hora no fijada",
    "MORELOS · CUAUTLA — ASESINAN A UN CONDUCTOR DE TRANSPORTE PÚBLICO EN LA CARRETERA CUAUTLA–ANENECUILCO",
    "Cuautla · <code>CARRETERA CUAUTLA–ANENECUILCO</code> " + PR + " · lunes 7-DIC, por titular (N+: «Balacera en Cuautla: Asesinan a Conductor de Transporte Público Hoy 7 de diciembre de 2026»); página fechada el 8 " + PR + " · " + AP + " · " + RET + " · <b>1 conductor de transporte público muerto</b>, por titular (🟡 homicidio doloso único) · ruta 6 " + PR + " · " + NOD,
    "<b>1 muerto</b>, conductor de transporte público", ["N+ (titular, 7-dic)"], N=1, R=3, mu=1, hk=13, nac="N+",
    campo="día por titular de N+, contradicho con la fecha de página (resumen); ninguna fuente institucional",
    desl="Sin ficha previa en esa carretera; ARG-93-001 (Ruta 69, Los Reyes La Paz): otro hecho. Noticias de Cuautla, Diario de Morelos y Punto por Punto, sin fecha en la ruta: mismo hecho."),
 ev(10, "amarillo", "MX-MEX", "Centro", "Estado de México", "Ecatepec (Sierra de Guadalupe, límite con Tlalnepantla)", "2026-12-08",
    "martes 8, por titular; hora no fijada", "MAR 8-DIC, POR TITULAR", "martes 8-dic, por titular; hora no fijada",
    "ESTADO DE MÉXICO · ECATEPEC — HALLAN EL CUERPO CALCINADO DE UN HOMBRE EN LA SIERRA DE GUADALUPE, EN EL LÍMITE CON TLALNEPANTLA",
    "Ecatepec · <code>SIERRA DE GUADALUPE</code> · martes 8-DIC, por titular (N+: «Hallan Cuerpo de Hombre Calcinado en Ecatepec, Edomex, Hoy 8 de Diciembre del 2026»; El Gráfico 2026/12/08: «¡Lo prendieron fuego hasta calcinarlo! Hallan un cadáver en la Sierra de Guadalupe») · <b>1 cuerpo calcinado</b>, por titular (🟡 hallazgo de un cuerpo) · «en límites de Ecatepec y Tlalnepantla» (El Universal Edomex, titular) · " + NOD,
    "<b>1 cuerpo</b> calcinado", ["El Gráfico (2026/12/08)", "N+ (titular, 8-dic)"], N=2, R=1, cu=1, hk=9, nac="N+ · El Gráfico",
    campo="causa de muerte no publicada; ninguna fuente institucional", desl="Xalostoc: ARG-144-007 y -019 (octubre), otros hechos. El Universal Edomex, sin fecha en la ruta: mismo hecho."),
 ev(11, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (Perisur)", "2026-12-07",
    "lunes 7, por ruta; aviso ~23:00 local, ~00:00 del 8 CDMX (solo por resumen)", "LUN 7-DIC, POR RUTA", "lunes 7-dic, por ruta; hora solo por resumen",
    "SINALOA · CULIACÁN — LOCALIZAN A UN HOMBRE ASESINADO A BALAZOS Y CON HUELLAS DE VIOLENCIA CERCA DE PERISUR",
    "Culiacán · <code>PERISUR</code> · lunes 7-DIC, por ruta (Luz Noticias 2026-12-07: «Localizan a un hombre asesinado a balazos cerca de Perisur, al sur de Culiacán»; Los Noticieristas 2026/12/7: «Con huellas de violencia y sin vida hallan a hombre en Perisur, Culiacán») · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b> con huellas de violencia", ["Luz Noticias (2026-12-07)", "Los Noticieristas (2026/12/7)"], R=4, mu=1, hk=16,
    desl="Sin ficha previa en Perisur. Noroeste y Noticiero Altavoz, sin fecha en la ruta: mismo hecho."),
 ev(12, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Ampliación Urías, solo por resumen)", "2026-12-08",
    "madrugada del martes 8, por titular", "MAR 8-DIC, POR TITULAR", "madrugada del martes 8-dic, por titular",
    "SINALOA · MAZATLÁN — EJECUTAN A BALAZOS A UNA MUJER DE 21 AÑOS DURANTE LA MADRUGADA",
    "Mazatlán · col. Ampliación Urías " + PR + " · madrugada del martes 8-DIC, por titular y ruta (Línea Directa 2026-12-08: «Asesinan a un hombre y a una mujer en distintas zonas de Mazatlán; ella era Gloria de 21 años»; Los Noticieristas 2026/12/8: «Una mujer y un hombre fueron ejecutados a balazos durante la madrugada en distintos sectores de Mazatlán») · <b>1 mujer muerta</b>, 21 años, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerta</b>, mujer de 21 años", ["Línea Directa (2026-12-08)", "Los Noticieristas (2026/12/8)"], R=2, mu=1, hk=15,
    desl="Las dos notas publican también ARG-168-013: otro punto, otro hecho."),
 ev(13, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Centro, solo por resumen)", "2026-12-08",
    "madrugada del martes 8, por titular", "MAR 8-DIC, POR TITULAR", "madrugada del martes 8-dic, por titular",
    "SINALOA · MAZATLÁN — EJECUTAN A BALAZOS A UN HOMBRE EN OTRO SECTOR DEL PUERTO, LA MISMA MADRUGADA",
    "Mazatlán · col. Centro " + PR + " · madrugada del martes 8-DIC, por titular (mismas notas que ARG-168-012) · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b> en otro sector", ["Línea Directa (2026-12-08)", "Los Noticieristas (2026/12/8)"], R=2, mu=1, hk=14,
    campo="colonia solo por resumen; ninguna fuente institucional", desl="Distinto de ARG-168-012: los titulares dicen «en distintas zonas»."),
 ev(14, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (El Castillo)", "2026-12-08",
    "martes 8, por ruta; ~16:15 local (solo por resumen)", "MAR 8-DIC, POR RUTA", "martes 8-dic, por ruta; hora solo por resumen",
    "SINALOA · MAZATLÁN — EJECUTAN A UN HOMBRE AFUERA DE UN PUESTO DE COMIDA EN EL CASTILLO",
    "Mazatlán · <code>EL CASTILLO</code> · martes 8-DIC, por ruta (Los Noticieristas 2026/12/8: «Ejecutan a balazos a un hombre afuera de una taquería en El Castillo, Mazatlán, Sinaloa») · ~16:15 local " + PR + " · <b>1 hombre muerto</b>, por titular; 54 años " + PR + " (🟡 homicidio doloso único) · un disparo en la cabeza (titular de Noroeste) · taquería (Los Noticieristas) o birriería de la que era dueño (Línea Directa 2026-12-08: «Pedro, dueño de birriería, fue asesinado en el ejido El Castillo, al sur de la ciudad de Mazatlán») · " + NOD,
    "<b>1 muerto</b> afuera de un puesto de comida", ["Los Noticieristas (2026/12/8)", "Línea Directa (2026-12-08)"], R=4, mu=1, hk=13,
    desl="El Castillo: ARG-127-004 y ARG-128-004 (penal de Culiacán), otro lugar. Noroeste, sin fecha en la ruta: mismo hecho."),
 ev(15, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (carretera a Imala, acceso a Los Ángeles)", "2026-12-08",
    "martes 8, por ruta; ~04:40 local, ~05:40 CDMX (solo por resumen)", "MAR 8-DIC, POR RUTA", "martes 8-dic, por ruta; hora solo por resumen",
    "SINALOA · CULIACÁN — LOCALIZAN A UN HOMBRE ASESINADO A BALAZOS EN LA CARRETERA A IMALA",
    "Culiacán · <code>CARRETERA A IMALA</code>, acceso al fraccionamiento Los Ángeles · martes 8-DIC, por ruta (Línea Directa 2026-12-08: «Localizan a un hombre asesinado a balazos sobre la carretera a Imala, al nororiente de Culiacán»; Los Noticieristas 2026/12/8: «Ejecutan a balazos a hombre en la entrada al fraccionamiento Los Ángeles en Culiacán») · sobre una banqueta, cerca de un puesto de tacos y del bulevar California " + PR + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b> en la carretera a Imala", ["Línea Directa (2026-12-08)", "Los Noticieristas (2026/12/8)"], R=3, mu=1, hk=12,
    desl="Distinto de ARG-168-016 (Las Glorias): otro fraccionamiento. Los Noticieristas 2026/12/8 («Atado de manos y asesinado localizan a hombre en Los Ángeles, Culiacán»): " + PD + " con este hecho; el atributo «atado de manos» no se integra. Noroeste, sin fecha en la ruta: mismo hecho."),
 ev(16, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (fracc. Las Glorias)", "2026-12-08",
    "martes 8, por ruta; ~19:30 (solo por resumen)", "MAR 8-DIC, POR RUTA", "martes 8-dic, por ruta; hora solo por resumen",
    "SINALOA · CULIACÁN — LOCALIZAN A UN HOMBRE ASESINADO A BALAZOS Y CON UN MENSAJE EN LAS GLORIAS",
    "Culiacán · <code>FRACC. LAS GLORIAS</code> · martes 8-DIC, por ruta (Ríodoce 2026/12/08: «Asesinado a balazos y con un mensaje, localizan un cuerpo en Las Glorias en Culiacán»; Línea Directa 2026-12-08) · <b>1 hombre muerto</b>, por titular; ~25 años " + PR + " (🟡 homicidio doloso único) · mensaje junto al cuerpo (titular) · " + NOD,
    "<b>1 muerto</b> con un mensaje", ["Ríodoce (2026/12/08)", "Línea Directa (2026-12-08)"], R=3, mu=1, hk=11,
    desl="Sin ficha previa en Las Glorias. Quadratín Sinaloa, sin fecha en la ruta: mismo hecho."),
 ev(17, "amarillo", "MX-BCN", "Noroeste", "Baja California", "Tijuana (Infonavit Presidentes)", "2026-12-07",
    "lunes 7, por ruta; tarde (solo por resumen)", "LUN 7-DIC, POR RUTA", "lunes 7-dic, por ruta; hora solo por resumen",
    "BAJA CALIFORNIA · TIJUANA — ATACAN A BALAZOS A UN HOMBRE AFUERA DE SU DOMICILIO EN INFONAVIT PRESIDENTES",
    "Tijuana · <code>INFONAVIT PRESIDENTES</code> · lunes 7-DIC, por ruta (El Imparcial 2026/12/07: «Atacan a balazos a hombre afuera de su domicilio en Infonavit Presidentes; su madre lo encuentra») · tarde " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, 45 años " + PR + " (🟡 homicidio doloso único) · " + FU + " · " + NOD,
    "<b>1 muerto</b> afuera de su casa", ["El Imparcial (2026/12/07)"], R=1, mu=1, hk=10, conf="★★☆☆☆",
    campo="fuente única; hora solo por resumen", desl="FUENTE ÚNICA. Sin ficha previa en Infonavit Presidentes."),

 ev(19, "rojo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (Infonavit Jabalíes, av. Insurgentes)", "2026-12-08",
    "martes 8, por ruta; tarde (solo por resumen)", "MAR 8-DIC, POR RUTA", "martes 8-dic, por ruta; hora solo por resumen",
    "SINALOA · MAZATLÁN — DETONAN UN ARTEFACTO EXPLOSIVO CASERO CONTRA UNA VIVIENDA EN EL INFONAVIT JABALÍES",
    "Mazatlán · <code>INFONAVIT JABALÍES</code>, av. Insurgentes " + PR + " · martes 8-DIC, por ruta (Línea Directa 2026-12-08: «Detona explosivo y otro aparentemente sin estallar en Infonavit Jabalíes, Mazatlán»; Los Noticieristas 2026/12/8: «Explota artefacto casero en casa del Infonavit Jabalíes en Mazatlán») · <b>1 artefacto explosivo casero detonado</b> contra una vivienda y un segundo objeto «aparentemente sin estallar», presunto artefacto, por titular de Línea Directa (🔴 ataque con explosivos) · sin lesionados " + PR + " · daños en la fachada " + PR + " · se notificó al Ejército para retirar el objeto " + PR + " · " + NOD,
    "<b>1 artefacto</b> detonado contra una vivienda; 1 objeto presunto sin estallar", ["Línea Directa (2026-12-08)", "Los Noticieristas (2026/12/8)"], R=2, hk=26, impacto="mediano",
    campo="carácter explosivo sin peritaje publicado; ninguna fuente institucional",
    desl="Infonavit Jabalíes: ataques con explosivo del 2-sep-2026 (rinoticias 2026/09/02) y de noviembre (Los Noticieristas 2026/11): otros hechos. Noroeste («Lanzan explosivo contra una vivienda en el Infonavit Jabalíes…»), Paher y Reporte 18, sin fecha en la ruta: no se atan a este hecho."),
 ev(20, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Escuinapa (col. Centro, calle Antonio Rosales)", "2026-12-07",
    "lunes 7, por ruta; ~09:30 o tarde (solo por resumen, contradicho)", "LUN 7-DIC, POR RUTA", "lunes 7-dic, por ruta; hora solo por resumen",
    "SINALOA · ESCUINAPA — EJECUTAN A UN CHOFER DE AUTOBUSES CUANDO LLEGABA A SU DOMICILIO EN EL CENTRO",
    "Escuinapa · <code>COL. CENTRO</code> · lunes 7-DIC, por ruta (Luz Noticias 2026-12-07: «Ejecutan a chofer de autobuses en el centro de Escuinapa»; Línea Directa 2026-12-07: «Hombres armados asesinan a chofer de autobús cuando llegaba a su casa en Escuinapa»; Los Noticieristas 2026/12/7) · " + AP + " · " + RET + " · <b>1 chofer de autobuses de pasajeros muerto</b>, por titular (🟡 homicidio doloso único) · edad contradicha, 39 años (Luz Noticias) o 36 (El Universal) " + PR + " · dos agresores en motocicleta " + PR + " · " + NOD,
    "<b>1 muerto</b>, chofer de autobuses, al llegar a su casa", ["Luz Noticias (2026-12-07)", "Línea Directa (2026-12-07)"], R=4, mu=1, hk=9,
    desl="Distinto de ARG-168-002 (Jurisdicción Sanitaria), el mismo día. Línea Directa 2026-12-06 («Ataque a balazos deja un hombre asesinado y otro herido en Escuinapa»): ventana de 167, otro hecho. Noroeste, sin fecha en la ruta: mismo hecho."),
 ev(21, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Independencia)", "2026-12-07",
    "noche del lunes 7, por ruta y resumen", "LUN 7-DIC, POR RUTA", "lunes 7-dic, por ruta; noche, solo por resumen",
    "SINALOA · MAZATLÁN — EJECUTAN A BALAZOS A UN HOMBRE EN LA COLONIA INDEPENDENCIA",
    "Mazatlán · <code>COL. INDEPENDENCIA</code> · lunes 7-DIC, por ruta (Los Noticieristas 2026/12/7: «Ejecutan a balazos a un hombre en la colonia Independencia de Mazatlán»; Línea Directa 2026-12-07) · noche " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · 32 años " + PR + " · caminaba por la av. De las Rosas " + PR + " · " + NOD,
    "<b>1 muerto</b> en la vía pública", ["Los Noticieristas (2026/12/7)", "Línea Directa (2026-12-07)"], R=4, mu=1, hk=8,
    campo="hora y edad solo por resumen; ninguna fuente institucional",
    desl="Los Noticieristas 2026/10 (colonia Independencia): otro hecho, octubre. Sinaloa en Línea, sin fecha en la ruta: mismo hecho."),
 # ======================= VERDES
 ev(18, "verde", "MX-GRO", "Sureste", "Guerrero", "Arcelia y San Miguel Totolapan", "2026-12-08",
    "«esta fecha», 8-dic (comunicado de las 21:49)", "MAR 8-DIC, COMUNICADO", "martes 8-dic, por comunicado; hora no publicada",
    "GUERRERO · ARCELIA Y TOTOLAPAN — GN Y EJÉRCITO DETIENEN A SEIS DE LA NUEVA FAMILIA MICHOACANA, ENTRE ELLOS UN JEFE DE PLAZA",
    "Arcelia y San Miguel Totolapan · comunicado de la Defensa del martes 8-DIC 21:49 («esta fecha», leído) · GN (Lobos) y Ejército (Murciélagos), 4 helicópteros, con SSPC y FGE Guerrero · <b>6 detenidos</b>: en Arcelia, Franco «N» «Frank», persona de confianza de «El Fresa» y «El Pez»; en Totolapan, Carlos «N» «La Beky» o «R1», jefe de plaza, Cindy «N», Ángel «N» «El Negro», Edder «N» «El Pavo»: el comunicado anuncia seis y nombra cinco · además radios, equipo táctico, droga sin cantidad y 1 vehículo (comunicado) · armas de fuego, cargadores y cartuchos " + CND + " · agresión del operativo en ARG-168-005",
    "<b>6 detenidos</b> de La Nueva Familia Michoacana", ["gob.mx/defensa (8-dic 21:49)", "Latinus (2026/12/8)"], I=1, N=4, R=1, hk=12, impacto="mediano",
    conf="★★★★☆", inst="Defensa (comunicado leído)", nac="Latinus · El Universal · López-Dóriga", campo="cantidad de armas no publicada",
    desl="Línea Directa 2026-12-08 da «5 detenidos»; el comunicado nombra 4 en Totolapan y 1 en Arcelia: la correspondencia es lectura propia. Informador 20261208: misma noticia. Los detenidos no figuran en armamento: el comunicado no publica cantidades."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
F = {
 "001": dict(tipo="hallazgo", lug="San Francisco Oztutla, Copalillo: camino de terracería y puente de la carretera a San Miguel Oztutla, cerca de la col. 3 de Mayo (resumen)", cuando="Lun 7-dic (titular) · primer punto de madrugada, segundo ~mediodía (resumen)", vic="<b>8 hombres muertos</b> (titulares), 4 en cada punto; maniatados y con disparos (titular); los cuatro del primer punto, familiares (resumen); sin identificar", agr="No identificados · <b>0 detenidos</b>", modus="<b>Víctimas maniatadas y ejecutadas a balazos</b>, abandonadas en dos puntos del mismo camino (titulares)", armas="<b>227 casquillos</b> (titular de IRZA); en el segundo punto 196 o 198, de <b>5.56</b> y <b>7.62×39</b>, y ~30 en el primero (resumen, contradicho)", aut="FGE Guerrero; cuerpos al Semefo de Chilpancingo (resumen)", rsv="hora del primer hallazgo"),
 "002": dict(tipo="homicidio", lug="Sexta Jurisdicción Sanitaria, calle Gabriel Leyva Solano, centro de Escuinapa, frente a una primaria (resumen)", cuando="Lun 7-dic (ruta) · mañana, durante el acto cívico (resumen)", vic="<b>1 trabajador de la Secretaría de Salud muerto</b>, área de Vectores y Zoonosis (titular); ~28 años, nombre contradicho (resumen)", agr="Hombres armados que entraron a las oficinas y huyeron (titular y resumen) · <b>0 detenidos</b>", modus="<b>Irrupción armada en una oficina pública</b> y disparos contra el empleado (titular)", armas="Arma de fuego; calibre no publicado", aut="Policía Estatal · Ejército · FGE Sinaloa (resumen)", rsv="hora por resumen"),
 "003": dict(tipo="hallazgo", lug="Jagüey de Acozac, límite Axapusco–Nopaltepec (resumen)", cuando="Noche del lun 7 o madrugada del mar 8 (resumen)", vic="<b>3 jóvenes hallados sin vida</b>, de Zempoala, Hidalgo (titular); desaparecidos desde el 5-dic (resumen); «con huellas de violencia» (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Desaparición y abandono de cuerpos</b> en otro estado (titulares)", armas="—", aut="Fiscalías del Estado de México e Hidalgo (resumen)", rsv="día por resumen"),
 "004": dict(tipo="hallazgo", lug="Arroyo El Gallo, Valle Dorado, Ensenada; excavación a la altura de las calles México y Río Plata (resumen)", cuando="Mar 8-dic (ruta)", vic="<b>1 hombre</b> enterrado, en descomposición (titular y resumen); sin identificar", agr="No identificados", modus="<b>Inhumación clandestina</b> en un arroyo con hallazgos previos (resumen)", armas="—", aut="Comisión Local de Búsqueda · célula municipal · FESC · FGE BC (resumen)", rsv="causa de muerte no publicada"),
 "005": dict(tipo="autoridad", lug="San Miguel Totolapan, Tierra Caliente; afueras de San Antonio de la Gavia (resumen)", cuando="Mar 8-dic (comunicado) · madrugada, 3–4 h (resumen)", vic="Personal federal sin bajas publicadas · <b>1 agresor muerto, 1 lesionado</b> (comunicado)", agr="Integrantes de La Nueva Familia Michoacana (comunicado)", modus="<b>Disparos contra personal federal durante un operativo</b>, repelidos (comunicado); «emboscada» según Azteca Guerrero (titular)", armas="—", aut="GN (Lobos) · Ejército (Murciélagos) · SSPC · FGE Guerrero", rsv="hora por resumen"),
 "006": dict(tipo="agresion", lug="Carretera Zinapécuaro–Acámbaro, límite Michoacán–Guanajuato (titulares)", cuando="Publicado mar 8-dic (ruta); hora no fijada", vic="<b>4 vehículos baleados</b> (titular); víctimas no publicadas; combi de personal de una empresa (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado contra vehículos en carretera</b> (titulares)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="víctimas no publicadas"),
 "007": dict(tipo="homicidio", lug="Florería en Dolores Hidalgo (titular)", cuando="Publicado lun 7-dic (ruta) · «noche del lunes» (resumen)", vic="<b>1 persona muerta</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado en un comercio</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="fuente única"),
 "008": dict(tipo="homicidio", lug="Obra en construcción, col. San Miguel, Jáltipan (titular)", cuando="Noche del lun 7 (resumen) · publicado mar 8 (ruta)", vic="<b>1 joven muerto</b>, 20 años (titular)", agr="Atacantes en motocicleta (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos en su lugar de trabajo</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="día por resumen"),
 "009": dict(tipo="homicidio", lug="Carretera Cuautla–Anenecuilco (resumen)", cuando="Lun 7-dic (titular); página fechada el 8 (resumen)", vic="<b>1 conductor de transporte público</b> (titular); ruta 6 (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a un conductor de transporte público</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="día contradicho, ambos en ventana"),
 "010": dict(tipo="hallazgo", lug="Sierra de Guadalupe, límite Ecatepec–Tlalnepantla (titulares)", cuando="Mar 8-dic (titular)", vic="<b>1 hombre calcinado</b> (titular); sin identificar", agr="No identificados", modus="<b>Cuerpo quemado y abandonado</b> en zona serrana (titulares)", armas="—", aut="—", rsv="causa de muerte no publicada"),
 "011": dict(tipo="homicidio", lug="Cerca del puente de Perisur, sur de Culiacán (titular)", cuando="Lun 7-dic (ruta) · aviso ~23:00 local (resumen)", vic="<b>1 hombre muerto</b>, con huellas de violencia (titular); sin identificar", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ejecución con huellas de violencia y abandono del cuerpo</b> (titular)", armas="Arma de fuego (titular: «a balazos»); calibre no publicado", aut="—", rsv="hora por resumen"),
 "012": dict(tipo="homicidio", lug="Mazatlán; col. Ampliación Urías (resumen)", cuando="Madrugada del mar 8-dic (titular)", vic="<b>1 mujer muerta</b>, «Gloria», 21 años (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ejecución a balazos</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="colonia por resumen"),
 "013": dict(tipo="homicidio", lug="Mazatlán; col. Centro (resumen)", cuando="Madrugada del mar 8-dic (titular)", vic="<b>1 hombre muerto</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ejecución a balazos</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="colonia por resumen"),
 "014": dict(tipo="homicidio", lug="Afuera de una taquería o birriería, ejido El Castillo, Mazatlán (titulares contradictorios)", cuando="Mar 8-dic (ruta) · ~16:15 local (resumen)", vic="<b>1 hombre muerto</b>, «Pedro», dueño de una birriería (titular de Línea Directa); 54 años (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Un disparo en la cabeza</b> en un puesto de comida (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "015": dict(tipo="homicidio", lug="Carretera a Imala, acceso al fracc. Los Ángeles, nororiente de Culiacán (titulares)", cuando="Mar 8-dic (ruta) · ~04:40 local (resumen)", vic="<b>1 hombre muerto</b> (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ejecución a balazos</b> en la vía pública (titulares)", armas="Arma de fuego (titular: «a balazos»); calibre no publicado", aut="Ejército lo localizó (resumen)", rsv="hora por resumen"),
 "016": dict(tipo="homicidio", lug="Fracc. Las Glorias, nororiente de Culiacán (titular)", cuando="Mar 8-dic (ruta) · ~19:30 (resumen)", vic="<b>1 hombre muerto</b> (titular); ~25 años (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ejecución con mensaje</b> junto al cuerpo (titular)", armas="Arma de fuego (titular: «a balazos»); calibre no publicado", aut="—", rsv="edad por resumen"),
 "017": dict(tipo="homicidio", lug="Afuera de su domicilio, Infonavit Presidentes, Tijuana (titular)", cuando="Lun 7-dic (ruta) · tarde (resumen)", vic="<b>1 hombre muerto</b>, 45 años (resumen); lo encontró su madre (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos afuera de su casa</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="fuente única"),
 "019": dict(tipo="explosivo", lug="Vivienda sobre la av. Insurgentes, Infonavit Jabalíes, Mazatlán (resumen)", cuando="Mar 8-dic (ruta) · tarde (resumen)", vic="Sin lesionados (resumen); daños en la fachada (resumen)", agr="Personas armadas colocaron el artefacto (resumen) · <b>0 detenidos</b>", modus="<b>Artefacto explosivo casero detonado contra una vivienda</b> (titulares)", armas="<b>1 artefacto explosivo casero</b> detonado (titulares) · 1 objeto «aparentemente sin estallar» (titular de Línea Directa); sin peritaje publicado", aut="Policía · se notificó al Ejército para retirar el objeto (resumen)", rsv="sin peritaje publicado"),
 "020": dict(tipo="homicidio", lug="Calle Antonio Rosales, col. Centro, Escuinapa (resumen)", cuando="Lun 7-dic (ruta) · ~09:30 o tarde (resumen, contradicho)", vic="<b>1 chofer de autobuses</b> de pasajeros (titulares); 39 o 36 años (resumen, contradicho)", agr="Hombres armados (titular); dos en motocicleta (resumen) · <b>0 detenidos</b>", modus="<b>Ataque al llegar a su domicilio</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora contradicha"),
 "021": dict(tipo="homicidio", lug="Av. De las Rosas, col. Independencia, Mazatlán (resumen)", cuando="Noche del lun 7-dic (ruta y resumen)", vic="<b>1 hombre muerto</b> (titulares); 32 años (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos a un peatón</b> (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="edad por resumen"),
 "018": dict(tipo="detencion", lug="Arcelia y San Miguel Totolapan, Tierra Caliente (comunicado)", cuando="Mar 8-dic, «esta fecha» (comunicado de las 21:49)", vic="—", agr="<b>6 detenidos</b> de La Nueva Familia Michoacana: «Frank», persona de confianza de «El Fresa» y «El Pez»; «La Beky» o «R1», jefe de plaza en Totolapan; Cindy «N», «El Negro» y «El Pavo»; el comunicado anuncia seis y nombra cinco", modus="<b>Operativos simultáneos con apoyo aéreo</b>: 4 helicópteros (comunicado)", armas="Armas de fuego, cargadores y cartuchos; " + CND, aut="GN (Lobos) · Ejército (Murciélagos) · SSPC · FGE Guerrero", rsv="seis anunciados, cinco nombrados"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

SEN = [
 dict(id="ARG-168-SEN-001", fis="FGE Guerrero", ent="Guerrero (Tepecoacuilco)", delito="Violación equiparada, víctima menor", n=1, pena="8 años", multa="—", rep="ordenada, sin monto", tipo="Condenatoria", firme="No informada"),
 dict(id="ARG-168-SEN-002", fis="FGE Guerrero", ent="Guerrero (Chilpancingo)", delito="Secuestro agravado (hecho del 31-mar-2016)", n=3, pena="70 años cada uno", multa="sin monto", rep="ordenada, sin monto", tipo="Condenatoria", firme="No informada"),
 dict(id="ARG-168-SEN-003", fis="FGE Guerrero", ent="Guerrero (Chilpancingo)", delito="Secuestro agravado (hecho del 10-mar-2013)", n=7, pena="35 años cada uno", multa="sin monto", rep="—", tipo="Condenatoria", firme="No informada"),
 dict(id="ARG-168-SEN-004", fis="FGE Guerrero", ent="Guerrero (Florencio Villarreal, Llano Grande)", delito="Homicidio calificado", n=2, pena="15 años cada uno", multa="—", rep="ordenada, sin monto", tipo="Condenatoria", firme="No informada"),
 dict(id="ARG-168-SEN-005", fis="FGE Guerrero", ent="Guerrero (Chilpancingo)", delito="Lesiones (hecho del 4-dic-2021)", n=1, pena="3 años", multa="sin monto", rep="—", tipo="Condenatoria", firme="No informada"),
 dict(id="ARG-168-SEN-006", fis="FGE Guerrero", ent="Guerrero (Tierra Caliente)", delito="Violencia familiar", n=1, pena="1 año 4 meses", multa="—", rep="—", tipo="Condenatoria", firme="No informada"),
 dict(id="ARG-168-SEN-007", fis="FGE Guerrero", ent="Guerrero (Acapulco)", delito="Extorsión agravada; «El Toluco», líder de célula", n=1, pena="16 años 8 meses", multa="$47,066.24", rep="$2,000.00", tipo="Condenatoria (8-dic, expresa)", firme="No informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (7, 16)
# pena acumulada en meses, personas distintas, sin penas concurrentes: cálculo propio
PENA_M = 1*96 + 3*840 + 7*420 + 2*180 + 1*36 + 1*16 + 1*200
assert PENA_M == 514 * 12, PENA_M

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
D46 = "4, 5 o 6-dic (agregado; día exacto no publicado) · " + EAP
D7 = "lun 7-dic (agregado); hora no fijada · <code>APERTURA</code>"
def A(i, est, reg, ent, mun, c, corp, nota, fecha="2026-12-06", ftxt=D46, nd=None, ficha=None, fuentes=None, color="verde"):
    d = dict(id=f"ARG-168-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf="Medio", nota=nota, integra=True, ficha=ficha or f"ARG-168-ARM-{i:03d}", fuentes=fuentes or [BF46])
    if nd: d["nd"] = nd
    return d
ARM = [
 # --- agregado del 4, 5 y 6-dic, publicado el 7-dic 09:20 (dentro de la ventana): EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE
 A(1, "MX-BCN", "Noroeste", "Baja California", "Tijuana (2 inmuebles)", [7, 0, 0, 0, 48, 7, 0, 0, 0, 1], "SSPC y FGR", "fuente oficial única; 1 mujer detenida"),
 A(2, "MX-MEX", "Centro", "Estado de México y Puebla", "Nezahualcóyotl, Tecamachalco y Huixcolotla (5 inmuebles)", [1, 0, 0, 0, 15, 1, 0, 0, 0, 6], "Autoridades federales (agregado)", "fuente oficial única; renglón conjunto de tres municipios en dos estados"),
 A(3, "MX-NLE", "Noreste", "Nuevo León", "Monterrey (col. Villa Mitras)", [0, 15, 0, 0, 3208, 72, 0, 0, 0, 0], "Ejército, FGR y Policía Estatal", "agregado federal; además 8 silenciadores (no son armamento especial); medios publican otras cifras: ver tabla de medios"),
 A(4, "MX-SIN", "Noroeste", "Sinaloa", "Angostura (Campo Pénjamo)", [0, 3, 0, 0, 590, 6, 0, 0, 0, 0], "Ejército", "fuente oficial única"),
 A(5, "MX-SIN", "Noroeste", "Sinaloa", "Angostura (Doce de Octubre)", [0, 3, 0, 0, 540, 18, 0, 0, 0, 0], "Ejército y Policía Estatal", "fuente oficial única; además 5 kg de metanfetamina"),
 A(6, "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (Arroyo Hondo)", [0, 0, 0, 0, 0, 3, 0, 0, 0, 0], "Marina, SSPC y FGR", "3 cargadores para arma larga y 7 aeronaves tipo Cessna; personas armadas huyeron; comunicado Semar del 7-dic 18:08 (leído) y agregado: se cuenta una vez", fuentes=[SEMA, BF46]),
 A(7, "MX-VER", "Golfo", "Veracruz", "Coatzacoalcos (Las Chopas, col. Gabriel Ramos Millán)", [2, 4, 0, 0, 33, 2, 0, 0, 0, 2], "Autoridades federales (agregado)", "fuente oficial única; los 2 detenidos tenían orden de aprehensión por homicidio calificado"),
 # --- agregado del 7-dic, publicado el 8-dic 09:24: del corte
 A(8, "MX-DUR", "Noroeste", "Durango", "Durango (capital)", [3, 0, 0, 0, 850, 9, 0, 0, 0, 1], "FGR y SSPC", "fuente oficial única; además 1 vehículo", fecha="2026-12-07", ftxt=D7, fuentes=[BF7]),
 A(9, "MX-JAL", "Occidente", "Jalisco", "Tlajomulco (San Miguel Cuyutlán)", [1, 0, 0, 0, 196, 2, 0, 0, 0, 1], "FGR, GN, Ejército y SSPC", "fuente oficial única", fecha="2026-12-07", ftxt=D7, fuentes=[BF7]),
 A(10, "MX-SIN", "Noroeste", "Sinaloa", "Escuinapa (Tecualilla, campamento)", [0, 0, 0, 0, 1064, 10, 0, 0, 0, 0], "Marina", "fuente oficial única; campamento clandestino; ropa táctica", fecha="2026-12-07", ftxt=D7, fuentes=[BF7]),
 A(11, "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (El Bajío)", [0, 5, 0, 0, 59, 6, 0, 0, 0, 0], "Ejército", "fuente oficial única; 2 chalecos tácticos", fecha="2026-12-07", ftxt=D7, fuentes=[BF7]),
 A(12, "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (carretera federal Mazatlán–Culiacán)", [0, 3, 0, 0, 0, 0, 0, 0, 0, 2], "SSPC", "fuente oficial única; cartuchos y cargadores no publicados (0 en el renglón)", fecha="2026-12-07", ftxt=D7, fuentes=[BF7]),
 A(13, "MX-SON", "Noroeste", "Sonora", "San Luis Río Colorado (col. Burócrata)", [0, 0, 7, 0, 470, 17, 0, 0, 0, 3], "Ejército, Marina, GN, PE y PM", "fuente oficial única; «siete armas de fuego», sin tipo: sin categoría", fecha="2026-12-07", ftxt=D7, fuentes=[BF7]),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-168-ARM-003", "Nuevo León", "Monterrey (Villa Mitras)", "4 granadas · 4,422 cartuchos · 73 cargadores · 0 o 4 detenidos (" + RES + ")", "Excélsior, Milenio y Telediario, sin fecha en la ruta; Diario de Yucatán 2026/12/08 y MVS 2026/12/8; difieren del agregado federal, que es el que se integra"),
 ("ARG-168-ARM-011", "Sinaloa", "Mazatlán", "8 armas largas · 16 cargadores · 1,123 cartuchos · 2 detenidos", "Meganoticias, sin fecha en la ruta: suma de los renglones -011 y -012 más otros cartuchos; no se suma"),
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
HORAS = 51 + 19 / 60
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
assert TOT == [14, 33, 7, 0, 7073, 153, 0, 0, 0, 16] and ARMAS == 54, (TOT, ND)
assert EAPN == 35, EAPN
assert AREG == {"Noroeste": [31, 3621, 76, 7], "Centro": [1, 15, 1, 6], "Noreste": [15, 3208, 72, 0], "Golfo": [6, 33, 2, 2], "Occidente": [1, 196, 2, 1]}, AREG
assert cnt == {"rojo": 5, "amarillo": 15, "verde": 1}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (21, 0, 5), (MU, HE, CU)
assert DENS == "0,41" and RPH == "0,10", (DENS, RPH)
assert (NAP, NFR, NRET) == (8, 0, 9), (NAP, NFR, NRET)
assert len(ENT) == 8 and len(ENT_ROJO) == 4, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 3, "Noreste": 0, "Occidente": 0, "Centro": 1, "Golfo": 0, "Sureste": 1}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-168-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-07" <= x["fecha"] <= "2026-12-09", x["id"]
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
    if RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 03:10 del 7, pasa a ARGOS 167")
    elif RETC in e["hecho"]: marcas.append("cláusula de retiro: si el primer hallazgo es anterior a las 03:10 del 7, 4 muertos pasan a ARGOS 167")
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
head = head.replace("<title>ARGOS 167 — Reporte Nacional de Seguridad — 2026-12-07</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE GUERRERO LA HORA DE LOS DOS HALLAZGOS, LA IDENTIFICACIÓN DE LAS VÍCTIMAS Y EL COTEJO BALÍSTICO DE LOS CASQUILLOS</b> (ARG-168-001).
      <br><b>2. SOLICITE A LA FISCALÍA DE SINALOA EL PARTE DE LOS DOS HOMICIDIOS DE ESCUINAPA Y EL TEXTO DEL MENSAJE DE LAS GLORIAS</b> (ARG-168-002, -020, -016).
      <br><b>3. SOLICITE A LAS FISCALÍAS DEL ESTADO DE MÉXICO E HIDALGO EL DÍA DEL HALLAZGO, LA CAUSA DE MUERTE Y LA CARPETA DE LA DESAPARICIÓN</b> (ARG-168-003).
      <br><b>4. SOLICITE A LA DEFENSA LA CANTIDAD Y EL TIPO DE ARMAS ASEGURADAS EN TOTOLAPAN Y LA IDENTIDAD DEL SEXTO DETENIDO</b> (ARG-168-005 y -018).
      <br><b>5. SOLICITE A LA DEFENSA Y A LA FISCALÍA DE SINALOA EL PERITAJE DEL ARTEFACTO DETONADO Y DEL OBJETO SIN ESTALLAR DE JABALÍES</b> (ARG-168-019).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-07", "2026-12-08", "2026-12-09")}
assert DIA == {"2026-12-07": 10, "2026-12-08": 11, "2026-12-09": 0}, DIA
DETF = {"018": 6}
NDETF = sum(DETF.values())
assert NDETF == 6 and all({e["id"]: e for e in E}[f"ARG-168-{k}"]["color"] == "verde" for k in DETF)
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Guerrero · Sinaloa (2) · Estado de México · Baja California"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (8) · Guerrero · Michoacán · Guanajuato · Veracruz · Morelos · Edomex · BC"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "captura federal en Tierra Caliente"),
 ptile("muertos", "Muertos por agresión", MU, "Copalillo 8 · Sinaloa 9 · otros 4; sin agresores abatidos; cálculo propio"),
 ptile("heridos", "Heridos", HE, "ninguno publicado fuera de agresores"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Axapusco 3 · Ensenada 1 · Ecatepec 1; sin causa informada"),
 ptile("armas", "Armas aseguradas", ARMAS, f"agregados federales; {EAPN} de hechos anteriores publicados en la ventana"),
 ptile("detenidos", "Detenidos", NDETF, "fichas verdes; 16 más en armamento; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, f"{NPERS} personas · FGE Guerrero"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>7-dic 03:10 → 9-dic 06:29 CDMX</b> (<b>{DUR}</b>) · lun 7 (desde 03:10; 20 h 50) · mar 8 (24 h) · mié 9 (hasta 06:29; 6 h 29) · por fecha asignada: lun 7 <b>{DIA["2026-12-07"]}</b> · mar 8 <b>{DIA["2026-12-08"]}</b> · mié 9 <b>{DIA["2026-12-09"]}</b>; reparto, <b>cálculo propio</b> · <b>ninguna recuperación</b>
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
    <b>Detenidos</b>: los 6 de ARG-168-018; los 16 de los agregados federales están en armamento, sin ficha · <b>muertos</b>: víctimas que los titulares dan por asesinadas; <b>cuerpos</b>: hallados sin causa de muerte informada · <b>armas</b>: total de la página de armamento
    <br><b>Vistos, fuera de totales</b>: <b>Mazatlán</b>, col. Colosio Sí, 2 jóvenes heridos (sin fecha en la ruta) · <b>Chilpancingo</b>, col. del PRI, 3 heridos en una tortillería (sin fecha en la ruta) · <b>Tijuana</b>, dos asesinados, uno atropellado (Zeta, ruta de mes) · <b>Los Cabos</b>, Santa Anita, cuerpo con lesiones (sin fecha en la ruta) · <b>San Pablo del Monte, Tlax.</b>, cuerpo en el límite con Puebla (Debate 20261208; día del hallazgo no fijado; fuente única) · <b>Coatzacoalcos</b>, tres narcomantas (Diario del Istmo 20261207; día de colocación no fijado) · <b>Ensenada</b>, «otro cuerpo» en el arroyo El Gallo (El Vigía 2026/12/9) {PD} con ARG-168-004.
    <br><code>FE DE ERRATAS — ARGOS 167</code>: sin correcciones · siguen abiertas las cláusulas de retiro de <b>ARG-167-001</b> (Tuxtuac: «sábado por la tarde» solo por resumen) y <b>-002</b> (Reynosa: Debate 20261207, publicación; día del hecho solo por resumen).
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-168-{i:03d}"]) for i in (1, 2, 3, 4, 19, 5, 6, 7, 8, 9, 10))
co2 = "\n".join(ficha(byid[f"ARG-168-{i:03d}"]) for i in (11, 12, 13, 14, 15, 16, 17, 20, 21, 18))
assert sorted(re.findall(r'id="(ARG-168-0\d\d)"', co1 + co2)) == sorted(byid)
assert not R

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
tiles = "\n".join([
 tile(0, "Armas cortas", tv(0), "Tijuana 7 · Durango 3 · Las Chopas 2 · Neza 1 · Tlajomulco 1"),
 tile(1, "Armas largas", tv(1), "Monterrey 15 · Mazatlán 8 · Angostura 6 · Las Chopas 4"),
 tile(2, "Sin categoría", tv(2), "«siete armas de fuego»: San Luis Río Colorado"),
 tile(3, "Cartuchos", tv(4, fmt), "Monterrey 3,208 · Escuinapa 1,064"),
 tile(4, "Cargadores", tv(5), "Monterrey 72"),
 tile(5, "Granadas", tv(6), "ninguna con cifra de autoridad"),
 tile(6, "AEI", tv(7), "ninguno con cifra de autoridad"),
 tile(7, "Explosivos", tv(8), "ninguno con cifra de autoridad"),
 tile(8, "Armamento especial", tv(3), "ninguno; 8 silenciadores en Monterrey"),
 tile(9, "Detenidos", tv(9), "en eventos con aseguramiento de armas"),
])

assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · trece renglones con cifra de autoridad, ninguno con enfrentamiento publicado; siete son hechos anteriores publicados en la ventana.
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
    <b>Fuente</b>: agregados del Gabinete de Seguridad publicados el 7-dic 09:20 (acciones del 4, 5 y 6) y el 8-dic 09:24 (acciones del 7) y comunicado de Marina del 7-dic 18:08, <b>leídos en el portal</b> · <b>Lectura regional</b> (cálculo propio): {REG}.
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
    <br><b>Cualitativo, sin cantidad</b>: Arcelia y Totolapan (ARG-168-018; Defensa, comunicado leído): armas de fuego, cargadores y cartuchos {CND} · Mazatlán, Infonavit Jabalíes (ARG-168-019): 1 artefacto explosivo casero detonado y 1 objeto presunto sin estallar, por titulares de medios, sin cifra de autoridad: no se suman.
    <br><b>Ya contados en ediciones anteriores, no se suman</b>: Concordia, La Escondida (ARG-166-ARM-001) · Tlaltenango, Tocatic (ARG-165-ARM-001) · Acayucan, Marte (ARG-164-ARM-002) · <b>Sin armas</b>: Ciudad Acuña 16 kg y Hermosillo 200 l de metanfetamina; 11 áreas de concentración de químicos en Culiacán y Santa Ana.
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
senrows_ = senrows
sent = f'''  <div class="conteo">
    <div class="tile">{svg("sentencia", 22)}<span class="lbl">Sentencias condenatorias</span><span class="num">{NSEN}</span><span class="sub">FGE Guerrero · comunicados leídos</span></div>
    <div class="tile">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">personas distintas</span></div>
    <div class="tile">{svg("cuando", 22)}<span class="lbl">Pena acumulada</span><span class="num">{PENA_M // 12} años</span><span class="sub">cálculo propio; sin penas concurrentes</span></div>
    <div class="tile">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">$2,000.00</span><span class="sub">solo «El Toluco»; 3 más ordenadas sin monto</span></div>
    <div class="tile">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">1</span><span class="sub">Guerrero</span></div>
  </div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows_}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;"><b>Fuente</b>: <code>fiscaliaguerrero.gob.mx</code>, boletines del 7-dic 15:00 a 17:30 y del 8-dic 08:43, <b>leídos en el portal</b> · fecha de la sentencia: la del boletín, salvo «El Toluco» (8-dic, expresa) · multa solo con monto en «El Toluco»: $47,066.24.</p>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Sinaloa</b><br>Navolato (El Álamo)</td><td>Acopio de armas, abreviado, 2 personas · Línea Directa 2026-12-06 y Argonmexico 2026/12/06 (titulares); republicado el 7 y el 8</td><td>9 años 9 meses 10 días ({RES})</td><td>FGR, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code> · <code>fgr.org.mx</code> con fallo TLS · primera publicación anterior a la ventana</td><td>Bajo</td></tr>
      <tr><td><b>Colima</b></td><td>Francisco «N», homicidio en grado de tentativa, abreviado («07 DIC», {RES})</td><td>no leída</td><td>FGE Colima, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code> · portal sin respuesta</td><td>No confirmado</td></tr>
      <tr><td><b>Zacatecas</b><br>Tabasco</td><td>Portación de explosivo y cartuchos, 2 personas (Imagen Zacatecas, sin fecha en la ruta)</td><td>11 años 8 meses y 3 años 11 meses ({RES})</td><td>FGR, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code> · fecha no fijada</td><td>No confirmado</td></tr>
      <tr><td colspan="6"><code>HEREDADO — NO REVERIFICADO</code>, sin novedad: Durango, Gómez Palacio (<code>POSIBLE CASO HOMÓNIMO — NO INTEGRAR HASTA VALIDACIÓN</code>) · Tabasco, D'Bar (<code>PENA COMPUESTA — REQUIERE REVISIÓN JURÍDICA</code>; fallo del 28-nov, sin boletín) · Yucatán, Kanasín (fallo sin pena) · Morelos, boletines 11716 y 11712 (portal sin respuesta; cuerpo no leído).</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, por búsqueda dirigida; <code>fgr.org.mx</code> con fallo TLS: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>21 de 32</b>; lectura directa del portal: Guerrero, Oaxaca, Yucatán, CDMX y Coahuila</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Guerrero</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>4</b>: Oaxaca · Yucatán · CDMX · Coahuila</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>16</b>: Chih, Dgo · Zac, Tamps, SLP · Jal, Ags, Gto, Mich, Nay, Col · Edomex · Ver, Tab · Chis, QRoo — Col y Tamps: portal no disponible, revisadas solo por buscador</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>10</b>: BC, BCS, Sin, Son (sin páginas indexadas; quinta edición) · NL · Pue, Tlax, Hgo, Qro · Camp</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — sentencias</td><td><b>1</b>: Morelos (<code>fiscaliamorelos.gob.mx</code> sin respuesta)</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Semar, Defensa, GN), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>fgjcdmx.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code>, <code>ssp.michoacan.gob.mx</code> · <b>denegado por el proxy</b> (403): <code>fgenay.gob.mx</code>, <code>fiscaliasinaloa.mx</code>, <code>veracruz.gob.mx</code> · <b>fallo TLS</b>: <code>fiscalia.durango.gob.mx</code>, <code>fgr.org.mx</code>, <code>spsc.campeche.gob.mx</code> · <b>conexión fallida</b>: <code>comunicacion.fiscaliamichoacan.gob.mx</code>, <code>fgecolima.mx</code> · <b>sin respuesta</b>: <code>fiscaliamorelos.gob.mx</code>, <code>fgjtam.gob.mx</code>: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: barrido por día (lun 7, mar 8, madrugada del 9) de los seis equipos; NL solo con consulta amplia · <b>armamento</b>: lectura directa de los agregados federales, Semar, Defensa, SSP Zacatecas, SSP Michoacán, FGEO, FGE Guerrero, FGJCDMX, FGE Yucatán y FGE Coahuila; <b>20 de 32 por dominio oficial o búsqueda dirigida</b> · <code>NO REVISADA</code> por dominio (12): BC, BCS, Son, Chih, Sin, Dgo · NL · Edomex, Mor, Qro · Tab, Chis</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 2 fichas (21 en total), 13 renglones de armamento y 7 sentencias; ningún rojo con comunicado de fiscalía</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Alto impacto en cuatro entidades</b>: norte de Guerrero, sur de Sinaloa, oriente del Estado de México y Ensenada; ningún rojo en Noreste, Occidente ni Golfo.
      <br><b>2.</b> <b>Mayor gravedad: el homicidio múltiple de Copalillo.</b>
      <br><b>3.</b> <b>Sinaloa concentra la violencia operativa y suma un ataque con explosivo casero en Mazatlán</b>, sin confrontación publicada con autoridades.
      <br><b>4.</b> <b>Ningún rojo cuenta con comunicado de fiscalía</b>; la respuesta institucional verificada es federal y judicial: captura de un mando de plaza y condenas en Guerrero.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES: VENTANA DE 51 H 19 MIN, TRES FECHAS DE CALENDARIO, FRENTE A 17 H 38 MIN DE 167. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. EJECUCIÓN EN GRUPO CON FUSILES DE ASALTO EN ZONA RURAL DEL NORTE DE GUERRERO</b> (ARG-168-001). Línea: <b>solicitar el cotejo balístico en IBIS y vigilar desplazamiento en las comunidades vecinas</b>.
      <br><b>2. ARTEFACTOS EXPLOSIVOS CASEROS CONTRA VIVIENDAS EN MAZATLÁN, PATRÓN REPETIDO EN EL MISMO FRACCIONAMIENTO</b> (ARG-168-019). Línea: <b>solicitar el peritaje de composición y vigilar el Infonavit Jabalíes</b>.
      <br><b>3. EL SUR DE SINALOA ATACA A TRABAJADORES DE SERVICIOS EN SU LUGAR DE TRABAJO O AL LLEGAR A CASA</b> (ARG-168-002, -020). Línea: <b>vigilar amenazas contra personal de salud y de transporte en Escuinapa</b>.
      <br><b>4. LOS MENSAJES JUNTO A LOS CUERPOS EN CULIACÁN PODRÍAN PERMITIR ATRIBUIR AUTORÍA; CONTENIDO NO PUBLICADO, REQUIERE VALIDACIÓN</b> (ARG-168-016). Línea: <b>solicitar el texto y cruzarlo con mensajes de semanas previas</b>.
      <br><b>5. RESISTENCIA ARMADA A UNA CAPTURA FEDERAL EN TIERRA CALIENTE: RIESGO DE RELEVO VIOLENTO</b> (ARG-168-005, -018). Línea: <b>vigilar represalias en Arcelia y Totolapan las próximas 72 horas</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>gabinetedeseguridad.gob.mx</b> — cifras preliminares de homicidio no extraídas en esta edición · <b>SESNSP e INEGI</b>: <code>NO REVISADOS</code> en esta edición.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "agregado de las acciones del 4, 5 y 6-dic, publicado el 7-dic 09:20, dentro de la ventana: sus renglones son <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code> · agregado de las acciones del 7-dic, publicado el 8-dic 09:24: del corte · agregado del 8-dic: no publicado al cierre; consulta por día, por agregado y por título sin dominio (<code>SIN RESULTADO INDEXADO EN VENTANA</code>) · Marina: aeronaves de Arroyo Hondo (7-dic 18:08) · Defensa: La Nueva Familia Michoacana (8-dic 21:49), sin cantidades · Guardia Nacional: último 3-dic, sin comunicado operativo en la ventana")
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
# la ventana de 168 toca tres fechas de calendario (7, 8 y 9-dic); la plantilla de 167 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1, "plantilla de 167 con WINDOW_DAYS = 2"
script = script.replace("WINDOW_DAYS = 2;", "WINDOW_DAYS = 3;")
assert script.count("WINDOW_DAYS = 3;") == 1 and "WINDOW_DAYS = 2;" not in script
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
