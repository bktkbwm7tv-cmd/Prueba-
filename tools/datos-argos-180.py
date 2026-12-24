# -*- coding: utf-8 -*-
# Generador de datos de ARGOS 180.
# Uso: python3 tools/datos-argos-180.py reports/argos-2026-12-23.html reports/argos-2026-12-24.html
# Ventana: mié 23-dic 07:49 → jue 24-dic 09:16 CDMX (25 h 27 min; mié 23 · jue 24). Archivo: argos-2026-12-24.html.
# La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM).
# Las fichas se citan por clave (@clave@): el ARG-ID lo da el orden del arreglo.
import sys, re, json, os, html as H

NUM, FECHA, HORA = "180", "2026-12-24", "09:16"
CONSULTA = "2026-12-24, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "25 h 27 min"
ESTR = {"★★★☆☆": "🟡 Medio", "★★☆☆☆": "🟠 Bajo", "★★★★☆": "🟢 Alto"}
FLAG = {"rojo": ("alto", "ROJO"), "amarillo": ("medio", "AMARILLO"), "verde": ("bajo", "VERDE"), "rec": ("sindato", "RECUPERACIÓN")}
SEM = {"rojo": "🔴 Rojo", "amarillo": "🟡 Amarillo", "verde": "🟢 Verde"}
FR = "<code>FRONTERA DE VENTANA — HORA NO FIJADA</code>"
AP = "<code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code>"
SB = "<span class=\"muted-note\">SIN BOLETÍN</span>"
PR = " <span class=\"muted-note\">(solo por resumen)</span>"
RET = "<code>SI RESULTA ANTERIOR A LAS 07:49 DEL 23, ES DE LA VENTANA DE ARGOS 179 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 07:49 DEL 23, ARGOS 179, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 07:49 DEL 23, SE RETIRA DE ESTE TOTAL</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

D23, D24 = "2026-12-23", "2026-12-24"
RUTA23, P23 = "MIÉ 23-DIC, POR RUTA", "PUBL. MIÉ 23-DIC"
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
HR = "hora solo por resumen; ninguna fuente institucional"

# ======================= ROJOS
add("izca", "rojo", MEX, "Cuautitlán Izcalli (La Piedad, resumen)", D23, "miércoles 23, por titular y ruta; tarde o noche (solo por resumen)", RUTA23,
    "ESTADO DE MÉXICO · CUAUTITLÁN IZCALLI — MATAN A BALAZOS A TRES PERSONAS DE UNA PRESUNTA FAMILIA, UNA DE TRES AÑOS",
    "Cuautitlán Izcalli · La Piedad" + PR, "miércoles 23-DIC, por titular (N+: «Mueren Tres Personas en Ataque Armado en Edomex Hoy 23 de diciembre de 2026») y por ruta (Cúspide México 2026/12/23)",
    ["tarde o noche" + PR, AP, RET], "<b>3 personas muertas</b>, por titulares",
    "<b>3 muertos</b>: dos adultos y una niña o niño de 3 años", ["Cúspide México (2026/12/23)", "Debate (20261224)"],
    dict(tipo="homicidio", lug="Fraccionamiento La Piedad, Cuautitlán Izcalli (resumen); lote baldío (titular)", cuando="Mié 23-dic (titular) · tarde o noche, contradicho (resumen)", vic="<b>3 personas muertas</b> (titulares): <b>dos adultos y una niña o niño de 3 años</b> (titulares; sexo contradicho) · presunta familia (titular)", agr="Dos, en motocicleta (resumen) · sin detenidos publicados", modus="<b>Ataque a balazos contra una familia</b> (titular)", armas=AF, aut="FGJ Edomex (citada por medios); sin comunicado leído", rsv="hora por resumen, contradicha"),
    N=2, R=3, mu=3, impacto="grande", nac="N+ · López-Dóriga (sin fecha en la ruta)", campo="hora solo por resumen y contradicha; ningún comunicado leído",
    desl="Sin ficha previa. ARG-146-012 (Infonavit Norte, 31-oct): otro hecho. Tres cuerpos en Las Brisas o Santa Bárbara, mismo municipio, días antes: otro hecho, en vistos.")
# ======================= AMARILLOS
add("jari", "amarillo", SIN, "Mazatlán (col. Jaripillo)", D23, "miércoles 23, por ruta; tarde o noche (solo por resumen)", RUTA23,
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN HOMBRE EN LA COLONIA JARIPILLO",
    "Mazatlán · <code>COL. JARIPILLO</code>, por titulares", "miércoles 23-DIC, por ruta (Línea Directa 2026-12-23: «Asesinan a balazos a un hombre en la colonia Jaripillo, Mazatlán»; Los Noticieristas 2026/12/23)",
    ["tarde o noche" + PR, AP, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> a balazos", ["Línea Directa (2026-12-23)", "Los Noticieristas (2026/12/23)", "Luz Noticias (2026-12-23)"],
    dict(tipo="homicidio", lug="Col. Jaripillo, Mazatlán (titulares); calles Tepic y Pachuca (resumen)", cuando="Mié 23-dic (ruta) · tarde o noche, contradicho (resumen)", vic="<b>1 hombre muerto</b> (titulares), sin identificar (resumen)", agr="Sujetos armados (resumen) · sin detenidos publicados", modus="<b>Homicidio a balazos en la vía pública</b> (titulares)", armas=AF, rsv="hora por resumen, contradicha"),
    R=3, mu=1, campo=HR, desl="Ampliación Jaripillo (10-dic) y taller de motos (31-oct): otros hechos.")
add("escu", "amarillo", SIN, "Escuinapa (col. Solidaridad, resumen)", D23, "publicado el miércoles 23, por ruta; madrugada (solo por resumen; anterior a la apertura)", P23,
    "SINALOA · ESCUINAPA — HALLAN ASESINADO A UN JOVEN EN UNA OBRA EN CONSTRUCCIÓN",
    "Escuinapa · obra en construcción, por titular", "publicado el miércoles 23-DIC, por ruta (Línea Directa 2026-12-23: «Localizan a joven asesinado a balazos en obra en construcción, en Escuinapa»)",
    ["madrugada" + PR + ": anterior a la apertura", AP, RET], "<b>1 hombre muerto</b>, por titular", "<b>1 joven muerto</b> a balazos", ["Línea Directa (2026-12-23)"],
    dict(tipo="homicidio", lug="Obra en construcción, Escuinapa (titular); col. Solidaridad (resumen)", cuando="Publicado el mié 23-dic (ruta) · madrugada (resumen)", vic="<b>1 joven muerto</b> (titular), sin identificar (resumen)", agr=NI, modus="<b>Homicidio a balazos</b> (titular)", armas="Arma de fuego (titular); casquillos calibre .45 (resumen)", rsv="fuente única; hora previa"),
    R=1, mu=1, conf="★★☆☆☆", campo="un solo medio; hora solo por resumen y anterior a la apertura", desl="Sin ficha previa. FUENTE ÚNICA.")
add("juar", "amarillo", CHH, "Juárez", D23, "miércoles 23, por ruta; mañana (solo por resumen)", RUTA23,
    "CHIHUAHUA · CIUDAD JUÁREZ — HALLAN MUERTO A CUCHILLADAS A UN HOMBRE EN UN TERRENO BALDÍO",
    "Ciudad Juárez · terreno baldío, por titular", "miércoles 23-DIC, por ruta (Puente Libre, ruta «23-diciembre-2026»: «Lo encuentran muerto a cuchilladas en un terreno baldío»)",
    ["hallazgo por la mañana" + PR, AP, RET], "<b>1 hombre muerto</b>, por titular", "<b>1 hombre muerto</b> con arma blanca", ["Puente Libre (23-diciembre-2026)", "Diario de Juárez (2026/dec/23)", "El Bordo (20261223)"],
    dict(tipo="homicidio", lug="Terreno baldío, Ciudad Juárez (titular)", cuando="Mié 23-dic (ruta) · hallazgo por la mañana (resumen)", vic="<b>1 hombre muerto</b> (titular)", agr=NI, modus="<b>Homicidio con arma blanca</b> (titular)", armas="Arma blanca (titular); un cuchillo y una navaja en el lugar (resumen)", aut="FGE Chihuahua (citada por el medio); sin comunicado leído", rsv="hora por resumen"),
    R=4, mu=1, campo=HR, desl="Sin ficha previa. Otra nota del Diario de Juárez del mismo día (1154458) sobre un hombre muerto a cuchilladas: sin acreditar si es el mismo caso. Chofer muerto en la col. San Antonio (22-dic): otro hecho.")
add("ense", "amarillo", BCN, "Ensenada (Zona Centro, resumen)", D23, "publicado el miércoles 23, por ruta; martes 22, ~21:30 de Ensenada, ~23:30 CDMX (solo por resumen; anterior a la apertura)", P23,
    "BAJA CALIFORNIA · ENSENADA — ASESINAN A UN EMPRESARIO RESTAURANTERO, EL SEGUNDO EN UNA SEMANA",
    "Ensenada", "publicado el miércoles 23-DIC, por ruta (Radio Fórmula 20261223-0062: «Matan a balazos a dueño de restaurante japonés; es el segundo empresario asesinado en Ensenada en una semana»; Proceso 2026/12/23)",
    ["martes 22, ~21:30 de Ensenada, ~23:30 CDMX" + PR + ": anterior a la apertura", AP, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 empresario muerto</b> a balazos", ["Proceso (2026/12/23)", "Radio Fórmula (20261223)", "El Imparcial (2026/12/23)", "PSN (2026/12/23)"],
    dict(tipo="homicidio", lug="Ensenada (titulares); Zona Centro (resumen)", cuando="Publicado el mié 23-dic (ruta) · mar 22, ~21:30 local, ~23:30 CDMX (resumen)", vic="<b>1 empresario restaurantero muerto</b> (titulares); segundo en una semana (titular)", agr="Huyeron y quemaron su vehículo (resumen) · sin detenidos publicados", modus="<b>Ataque a balazos</b> (titular), directo (resumen)", armas="Arma de fuego; calibre .223 (resumen)", aut="FGE Baja California (citada por medios); sin comunicado leído", rsv="hora previa, por resumen"),
    N=3, R=6, mu=1, impacto="mediano", nac="Proceso · Radio Fórmula · Grupo Animal", campo="hora solo por resumen y anterior a la apertura; ningún comunicado leído", desl="Sin ficha previa. El primer empresario (17-dic, por resumen): otro hecho.")
add("acaj", "amarillo", GUA, "Acámbaro (San Juan Jaripeo, resumen)", D23, "publicado el miércoles 23, por ruta; martes 22, ~21:00 (solo por resumen; anterior a la apertura)", P23,
    "GUANAJUATO · ACÁMBARO — BALEAN A UN HOMBRE; LO REPORTAN GRAVE",
    "Acámbaro", "publicado el miércoles 23-DIC, por ruta (AM 2026/12/23: «Balean a hombre en Acámbaro; lo reportan grave tras ataque»)",
    ["martes 22, ~21:00" + PR + ": anterior a la apertura", AP, RET], "<b>1 hombre herido</b>, por titulares", "<b>1 hombre herido</b>, grave", ["AM (2026/12/23)"],
    dict(tipo="agresion", lug="Fuera de un depósito, Acámbaro (ruta); San Juan Jaripeo (resumen)", cuando="Publicado el mié 23-dic (ruta) · mar 22, ~21:00 (resumen)", vic="<b>1 hombre herido</b>, grave (titular)", agr=NI, modus="<b>Ataque a balazos</b> (titular)", armas=AF, rsv="identidad con N+ inferida"),
    N=1, R=1, he=1, conf="★★☆☆☆", nac="N+ (sin fecha en la ruta)", campo="hora solo por resumen y anterior a la apertura; identidad del caso entre los dos medios, inferida", desl="FUENTE ÚNICA CON RUTA FECHADA: N+ no publica localidad ni gravedad. ARG-179-011 (tres muertos, mismo municipio): otro hecho.")
# ======================= VERDES
add("acap", "verde", GRO, "Acapulco", D23, "comunicado del miércoles 23, 11:30; día de la aprehensión no publicado", P23,
    "GUERRERO · ACAPULCO — APREHENDEN A UN HOMBRE BUSCADO POR UN SECUESTRO DE 2002",
    "Acapulco", "comunicado FGE Guerrero 7826, 23-DIC 11:30 (leído)", [RETP], "<b>1 detenido</b> por orden de aprehensión · hecho de 2002", "<b>1 detenido</b> por secuestro", ["fiscaliaguerrero.gob.mx, comunicado 7826, 23-dic 11:30 (leído)"],
    dict(tipo="detencion", lug="Acapulco (comunicado)", cuando="Comunicado del mié 23-dic 11:30 · día no publicado", agr="<b>1 detenido</b> (comunicado)", modus="<b>Secuestro</b> cometido en 2002, col. Emiliano Zapata (comunicado); fuera del corte", aut="FGE Guerrero (comunicado)", rsv="día de detención no publicado"),
    I=1, R=3, inst="FGE Guerrero (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa. ARG-177-025 y ARG-178-008 (Acapulco): otras aprehensiones.")
add("huaj", "verde", OA, "Huajuapan de León", D23, "boletín del miércoles 23, 11:31; día de la detención no publicado", P23,
    "OAXACA · HUAJUAPAN DE LEÓN — APREHENDEN A UN HOMBRE POR FRAUDE DE 900 MIL PESOS",
    "Huajuapan de León", "boletín FGEO 3,101, 23-DIC 11:31 (leído)", [RETP], "<b>1 detenido</b> por orden de aprehensión", "<b>1 detenido</b> por fraude", ["portal.fgeo.gob.mx, boletín 3,101, 23-dic 11:31 (leído)"],
    dict(tipo="detencion", lug="Huajuapan de León (boletín)", cuando="Boletín del mié 23-dic 11:31 · día no publicado", agr="<b>1 detenido</b> (boletín)", modus="<b>Fraude por 900 mil pesos</b> (boletín)", aut="FGEO (boletín)", rsv="día de detención no publicado"),
    I=1, inst="FGEO (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa.")
add("vill", "verde", GUA, "Villagrán", D23, "boletín del miércoles 23, 14:30; día de la detención no publicado", P23,
    "GUANAJUATO · VILLAGRÁN — DETIENEN A UN HOMBRE BUSCADO EN OAXACA POR UN HOMICIDIO DE 2018",
    "Villagrán", "boletín FGEO 3,102, 23-DIC 14:30 (leído)", [RETP], "<b>1 detenido</b> · hecho del 13-dic-2018 en San Pedro Ixcatlán, Oaxaca", "<b>1 detenido</b> por homicidio calificado", ["portal.fgeo.gob.mx, boletín 3,102, 23-dic 14:30 (leído)", "Primera Línea (2026/12/23)"],
    dict(tipo="detencion", lug="Villagrán, Guanajuato (boletín)", cuando="Boletín del mié 23-dic 14:30 · día no publicado", vic="1 muerto el 13-dic-2018 en San Pedro Ixcatlán, Oaxaca (boletín); fuera del corte", agr="<b>1 detenido</b> (boletín)", modus="<b>Homicidio calificado con ventaja</b> (boletín)", aut="FGEO · Agencia de Investigación Criminal de Guanajuato (boletín)", rsv="día de detención no publicado"),
    I=1, R=3, inst="FGEO (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa.")

def ref(s):  # @clave@ → ARG-ID
    return re.sub(r"@(\w+)@", lambda m: K[m.group(1)], s)
for _e in E:  # las fichas se citan entre sí: se resuelven aquí para que el JS no lleve claves
    for _k in ("hecho", "desl", "panel"): _e[_k] = ref(_e[_k])
    for _k in _e["F"]: _e["F"][_k] = ref(_e["F"][_k])

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana (hora del propio portal).
def sj(n, com, mun, delito, pena, multa, rep, tipo, per=1, conf="Medio"):
    return dict(id=f"ARG-{NUM}-SEN-{n:03d}", fis=f"Fiscalía de Jalisco · comunicado {com} (leído)", ent="Jalisco · " + mun, delito=delito, n=per, conf=conf, pena=pena, multa=multa, rep=rep, tipo=tipo, firme="no informada")
AB = "Condenatoria, procedimiento abreviado"
SEN = [
 sj(1, "2370, 23-dic 16:28", "Lagos de Moreno", "Delitos vinculados con la desaparición de cinco jóvenes (vistos por última vez el 11-ago-2023)", "60 años a cada uno", "4,500 unidades de medida a cada uno", "no publicada", "Condenatoria, juicio; resolución del 22-dic", 5, "Alto"),
 sj(2, "2367, 23-dic 10:46", "Guadalajara", "Robo calificado de vehículo a un conductor de plataforma (19-nov-2020)", "6 años", "3,476 pesos", "no solicitada por la víctima", AB),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (2, 6)
PENA = 60 * 5 + 6
PEND = ": <code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code>"
SENMED = [("Quintana Roo · FGE (resumen)", "Homicidio de un mototaxista, Cancún", "5 (resumen)", "50 años a cuatro y 25 a uno (resumen)", "Periodistas Quintana Roo y El Sureste, sin fecha en la ruta" + PEND),
          ("Puebla · autoridad no vista en titular", "Secuestro, Chachapa", "2 (resumen)", "50 años (resumen)", "Diario Cambio y Primera Plana, sin fecha en la ruta" + PEND)]

R = [
 dict(id="ARG-180-REC-001", estado="MX-SIN", region="Noroeste", fecha="2026-12-22", hora="no publicada", orig="ARGOS 179", mu=0, he=0, cu=0,
  ent="Sinaloa", mun="El Rosario (Ejido El Ponce)", dia="MAR 22-DIC, POR BOLETÍN", fecha_txt="martes 22 sin hora: ventana de ARGOS 179 (o 178)",
  title="SINALOA · EL ROSARIO — ATACAN A PERSONAL DE MARINA EN EL PONCE; DOS AGRESORES ABATIDOS Y ARSENAL ASEGURADO",
  hecho="<code>VENTANA DE ORIGEN: ARGOS 179</code> · <code>FRONTERA DE VENTANA — HORA NO FIJADA</code> · El Rosario · Ejido El Ponce · boletín federal del 22-dic (SSPC, 23-dic 08:51, leído); Infobae 2026/12/23: «Marina repele ataque en Rosario, Sinaloa, y abate a dos agresores» · 2 agresores abatidos, por titulares, fuera de muertos · 3 largas, 4,520 cartuchos y 35 cargadores, por boletín · no entra en los totales de este corte",
  panel="Ataque a la Marina; <b>2 agresores abatidos</b>", inst="SSPC, boletín del 22-dic (leído)", nac="Infobae",
  conf="★★★☆☆", campo="hora no publicada; los abatidos constan por titulares, no en el boletín", I=1, N=1, R=8, A=0,
  fechadas=["gob.mx/sspc, 23-dic 08:51 (leído)", "Infobae (2026/12/23)", "Los Noticieristas (2026/12/23)"], estatus="Parcialmente corroborado",
  desl="ARG-179-002 (Mesillas, Concordia) y El Ponce de Mazatlán (547 cartuchos, 21-dic): otros hechos.",
  F=dict(tipo="autoridad", lug="Ejido El Ponce, El Rosario (boletín)", cuando="Mar 22-dic (boletín) · hora no publicada", vic="Ningún marino herido (resumen)", agr="Grupo armado · <b>2 abatidos</b> (titulares) · sin detenidos publicados", modus="<b>Ataque a personal naval en recorrido, repelido</b> (titulares; el recorrido, por resumen)", armas="<b>3 largas, 4,520 cartuchos, 35 cargadores</b> y 8 chalecos asegurados (boletín)", aut="Marina (boletín) · SSP Sinaloa (citada por medios)", rsv="hora no publicada")),
 dict(id="ARG-180-REC-002", estado="MX-GUA", region="Occidente", fecha="2026-12-21", hora="noche del lunes 21 (solo por resumen); publicado el 21, por ruta", orig="ARGOS 178", mu=3, he=0, cu=0,
  ent="Guanajuato", mun="Acámbaro", dia="LUN 21-DIC, POR RUTA", fecha_txt="lunes 21 sin hora: ventana de ARGOS 178 (o 177)",
  title="GUANAJUATO · ACÁMBARO — UN MOTOCICLISTA ARMADO MATA A TRES PERSONAS Y HUYE",
  hecho="<code>VENTANA DE ORIGEN: ARGOS 178</code> · <code>FRONTERA DE VENTANA — HORA NO FIJADA</code> · Acámbaro · La Silla Rota 2026/12/21: «Motociclista armado disparó contra grupo de personas en Acámbaro; mató a tres y huyó» · <b>3 personas muertas</b>, por titulares · sustituye a ARG-179-011 · no entra en los totales de este corte",
  panel="<b>3 muertos</b>; sustituye a ARG-179-011", inst=SB, nac="La Silla Rota · El Universal",
  conf="★★★☆☆", campo="versiones contradichas sobre víctimas y lugar; ningún comunicado leído", I=0, N=2, R=8, A=0,
  fechadas=["La Silla Rota (2026/12/21)", "La Silla Rota (2026/12/22)", "AM (2026/12/22)"], estatus="Parcialmente corroborado",
  desl="Mismo caso que ARG-179-011; la identidad de las dos versiones es inferencia de ARGOS por municipio, saldo y huida.",
  F=dict(tipo="homicidio", lug="Acámbaro (titulares); vía pública o vivienda, contradicho", cuando="Lun 21-dic (ruta) · noche (resumen)", vic="<b>3 personas muertas</b> (titulares): los padres y la pareja del presunto agresor (titular del 22)", agr="1, en motocicleta, prófugo (titular) · sin detenidos publicados", modus="<b>Homicidio múltiple a balazos</b> (titulares)", armas=AF, rsv="hora, víctimas y lugar")),
 dict(id="ARG-180-REC-003", estado="MX-PUE", region="Centro", fecha="2026-12-19", hora="mañana del sábado 19 (solo por resumen)", orig="ARGOS 176", mu=0, he=0, cu=6,
  ent="Puebla", mun="Ahuehuetitla", dia="SÁB 19-DIC, POR RUTA", fecha_txt="sábado 19 sin hora: ventana de ARGOS 176 (o 175)",
  title="PUEBLA · AHUEHUETITLA — HALLAN SEIS CUERPOS; CINCO, IDENTIFICADOS",
  hecho="<code>VENTANA DE ORIGEN: ARGOS 176</code> · <code>FRONTERA DE VENTANA — HORA NO FIJADA</code> · Ahuehuetitla · El Imparcial 2026/12/19: «Hallan cinco hombres sin vida dentro de una camioneta abandonada»; Intolerancia 2026/12/22: «Logran identificar a cinco de seis cuerpos abandonados entre Tehuitzingo y Ahuehuetitla» · <b>6 cuerpos</b>, por titular; el primer parte daba 5 · no entra en los totales de este corte",
  panel="<b>6 cuerpos hallados</b>; cinco, identificados", inst=SB, nac="La Razón · La Silla Rota · N+",
  conf="★★★☆☆", campo="hora solo por resumen; ningún comunicado leído", I=0, N=3, R=6, A=0,
  fechadas=["El Imparcial (2026/12/19)", "Intolerancia (2026/12/22)", "La Razón (2026/12/22)", "La Silla Rota (2026/12/20)", "Síntesis (2026/12/21)"], estatus="Parcialmente corroborado",
  desl="Visto de ARGOS 179, entonces con cinco cuerpos. No figura en 175, 176, 177 ni 178.",
  F=dict(tipo="hallazgo", lug="Entre Tehuitzingo y Ahuehuetitla (titular)", cuando="Sáb 19-dic (ruta) · mañana (resumen)", vic="<b>6 hombres muertos</b> (titular), cinco identificados (titular); originarios de Tlapa, Guerrero (titular; cuántos, contradicho)", agr=NI, modus="<b>Homicidio múltiple y abandono de los cuerpos</b> en una camioneta (titulares)", aut="FGE Puebla (citada por medios); sin comunicado leído", rsv="hora por resumen")),
 dict(id="ARG-180-REC-004", estado="MX-TAB", region="Golfo", fecha="2026-12-21", hora="no publicada", orig="ARGOS 177", mu=0, he=0, cu=2,
  ent="Tabasco", mun="Carretera Teapa–Villahermosa", dia="LUN 21-DIC, POR RUTA", fecha_txt="lunes 21 sin hora: ventana de ARGOS 177 (o 178)",
  title="TABASCO · CARRETERA TEAPA–VILLAHERMOSA — HALLAN DOS CUERPOS EN UNA CAMIONETA; UN MEDIO REPORTA EJECUCIÓN",
  hecho="<code>VENTANA DE ORIGEN: ARGOS 177</code> · <code>FRONTERA DE VENTANA — HORA NO FIJADA</code> · carretera Teapa–Villahermosa · Diario de Tabasco 2026/12/21: «Localizan a dos personas sin vida dentro de una camioneta»; XEVT 457181: «Hallan pareja ejecutada» · <b>2 cuerpos</b>, por titulares · no entra en los totales de este corte",
  panel="<b>2 cuerpos hallados</b> en una camioneta", inst=SB, nac="—",
  conf="★★★☆☆", campo="causa de muerte sin autoridad que la confirme; hora no publicada", I=0, N=0, R=4, A=0,
  fechadas=["Diario de Tabasco (2026/12/21)"], estatus="Parcialmente corroborado",
  desl="Visto de ARGOS 179. No figura en 177 ni en 178.",
  F=dict(tipo="hallazgo", lug="Carretera Teapa–Villahermosa (titular)", cuando="Lun 21-dic (ruta) · hora no publicada", vic="<b>2 cuerpos</b> (titulares), pareja (titular)", agr=NI, modus="<b>Presunta ejecución</b> (titular); otra versión refiere un choque contra un poste (resumen)", rsv="causa de muerte no confirmada")),
]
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
MED = [("—", "Sonora", "San Luis Río Colorado", "<b>7 armas y 430 cartuchos</b>; 3 detenidos (titular)", "Infobae 2026/12/23 y El Imparcial 2026/12/23, notas de vinculación a proceso · <code>POSIBLE DUPLICIDAD</code> con ARG-168-ARM-013")]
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
HORAS = 25 + 27 / 60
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
assert TOTV == [0] * 10 and TOTP == [0] * 10, (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if aparte(a) else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert TOT == TOTP and ARMAS == 0, (TOT, ARMAS)
assert cnt == {"rojo": 1, "amarillo": 5, "verde": 3}, cnt
assert (MU, HE, CU) == (7, 1, 0), (MU, HE, CU)
assert len(ENT) == 7 and len(ENT_ROJO) == 1, (ENT, ENT_ROJO)
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-23" <= x["fecha"] <= "2026-12-24", x["id"]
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 07:49 del 23; si se confirma, pasa a ARGOS 179")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 07:49 del 23, pasa a ARGOS 179")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 07:49 del 23, pasa a ARGOS 179")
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
head = head.replace("<title>ARGOS 179 — Reporte Nacional de Seguridad — 2026-12-23</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA MEXIQUENSE EL COTEJO BALÍSTICO DEL ATAQUE DE CUAUTITLÁN IZCALLI CON HECHOS RECIENTES DEL MUNICIPIO</b> (@izca@).
      <br><b>2. SOLICITE A LA FISCALÍA DE BAJA CALIFORNIA EL MÓVIL QUE INVESTIGA EN ENSENADA Y SI HAY DENUNCIAS PREVIAS DE AMENAZA</b> (@ense@).
      <br><b>3. SOLICITE A MARINA EL PARTE DE EL PONCE: HORA, SALDO Y NÚMEROS DE SERIE DE LAS ARMAS</b> (ARG-180-REC-001).
      <br><b>4. SOLICITE A LA FISCALÍA DE PUEBLA COTEJAR CON GUERRERO LOS REPORTES DE DESAPARICIÓN DEL CASO AHUEHUETITLA</b> (ARG-180-REC-003).
      <br><b>5. SOLICITE A LA FISCALÍA DE JALISCO EL ESTADO DE LA IDENTIFICACIÓN DE LOS RESTOS DE LA LADRILLERA DE LAGOS DE MORENO</b> (ARG-180-SEN-001).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], x["id"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in (D23, D24)}
DETF = {"acap": 1, "huaj": 1, "vill": 1}  # detenidos con comunicado o boletín leído en fichas sin renglón de armamento
NDETF = sum(DETF.values())
DETVENT = TOTV[9] + NDETF
assert DETVENT == 3, DETVENT
byid0 = {e["id"]: e for e in E}
KK = {v: k for k, v in K.items()}
# sensibilidad: hechos con cláusula de retiro (cálculo propio)
SR_AP = [e for e in E if AP in e["hecho"] and e["color"] != "verde"]
SR_D = [e for e in E if RETD in e["hecho"]]
SR_P = [e for e in E if RETP in e["hecho"]]
def sm(L, k): return sum(e[k] for e in L)
def ids(L): return ", ".join([L[0]["id"]] + ["-" + e["id"][-3:] for e in L[1:]])
assert (len(SR_AP), len(SR_D), len(SR_P)) == (6, 0, 3), (len(SR_AP), len(SR_D), len(SR_P))
RAP = sum(1 for e in SR_AP if e["color"] == "rojo")
DETP = sum(DETF.values())
RD = sum(1 for e in SR_D if e["color"] == "rojo")
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'

ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora · cálculo propio"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Estado de México"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (2) · Chihuahua · Baja California · Guanajuato"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "Guerrero · Oaxaca · Guanajuato"),
 ptile("muertos", "Muertos por agresión", MU, "Cuautitlán Izcalli 3 · Mazatlán, Escuinapa, Juárez y Ensenada, 1 cada uno; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Acámbaro 1"),
 ptile("cuerpos", "Cuerpos hallados", CU, "ninguno con día en la ventana"),
 ptile("armas", "Armas aseguradas", ARMASV, "ninguna cifra de autoridad con día en la ventana"),
 ptile("detenidos", "Detenidos", DETVENT, "con comunicado leído: Acapulco, Huajuapan y Villagrán, 1 cada uno; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, f"Jalisco 2, con comunicado leído · {NPERS} personas"),
 ptile("recup", "Recuperaciones", len(R), "Sinaloa · Guanajuato · Puebla · Tabasco; ventanas de 176 a 179; fuera de totales"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
PREV = [byid0[K[k]] for k in ("escu", "ense", "acaj")]  # hora por resumen anterior a la apertura
MA, HA, CA = sm(SR_AP, "mu"), sm(SR_AP, "he"), len([e for e in SR_AP if e["color"] == "amarillo"])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>23-dic 07:49 → 24-dic 09:16 CDMX</b> (<b>{DUR}</b>) · mié 23 (desde 07:49; 16 h 11) · jue 24 (hasta 09:16; 9 h 16) · por fecha asignada (del hecho o de la publicación): mié 23 <b>{DIA[D23]}</b> · jue 24 <b>{DIA[D24]}</b>; reparto, <b>cálculo propio</b> · jueves 24: <code>SIN RESULTADO INDEXADO EN VENTANA</code>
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
    <b>Sensibilidad de los totales</b> (cálculo propio): <b>Escuinapa, Ensenada y Acámbaro</b> ({ids(PREV)}) son, por resumen, anteriores a la apertura; si se confirma, pasan a 179: hechos {len(E)} → {len(E) - 3}, amarillos {cnt["amarillo"]} → {cnt["amarillo"] - 3}, entidades {len(ENT)} → {len(ENT) - 1}, muertos {MU} → {MU - sm(PREV, "mu")}, heridos {HE} → {HE - sm(PREV, "he")} · si resultan anteriores a las 07:49 todos los publicados el mié 23 sin hora ({ids(SR_AP)}): hechos → {len(E) - len(SR_AP)}, amarillos → {cnt["amarillo"] - CA}, muertos → {MU - MA}, heridos → {HE - HA}, rojos → {cnt["rojo"] - RAP} · si las detenciones con día no publicado (@acap@, @huaj@, @vill@) son anteriores: detenidos {DETVENT} → {DETVENT - DETP}.
    <br><b>Vistos, fuera de totales</b>: <b>Benito Juárez, Gro.</b>, carretera a Llanos de la Puerta: tres hombres muertos (titular); identidades contradichas; sin fecha en la ruta; sería 🔴 · <b>Cuautitlán Izcalli</b>, Las Brisas o Santa Bárbara: tres cuerpos, lunes 21 por resumen; sería 🔴 · <b>Temixco</b>, Alta Palmira: dos heridos en un taller de motos, menores según Excélsior (titular); sin fecha en la ruta · <b>Fresnillo</b>, col. Benito Juárez: hombre muerto con arma blanca (resumen) · <b>Cunduacán</b>: hombre muerto con huellas de violencia (XEVT 457543, sin fecha) · <b>Tonalá</b>, Santa Paula: hombre muerto a balazos (N+, sin fecha) · <b>Amozoc</b>: hombre muerto (resumen) · <b>Guadalupe, NL</b>, Villa Olímpica: hombre muerto; noche del 22, por resumen · <b>Juárez</b>, col. San Antonio: chofer de transporte de personal muerto (El Diario, ruta del 22-dic); ventana de 178 o 179 · <b>Coquimatlán</b>: sigue sin día; sería 🔴.
    <br><b>Seguimientos</b>: <b>Tepetongo</b> (ARG-179-001): Infobae (2026/12/23) titula que el muerto era comandante de la policía de Tepetongo; otros, policía estatal · <b>Mesillas</b> (ARG-179-002): el boletín federal confirma 10 armas largas; abatidos, sin cifra oficial · <b>Culiacán</b> (ARG-179-021): una ruta (Tribuna 2026/12/23) añade otro hombre herido · <b>Las Cruces</b> (ARG-179-REC-001): 32 heridos en más medios (Crónica 2026/12/22; El Independiente 2026/12/23) · <b>Salamanca</b> (ARG-178-005): el fiscal no contempla móvil político (titular, Omnia) · <b>fosas de Mazatlán</b> (ARG-173-005): «17 cuerpos», cifra de colectivos (adn40 2026-12-20) · <b>La Salada</b> (ARG-173-006) y <b>Cuautlancingo</b> (ARG-173-015): sin novedad.
    <br><code>FE DE ERRATAS — ARGOS 179</code> (cálculo propio): <b>Acámbaro</b> (ARG-179-011) pasa a 178 y entra <b>El Ponce</b> (ARG-180-REC-001): hechos 27 → 27, rojos 11 → 11, muertos 18 → 15, entidades con alto impacto 9 → 8 · el boletín federal del 22-dic (SSPC, 23-dic 08:51, leído) trae siete renglones del 22 sin hora; se integran a 179 con <code>FRONTERA DE VENTANA — HORA NO FIJADA</code> (si son anteriores a las 08:12, son de 178; igual, Tecoanapa y Tlajomulco): <b>Concordia</b>, Mesillas, 10 largas · <b>Escuinapa</b>, 2 largas, 11 cargadores y 550 cartuchos · <b>El Rosario</b>, El Ponce, 3 largas, 35 cargadores y 4,520 cartuchos · <b>Tabasco, Zac.</b>, 4 largas, 6 cargadores, 290 cartuchos, 1 AEI (Defensa, 23-dic 15:42, leído), 2 detenidos y 1 persona liberada · <b>Zihuatanejo</b>, 2 detenidos por secuestro y 1 persona liberada · <b>Calpulalpan</b>, 31,800 litros de hidrocarburo y 2 detenidos · <b>Culiacán</b>, 4,220 litros y 50 kg de químicos · detenidos del 22 por comunicado estatal leído: <b>Tecoanapa</b> 4, con 115 bolsas de probable cristal · <b>San José del Progreso</b> 1, por feminicidio · <b>Tlajomulco</b> 1, por abuso sexual infantil · totales de 179: armas y largas 0 → 19, cartuchos 0 → 5,360 más los de Mesillas, sin cifra, cargadores 0 → 52 más los de Mesillas, AEI 0 → 1, eventos con armamento 0 → 4, estados 0 → 2, detenidos 3 → 15, de ellos 0 → 2 en evento con aseguramiento de armas · lectura regional de 179: Noroeste 15 armas y 5,070 cartuchos; Noreste 4 armas, 290 cartuchos y 2 detenidos · sensibilidad de 179, primer supuesto: léase hechos 27 → 22, rojos 11 → 9, muertos 15 → 10, heridos 13 → 10 · detenidos, si los de día no publicado son anteriores: 15 → 12; si se suman los de titulares: 43 o 44 · las 10 largas de Mesillas dejan la tabla de medios · <b>Silao</b> (ARG-179-015): deja de ser fuente única (Milenio y N+): ★★★☆☆.
    <br><code>FE DE ERRATAS — ARGOS 178, 177 Y 176</code> (cálculo propio): <b>178</b>, con Acámbaro: hechos 12 → 13, rojos 5 → 6, muertos 6 → 9; sin hora por titular, puede ser de 177 · <b>177</b>, con Teapa–Villahermosa (ARG-180-REC-004): hechos 29 → 30, rojos 3 → 4, cuerpos 0 → 2, entidades 13 → 14, con alto impacto 3 → 4; si fue un choque, 177 no cambia · <b>176</b>, con Ahuehuetitla (ARG-180-REC-003): hechos 9 → 10, rojos 4 → 5, cuerpos 0 → 6, entidades 7 → 8, con alto impacto 4 → 5.
  </p>
'''

byid = {e["id"]: e for e in E}
GK = [("izca",), ("jari", "escu", "juar", "ense", "acaj"), ("acap", "huaj", "vill")]
COS = ["\n".join(ficha(byid[K[k]]) for k in g) for g in GK]
COS[0] += "\n" + "\n".join(ficha(r, True) for r in R)
assert sorted(re.findall(r'id="(ARG-180-0\d\d)"', "".join(COS))) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'

tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), "ninguna"),
 tile(1, "Armas largas", tvp(1), "ninguna"),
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
    <b>Total nacional del corte</b>: en la página de panorama · <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ningún aseguramiento con cifra de autoridad tiene el día dentro de la ventana · estados con aseguramientos: 0 · eventos contabilizados: 0 · cualitativos sin cantidad: 0 · drones armados: 0.
  </p>
  <div class="conteo">
{tiles}
  </div>
  <div class="panel" style="margin-top:8px;">
    <div class="panel-title"><span>MAPA DE ASEGURAMIENTOS — SEMÁFORO ARGOS</span><span>GIS POR ENTIDAD</span></div>
    <div class="map-box" id="argos-map-arm"></div>
    <div class="map-caption">Pase el cursor sobre un estado. Sin aseguramientos con cifra de autoridad en la ventana.</div>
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

def regtxt(D): return " · ".join(f"{g} {pl(v[0], 'arma', 'armas')}, {fmt(v[1])} cartuchos, {pl(v[3], 'detenido', 'detenidos')}" for g, v in D.items())
FED17 = os.environ.get("ARGOS_FED17") or "el del 22-dic (SSPC, 23-dic 08:51, leído) corresponde al corte anterior y consta en la fe de erratas de ARGOS 179, en la página de panorama; el del 23-dic no estaba publicado: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>"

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
    <b>Lectura regional</b>: sin aseguramientos con cifra de autoridad en ninguna región dentro de la ventana.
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
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · 1 en juicio y 1 en procedimiento abreviado · absolutorias: 0 · firmes: ninguna informada · <b>pena acumulada</b>: {PENA} años, seis personas distintas (cinco de 60 años y una de 6); <b>cálculo propio</b> · <b>multas</b>: 3,476 pesos, y 4,500 unidades de medida a cada uno de los cinco de Lagos de Moreno; no se suman · <b>reparación con monto</b>: ninguna · la de Lagos de Moreno se resolvió el 22-dic: <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>; la de Guadalajara no publica fecha · Lagos de Moreno, corroborada por Infobae y Crónica (2026/12/24).</p>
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
      <tr><td><b>FGR revisada</b></td><td><b>Sí, solo por buscador</b>: listados sin fecha verificable; el archivo de <code>gob.mx/fgr</code> termina en 2023 (<code>HEREDADO — NO REVERIFICADO</code>)</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>26 de 32</b>: <b>5 por lectura directa</b> del portal (Oaxaca, Guerrero, Yucatán, Coahuila, Jalisco) y <b>21 por buscador</b> (BC, Chih, Sin, NL, Dgo, Tamps, SLP, Zac, Ags, Gto, CDMX, Edomex, Mor, Pue, Tlax, Hgo, Qro, Ver, Tab, QRoo, Chis)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Jalisco</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>4</b>: Oaxaca · Guerrero · Yucatán (ningún boletín de sentencia) · Coahuila (su última entrada es del 31-ago)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>21</b>, las revisadas por buscador</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>6</b>: Sonora, BCS, Michoacán, Colima, Nayarit, Campeche</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — lectura directa</td><td>Morelos, Colima, Tamaulipas, Aguascalientes, CDMX, Chiapas, <code>gabinetedeseguridad.gob.mx</code>, <code>ssp.guerrero.gob.mx</code>, <code>seguridad.durango.gob.mx</code>, <code>sspbcs.gob.mx</code> y <code>sseguridad.edomex.gob.mx</code> (403 del proxy); Nuevo León, API de SSP Michoacán y <code>fgenay.gob.mx</code> (403 del sitio); Chihuahua, <code>fgr.org.mx</code> y <code>fiscalia.durango.gob.mx</code> (sin respuesta) · heredados de ARGOS 179, no reintentados</td></tr>
      <tr><td><b>Páginas no disponibles</b></td><td><b>17</b> (las de la fila anterior)</td></tr>
      <tr><td><b>Portales leídos</b></td><td><code>gob.mx</code> (SSPC, Defensa, Semar, Guardia Nacional), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code> y <code>fiscalia.jalisco.gob.mx</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: solo con consulta amplia en Son, BC, BCS, Nay, Ags y Col · <b>armamento</b>: <b>21 de 32</b>: <b>6 por lectura directa</b> (Oax, Gro, Yuc, Coah y Jal, fiscalía; Zac, SSP) y <b>15 por buscador</b> (Sin, Chih, Dgo, Tamps, SLP, Ags, Mich, Gto, CDMX, Mor, Ver, Tab, Camp, QRoo, Chis) · <code>NO REVISADA</code> (11): Son, BC, BCS, NL, Col, Nay, Edomex, Pue, Tlax, Hgo, Qro</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 3 fichas ({len(E)} en total) y en {NSEN} sentencias</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel alto</b>: lo fija el homicidio múltiple de una presunta familia, con una víctima de tres años (@izca@).
      <br><b>2.</b> <b>Perfil de víctimas</b>: población civil; ningún ataque a autoridades con día dentro de la ventana.
      <br><b>3.</b> <b>Capacidad de respuesta</b>: ningún hecho violento del corte tiene detenidos publicados; las aprehensiones son por hechos anteriores.
      <br><b>4.</b> <b>Sostén</b>: ningún hecho violento tiene comunicado de autoridad leído; sus horas constan solo por resumen.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES CON 179: SIN HECHOS DEL 24-DIC EN LOS RESULTADOS DE BÚSQUEDA; UN TOTAL BAJO NO ACREDITA MENOS VIOLENCIA.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. CUAUTITLÁN IZCALLI: ATAQUE CONTRA UNA PRESUNTA FAMILIA, CON UNA VÍCTIMA DE TRES AÑOS; MÓVIL NO PUBLICADO</b> (@izca@). Línea: <b>vigilar represalias y revisar cámaras y rutas de motocicletas en la zona</b>.
      <br><b>2. ENSENADA: DOS EMPRESARIOS ASESINADOS EN UNA SEMANA, MÓVIL NO PUBLICADO; LA PRESIÓN SOBRE NEGOCIOS ES HIPÓTESIS</b> (@ense@). Línea: <b>abrir un canal reservado de denuncia y vigilar la zona de restaurantes</b>.
      <br><b>3. SUR DE SINALOA: LA MUNICIÓN DE EL PONCE ES DESPROPORCIONADA PARA TRES ARMAS LARGAS Y SUGIERE UN PUNTO DE ABASTO (HIPÓTESIS)</b> (ARG-180-REC-001). Línea: <b>rastrear lote y serie, y buscar otros depósitos entre El Rosario y Escuinapa</b>.
      <br><b>4. MIXTECA POBLANA: ABANDONO DE SEIS CUERPOS EN ZONA LIMÍTROFE</b> (ARG-180-REC-003). Línea: <b>cotejar desapariciones en Tlapa, Guerrero, y vigilar los caminos entre Ahuehuetitla y Tehuitzingo</b>.
      <br><b>5. LAGOS DE MORENO: HAY CONDENA POR LA DESAPARICIÓN, PERO NO POR LOS RESTOS DE LA LADRILLERA</b> (ARG-180-SEN-001). Línea: <b>reforzar la prueba forense e investigar la cadena de mando</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>SESNSP, SSPC, FGR e INEGI</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code> en lo leído.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO · RECUPERACIONES DE LAS VENTANAS DE 176 A 179", COS[0])
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA", COS[1])
 + page("CRIMEN ORGANIZADO (III) — ACCIONES INSTITUCIONALES", COS[2])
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
# la ventana de 180 toca dos fechas de calendario (23 y 24-dic); la plantilla de 179 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1  # sin cambio: dos fechas, como en 179
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)

# Volcado opcional de las fichas para componer el archivo de fuentes.
if os.environ.get("ARGOS_VOLCADO"):
    json.dump([{k: e[k] for k in ("id", "fecha", "title", "color", "conf", "I", "N", "R", "nac", "desl", "campo")} | {"fu": e.get("fech") or e.get("fechadas")} for e in E], open(os.environ["ARGOS_VOLCADO"], "w", encoding="utf-8"), ensure_ascii=False)
