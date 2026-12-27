# -*- coding: utf-8 -*-
# Generador de datos de ARGOS 182.
# Uso: python3 tools/datos-argos-182.py reports/argos-2026-12-26.html reports/argos-2026-12-27.html
# Ventana: sáb 26-dic 11:06 → dom 27-dic 10:56 CDMX (23 h 50 min; sáb 26 · dom 27). Archivo: argos-2026-12-27.html.
# La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM).
# Las fichas se citan por clave (@clave@): el ARG-ID lo da el orden del arreglo.
import sys, re, json, os, html as H

NUM, FECHA, HORA = "182", "2026-12-27", "10:56"
CONSULTA = "2026-12-27, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "23 h 50 min"
ESTR = {"★★★☆☆": "🟡 Medio", "★★☆☆☆": "🟠 Bajo", "★★★★☆": "🟢 Alto"}
FLAG = {"rojo": ("alto", "ROJO"), "amarillo": ("medio", "AMARILLO"), "verde": ("bajo", "VERDE"), "rec": ("sindato", "RECUPERACIÓN")}
SEM = {"rojo": "🔴 Rojo", "amarillo": "🟡 Amarillo", "verde": "🟢 Verde"}
FR = "<code>FRONTERA DE VENTANA — HORA NO FIJADA</code>"
AP = "<code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code>"
SB = "<span class=\"muted-note\">SIN BOLETÍN</span>"
PR = " <span class=\"muted-note\">(solo por resumen)</span>"
RET = "<code>SI RESULTA ANTERIOR A LAS 11:06 DEL 26, ES DE LA VENTANA DE ARGOS 181 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 11:06 DEL 26, ARGOS 181, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 11:06 DEL 26, SE RETIRA DE ESTE TOTAL</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

D26, D27 = "2026-12-26", "2026-12-27"
RUTA26, RUTA27 = "SÁB 26-DIC, POR RUTA", "DOM 27-DIC, POR RUTA"
P26, P27 = "PUBL. SÁB 26-DIC", "PUBL. DOM 27-DIC"
NODIA = "día de la acción no publicado"
AF = "Arma de fuego; calibre no publicado"
NI = "No identificados · sin detenidos publicados"
E, F, K = [], {}, {}
# clave, color, (estado, región, entidad), municipio, fecha, hora, día, título, lugar, publicación, marcas, saldo, panel, fechadas, campos F, …
def add(k, color, geo, mun, fecha, hora, dia, title, lugar, pub, marcas, saldo, panel, fech, f, **kw):
    i = len(E) + 1
    hecho = " · ".join([lugar, pub] + marcas + [saldo] + ([] if color == "verde" or "detenid" in saldo or "detención" in saldo else [NOD]))
    e = ev(i, color, *geo, mun, fecha, hora, dia, hora, title, hecho, panel, fech, hk=100 - i, **kw)
    e["F"] = f; E.append(e); K[k] = e["id"]; F[f"{i:03d}"] = f

GUA, MIC = ("MX-GUA", "Occidente", "Guanajuato"), ("MX-MIC", "Occidente", "Michoacán")
VER, OA = ("MX-VER", "Golfo", "Veracruz"), ("MX-OAX", "Sureste", "Oaxaca")
MEX, SIN = ("MX-MEX", "Centro", "Estado de México"), ("MX-SIN", "Noroeste", "Sinaloa")
GRO, CMX = ("MX-GRO", "Sureste", "Guerrero"), ("MX-CMX", "Centro", "Ciudad de México")
BCN, ZAC = ("MX-BCN", "Noroeste", "Baja California"), ("MX-ZAC", "Noreste", "Zacatecas")
CHH, PUE = ("MX-CHH", "Noroeste", "Chihuahua"), ("MX-PUE", "Centro", "Puebla")
TAM, SLP = ("MX-TAM", "Noreste", "Tamaulipas"), ("MX-SLP", "Noreste", "San Luis Potosí")
JAL, NAY = ("MX-JAL", "Occidente", "Jalisco"), ("MX-NAY", "Occidente", "Nayarit")
DUG, ROO = ("MX-DUR", "Noroeste", "Durango"), ("MX-ROO", "Sureste", "Quintana Roo")  # regiones del radar (STATE_REGION)
CHP, TLA, NLE = ("MX-CHP", "Sureste", "Chiapas"), ("MX-TLA", "Centro", "Tlaxcala"), ("MX-NLE", "Noreste", "Nuevo León")
HR = "hora solo por resumen; ninguna fuente institucional"

ANT = ": anterior a la apertura"
SR = "sin detenidos publicados"
# ======================= ROJOS
add("coat", "rojo", VER, "Coatzacoalcos (col. Teresa Morales)", D27, "publicado el domingo 27, por ruta; sábado 26 ~22:00 (solo por resumen)", P27,
    "VERACRUZ · COATZACOALCOS — ATAQUE A BALAZOS AFUERA DE UN BAR: UN MUERTO Y AL MENOS UN HERIDO",
    "Coatzacoalcos · <code>COL. TERESA MORALES</code>, por titulares", "publicado el domingo 27-DIC, por ruta (Imagen del Golfo 20261227-0016: «Ataque armado afuera de bar en Coatzacoalcos deja un muerto y varios lesionados»; XEU 1445091: «deja un muerto y un herido»)",
    ["sábado 26, ~22:00" + PR], "<b>1 hombre muerto y al menos 1 herido</b>, por titulares", "<b>1 muerto y al menos 1 herido</b> («varios», según otro titular)", ["Imagen del Golfo (20261227)", "Diario del Istmo (20261227)", "Municipio Sur (2026/12/27)"],
    dict(tipo="homicidio", lug="Afuera de un bar, col. Teresa Morales, Coatzacoalcos (titulares); calle Bonampak (resumen)", cuando="Publicado el dom 27-dic (ruta) · sáb 26, ~22:00 (resumen)", vic="<b>1 hombre muerto y 1 herido</b> (titulares de XEU y El Piñero); «varios lesionados», según Imagen del Golfo", agr=NI, modus="<b>Ataque a balazos</b> afuera de un bar (titulares)", armas=AF, rsv="heridos: uno o varios"),
    N=1, R=5, mu=1, he=1, impacto="grande", nac="N+ (sin fecha en la ruta)", campo="heridos contradichos; hora solo por resumen", desl="Sin ficha previa. Se cuenta el mínimo de heridos. ARG-172-014, -175-012 (Coatzacoalcos): otros hechos.")
add("leon", "rojo", GUA, "León (Villas de San Juan)", D27, "domingo 27, por ruta; poco antes de la 01:00 (solo por resumen)", RUTA27,
    "GUANAJUATO · LEÓN — IRRUMPEN EN UNA VIVIENDA: MATAN A UNA MUJER Y HIEREN A SU ESPOSO",
    "León · <code>VILLAS DE SAN JUAN</code>, por titular", "domingo 27-DIC, por ruta (Correo 2026/dec/27, nota 174808: «Asesinan a mujer y dejan a su pareja herida tras irrupción armada en su casa en León»; AM 2026/12/27, nota 1881679)",
    ["poco antes de la 01:00" + PR], "<b>1 mujer muerta y 1 hombre herido</b>, por titulares", "<b>1 mujer muerta y 1 hombre herido</b>, grave", ["Correo (2026/dec/27)", "AM (2026/12/27)"],
    dict(tipo="homicidio", lug="Vivienda en Villas de San Juan, León (titular)", cuando="Dom 27-dic (ruta) · poco antes de la 01:00 (resumen)", vic="<b>1 mujer muerta y su esposo herido</b>, grave; dormían (titular)", agr=NI, modus="<b>Irrupción armada en una vivienda</b> (titular)", armas=AF, rsv="hora por resumen"),
    R=2, mu=1, he=1, impacto="grande", campo=HR, desl="Sin ficha previa. ARG-181-019 (Santa Clara, León): otro hecho. Ruta con nombre: se cita por emisor y número.")
add("expl", "rojo", SIN, "Mazatlán (Marina Mazatlán)", D26, "sábado 26, por ruta; primeras horas, antes de las 07:00 locales, 08:00 CDMX (solo por resumen; anterior a la apertura)", RUTA26,
    "SINALOA · MAZATLÁN — ATACAN UN RESTAURANTE CON EXPLOSIVOS; MARINA NEUTRALIZA UN SEGUNDO ARTEFACTO",
    "Mazatlán · Marina Mazatlán, por titulares", "sábado 26-DIC, por ruta (Luz Noticias 2026-12-26, nota 320907: «Atacan con explosivo restaurante en zona de la Marina Mazatlán; hallan segundo artefacto sin detonar»; Los Noticieristas 2026/12/26)",
    ["primeras horas" + PR + ANT, AP, RET], "2 artefactos explosivos improvisados, por titulares · ningún lesionado, por resumen", "<b>2 artefactos explosivos improvisados</b> contra un restaurante; daños, sin heridos", ["Luz Noticias (2026-12-26)", "Línea Directa (2026-12-26)", "Los Noticieristas (2026/12/26)", "Infobae (2026/12/27)", "La Silla Rota (2026/12/26)"],
    dict(tipo="explosivo", lug="Restaurante en Marina Mazatlán (titulares)", cuando="Sáb 26-dic (ruta) · primeras horas, antes de las 08:00 CDMX (resumen)", vic="Ninguna (resumen); <b>daños materiales</b> (titular)", agr=NI, modus="<b>Artefactos arrojados contra un comercio; uno detonó</b> (titular); segundo ataque en menos de un mes en la zona (titular, Infobae). La empresa lo atribuye a vandalismo (titular)", armas="<b>2 artefactos explosivos improvisados</b> (titulares)", aut="Marina (citada por medios); sin comunicado en su listado, leído", rsv="hora previa, por resumen"),
    N=2, R=8, impacto="grande", nac="Infobae · La Silla Rota", campo="hora solo por resumen y anterior a la apertura; ningún comunicado leído", desl="Sin ficha previa. Ataque y hallazgo de los artefactos, un solo hecho: Luz Noticias los une en el titular. ARG-145-REC-002 (misma zona, 29-oct): otro hecho.")
add("cist", "rojo", TAM, "Reynosa (zona rural poniente, resumen)", D26, "sábado 26, por ruta; hora no publicada", RUTA26,
    "TAMAULIPAS · REYNOSA — COLECTIVO LOCALIZA RESTOS ÓSEOS CALCINADOS EN UNA CISTERNA",
    "Reynosa", "sábado 26-DIC, por ruta (Debate 20261226-0162: «Hallan restos calcinados en cisterna de Reynosa»); Excélsior: «Colectivo localiza restos óseos calcinados en una cisterna en Reynosa»",
    ["hora no publicada", FR, RET], "<b>restos óseos calcinados</b>, número de personas no publicado", "<b>Restos óseos calcinados</b>; número de personas no publicado", ["Debate (20261226)"],
    dict(tipo="hallazgo", lug="Cisterna en Reynosa (titulares); zona rural al poniente (resumen)", cuando="Sáb 26-dic (ruta) · hora no publicada", vic="<b>Restos óseos calcinados</b> (titulares); número de personas no publicado", agr=NI, modus="<b>Restos calcinados en una cisterna</b>; hallazgo de un colectivo de búsqueda (titulares)", rsv="hora y personas no publicadas"),
    N=1, R=3, impacto="grande", nac="Excélsior (sin fecha en la ruta)", campo="hora no publicada; ninguna fuente institucional", desl="No suma a cuerpos: cantidad no publicada. ARG-181-007 (auto calcinado, Reynosa) y ARG-181-011 (Matamoros): otros hallazgos.")
# ======================= AMARILLOS
add("rivi", "amarillo", SIN, "Mazatlán (Jardines de la Riviera)", D26, "sábado 26, por ruta; tarde, ~18:20 local, 19:20 CDMX (solo por resumen)", RUTA26,
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN HOMBRE DENTRO DE SU VIVIENDA",
    "Mazatlán · <code>JARDINES DE LA RIVIERA</code>, por titulares", "sábado 26-DIC, por ruta (Luz Noticias 2026-12-26, nota 320957: «Asesinan a balazos a un hombre dentro de su vivienda en Jardines de la Riviera, Mazatlán»)",
    ["~19:20 CDMX" + PR, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> en su vivienda", ["Luz Noticias (2026-12-26)", "Los Noticieristas (2026/12/26)", "Línea Directa (2026-12-26)"],
    dict(tipo="homicidio", lug="Vivienda en Jardines de la Riviera, Mazatlán (titulares)", cuando="Sáb 26-dic (ruta) · ~18:20 local, 19:20 CDMX (resumen)", vic="<b>1 hombre muerto</b> (titulares), de 36 años (titular) o 32 (resumen)", agr=NI, modus="<b>Ataque a balazos dentro de su domicilio</b> (titulares)", armas=AF, rsv="hora por resumen"),
    R=5, mu=1, impacto="mediano", campo=HR, desl="Sin ficha previa. Ruta con nombre (Línea Directa 1755715): se cita por emisor y número.")
add("coso", "amarillo", VER, "Cosoleacaque (Barrio Segundo)", D27, "publicado el domingo 27, por ruta; noche del sábado 26 (solo por resumen)", P27,
    "VERACRUZ · COSOLEACAQUE — ASESINAN A BALAZOS A UN HOMBRE DENTRO DE SU AUTOMÓVIL",
    "Cosoleacaque · <code>BARRIO SEGUNDO</code>, por titular", "publicado el domingo 27-DIC, por ruta (Diario del Istmo 20261227-0001: «Asesinan a conductor dentro de un automóvil en el Barrio Segundo de Cosoleacaque»; Golpe Político 2026/12/27)",
    ["noche del sábado 26" + PR], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> en su auto", ["Diario del Istmo (20261227)", "Golpe Político (2026/12/27)"],
    dict(tipo="homicidio", lug="Barrio Segundo, Cosoleacaque (titular)", cuando="Publicado el dom 27-dic (ruta) · noche del sáb 26 (resumen)", vic="<b>1 hombre muerto</b> (titulares), de 26 años (titular)", agr=NI, modus="<b>Ataque a balazos a un conductor</b>, tras una persecución (titulares)", armas=AF, rsv="hora por resumen"),
    R=3, mu=1, impacto="mediano", campo=HR, desl="La Nigua (26 años, persecución) y Diario del Istmo se tratan como un solo hecho por municipio, auto y noche; inferencia propia.")
add("huhu", "amarillo", PUE, "Huehuetlán el Chico (Tzicatlán)", D27, "publicado el domingo 27, por ruta; tarde del sábado 26 o madrugada del 27, contradicho (resumen)", P27,
    "PUEBLA · HUEHUETLÁN EL CHICO — ASESINAN A BALAZOS A UNA MUJER QUE TRABAJABA EN UNA FIESTA",
    "Huehuetlán el Chico · Tzicatlán, por titular", "publicado el domingo 27-DIC, por ruta (Reto Diario 2026/12/27: «Reclaman falta de policía tras ataque que dejó una mujer muerta en Huehuetlán el Chico»); Almanaque: «Asesinan a balazos a una joven afuera de un salón de fiestas»",
    ["hora contradicha" + PR], "<b>1 mujer muerta</b>, por titulares", "<b>1 mujer muerta</b> afuera de un salón de fiestas", ["Reto Diario (2026/12/27)"],
    dict(tipo="homicidio", lug="Afuera de un salón de fiestas, Tzicatlán, Huehuetlán el Chico (titulares)", cuando="Publicado el dom 27-dic (ruta) · ~18:40 del sáb 26 o madrugada del 27 (resumen)", vic="<b>1 mujer muerta</b>, de Axochiapan, Mor., trabajadora de un equipo de sonido (titulares)", agr=NI, modus="<b>Ataque a balazos</b> (titular); otra versión refiere privación de la libertad previa (resumen)", armas=AF, aut="FGE Puebla (citada por medios); sin comunicado leído", rsv="hora y mecánica contradichas"),
    R=4, mu=1, impacto="mediano", campo="hora y mecánica contradichas; ninguna fuente institucional", desl="Sin ficha previa. Xonacatlán, Edomex (24-dic, salón de fiestas): otro hecho, en vistos.")
add("penj", "amarillo", GUA, "Pénjamo (zona centro)", D27, "publicado el domingo 27, por ruta; tarde del sábado 26 (solo por resumen)", P27,
    "GUANAJUATO · PÉNJAMO — ATAQUE EN LA ZONA CENTRO DEJA UN HOMBRE MUERTO",
    "Pénjamo · <code>ZONA CENTRO</code>, por titular", "publicado el domingo 27-DIC, por ruta (AM 2026/12/27, nota 1881662: «Ataque en la Zona Centro de Pénjamo deja un hombre muerto»)",
    ["tarde del sábado 26" + PR], "<b>1 hombre muerto</b>, por titular", "<b>1 hombre muerto</b>", ["AM (2026/12/27)"],
    dict(tipo="homicidio", lug="Zona Centro de Pénjamo (titular)", cuando="Publicado el dom 27-dic (ruta) · tarde del sáb 26 (resumen)", vic="<b>1 hombre muerto</b> (titular)", agr=NI, modus="<b>Ataque armado</b> (titular)", armas=AF, rsv="fuente única"),
    R=1, mu=1, conf="★★☆☆☆", campo="un solo medio", desl="FUENTE ÚNICA. ARG-147-005 (zona centro, 4-nov): otro hecho.")
add("play", "amarillo", ROO, "Playa del Carmen (fracc. Pescadores)", D27, "domingo 27, por ruta; primeras horas (solo por resumen; hora contradicha)", RUTA27,
    "QUINTANA ROO · PLAYA DEL CARMEN — EJECUTAN A UN HOMBRE EN UN ÁREA VERDE",
    "Playa del Carmen · <code>FRACC. PESCADORES</code>, por titular", "domingo 27-DIC, por ruta (PorEsto 2026/12/27: «Ejecutan a hombre en área verde del fraccionamiento Pescadores en Playa del Carmen»)",
    ["primeras horas" + PR], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b>", ["PorEsto (2026/12/27)"],
    dict(tipo="homicidio", lug="Área verde del fracc. Pescadores, Playa del Carmen (titular)", cuando="Dom 27-dic (ruta) · primeras horas (resumen)", vic="<b>1 hombre muerto</b> (titular)", agr=NI, modus="<b>Ejecución</b> en un espacio abierto (titular)", armas=AF, rsv="hora contradicha, por resumen"),
    R=3, mu=1, impacto="mediano", campo="hora contradicha y solo por resumen", desl="Sin ficha previa. ARG-181-023 (cenote, In House): otro hecho.")
add("ixta", "amarillo", TLA, "Ixtacuixtla (San Antonio Atotonilco)", D26, "sábado 26, por ruta; ~16:40 (solo por resumen)", RUTA26,
    "TLAXCALA · IXTACUIXTLA — SUJETOS ARMADOS QUEMAN DOS VEHÍCULOS EN ATOTONILCO",
    "Ixtacuixtla · Atotonilco, por titular", "sábado 26-DIC, por ruta (Gentetlx 2026/12/26: «Sujetos armados queman dos vehículos en Atotonilco, Ixtacuixtla»); Quadratín: «Persecución desde Puebla a Tlaxcala y queman 2 vehículos»",
    ["~16:40" + PR, RET], "2 vehículos quemados · ningún lesionado ni detenido, por resumen", "<b>2 vehículos quemados</b> por sujetos armados", ["Gentetlx (2026/12/26)"],
    dict(tipo="vehiculos", lug="San Antonio Atotonilco, Ixtacuixtla (titular)", cuando="Sáb 26-dic (ruta) · ~16:40 (resumen)", vic="Ninguna publicada; paradero de los ocupantes, no publicado (resumen)", agr="Sujetos armados (titular) · sin detenidos (resumen)", modus="<b>Quema de dos vehículos</b> (titulares), tras una persecución desde Puebla, según Quadratín", armas="Arma de fuego (titular); calibre no publicado", rsv="persecución sin confirmar"),
    R=4, impacto="mediano", campo=HR, desl="Sin ficha previa. La intervención de Marina y de la policía de Puebla consta solo por resumen y sin confirmar: no se publica como hecho.")
add("lomb", "amarillo", SIN, "Mazatlán (col. Loma Bonita)", D26, "sábado 26, por ruta; hora no publicada", RUTA26,
    "SINALOA · MAZATLÁN — BALEAN UNA VIVIENDA Y UNA MOTOCICLETA",
    "Mazatlán · <code>COL. LOMA BONITA</code>, por titular", "sábado 26-DIC, por ruta (Los Noticieristas 2026/12/26, nota 167442: «Balean vivienda y motocicleta durante ataque armado en la colonia Loma Bonita de Mazatlán»)",
    ["hora no publicada", FR, RET], "ninguna víctima en el titular", "Vivienda y motocicleta baleadas", ["Los Noticieristas (2026/12/26)"],
    dict(tipo="agresion", lug="Col. Loma Bonita, Mazatlán (titular)", cuando="Sáb 26-dic (ruta) · hora no publicada", vic="Ninguna en el titular", agr=NI, modus="<b>Disparos contra una vivienda y una motocicleta</b> (titular)", armas=AF, rsv="fuente única; hora no publicada"),
    R=1, conf="★★☆☆☆", campo="un solo medio; hora no publicada", desl="FUENTE ÚNICA. Sin ficha previa.")
add("vivi", "amarillo", SIN, "Culiacán (Los Ángeles y Los Almendros)", D26, "sábado 26, por ruta, la incendiada; la baleada, día no fijado; hora no publicada", "SÁB 26-DIC, POR RUTA",
    "SINALOA · CULIACÁN — BALEAN UNA VIVIENDA E INCENDIAN OTRA",
    "Culiacán", "sábado 26-DIC, por ruta (Línea Directa 2026-12-26, nota 1755740: «Vandalizan e incendian una vivienda en Los Almendros»); Diario de Yucatán 2026/12/27: «Balean una casa e incendian otra en distintos sectores de Culiacán»",
    ["hora no publicada", FR, RET], "ninguna víctima, por resumen", "<b>2 viviendas atacadas</b>: una baleada y otra incendiada", ["Diario de Yucatán (2026/12/27)", "Línea Directa (2026-12-26)"],
    dict(tipo="agresion", lug="Los Almendros (titular) y Los Ángeles (ruta), Culiacán", cuando="Sáb 26-dic (ruta, la incendiada) · la baleada, día no fijado · hora no publicada", vic="Ninguna (resumen)", agr="Dos sujetos en motocicleta en Los Almendros (resumen) · " + SR, modus="<b>Disparos contra una vivienda e incendio de otra</b> (titulares)", armas=AF, rsv="hora; vínculo no acreditado"),
    R=3, campo="hora no publicada; día de la vivienda baleada no fijado", desl="Dos ataques en una ficha, como los publican los medios; que tengan un mismo autor no consta.")
# ======================= VERDES
add("reca", "verde", GRO, "Acapulco", D26, "sábado 26 (solo por resumen); hora no publicada", "SÁB 26-DIC, POR RESUMEN",
    "GUERRERO · ACAPULCO — RECAPTURAN AL SEGUNDO FUGADO DEL PENAL",
    "Acapulco", "N+: «Recapturan a segundo reo que se fugó del penal de Acapulco durante motín»; Quadratín Guerrero (sin fecha en la ruta)",
    ["sábado 26" + PR, FR, RETD, "seguimiento de ARG-179-REC-001"], "<b>1 detenido</b>, por titulares; sin comunicado leído", "<b>1 recapturado</b>, según medios", [],
    dict(tipo="detencion", lug="Lugar de la captura no publicado (resumen)", cuando="Sáb 26-dic (resumen) · hora no publicada", agr="<b>1 recapturado</b>, segundo de los dos fugados (titulares)", modus="<b>Fuga durante un motín</b> el 21-dic (ARG-179-REC-001); fuera del corte", aut="SSP Guerrero (citada por medios); portal no disponible", rsv="día por resumen"),
    N=1, R=2, impacto="mediano", nac="N+ (sin fecha en la ruta)", campo="día solo por resumen; ningún comunicado leído", desl="ARG-181-026: el primer recapturado. Fuera del total de detenidos: ninguna autoridad leída.")
add("garc", "verde", NLE, "García", D27, "publicado el domingo 27, por ruta; día de la detención no publicado", P27,
    "NUEVO LEÓN · GARCÍA — DETIENEN A UN HOMBRE INVESTIGADO POR UN HOMICIDIO EN MONTERREY",
    "García", "publicado el domingo 27-DIC, por ruta (MVS 2026/12/27, nota 758126: «Detienen en García a hombre investigado por homicidio en Monterrey»)",
    [RETP], "<b>1 detenido</b>, por titulares; sin comunicado leído", "<b>1 detenido</b>, según medios", ["MVS (2026/12/27)"],
    dict(tipo="detencion", lug="García, Nuevo León (titulares)", cuando="Publicado el dom 27-dic (ruta) · día no publicado", vic="Homicidio en Monterrey (titular), col. Independencia (resumen); fuera del corte", agr="<b>1 detenido</b>, de 26 años (resumen), ligado a un grupo delictivo (titular)", modus="<b>Homicidio</b>; llevaba droga (titular)", aut="Fuerza Civil (citada por medios); sin comunicado leído", rsv="día no publicado"),
    N=2, R=2, impacto="mediano", nac="MVS · Milenio", campo=NODIA + "; ningún comunicado leído", desl="Sin ficha previa. Fuera del total de detenidos: ninguna autoridad leída.")
add("huay", "verde", OA, "San Andrés Huayápam", D26, "boletín del sábado 26, 16:39; día de la detención no publicado", P26,
    "OAXACA · SAN ANDRÉS HUAYÁPAM — APREHENDEN A UN HOMBRE POR VIOLENCIA FAMILIAR",
    "San Andrés Huayápam", "boletín FGEO 3,112, 26-DIC 16:39 (leído)", [RETP], "<b>1 detenido</b> por orden de aprehensión", "<b>1 detenido</b> por violencia familiar", ["portal.fgeo.gob.mx, boletín 3,112, 26-dic 16:39 (leído)"],
    dict(tipo="detencion", lug="San Andrés Huayápam, Oaxaca (boletín)", cuando="Boletín del sáb 26-dic 16:39 · día no publicado", agr="<b>1 detenido</b> (boletín)", modus="<b>Violencia familiar</b>, hechos de julio a octubre de 2026 en Tlalixtac de Cabrera (boletín); fuera del corte", aut="FGEO (boletín)", rsv="día de detención no publicado"),
    I=1, inst="FGEO (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa.")


def ref(s):  # @clave@ → ARG-ID
    return re.sub(r"@(\w+)@", lambda m: K[m.group(1)], s)
for _e in E:  # las fichas se citan entre sí: se resuelven aquí para que el JS no lleve claves
    for _k in ("hecho", "desl", "panel"): _e[_k] = ref(_e[_k])
    for _k in _e["F"]: _e["F"][_k] = ref(_e["F"][_k])

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana (hora del propio portal).
def sj(n, com, mun, delito, pena, multa, rep, tipo, per=1, conf="Medio", fis="Fiscalía de Jalisco", ent="Jalisco"):
    return dict(id=f"ARG-{NUM}-SEN-{n:03d}", fis=f"{fis} · comunicado {com} (leído)", ent=ent + " · " + mun, delito=delito, n=per, conf=conf, pena=pena, multa=multa, rep=rep, tipo=tipo, firme="no informada")
AB = "Condenatoria, procedimiento abreviado; fecha de la resolución no publicada"
SEN = [
 sj(1, "2381, 27-dic 08:49", "Guadalajara", "Narcomenudeo, posesión simple (25-jul-2020)", "6 meses 20 días", "1,129 pesos", "1,000 pesos", AB),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (1, 1)
PENA, MULTA, REPAR = "6 meses y 20 días", 1129, 1000
PEND = ": <code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code>"
SENMED = [("Quintana Roo · FGE (resumen)", "Homicidio calificado de un mototaxista, Cancún", "5 (titular)", "50 y 25 años (resumen)", "El Sureste y Turquesa News, sin fecha en la ruta; anuncio del 23-dic, por resumen: anterior a la ventana" + PEND),
          ("Puebla · autoridad no vista en titular", "Secuestro agravado, Chachapa", "2 (titular)", "50 años (titular)", "Reto Diario (2026/12/23); anterior a la ventana" + PEND),
          ("Tabasco · FGR (resumen)", "Portación de arma de fuego, Huimanguillo", "1 (titular)", "4 años (titular)", "Quadratín Tabasco, sin fecha en la ruta; 25-dic, por resumen: anterior a la ventana" + PEND)]

R = []
for r in R:
    r["color"] = "rec"; r["col_orig"] = "rojo"; r["impacto"] = "grande"

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
def A(i, est, reg, ent, mun, c, corp, nota, fecha, ftxt, nd=None, ficha=None, fuentes=None, color="verde", conf="Medio", integra=True):
    d = dict(id=f"ARG-{NUM}-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf=conf, nota=nota, integra=integra, ficha=ficha or f"ARG-{NUM}-ARM-{i:03d}", fuentes=fuentes)
    if nd: d["nd"] = nd
    return d
def aparte(a): return "EVENTO ANTERIOR" in a["fecha_txt"] or "SIN SUMAR" in a["fecha_txt"]
ARM = []  # ninguna cifra de armamento de autoridad con el día dentro de la ventana
for a in ARM: a["ficha"] = ref(a["ficha"])
MED = [("@expl@", "Sinaloa", "Mazatlán (Marina Mazatlán)", "<b>2 artefactos explosivos improvisados</b> (titulares)", "Los Noticieristas y Línea Directa (2026-12-26); uno detonó en el ataque de la ficha y el otro lo neutralizó Marina; ningún comunicado en el listado de Marina, leído"),
       ("—", "Chihuahua", "Guadalupe y Calvo", "<b>1 fusil Barrett, 7 cargadores y 105 cartuchos</b> (resumen); 2 detenidos (titular)", "La Jornada (2026/12/26), Informador (20261226) y UnoTV; acción del 25-dic, por resumen: ventana de ARGOS 181"),
       ("—", "Michoacán", "Zinapécuaro", "<b>1 ametralladora 5.56, 1 arma larga, 6 cargadores y 390 cartuchos</b> (resumen); campamento inhabilitado (titular)", "El Diario del Noroeste (2026/dec/26) y Zócalo; acción del 25-dic, por resumen: ventana de ARGOS 181"),
       ("—", "Sinaloa", "Concordia (brecha a la carretera El Salto–Villa Unión)", "<b>4 armas, 8 cargadores y 165 cartuchos</b> (resumen)", "La Jornada (2026/12/26); acción del 25-dic, por resumen: ventana de ARGOS 181"),
       ("—", "Nayarit", "Huajicori", "<b>1 arma larga, 7 cargadores y 330 cartuchos</b> (titular)", "Debate (20261225): publicado en la ventana de ARGOS 181; día de la acción no publicado"),
       ("—", "San Luis Potosí", "Varios municipios, sin nombrar", "<b>2 armas cortas, 2 cargadores y 11 cartuchos</b> (resumen)", "Potosí Noticias (2026/12/26); agregado estatal, periodo no publicado")]

MED = [tuple(ref(x) for x in m) for m in MED]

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
HORAS = 23 + 50 / 60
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
assert TOTV == TOTP == [0] * 10, (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if aparte(a) else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert ARMAS == 0, (TOT, ARMAS)
assert cnt == {"rojo": 4, "amarillo": 8, "verde": 3}, cnt
assert (MU, HE, CU) == (7, 2, 0), (MU, HE, CU)
assert len(ENT) == 10 and len(ENT_ROJO) == 4, (ENT, ENT_ROJO)
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-26" <= x["fecha"] <= "2026-12-27", x["id"]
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
_P["municion"] = _P["contrabando"] = _P["aseguramiento"]
_P["vehiculos"] = '<path d="M3 16v-4l2-5h12l3 5v4zM3 12h17"/><circle cx="7" cy="17" r="2"/><circle cx="16" cy="17" r="2"/>'
_P["motin"] = '<path d="M4 3h16v18H4zM8 3v18M12 3v18M16 3v18"/>'
def svg(k, w=14):
    return f'<svg class="ico" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-2px;flex:none;">{_P[k]}</svg>'
TIPO_TXT = {"homicidio": "Homicidio", "autoridad": "Agresión a autoridad", "hallazgo": "Hallazgo de cuerpos", "agresion": "Agresión armada", "detencion": "Detención", "rescate": "Localización de víctimas", "explosivo": "Ataque con explosivos", "laboratorio": "Laboratorio clandestino", "aseguramiento": "Aseguramiento de droga", "municion": "Aseguramiento de munición", "vehiculos": "Quema de vehículos", "contrabando": "Contrabando", "motin": "Motín"}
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 11:06 del 26; si se confirma, pasa a ARGOS 181")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 11:06 del 26, pasa a ARGOS 181")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 11:06 del 26, pasa a ARGOS 181")
    if "VENTANA DE ORIGEN" in e["hecho"]: marcas.append("ventana de origen: " + e["orig"] + "; fuera de los totales")
    if "DÍA SOLO POR RESUMEN" in e["hecho"]: marcas.append("día sin titular que lo fije")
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
head = head.replace("<title>ARGOS 181 — Reporte Nacional de Seguridad — 2026-12-26</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
assert f"<title>ARGOS {NUM}" in head
if ".exec a{" not in head: head = head.replace("</style>", "  .exec a{color:var(--cyan);white-space:nowrap;}\n</style>", 1)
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
      <b>1. SOLICITE A MARINA Y A LA FISCALÍA DE SINALOA EL DICTAMEN DE LOS ARTEFACTOS Y SU COTEJO CON ATAQUES PREVIOS A COMERCIOS</b> (@expl@).
      <br><b>2. SOLICITE A LA FISCALÍA DE TAMAULIPAS EL RESGUARDO PERICIAL DEL PREDIO Y EL NÚMERO MÍNIMO DE PERSONAS</b> (@cist@).
      <br><b>3. SOLICITE A LA FISCALÍA DE GUANAJUATO LAS CÁMARAS Y LA RUTA DE HUIDA DE LA IRRUPCIÓN EN VIVIENDA</b> (@leon@).
      <br><b>4. SOLICITE A LA FISCALÍA DE VERACRUZ EL COTEJO BALÍSTICO DE LOS HOMICIDIOS DEL SUR DEL ESTADO</b> (@coat@, @coso@).
      <br><b>5. COTEJE CON PUEBLA Y TLAXCALA LA PROPIEDAD Y EL DESTINO DE LOS OCUPANTES DE LOS VEHÍCULOS QUEMADOS</b> (@ixta@).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], x["id"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in (D26, D27)}
DETF = {"huay": 1}  # detenidos con comunicado o boletín leído en fichas sin renglón de armamento
NDETF = sum(DETF.values())
DETVENT = TOTV[9] + NDETF
assert DETVENT == 1, DETVENT
byid0 = {e["id"]: e for e in E}
KK = {v: k for k, v in K.items()}
# sensibilidad: hechos con cláusula de retiro (cálculo propio)
PREVK = ("expl",)  # hora o día por resumen anterior a la apertura
SR_PREV = [byid0[K[k]] for k in PREVK]
assert [e for e in E if "anterior a la apertura" in e["hecho"]] == SR_PREV
SR_24 = [byid0[K[k]] for k in ("expl", "cist", "rivi", "ixta", "lomb", "vivi", "reca")]  # todos los que llevan cláusula de retiro, salvo acciones
assert SR_24 == [e for e in E if (RET in e["hecho"] or RETD in e["hecho"])], [KK[e['id']] for e in E]
SR_P = [e for e in E if RETP in e["hecho"]]
def sm(L, k): return sum(e[k] for e in L)
def nc(L, c): return sum(1 for e in L if e["color"] == c)
def nent(L): return len(set(e["estado"] for e in E if e not in L))
def ids(L): return ", ".join([L[0]["id"]] + ["-" + e["id"][-3:] for e in L[1:]])
assert (len(SR_PREV), len(SR_24), len(SR_P)) == (1, 7, 2), (len(SR_PREV), len(SR_24), len(SR_P))
DETP = TOTV[9] + sum(v for k, v in DETF.items() if k != "")
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'

def porent(c, mu=None):
    d = {}
    for e in E:
        if e["color"] == c: d[e["ent"]] = d.get(e["ent"], 0) + 1
    return " · ".join(k + (f" ({v})" if v > 1 else "") for k, v in sorted(d.items(), key=lambda t: -t[1]))
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora · cálculo propio"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], porent("rojo")),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], porent("amarillo")),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], porent("verde")),
 ptile("muertos", "Muertos por agresión", MU, "siete hechos con 1 cada uno; cálculo propio"),
 ptile("heridos", "Heridos", HE, "León 1 · Coatzacoalcos 1 (mínimo: un titular dice «varios»); cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Reynosa: restos calcinados, sin número de personas"),
 ptile("armas", "Armas aseguradas", ARMASV, "ninguna cifra de autoridad con día en la ventana"),
 ptile("detenidos", "Detenidos", DETVENT, "con boletín leído: Oaxaca 1; aparte, sin sumar, por medios: Acapulco 1 y García 1; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, "Jalisco 1, con comunicado leído · 1 persona"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>26-dic 11:06 → 27-dic 10:56 CDMX</b> (<b>{DUR}</b>) · sáb 26 (desde 11:06; 12 h 54) · dom 27 (hasta 10:56; 10 h 56) · por fecha asignada (del hecho o de la publicación): sáb 26 <b>{DIA[D26]}</b> · dom 27 <b>{DIA[D27]}</b>; reparto, <b>cálculo propio</b>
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
    <code>NINGUNA AUTORIDAD PUBLICÓ UN AGREGADO NACIONAL DE HECHOS DE ESTA VENTANA</code>, en lo leído.
  </p>
  <div class="conteo">
{ptiles}
  </div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <b>Sensibilidad de los totales</b> (cálculo propio): el ataque de <b>Marina Mazatlán</b> ({ids(SR_PREV)}) es, por resumen, anterior a la apertura; si se confirma, pasa a 181: hechos {len(E)} → {len(E) - 1}, rojos {cnt["rojo"]} → {cnt["rojo"] - 1} · si además resultan anteriores los otros {len(SR_24) - 1} con cláusula ({ids([e for e in SR_24 if e not in SR_PREV])}): hechos → {len(E) - len(SR_24)}, rojos → {cnt["rojo"] - nc(SR_24, "rojo")}, amarillos {cnt["amarillo"]} → {cnt["amarillo"] - nc(SR_24, "amarillo")}, verdes {cnt["verde"]} → {cnt["verde"] - nc(SR_24, "verde")}, muertos {MU} → {MU - sm(SR_24, "mu")}, entidades {len(ENT)} → {nent(SR_24)} · si las acciones con día no publicado ({ids(SR_P)}) son anteriores: hechos {len(E)} → {len(E) - len(SR_P)}, verdes {cnt["verde"]} → {cnt["verde"] - len(SR_P)}, detenidos {DETVENT} → {DETVENT - DETP} · si en Coatzacoalcos fueron «varios» los lesionados: heridos {HE} o más.
    <br><b>Vistos, fuera de totales</b>: <b>Ometepec, Gro.</b>: un hombre muerto y otro herido en Navidad, ~18:20 (resumen); sin fecha en la ruta; sería 🔴, de 181 · <b>Cerritos, SLP</b>: un hombre muerto en Nochebuena (Potosí Noticias 2026/12/25) y una mujer (El Heraldo de SLP 2026/12/26); dos hechos, por resumen; ventana de 181; serían 🟡 · <b>Zamora</b>, Libramiento Sur: hombre muerto; sábado 26 ~07:15, por resumen; sin día en la ruta; sería 🟡, de 181 · <b>Acapulco</b>, Las Playas: ~08:30 del 26, por resumen; sería 🟡, de 181 · <b>Zihuatanejo</b>, <b>Benito Juárez, Gro.</b> (sería 🔴) y <b>Coquimatlán</b> (sería 🔴): siguen sin ruta fechada · <b>Xonacatlán, Edomex</b>: mujer muerta en un salón de fiestas; 24-dic, por resumen; sin fecha en la ruta · <b>Guadalajara</b>, av. Américas: cuerpo de mujer sin causa publicada (Informador 20261226) · <b>Ciudad Juárez</b>: joven desaparecido hallado sin vida; causa no publicada · <b>Tijuana</b>, Zona Centro: un herido la noche del 25 (El Imparcial 2026/12/26) · <b>Playa del Carmen</b>: un detenido por incendiar la casa de su expareja (PorEsto 2026/12/27) · <b>Fiscalía de Jalisco 2380</b> (leído): hombre detenido en España, a disposición del juzgado el 24-dic · <b>FGEO 3,110</b> (leído, 26-dic 11:00): cinco cateos en Tuxtepec y Loma Bonita, sin cantidades.
    <br><b>Seguimientos</b>: <b>Reynosa</b> (ARG-181-007): localizan sin vida a una mujer de Nuevo León desaparecida (ABC Noticias 2026/12/26); vínculo con el auto calcinado, sin comunicado leído · <b>penal de Acapulco</b> (ARG-179-REC-001): los dos fugados, recapturados, según titulares · <b>La Salada</b> (ARG-173-006): al menos 15 personas en 11 fosas (Circuito Frontera 2026/12/22) · <b>Concordia</b> (ARG-181-001), <b>San Luis Potosí</b> (-003), <b>Mazatlán</b> (-008, -014), <b>Suaqui Grande</b> (ARG-181-REC-001) y <b>Tijuana</b> (ARG-179-020): sin novedad.
    <br><code>FE DE ERRATAS — ARGOS 181</code> (cálculo propio): <b>Xalapa</b> (ARG-181-004): murió un segundo hombre el sábado 26 (Golpe Político 2026/12/26; Imagen de Veracruz 20261226): muertos 16 → 17; heridos, 6 (Golpe Político) o 5 (Imagen de Veracruz): 24, o 23.
    <br><code>FE DE ERRATAS — ARGOS 179 Y 178</code> (cálculo propio, sobre los totales ya corregidos en 180): <b>Celaya</b> (ARG-179-018) se publicó el 21-dic (El Otro Enfoque 2026/12/21: «Balean a tres personas en dos ataques simultáneos en Celaya»): pasa a 178 · 179: hechos 27 → 26, amarillos 10 → 9, heridos 13 → 11 · 178: hechos 13 → 14, amarillos 2 → 3, heridos 7 → 9 (10 si fueron tres).
  </p>
'''

byid = {e["id"]: e for e in E}
_r, _a2, _v = ([KK[e["id"]] for e in E if e["color"] == c] for c in ("rojo", "amarillo", "verde"))
GK = [_r, _a2[:4], _a2[4:], _v]
COS = ["\n".join(ficha(byid[K[k]]) for k in g) for g in GK]
assert sorted(re.findall(r'id="(ARG-182-0\d\d)"', "".join(COS))) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'

tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), "sin cifra oficial"),
 tile(1, "Armas largas", tvp(1), "sin cifra oficial"),
 tile(2, "Sin categoría", tvp(2), "sin cifra oficial"),
 tile(3, "Cartuchos", fmt(TOTV[4]), "sin cifra oficial"),
 tile(4, "Cargadores", tvp(5), "sin cifra oficial"),
 tile(5, "Granadas", tvp(6), "ninguna"),
 tile(6, "AEI", tvp(7), "2 por medios, sin sumar"),
 tile(7, "Explosivos", tvp(8), "ninguno"),
 tile(8, "Armamento especial", tvp(3), "ninguno"),
 tile(9, "Detenidos", tvp(9), "en evento con aseguramiento"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ninguna cifra de autoridad leída con el día dentro de la ventana · estados con aseguramientos: 0 · eventos contabilizados: 0 · cualitativos sin cantidad: 0 · drones armados: 0.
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

def regtxt(D): return " · ".join(f"{g} {pl(v[0], 'arma', 'armas')}, más de {fmt(v[1])} cartuchos (mínimo), {pl(v[3], 'detenido', 'detenidos')}" for g, v in D.items())
FED17 = os.environ.get("ARGOS_FED17") or "los del 23, 24, 25 y 26-dic no estaban publicados en el listado de la SSPC (leído): <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>; el último es el del 22-dic, ya incorporado en ARGOS 180. Las cifras de la tabla con acción del 25-dic no se suman a 181: ningún comunicado leído"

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
    <b>Lectura regional</b> (cálculo propio): ninguna región con cifra de autoridad leída.
  </p>
  <div class="section-head" style="margin-top:10px;">REPORTADO POR MEDIOS — NO SE SUMA AL TOTAL</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Ficha</th><th>Entidad · Municipio</th><th>Cifra publicada</th><th>Quién la publica</th></tr></thead>
    <tbody>
{medrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <b>BOLETÍN FEDERAL</b>: {FED17}.
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>{x["conf"]}</td></tr>' for x in SEN)
SINSEN = '      <tr><td colspan="12"><code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code></td></tr>'
senmed = "\n".join(f'      <tr><td>{m[0]}</td><td>{m[1]}</td><td>{m[2]}</td><td><b>{m[3]}</b></td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in SENMED)
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · 1 en procedimiento abreviado · en juicio oral: 0 · absolutorias: 0 · firmes: ninguna informada · <b>pena acumulada</b>: {PENA} · <b>multas</b>: {fmt(MULTA)} pesos · <b>reparación con monto</b>: {fmt(REPAR)} pesos.</p>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows or SINSEN}
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Entidad · Autoridad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Quién la publica</th></tr></thead>
    <tbody>
{senmed}
    </tbody>
  </table></div>
    <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>No</b>: <code>NO REVISADA</code> en esta edición; el archivo de <code>gob.mx/fgr</code> termina en 2023 (<code>HEREDADO — NO REVERIFICADO</code>)</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>18 de 32</b>: <b>5 por lectura directa</b> del portal (Oaxaca, Guerrero, Yucatán, Coahuila, Jalisco) y <b>13 por buscador</b> (Chis, Tamps, SLP, Zac, CDMX, Mor, Tlax, Gto, Ags, Ver, Tab, Chih, Sin)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Jalisco</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>4</b>: Oaxaca · Guerrero · Yucatán · Coahuila (su última entrada es del 31-ago)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>13</b>, las revisadas por buscador</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>14</b>: BC, BCS, Son, NL, Dgo, Mich, Col, Nay, Edomex, Pue, Hgo, Qro, Camp, QRoo</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — lectura directa</td><td>Morelos, Colima, Tamaulipas, Aguascalientes, CDMX, Chiapas, <code>gabinetedeseguridad.gob.mx</code>, <code>ssp.guerrero.gob.mx</code>, <code>seguridad.durango.gob.mx</code>, <code>sspbcs.gob.mx</code>, <code>sseguridad.edomex.gob.mx</code>, <code>fgeqroo.gob.mx</code> y <code>fiscaliatabasco.gob.mx</code> (403 del proxy); Nuevo León, API de SSP Michoacán y <code>fgenay.gob.mx</code> (403 del sitio); Chihuahua, <code>fgr.org.mx</code> y <code>fiscalia.durango.gob.mx</code> (sin respuesta) · 19 heredados de ARGOS 181, no reintentados · nuevos: <code>fiscaliasinaloa.mx</code> (403 del sitio) y <code>comunicacion.fiscaliaveracruz.gob.mx</code> (conexión reiniciada)</td></tr>
      <tr><td><b>Páginas no disponibles</b></td><td><b>21</b> (las de la fila anterior)</td></tr>
      <tr><td><b>Portales leídos</b></td><td><code>gob.mx</code> (SSPC, Defensa, Semar, Guardia Nacional), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code> y <code>fiscalia.jalisco.gob.mx</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: sin consulta propia en BCS; compartida en Ags, Col y Nay · <b>armamento</b>: <b>20 de 32</b>: 6 por lectura directa (Oax, Gro, Yuc, Coah y Jal, fiscalía; Zac, SSP) y 14 por buscador (Camp, NL, Tamps, Dgo, CDMX, Mor, Pue, Mich, Gto, Col, Nay, Ags, BCS, Chih) · <code>NO REVISADA</code>: <b>12</b> (BC, Son, Sin, SLP, Edomex, Tlax, Hgo, Qro, Ver, Tab, Chis, QRoo)</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en {sum(1 for e in E if e["I"])} ficha de {len(E)} y en {NSEN} sentencia</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel alto</b>: lo fijan los ataques con más de una víctima, el uso de explosivos y el hallazgo de restos humanos.
      <br><b>2.</b> <b>Territorio</b>: el alto impacto se reparte entre el Pacífico norte, el Bajío, el Golfo sur y la frontera noreste, sin una entidad dominante.
      <br><b>3.</b> <b>Capacidad de respuesta</b>: ningún hecho violento del corte tiene captura publicada; las detenciones corresponden a hechos previos.
      <br><b>4.</b> <b>Sostén</b>: ningún hecho violento tiene comunicado de autoridad leído; las horas constan casi siempre solo por resumen.
      <br><b>5.</b> <code>COMPARE CON 181 POR HORA, NO POR TOTAL. FIN DE SEMANA FESTIVO: LA INDEXACIÓN DEL DOMINGO 27 PUEDE ESTAR INCOMPLETA.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. MAZATLÁN: EXPLOSIVOS CONTRA UN COMERCIO DE ZONA TURÍSTICA; EXTORSIÓN, HIPÓTESIS (LA EMPRESA HABLA DE VANDALISMO, SEGÚN MEDIOS)</b> (@expl@). Línea: <b>revisar denuncias de cobro a restaurantes y el origen de los artefactos</b>.
      <br><b>2. LEÓN Y MAZATLÁN: LA VIVIENDA COMO LUGAR DE EJECUCIÓN; ATAQUE DIRIGIDO, HIPÓTESIS</b> (@leon@, @rivi@). Línea: <b>revisar amenazas previas y vigilancia sobre los domicilios</b>; sin vínculo entre ambos casos.
      <br><b>3. SUR DE VERACRUZ: DOS HOMICIDIOS A BALAZOS EN MUNICIPIOS CERCANOS EN UNA MISMA NOCHE (HORAS, POR RESUMEN)</b> (@coat@, @coso@). Línea: <b>cotejar casquillos y vehículos</b>; coordinación, no acreditada.
      <br><b>4. LÍMITE PUEBLA–TLAXCALA: QUEMA DE VEHÍCULOS POR SUJETOS ARMADOS; MÓVIL NO PUBLICADO</b> (@ixta@). Línea: <b>identificar los vehículos por serie y buscar a sus ocupantes</b>.
      <br><b>5. MIXTECA POBLANA: ATAQUE EN UNA FIESTA CONTRA UNA MUJER DE MORELOS (TITULARES)</b> (@huhu@). Línea: <b>solicitar a la Fiscalía de Morelos antecedentes de amenaza en Axochiapan</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>Homicidio doloso, 25 y 26-dic</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>; el reporte diario preliminar no se halló por buscador y <code>gabinetedeseguridad.gob.mx</code> sigue <code>PORTAL NO DISPONIBLE</code>.
    <br><b>SESNSP, FGR e INEGI</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code> en lo leído.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO", COS[0])
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA", COS[1])
 + page("CRIMEN ORGANIZADO (III) — VIOLENCIA OPERATIVA", COS[2])
 + page("CRIMEN ORGANIZADO (IV) — ACCIONES INSTITUCIONALES", COS[3])
 + page("CONTEO NACIONAL DE ARMAMENTO Y ARTEFACTOS EXPLOSIVOS ASEGURADOS", arm1 + arm2)
 + page("RASTREO NACIONAL DE SENTENCIAS Y RESULTADOS JUDICIALES", sent)
 + page("VALORACIÓN ARGOS, CONCLUSIONES E INDICADORES", cierre)
 + "\n")
body = ref(body)
assert not re.search(r"@\w+@", body)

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
# la ventana de 182 toca dos fechas de calendario (26 y 27-dic); la plantilla de 181 trae 3
assert script.count("WINDOW_DAYS = 3;") == 1
script = script.replace("WINDOW_DAYS = 3;", "WINDOW_DAYS = 2;")
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)

# Volcado opcional de las fichas para componer el archivo de fuentes.
if os.environ.get("ARGOS_VOLCADO"):
    json.dump([{k: e[k] for k in ("id", "fecha", "title", "color", "conf", "I", "N", "R", "nac", "desl", "campo")} | {"fu": e.get("fech") or e.get("fechadas")} for e in E], open(os.environ["ARGOS_VOLCADO"], "w", encoding="utf-8"), ensure_ascii=False)
