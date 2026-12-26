# -*- coding: utf-8 -*-
# Generador de datos de ARGOS 181.
# Uso: python3 tools/datos-argos-181.py reports/argos-2026-12-24.html reports/argos-2026-12-26.html
# Ventana: jue 24-dic 09:16 → sáb 26-dic 11:06 CDMX (49 h 50 min; jue 24 · vie 25 · sáb 26). Archivo: argos-2026-12-26.html.
# La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM).
# Las fichas se citan por clave (@clave@): el ARG-ID lo da el orden del arreglo.
import sys, re, json, os, html as H

NUM, FECHA, HORA = "181", "2026-12-26", "11:06"
CONSULTA = "2026-12-26, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "49 h 50 min"
ESTR = {"★★★☆☆": "🟡 Medio", "★★☆☆☆": "🟠 Bajo", "★★★★☆": "🟢 Alto"}
FLAG = {"rojo": ("alto", "ROJO"), "amarillo": ("medio", "AMARILLO"), "verde": ("bajo", "VERDE"), "rec": ("sindato", "RECUPERACIÓN")}
SEM = {"rojo": "🔴 Rojo", "amarillo": "🟡 Amarillo", "verde": "🟢 Verde"}
FR = "<code>FRONTERA DE VENTANA — HORA NO FIJADA</code>"
AP = "<code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code>"
SB = "<span class=\"muted-note\">SIN BOLETÍN</span>"
PR = " <span class=\"muted-note\">(solo por resumen)</span>"
RET = "<code>SI RESULTA ANTERIOR A LAS 09:16 DEL 24, ES DE LA VENTANA DE ARGOS 180 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 09:16 DEL 24, ARGOS 180, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 09:16 DEL 24, SE RETIRA DE ESTE TOTAL</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

D24, D25, D26 = "2026-12-24", "2026-12-25", "2026-12-26"
RUTA24, RUTA25 = "JUE 24-DIC, POR RUTA", "VIE 25-DIC, POR RUTA"
P24, P25, P26 = "PUBL. JUE 24-DIC", "PUBL. VIE 25-DIC", "PUBL. SÁB 26-DIC"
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
CHP = ("MX-CHP", "Sureste", "Chiapas")
HR = "hora solo por resumen; ninguna fuente institucional"

ANT = ": anterior a la apertura"
SR = "sin detenidos publicados"
# ======================= ROJOS
add("conc", "rojo", SIN, "Concordia (cabecera)", D24, "jueves 24, en Nochebuena, por titulares; minutos antes de la medianoche (solo por resumen)", "JUE 24-DIC, POR TITULAR",
    "SINALOA · CONCORDIA — ASESINAN A UN POLICÍA MUNICIPAL EN ACTIVO, JUNTO AL PALACIO MUNICIPAL",
    "Concordia · centro", "jueves 24-DIC en Nochebuena, por titulares (Luz Noticias 2026-12-25, nota 320866: «A horas de la Navidad, asesinan a policía en activo a espaldas del Palacio Municipal de Concordia»; La Jornada 2026/12/25)",
    ["minutos antes de la medianoche" + PR], "<b>1 policía municipal muerto</b>, por titulares", "<b>1 policía municipal en activo muerto</b>", ["Luz Noticias (2026-12-25)", "La Jornada (2026/12/25)", "Los Noticieristas (2026/12/25)", "Infobae (2026/12/25)"],
    dict(tipo="autoridad", lug="Centro de Concordia, a espaldas del Palacio Municipal (titular)", cuando="Jue 24-dic, Nochebuena (titulares) · minutos antes de la medianoche (resumen)", vic="<b>1 policía municipal en activo muerto</b> (titulares)", agr="Dos (resumen) · " + SR, modus="<b>Homicidio de un policía</b> a metros de oficinas de seguridad (titular)", armas=AF, rsv="hora por resumen"),
    N=2, R=3, mu=1, impacto="grande", nac="La Jornada · Infobae", campo=HR, desl="Sin ficha previa. ARG-179-002 (Mesillas, mismo municipio): otro hecho.")
add("zona", "rojo", SIN, "Culiacán (fracc. Zona Dorada)", D25, "viernes 25, por ruta; tarde o noche (solo por resumen)", RUTA25,
    "SINALOA · CULIACÁN — BALACERA EN ZONA DORADA: UN MUERTO Y CUATRO HERIDOS",
    "Culiacán · <code>FRACC. ZONA DORADA</code>, por titulares", "viernes 25-DIC, por ruta (Línea Directa 2026-12-25: «Hombres se enfrentan a balazos: hay un muerto y cuatro heridos en Zona Dorada, Culiacán»)",
    ["tarde o noche" + PR], "<b>1 hombre muerto y 4 heridos</b>, por titulares", "<b>1 muerto y 4 heridos</b>", ["Línea Directa (2026-12-25)", "Luz Noticias (2026-12-25)", "Los Noticieristas (2026/12/25)", "Infobae (2026/12/26)"],
    dict(tipo="homicidio", lug="Fracc. Zona Dorada, Culiacán (titulares)", cuando="Vie 25-dic (ruta) · tarde o noche (resumen)", vic="<b>1 hombre muerto</b>, señalado como presunto agresor, y <b>4 jóvenes heridos</b> (titulares)", agr="Presunto agresor, entre los muertos (titular) · " + SR, modus="<b>Ataque y respuesta a balazos</b> (titulares) en una fiesta (resumen)", armas=AF, rsv="papel del muerto, preliminar"),
    N=2, R=3, mu=1, he=4, impacto="grande", nac="Infobae · N+", campo=HR, desl="Sin ficha previa. Zona Dorada de Mazatlán (ARG-179-019): otro municipio.")
add("slpo", "rojo", SLP, "San Luis Potosí (Balcones del Valle, resumen)", D24, "jueves 24, por ruta; tarde (solo por resumen)", RUTA24,
    "SAN LUIS POTOSÍ · CAPITAL — ASESINAN AL PADRE DEL ALCALDE DE CERRO DE SAN PEDRO EN UN LOCAL DE COMIDA; UNA MUJER HERIDA",
    "San Luis Potosí · local de comida, por titular", "jueves 24-DIC, por ruta (Heraldo de México 2026/12/24: «Irrumpen a tiros en local de comida en SLP; muere un hombre y hieren a una mujer»; Proceso 2026/12/25)",
    ["tarde" + PR, AP, RET], "<b>1 hombre muerto y 1 mujer herida</b>, por titulares", "<b>1 muerto</b>, padre de un alcalde, <b>y 1 herida</b>", ["Heraldo de México (2026/12/24)", "Proceso (2026/12/25)", "Expansión (2026/12/25)"],
    dict(tipo="homicidio", lug="Local de comida, San Luis Potosí (titular); col. Balcones del Valle (resumen)", cuando="Jue 24-dic (ruta) · tarde (resumen)", vic="<b>1 hombre muerto</b>, padre del alcalde de Cerro de San Pedro, y <b>1 mujer herida</b> (titulares); el alcalde refiere amenazas previas (Expansión)", agr=NI, modus="<b>Irrupción a tiros en un comercio</b> (titular)", armas=AF, aut="FGE San Luis Potosí (citada por medios); sin comunicado leído", rsv="hora por resumen; móvil no publicado"),
    N=7, R=4, mu=1, he=1, impacto="grande", nac="Heraldo de México · Proceso · Expansión · El Financiero", campo=HR, desl="Sin ficha previa. La víctima no es autoridad. El alcalde refiere amenazas previas (Expansión).")
add("xala", "rojo", VER, "Xalapa (Plan de Ayala o Independencia, contradicho)", D25, "viernes 25, por ruta; noche (solo por resumen)", RUTA25,
    "VERACRUZ · XALAPA — ATAQUE A BALAZOS EN NAVIDAD: UN MUERTO Y SEIS HERIDOS, O DOS",
    "Xalapa", "viernes 25-DIC, por ruta (Golpe Político 2026/12/25: «Investigan riña que dejó un joven muerto y seis lesionados en la colonia Plan de Ayala»; Formato Siete 2026/12/26)",
    ["noche" + PR], "<b>1 hombre muerto y 6 heridos</b>, por titulares; otros titulares dan 2", "<b>1 muerto y 6 heridos</b> (o 2, contradicho)", ["Golpe Político (2026/12/25)", "Formato Siete (2026/12/26)", "La Silla Rota (2026/12/25)", "Imagen del Golfo (20261226)"],
    dict(tipo="homicidio", lug="Xalapa (titulares); col. Plan de Ayala o Independencia, contradicho", cuando="Vie 25-dic (ruta) · noche (resumen)", vic="<b>1 hombre muerto</b>, de 24 años, y <b>6 heridos</b>, uno menor de edad (titulares de Golpe Político y XEU); 2, según La Silla Rota e Imagen del Golfo", agr=NI, modus="<b>Riña que terminó a balazos</b> (titular)", armas=AF, aut="FGE Veracruz (citada por medios); sin comunicado leído", rsv="heridos: 6 o 2"),
    N=1, R=8, mu=1, he=6, impacto="grande", nac="La Silla Rota", campo="heridos contradichos (6 o 2); hora solo por resumen", desl="Sin ficha previa. Las dos colonias se tratan como un solo hecho por saldo, calle y noche; inferencia propia.")
add("mesi", "rojo", SIN, "Concordia (Mesillas)", D24, "jueves 24, por ruta; hora no publicada", RUTA24,
    "SINALOA · CONCORDIA — HALLAN DOS CUERPOS EN UN CAMINO DE TERRACERÍA CERCA DE MESILLAS",
    "Concordia · Mesillas", "jueves 24-DIC, por ruta (Luz Noticias 2026-12-24: «Localizan dos cuerpos en un camino de terracería cerca de Mesillas, Concordia»; Línea Directa 2026-12-24)",
    [AP, RET], "<b>2 cuerpos</b>, por titular", "<b>2 cuerpos hallados</b>", ["Luz Noticias (2026-12-24)", "Línea Directa (2026-12-24)"],
    dict(tipo="hallazgo", lug="Camino de terracería cerca de Mesillas, Concordia (titular)", cuando="Jue 24-dic (ruta) · hora no publicada", vic="<b>2 personas asesinadas</b> (titular), en descomposición (resumen)", agr=NI, modus="<b>Homicidio y abandono de los cuerpos</b> (titulares)", aut="FGE Sinaloa (citada por medios); sin comunicado leído", rsv="hora no publicada"),
    N=1, R=3, cu=2, impacto="grande", nac="Infobae (en el cuerpo, resumen)", campo="hora no publicada; ningún comunicado leído", desl="Dos cuerpos frente al Ayuntamiento de Concordia (15-dic): otro hecho. Vínculo con ARG-179-002: hipótesis de un medio, no confirmada.")
add("mazr", "rojo", SIN, "Mazatlán (cerca del basurón, resumen)", D24, "jueves 24, por ruta; hora no publicada", RUTA24,
    "SINALOA · MAZATLÁN — LOCALIZAN RESTOS ÓSEOS DE DOS PERSONAS",
    "Mazatlán", "jueves 24-DIC, por ruta (Línea Directa 2026-12-24: «Localizan a dos personas asesinadas y restos óseos de otras dos en Mazatlán y Concordia»)",
    ["reparto entre los dos municipios" + PR, AP, RET], "<b>restos óseos de 2 personas</b>, por titular", "<b>Restos óseos de 2 personas</b>", ["Línea Directa (2026-12-24)"],
    dict(tipo="hallazgo", lug="Mazatlán (titular, con Concordia); cerca del basurón (resumen)", cuando="Jue 24-dic (ruta) · hora no publicada", vic="<b>Restos óseos de 2 personas</b> (titular), sin identificar (resumen)", agr=NI, modus="<b>Hallazgo de un colectivo de búsqueda</b> (resumen)", aut="Comisiones de Búsqueda (resumen)", rsv="fuente única; municipio por resumen"),
    R=1, cu=2, impacto="mediano", conf="★★☆☆☆", campo="un solo medio; reparto por municipio solo por resumen", desl="FUENTE ÚNICA. ARG-173-005 (fosas de Mazatlán): relación no acreditada.")
add("reyn", "rojo", TAM, "Reynosa (brecha junto al Club Campestre, resumen)", D24, "jueves 24 (solo por resumen); hora no publicada", "JUE 24-DIC, POR RESUMEN",
    "TAMAULIPAS · REYNOSA — HALLAN RESTOS HUMANOS EN UN AUTOMÓVIL CALCINADO",
    "Reynosa", "publicado el 26-DIC, por ruta (Expreso 2026/12/26); Omnia 454515: «Hallan restos de una persona al interior de automóvil calcinado en Reynosa, Tamaulipas»",
    ["jueves 24" + PR, FR, RETD], "<b>restos de 1 persona</b>, por titular", "<b>Restos de 1 persona</b> en un auto calcinado", ["Expreso (2026/12/26)"],
    dict(tipo="hallazgo", lug="Reynosa (titulares); brecha junto al Club Campestre, El Morillo (resumen)", cuando="Jue 24-dic (resumen) · hora no publicada", vic="<b>Restos de 1 persona</b>, sin identidad confirmada (titulares)", agr=NI, modus="<b>Restos quemados dentro de un vehículo</b> (titulares)", aut="FGJ Tamaulipas (citada por medios); sin comunicado leído", rsv="día por resumen; identidad pendiente"),
    R=8, cu=1, impacto="mediano", campo="día solo por resumen; ninguna fuente institucional", desl="Sin ficha previa. Mujer hallada en la brecha El Morillo (nota sin fecha): sin acreditar si es otro hecho.")
add("mazp", "rojo", SIN, "Mazatlán (fracc. Los Ángeles, resumen)", D24, "jueves 24, antes de Nochebuena, por titular; hora no publicada", "JUE 24-DIC, POR TITULAR",
    "SINALOA · MAZATLÁN — ATACAN A BALAZOS A UN POLICÍA MUNICIPAL; RESULTA HERIDO",
    "Mazatlán", "jueves 24-DIC, por titular (Informador 20261225-0031: «Jornada violenta en Mazatlán previo a Nochebuena; asesinan a una mujer, atacan a un policía y balean autobús federal»)",
    ["hora no publicada", FR, RET], "<b>1 policía atacado</b>, por titular, <b>y herido</b>, por resumen; otros medios lo dan como expolicía", "<b>1 policía municipal herido</b> (activo o expolicía, contradicho)", ["Informador (20261225)"],
    dict(tipo="autoridad", lug="Mazatlán (titulares); fracc. Los Ángeles (resumen)", cuando="Jue 24-dic, antes de Nochebuena (titular) · hora no publicada", vic="<b>1 policía municipal</b> atacado (titular) y <b>herido</b> (resumen); activo o expolicía, contradicho", agr=NI, modus="<b>Ataque a balazos</b> cuando iba en su vehículo (resumen)", armas=AF, rsv="cargo contradicho"),
    N=1, R=3, he=1, impacto="mediano", nac="El Universal (sin fecha en la ruta)", campo="cargo contradicho: policía en activo o expolicía", desl="POSIBLE DUPLICIDAD con @expo@. Se tratan como dos hechos. Distinto del expolicía de San Ángel (@expo@): Omnia 454517 cuenta tres heridos, según resumen; posible confusión entre ambos en medios.")
add("ecat", "rojo", MEX, "Ecatepec (calle Tolstói, resumen)", D24, "jueves 24, por ruta; ~05:00 (solo por resumen; anterior a la apertura)", RUTA24,
    "ESTADO DE MÉXICO · ECATEPEC — HALLAN ASESINADOS A BALAZOS A UN HOMBRE Y UNA MUJER",
    "Ecatepec", "jueves 24-DIC, por ruta (Infobae 2026/12/24: «Un hombre y una mujer fueron asesinados a disparos en Ecatepec en vísperas de Navidad»; Tribuna 2026/12/24)",
    ["~05:00" + PR + ANT, AP, RET], "<b>2 personas muertas</b>, por titulares", "<b>2 muertos</b>, un hombre y una mujer", ["Infobae (2026/12/24)", "Tribuna (2026/12/24)"],
    dict(tipo="homicidio", lug="Ecatepec (titulares); calle Tolstói, junto a una unidad habitacional (resumen)", cuando="Jue 24-dic (ruta) · ~05:00 (resumen)", vic="<b>1 hombre y 1 mujer muertos</b> (titulares), de 25 a 30 años (resumen)", agr=NI, modus="<b>Homicidio a balazos</b> (titulares); se investiga una camioneta (titular)", armas=AF, aut="FGJ Edomex (citada por medios); sin comunicado leído", rsv="hora previa, por resumen"),
    N=2, R=2, mu=2, impacto="grande", nac="Infobae · N+", campo="hora solo por resumen y anterior a la apertura", desl="Sin ficha previa. ARG-180-001 (Izcalli): otro hecho.")
add("barb", "rojo", CMX, "Cuauhtémoc o Venustiano Carranza (San Antonio Tomatlán, resumen)", D24, "madrugada del jueves 24 (solo por resumen; anterior a la apertura); publicado el 26, por ruta", "JUE 24-DIC, POR RESUMEN",
    "CIUDAD DE MÉXICO — ATAQUE EN UNA BARBERÍA: UN MUERTO Y DOS HERIDOS",
    "Ciudad de México · barbería, por titular", "publicado el 26-DIC, por ruta (Infobae 2026/12/26; Debate 20261226-0025; El Gráfico 2026/12/26)",
    ["madrugada del jueves 24" + PR + ANT, RET], "<b>1 hombre muerto</b>, por titulares, <b>y 2 heridos</b>, por resumen; 2 detenidos, solo por resumen, sin contar", "<b>1 muerto y 2 heridos</b> en una barbería", ["Infobae (2026/12/26)", "El Gráfico (2026/12/26)", "Debate (20261226)"],
    dict(tipo="homicidio", lug="Barbería, CDMX (titular); San Antonio Tomatlán; alcaldía contradicha (resumen)", cuando="Madrugada del jue 24-dic (resumen)", vic="<b>1 hombre muerto</b>, hijo de un fundador de La Unión Tepito (titulares), y <b>2 heridos</b> (resumen); el padre advierte venganza (titulares)", agr="Dos detenidos, solo por resumen: no se fichan ni se cuentan", modus="<b>Ataque directo en un comercio</b> (titular)", armas=AF, aut="SSC y FGJ CDMX (citadas por medios)", rsv="día y heridos por resumen"),
    N=2, R=4, mu=1, he=2, impacto="grande", nac="Infobae · Milenio", campo="día y heridos solo por resumen; hora anterior a la apertura", desl="Sin ficha previa. El padre de la víctima lanza advertencias de venganza (titulares). Rutas con alias: se citan por emisor.")
add("mata", "rojo", TAM, "Matamoros (ejido)", D24, "publicado el jueves 24, por ruta; miércoles 23 (solo por resumen; anterior a la apertura)", P24,
    "TAMAULIPAS · MATAMOROS — LOCALIZAN RESTOS ÓSEOS EN UN EJIDO",
    "Matamoros · ejido, por titular", "publicado el jueves 24-DIC, por ruta (Expreso 2026/12/24: «Localizan restos óseos en ejido de Matamoros»)",
    ["miércoles 23" + PR + ANT, AP, RET], "<b>restos óseos</b>, número de personas no publicado", "<b>Restos óseos</b>; número de personas no publicado", ["Expreso (2026/12/24)"],
    dict(tipo="hallazgo", lug="Ejido de Matamoros (titular)", cuando="Publicado el jue 24-dic (ruta) · mié 23 (resumen)", vic="<b>Restos óseos</b> (titular); número de personas no publicado", agr=NI, modus="<b>Hallazgo de un colectivo</b>; algunos restos, expuestos al fuego (resumen)", rsv="día previo, por resumen"),
    N=1, R=3, impacto="mediano", nac="N+ (sin fecha en la ruta)", campo="día solo por resumen y anterior a la apertura", desl="Sin ficha previa. No suma a cuerpos: cantidad no publicada.")
# ======================= AMARILLOS
add("muje", "amarillo", SIN, "Mazatlán (Valles del Ejido, resumen)", D24, "jueves 24, en Nochebuena, por titulares; hora no publicada", "JUE 24-DIC, POR TITULAR",
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UNA MUJER FRENTE A SU HIJO",
    "Mazatlán", "jueves 24-DIC en Nochebuena, por titulares (El Imparcial 2026/12/25: «Mazatlán registra jornada violenta en Nochebuena; asesinan a una mujer, hieren a tres y balean un autobús»; Radio Fórmula 20261224-0068)",
    [AP, RET], "<b>1 mujer muerta</b>, por titulares", "<b>1 mujer muerta</b>", ["Radio Fórmula (20261224)", "El Imparcial (2026/12/25)", "Infobae (2026/12/25)"],
    dict(tipo="homicidio", lug="Mazatlán (titulares); col. Valles del Ejido (resumen)", cuando="Jue 24-dic, Nochebuena (titulares) · hora no publicada", vic="<b>1 mujer muerta</b> (titulares), de 32 o 38 años, contradicho (resumen); iba con su hijo (titular)", agr=NI, modus="<b>Ataque a balazos en la vía pública</b>", armas=AF, rsv="hora no publicada"),
    N=3, R=5, mu=1, impacto="mediano", nac="Radio Fórmula · Infobae · El Universal", campo="hora no publicada; ninguna fuente institucional", desl="ARG-166-004 (misma colonia, 5-dic): otro hecho.")
add("auto", "amarillo", SIN, "Mazatlán (México 15, Infonavit Playas, resumen)", D24, "jueves 24, en Nochebuena, por titulares; hora no publicada", "JUE 24-DIC, POR TITULAR",
    "SINALOA · MAZATLÁN — BALEAN UN AUTOBÚS DE PASAJEROS Y HIEREN A UNA MUJER EN LA MISMA ZONA",
    "Mazatlán", "jueves 24-DIC en Nochebuena, por titulares (Infobae 2026/12/25: «Nochebuena sin tregua en Sinaloa: balean un autobús, asesinan a una mujer y a un policía»; El Imparcial 2026/12/25)",
    [AP, RET], "<b>1 mujer herida</b>, por resumen; ningún pasajero herido, por resumen", "Autobús baleado; <b>1 mujer herida</b> en la zona", ["Radio Fórmula (20261224)", "El Imparcial (2026/12/25)", "Infobae (2026/12/25)"],
    dict(tipo="agresion", lug="Carretera México 15 e Infonavit Playas, Mazatlán (resumen)", cuando="Jue 24-dic, Nochebuena (titulares) · hora no publicada", vic="<b>1 mujer herida</b>, grave (resumen); pasajeros ilesos (resumen)", agr=NI, modus="<b>Disparos contra un autobús federal</b> (titulares) y ataque a una mujer (resumen)", armas=AF, rsv="vínculo entre ambos no acreditado"),
    N=3, R=5, he=1, nac="Radio Fórmula · Infobae · El Universal", campo="la mujer herida consta solo por resumen; hora no publicada", desl="Ambos ataques, misma zona y jornada; que sean uno solo no consta.")
add("expo", "amarillo", SIN, "Mazatlán (San Ángel, resumen)", D24, "jueves 24 (solo por resumen); hora no publicada", "JUE 24-DIC, POR RESUMEN",
    "SINALOA · MAZATLÁN — BALEAN A UN EXPOLICÍA MUNICIPAL; RESULTA HERIDO",
    "Mazatlán", "jueves 24-DIC, por resumen (Noroeste UG1272980: «Disparan contra ex policía municipal en Mazatlán»; El Imparcial 2026/12/25, tres heridos en la jornada)",
    ["hora no publicada", FR, RETD], "<b>1 hombre herido</b>, por resumen", "<b>1 expolicía herido</b>", ["El Imparcial (2026/12/25)"],
    dict(tipo="agresion", lug="Mazatlán (titular); fracc. San Ángel (resumen)", cuando="Jue 24-dic (resumen) · hora contradicha (resumen)", vic="<b>1 expolicía municipal</b> (titular), <b>herido</b> (resumen); llegó por sus medios al hospital (resumen)", agr=NI, modus="<b>Ataque a balazos</b> (titular)", armas=AF, rsv="día por resumen"),
    R=4, he=1, campo="día solo por resumen", desl="POSIBLE DUPLICIDAD con @mazp@: los medios confunden policía y expolicía; Omnia 454517 los cuenta por separado (resumen).")
add("pigg", "amarillo", SIN, "Culiacán (Piggy Back)", D25, "viernes 25, por ruta; hora no publicada", RUTA25,
    "SINALOA · CULIACÁN — ASESINAN A BALAZOS A UN MOTOCICLISTA EN NAVIDAD",
    "Culiacán", "viernes 25-DIC, por ruta (Línea Directa 2026-12-25, nota 1755504); Reflectores: «En plena Navidad, asesinan a balazos a un motociclista en Culiacán»",
    ["hora no publicada"], "<b>1 hombre muerto</b>, por titulares", "<b>1 motociclista muerto</b>", ["Línea Directa (2026-12-25)"],
    dict(tipo="homicidio", lug="Culiacán (titulares); Piggy Back, al sur (titular)", cuando="Vie 25-dic, Navidad (titulares) · hora no publicada", vic="<b>1 motociclista muerto</b> (titulares)", agr=NI, modus="<b>Ataque a balazos</b> (titular)", armas=AF, rsv="hora no publicada"),
    R=4, mu=1, campo="hora no publicada; ninguna fuente institucional", desl="El muerto que Extraoficial sitúa en el campo El Diez es este caso: Línea Directa une ambos lugares (resumen).")
add("delc", "amarillo", CHH, "Juárez (Del Carmen, resumen)", D25, "viernes 25, por ruta; madrugada, por titular", RUTA25,
    "CHIHUAHUA · CIUDAD JUÁREZ — ASESINAN A PUÑALADAS A UN HOMBRE FRENTE A SU CASA",
    "Ciudad Juárez", "viernes 25-DIC, por ruta (El Diario de Juárez 2026/dec/25, nota 1154604: «Asesinan a hombre a puñaladas frente a su casa»); madrugada de Navidad, por titular (La Paradoja 2026/12)",
    [], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> con arma blanca", ["El Diario de Juárez (2026/dec/25)", "Zolo Noticias (2026/12/25)", "La Opción (20261225)"],
    dict(tipo="homicidio", lug="Frente a su vivienda, Ciudad Juárez (titular); col. Del Carmen (resumen)", cuando="Vie 25-dic, madrugada (titular)", vic="<b>1 hombre muerto</b> (titulares), de 41 años (resumen)", agr="Un guardia de seguridad (titular), prófugo (resumen)", modus="<b>Homicidio con arma blanca</b> (titular)", armas="Arma blanca (titular)", rsv="sin comunicado"),
    R=4, mu=1, campo="ninguna fuente institucional", desl="Sin ficha previa. ARG-180-004 (23-dic): otro hecho.")
add("alda", "amarillo", CHH, "Juárez (Aldama, resumen)", D25, "viernes 25, por ruta; hora no publicada", RUTA25,
    "CHIHUAHUA · CIUDAD JUÁREZ — DEJAN EL CUERPO DE UN HOMBRE EN UNA CAMIONETA ABANDONADA",
    "Ciudad Juárez", "viernes 25-DIC, por ruta (El Diario de Juárez 2026/dec/25, nota 1154692: «Navidad sangrienta: dejan cadáver en camioneta»)",
    ["hora no publicada"], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> en una camioneta", ["El Diario de Juárez (2026/dec/25)"],
    dict(tipo="homicidio", lug="Camioneta abandonada, Ciudad Juárez (titulares); col. Aldama (resumen)", cuando="Vie 25-dic (ruta) · hora no publicada", vic="<b>1 hombre muerto</b> (titulares)", agr=NI, modus="<b>Homicidio y abandono del cuerpo</b> (titular)", armas="Arma blanca (resumen)", rsv="hora no publicada"),
    N=1, R=1, mu=1, nac="N+ (sin fecha en la ruta)", campo="hora no publicada; ninguna fuente institucional", desl="Sin ficha previa. Hombre apuñalado muerto en el hospital (El Diario 1154691): sin acreditar si es @delc@; fuera.")
add("vall", "amarillo", JAL, "Puerto Vallarta", D25, "viernes 25, en Navidad, por titulares; ~01:11 (solo por resumen)", "VIE 25-DIC, POR TITULAR",
    "JALISCO · PUERTO VALLARTA — ASESINAN A BALAZOS A UN HOMBRE DENTRO DE UN AUTO",
    "Puerto Vallarta", "viernes 25-DIC en Navidad, por titulares (Meridiano 2026/12/26: «Asesinado a balazos en plena Navidad»; Quadratín Jalisco)",
    ["~01:11" + PR], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> en un auto", ["Meridiano (2026/12/26)"],
    dict(tipo="homicidio", lug="Puerto Vallarta (titulares); colonia contradicha", cuando="Vie 25-dic, Navidad (titulares) · ~01:11 (resumen)", vic="<b>1 hombre muerto</b> (titulares)", agr=NI, modus="<b>Ataque a balazos dentro de un auto</b> (titulares)", armas=AF, rsv="colonia y oficio contradichos"),
    R=4, mu=1, campo=HR, desl="Sin ficha previa.")
add("leon", "amarillo", GUA, "León (Santa Clara)", D25, "viernes 25, por ruta; ~02:00 (solo por resumen)", RUTA25,
    "GUANAJUATO · LEÓN — ATAQUE A BALAZOS EN LA COLONIA SANTA CLARA: TRES HERIDOS",
    "León · <code>COL. SANTA CLARA</code>, por titulares", "viernes 25-DIC, por ruta (Correo 2026/dec/25: «Balacera en colonia Santa Clara de León deja tres heridos durante Nochebuena»)",
    ["~02:00" + PR], "<b>3 heridos</b>, por titulares", "<b>3 hombres heridos</b>", ["Correo (2026/dec/25)"],
    dict(tipo="agresion", lug="Col. Santa Clara, León (titulares)", cuando="Vie 25-dic (ruta) · ~02:00 (resumen)", vic="<b>3 heridos</b> (titulares), uno crítico (resumen)", agr=NI, modus="<b>Ataque a balazos</b> (titulares) desde un vehículo (resumen)", armas=AF, rsv="hora por resumen"),
    N=1, R=2, he=3, impacto="mediano", nac="Milenio (sin fecha en la ruta)", campo=HR, desl="ARG-179-015 (Santa Clara de Marines, Silao) y ARG-177-005 (León): otros hechos.")
add("irap", "amarillo", GUA, "Irapuato (Bajada de San Martín y Playa Azul, resumen)", D25, "viernes 25, por ruta; 04:00 a 05:00 (solo por resumen)", RUTA25,
    "GUANAJUATO · IRAPUATO — DOS ATAQUES ARMADOS EN NAVIDAD: CUATRO HERIDOS",
    "Irapuato", "viernes 25-DIC, por ruta (AM 2026/12/25: «Navidad violenta en Irapuato: dos ataques armados dejan cuatro heridos»)",
    ["04:00 a 05:00" + PR], "<b>4 heridos</b>, por titular", "<b>4 heridos</b> en dos ataques", ["AM (2026/12/25)"],
    dict(tipo="agresion", lug="Irapuato (titular); cols. Bajada de San Martín y Playa Azul (resumen)", cuando="Vie 25-dic (ruta) · 04:00 a 05:00 (resumen)", vic="<b>4 heridos</b> (titular)", agr=NI, modus="<b>Dos ataques a balazos</b> (titular)", armas=AF, rsv="hora por resumen"),
    N=1, R=1, he=4, impacto="mediano", nac="N+ (sin fecha en la ruta)", campo=HR, desl="N+ reporta dos heridos: es uno de los dos ataques, no se suma; inferencia propia.")
add("chal", "amarillo", MEX, "Valle de Chalco", D25, "publicado el viernes 25, por ruta; día del hecho no publicado", P25,
    "ESTADO DE MÉXICO · VALLE DE CHALCO — MATAN DE 11 BALAZOS A UN JOVEN QUE CAMINABA POR LA CALLE",
    "Valle de Chalco", "publicado el viernes 25-DIC, por ruta (Cúspide México 2026/12/25: «Matan a joven de 11 balazos mientras caminaba por calles de Valle de Chalco»)",
    ["día del hecho no publicado", RET], "<b>1 hombre muerto</b>, por titular", "<b>1 joven muerto</b>", ["Cúspide México (2026/12/25)"],
    dict(tipo="homicidio", lug="Valle de Chalco (titular); col. Guadalupana (resumen)", cuando="Publicado el vie 25-dic (ruta) · antes de las 15:00, día no publicado (resumen)", vic="<b>1 joven muerto</b> (titular)", agr=NI, modus="<b>Ataque directo, 11 balazos</b> (titular)", armas=AF, rsv="fuente única; día no publicado"),
    R=1, mu=1, conf="★★☆☆☆", campo="un solo medio; día del hecho no publicado", desl="Sin ficha previa. FUENTE ÚNICA.")
add("vega", "amarillo", VER, "Vega de Alatorre (Emilio Carranza, resumen)", D24, "jueves 24, en Nochebuena, por titulares; hora no publicada", "JUE 24-DIC, POR TITULAR",
    "VERACRUZ · VEGA DE ALATORRE — ASESINAN A BALAZOS A UNA MUJER DE 25 AÑOS EN NOCHEBUENA",
    "Vega de Alatorre", "jueves 24-DIC en Nochebuena, por titulares (Telediario: «Joven de 25 años asesinada en Nochebuena; buscan al agresor»; La Silla Rota 2026/12/25, nota 543150)",
    [], "<b>1 mujer muerta</b>, por titulares; detención en @verd@", "<b>1 mujer muerta</b>, de 25 años", ["La Silla Rota (2026/12/25)", "Imagen del Golfo (20261225)", "Golpe Político (2026/12/25)"],
    dict(tipo="homicidio", lug="Vega de Alatorre (medios); localidad Emilio Carranza (resumen)", cuando="Jue 24-dic, Nochebuena (titulares)", vic="<b>1 mujer muerta</b>, de 25 años (titulares)", agr="Un hombre, detenido al día siguiente (medios); ficha @verd@", modus="<b>Homicidio a balazos</b> (titulares); los medios lo llaman feminicidio, sin clasificación oficial leída", armas=AF, rsv="sin comunicado"),
    N=1, R=5, mu=1, impacto="mediano", nac="La Silla Rota", campo="ninguna fuente institucional", desl="Delito y detención dentro de la ventana: dos fichas. Rutas con nombre: se citan por emisor y número.")
add("play", "amarillo", ROO, "Playa del Carmen (In House)", D25, "publicado el viernes 25, por ruta; hora no publicada", P25,
    "QUINTANA ROO · PLAYA DEL CARMEN — HALLAN EN UN CENOTE A UN HOMBRE ASESINADO A BALAZOS",
    "Playa del Carmen · In House, por titulares", "publicado el viernes 25-DIC, por ruta (Noticaribe 2026/12/25: «Hallan a hombre asesinado a balazos dentro de un cenote en la zona de In House»)",
    ["día y hora de la muerte no publicados"], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> en un cenote", ["Noticaribe (2026/12/25)"],
    dict(tipo="homicidio", lug="Cenote en la zona In House, Playa del Carmen (titulares)", cuando="Publicado el vie 25-dic (ruta) · hora no publicada", vic="<b>1 hombre muerto</b> (titulares), sin identificar (resumen)", agr=NI, modus="<b>Homicidio a balazos y abandono en un cenote</b> (titulares)", armas=AF, rsv="hora del hallazgo no publicada"),
    R=3, mu=1, campo="hora no publicada; ninguna fuente institucional", desl="Sin ficha previa.")
add("gome", "amarillo", DUG, "Gómez Palacio (El Refugio, resumen)", D25, "viernes 25, en Navidad, por titulares; tarde (solo por resumen)", "VIE 25-DIC, POR TITULAR",
    "DURANGO · GÓMEZ PALACIO — BALEAN A UN HOMBRE EN UNA DISCUSIÓN POR MÚSICA",
    "Gómez Palacio", "viernes 25-DIC en Navidad, por titulares (El Siglo de Durango 2026: «Sujeto disparó a su excuñado en Navidad por poner música que no le gustaba»; Milenio)",
    ["tarde" + PR], "<b>1 hombre herido</b>, por titulares", "<b>1 hombre herido</b>", ["El Siglo de Durango (2026)"],
    dict(tipo="agresion", lug="Gómez Palacio (titulares); col. El Refugio (resumen)", cuando="Vie 25-dic, Navidad (titulares) · tarde (resumen)", vic="<b>1 hombre herido</b> (titulares)", agr="Un excuñado (titular), prófugo (resumen)", modus="<b>Disparo durante una discusión</b> (titulares)", armas=AF, rsv="ruta solo con el año"),
    N=1, R=1, he=1, nac="Milenio (sin fecha en la ruta)", campo="la ruta fija el año, no el día", desl="Sin ficha previa.")
add("tula", "amarillo", TAM, "Tula", D24, "publicado el jueves 24, por ruta; noche del miércoles 23 (solo por resumen; anterior a la apertura)", P24,
    "TAMAULIPAS · TULA — BALACERA EN UNA FIESTA DE QUINCE AÑOS: UN MUERTO",
    "Tula · fiesta de quince años, por titular", "publicado el jueves 24-DIC, por ruta (ABC Noticias 2026/12/24, nota 299473: «Balacera en XV años deja un muerto»)",
    ["noche del miércoles 23" + PR + ANT, AP, RET], "<b>1 hombre muerto</b>, por titular", "<b>1 muerto</b> en una fiesta", ["ABC Noticias (2026/12/24)"],
    dict(tipo="homicidio", lug="Tula, Tamaulipas (resumen)", cuando="Publicado el jue 24-dic (ruta) · noche del mié 23 (resumen)", vic="<b>1 muerto</b> (titular)", agr=NI, modus="<b>Balacera en una fiesta</b> (titular)", armas=AF, rsv="fuente única; hora previa"),
    R=1, mu=1, conf="★★☆☆☆", campo="un solo medio; hora solo por resumen y anterior a la apertura", desl="Sin ficha previa. FUENTE ÚNICA.")
# ======================= VERDES
add("reca", "verde", GRO, "Acapulco (Ciudad Renacimiento)", D24, "jueves 24, por comunicado; noche (solo por resumen)", "JUE 24-DIC, POR COMUNICADO",
    "GUERRERO · ACAPULCO — RECAPTURAN A UNO DE LOS FUGADOS DEL PENAL",
    "Acapulco · col. Ciudad Renacimiento", "jueves 24-DIC, por comunicado FGE Guerrero 7850, 25-DIC 11:39 (leído); Infobae 2026/12/25: «Recapturan en Nochebuena a uno de los hombres que se fugaron durante un motín»",
    ["seguimiento de ARG-179-REC-001"], "<b>1 detenido</b>", "<b>1 recapturado</b> del penal de Acapulco", ["fiscaliaguerrero.gob.mx, comunicado 7850, 25-dic 11:39 (leído)", "Infobae (2026/12/25)", "La Jornada (2026/12/26)"],
    dict(tipo="detencion", lug="Col. Ciudad Renacimiento, Acapulco (comunicado); fuga: ARG-179-REC-001", cuando="Jue 24-dic (comunicado), Nochebuena (titular)", agr="<b>1 recapturado</b>, fugado el 21-dic (comunicado)", modus="<b>Fuga durante un motín</b> (titular); fuera del corte", aut="FGE Guerrero · Ejército · Guardia Nacional · Policía Estatal (comunicado)", rsv="hora por resumen"),
    I=1, N=4, conf="★★★★☆", impacto="mediano", inst="FGE Guerrero (leído)", nac="Infobae · La Jornada", campo=HR.replace("ninguna fuente institucional", "día por comunicado"), desl="Seguimiento de ARG-179-REC-001; la fuga no se recuenta.")
add("culi", "verde", SIN, "Culiacán (El Dorado, Comanito y San Diego)", D25, "comunicado del viernes 25, 04:48; día de la acción no publicado", P25,
    "SINALOA · CULIACÁN — MARINA DETIENE A CUATRO PERSONAS CON DIEZ ARMAS Y UNA GRANADA",
    "Culiacán · El Dorado, Comanito y San Diego", "comunicado de Marina, 25-DIC 04:48 (leído)", [RETP], "<b>4 detenidos</b> · 10 armas · armamento en ARG-181-ARM-001", "<b>4 detenidos</b>, 10 armas y 1 granada", ["gob.mx/semar, 25-dic 04:48 (leído)"],
    dict(tipo="detencion", lug="Inmediaciones de El Dorado, Comanito y San Diego, Culiacán (comunicado)", cuando="Comunicado del vie 25-dic 04:48 · día no publicado", agr="<b>4 detenidos</b>, señalados como integrantes de Los Mayos (comunicado)", modus="<b>Acción de Marina y SSPC</b>, Operación Sable (comunicado)", armas="<b>7 largas, 3 cortas, 1 aditamento lanzagranadas, 1 granada, 116 cargadores y más de 2,100 cartuchos</b> (comunicado)", aut="Marina · SSPC (comunicado)", rsv="día de la acción no publicado"),
    I=1, N=2, R=1, conf="★★★★☆", impacto="grande", inst="Marina (leído)", nac="López-Dóriga · UnoTV (sin fecha en la ruta)", campo=NODIA, desl="Sin ficha previa.")
add("chia", "verde", CHP, "Mar, 340 mn al suroeste de Puerto Chiapas", D25, "comunicado del sábado 26, 04:46; en Navidad, por titulares", "VIE 25-DIC, POR TITULAR",
    "CHIAPAS · ALTAMAR — MARINA ASEGURA 1.2 TONELADAS DE PRESUNTA COCAÍNA",
    "340 millas náuticas al suroeste de Puerto Chiapas", "comunicado de Marina, 26-DIC 04:46 (leído); Heraldo de México 2026/12/26: «Marina asegura 1.2 toneladas de presunta cocaína frente a las costas de Chiapas en Navidad»",
    [RETP], "39 bultos · 1.2 t, peso preliminar · ningún detenido mencionado", "<b>1.2 t de presunta cocaína</b>, 39 bultos", ["gob.mx/semar, 26-dic 04:46 (leído)", "Heraldo de México (2026/12/26)"],
    dict(tipo="aseguramiento", lug="Unas 340 millas náuticas al suroeste de Puerto Chiapas (comunicado)", cuando="Vie 25-dic, Navidad (titulares) · día no publicado por Marina", modus="<b>39 bultos de presunta cocaína, 1.2 toneladas</b>, peso preliminar (comunicado)", aut="Marina, buque Chiapas (comunicado)", rsv="día solo por titulares"),
    I=2, N=1, R=2, conf="★★★★☆", impacto="grande", inst="Marina · SSPC (leídos)", nac="Heraldo de México", campo=NODIA + " por la autoridad", desl="Sin ficha previa. Los medios republican el comunicado: no son fuentes independientes.")
add("mezc", "verde", NAY, "Bahía de Banderas (Mezcalitos)", D24, "comunicado del jueves 24, 09:31; día de la acción no publicado", P24,
    "NAYARIT · BAHÍA DE BANDERAS — INHABILITAN DOS LABORATORIOS CON 1,800 KILOS DE METANFETAMINA",
    "Mezcalitos", "comunicado de la SSPC, 24-DIC 09:31, y de Marina, 10:12 (leídos)", [RETP], "2 laboratorios · 1,800 kg de metanfetamina · ningún detenido mencionado", "<b>2 laboratorios</b>; 1,800 kg de metanfetamina", ["gob.mx/sspc, 24-dic 09:31 (leído)", "gob.mx/semar, 24-dic 10:12 (leído)", "Tus Buenas Noticias (2026/12/24)"],
    dict(tipo="laboratorio", lug="Mezcalitos, Nayarit (comunicado); municipio Bahía de Banderas (titular)", cuando="Comunicado del jue 24-dic 09:31 · día no publicado", modus="<b>2 laboratorios: 1,800 kg de metanfetamina, 12,550 litros de acetona</b> (suma propia), 1,050 kg de cloruro de amonio, 575 kg de ácido tartárico y 2 reactores (comunicado)", aut="Marina · SSPC · FGR (comunicado)", rsv="día y municipio no oficiales"),
    I=2, R=4, impacto="grande", inst="SSPC · Marina (leídos)", campo=NODIA + "; municipio solo por medios", desl="Sin ficha previa. 12,550 litros: suma propia de 800 y 11,750.")
add("verd", "verde", VER, "Veracruz (puerto)", D25, "viernes 25, por ruta; ~06:32 (solo por resumen)", RUTA25,
    "VERACRUZ · PUERTO DE VERACRUZ — DETIENEN AL PRESUNTO RESPONSABLE DEL HOMICIDIO DE VEGA DE ALATORRE",
    "Veracruz", "viernes 25-DIC, por ruta (Golpe Político 2026/12/25; Imagen del Golfo 20261225-0041)",
    ["~06:32" + PR], "<b>1 detenido</b>, por medios; sin comunicado leído · delito en @vega@", "<b>1 detenido</b>, según medios", ["Golpe Político (2026/12/25)", "Imagen del Golfo (20261225)"],
    dict(tipo="detencion", lug="Puerto de Veracruz (medios)", cuando="Vie 25-dic (ruta) · ~06:32 (resumen)", agr="<b>1 detenido</b> (medios)", modus="<b>Homicidio de una mujer</b>, ficha @vega@", aut="Policía Ministerial (citada por medios); sin comunicado leído", rsv="sin comunicado"),
    R=3, campo=HR, desl="Delito y detención dentro de la ventana: dos fichas. Fuera del total de detenidos: ninguna autoridad leída.")
add("sanj", "verde", OA, "San Juan Colorado", D24, "boletín del jueves 24, 17:30; día de la detención no publicado", P24,
    "OAXACA · SAN JUAN COLORADO — APREHENDEN A UN HOMBRE POR HERIR A UNA MUJER CON ARMA BLANCA",
    "San Juan Colorado", "boletín FGEO sin número, 24-DIC 17:30 (leído)", [RETP], "<b>1 detenido</b> por orden de aprehensión", "<b>1 detenido</b> por lesiones a una mujer", ["portal.fgeo.gob.mx, 24-dic 17:30 (leído)"],
    dict(tipo="detencion", lug="San Juan Colorado, Oaxaca (boletín)", cuando="Boletín del jue 24-dic 17:30 · día no publicado", vic="1 mujer herida el 20-nov-2026 (boletín); fuera del corte", agr="<b>1 detenido</b> (boletín)", modus="<b>Lesiones calificadas con arma blanca</b> (boletín)", aut="FGEO (boletín)", rsv="día de detención no publicado"),
    I=1, inst="FGEO (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa.")
add("mixt", "verde", OA, "Mixteca (municipio no publicado)", D25, "boletín del viernes 25, 08:41; día de la detención no publicado", P25,
    "OAXACA · MIXTECA — APREHENDEN A UN HOMBRE POR UN HOMICIDIO DE 2022",
    "Mixteca oaxaqueña", "boletín FGEO 3,107, 25-DIC 08:41 (leído)", [RETP], "<b>1 detenido</b> · hecho del 22-sep-2022 en San Nicolás Hidalgo", "<b>1 detenido</b> por homicidio calificado", ["portal.fgeo.gob.mx, boletín 3,107, 25-dic 08:41 (leído)"],
    dict(tipo="detencion", lug="Región Mixteca, Oaxaca (boletín); municipio no publicado", cuando="Boletín del vie 25-dic 08:41 · día no publicado", vic="Homicidio del 22-sep-2022 en San Nicolás Hidalgo (boletín); fuera del corte", agr="<b>1 detenido</b> (boletín)", modus="<b>Homicidio calificado con ventaja</b> (boletín)", aut="FGEO (boletín)", rsv="día y lugar no publicados"),
    I=1, inst="FGEO (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa.")
add("zima", "verde", OA, "Zimatlán de Álvarez (Valdeflores)", D25, "boletín del viernes 25, 17:30; día de la detención no publicado", P25,
    "OAXACA · ZIMATLÁN DE ÁLVAREZ — APREHENDEN A UN HOMBRE POR VIOLACIÓN",
    "Zimatlán de Álvarez", "boletín FGEO 3,109, 25-DIC 17:30 (leído)", [RETP], "<b>1 detenido</b> por orden de aprehensión", "<b>1 detenido</b> por violación", ["portal.fgeo.gob.mx, boletín 3,109, 25-dic 17:30 (leído)"],
    dict(tipo="detencion", lug="Zimatlán de Álvarez, Oaxaca (boletín)", cuando="Boletín del vie 25-dic 17:30 · día no publicado", agr="<b>1 detenido</b> (boletín)", modus="<b>Violación</b>, hechos de marzo y mayo de 2026 (boletín); fuera del corte", aut="FGEO (boletín)", rsv="día de detención no publicado"),
    I=1, R=2, inst="FGEO (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa.")
add("pint", "verde", JAL, "Tlaquepaque (Las Pintas)", D26, "comunicado del sábado 26, 10:49; día de la detención no publicado", P26,
    "JALISCO · TLAQUEPAQUE — APREHENDEN A DOS HOMBRES POR UN HOMICIDIO DE OCTUBRE",
    "Tlaquepaque · col. Las Pintas", "comunicado Fiscalía de Jalisco 2379, 26-DIC 10:49 (leído)", [RETP], "<b>2 detenidos</b> · hecho del 20-oct en la col. Las Juntas", "<b>2 detenidos</b> por homicidio calificado", ["fiscalia.jalisco.gob.mx, comunicado 2379, 26-dic 10:49 (leído)"],
    dict(tipo="detencion", lug="Col. Las Pintas, Tlaquepaque (comunicado)", cuando="Comunicado del sáb 26-dic 10:49 · día no publicado", vic="Homicidio del 20-oct-2026, col. Las Juntas (comunicado); fuera del corte", agr="<b>2 detenidos</b> (comunicado)", modus="<b>Homicidio calificado</b> (comunicado)", aut="Fiscalía de Jalisco (comunicado)", rsv="día de detención no publicado"),
    I=1, inst="Fiscalía de Jalisco (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa. Ciclista muerto en Las Juntas (N+, sin fecha): otro hecho, en vistos.")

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
 sj(1, "2373, 24-dic 10:36", "Guadalajara", "Robo calificado a vivienda (22-jun-2025)", "6 años 9 meses 18 días", "2,715 pesos", "<b>1,770,000 pesos</b>", AB),
 sj(2, "2374, 24-dic 11:23", "Tonalá", "Abuso sexual infantil agravado (25-oct-2025)", "4 años", "no publicada", "20,000 pesos", AB),
 sj(3, "2376, 25-dic 08:56", "Guadalajara", "Robo calificado (15-nov-2021)", "5 años", "1,434 pesos", "4,798 pesos", AB),
 sj(4, "2378, 26-dic 08:50", "Tonalá", "Robo y lesiones calificadas; tres heridos de bala (30-sep-2021)", "5 años 6 meses 11 días", "1,613 pesos", "55,700 pesos", AB),
 sj(5, "del 24-dic, sin hora", "Akil", "Narcomenudeo (causa 40/2024)", "2 años 6 meses", "67 días multa", "no publicada", AB + "; <code>FRONTERA DE VENTANA — HORA NO FIJADA</code>", fis="Fiscalía de Yucatán", ent="Yucatán"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (5, 5)
_a, _m, _d = 6 + 4 + 5 + 5 + 2, 9 + 6 + 6, 18 + 11
PENA = f"{_a + _m // 12} años, {_m % 12} meses y {_d} días"
assert PENA == "23 años, 9 meses y 29 días", PENA
MULTA, REPAR = 2715 + 1434 + 1613, 1770000 + 20000 + 4798 + 55700
assert (MULTA, REPAR) == (5762, 1850498)
PEND = ": <code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code>"
SENMED = [("Quintana Roo · FGE (titular)", "Homicidio calificado en tentativa", "5 (titular)", "16 y 12 años (titular)", "Canal 13 México, sin fecha en la ruta" + PEND),
          ("Sinaloa · autoridad no vista en titular", "Secuestro, Ahome", "5 (titular)", "270 años en conjunto (titular)", "Los Noticieristas (2026/12/21) y Línea Directa (2026-12-21); anterior a la ventana" + PEND)]

R = [
 dict(id="ARG-181-REC-001", estado="MX-SON", region="Noroeste", fecha="2026-12-13", hora="no publicada", orig="ARGOS 172", mu=0, he=0, cu=5,
  ent="Sonora", mun="Suaqui Grande", dia="DOM 13-DIC, POR RUTA", fecha_txt="domingo 13 sin hora: ventana de ARGOS 172 (o 171)",
  title="SONORA · SUAQUI GRANDE — LOCALIZAN DOS FOSAS CLANDESTINAS CON CINCO OSAMENTAS",
  hecho="<code>VENTANA DE ORIGEN: ARGOS 172</code> · <code>FRONTERA DE VENTANA — HORA NO FIJADA</code> · Suaqui Grande · El Imparcial 2026/12/13: «Localizan dos fosas clandestinas con cinco osamentas y restos óseos en Suaqui Grande, Sonora; durante diciembre suman 15 hallazgos en la zona» · <b>5 osamentas</b>, por titular · no entra en los totales de este corte",
  panel="<b>2 fosas, 5 osamentas</b>", inst=SB, nac="—",
  conf="★★★☆☆", campo="hora no publicada; ningún comunicado leído", I=0, N=0, R=2, A=0,
  fechadas=["El Imparcial (2026/12/13)", "Tribuna (2026/12/15)"], estatus="Parcialmente corroborado",
  desl="ARG-146-010 (3-nov, mismo municipio, restos de al menos 4): otro hallazgo, por fecha y número. Visto en los informes de 172; no se publicó.",
  F=dict(tipo="hallazgo", lug="Suaqui Grande, Sonora (titulares)", cuando="Publicado el dom 13-dic (ruta) · hora no publicada", vic="<b>5 osamentas</b> y otros restos óseos (titular)", agr=NI, modus="<b>Inhumación clandestina en dos fosas</b>; 15 hallazgos en la zona en diciembre (titular)", aut="FGJE Sonora (citada por medios); sin comunicado leído", rsv="hora no publicada")),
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
ARM = [A(1, *SIN, "Culiacán (El Dorado, Comanito y San Diego)", [3, 7, 0, 1, 2100, 116, 1, 0, 0, 4], "Marina · SSPC", "cartuchos: «más de 2,100», se cuenta el mínimo; especial: 1 aditamento lanzagranadas; además 14 chalecos, 8 cascos, 10 placas y 2 camionetas con reporte de robo", D25, "publicado vie 25-dic 04:48; día no publicado. <code>SI ES ANTERIOR A LAS 09:16 DEL 24, ES DE ARGOS 180</code>", ficha="@culi@", fuentes=["gob.mx/semar, 25-dic 04:48 (leído)"], conf="Alto")]
for a in ARM: a["ficha"] = ref(a["ficha"])
MED = [("—", "Sinaloa", "Concordia (La Pastoría)", "<b>6 armas largas</b>; cargadores y cartuchos sin cifra; 3 vehículos (titular y resumen)", "Canal 44 (titular), La Jornada (2026/12/24) e Infobae (2026/12/25), que citan a Defensa; acción del 23-dic, por resumen: ventana de ARGOS 180; ningún comunicado leído")]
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
HORAS = 49 + 50 / 60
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
assert TOTV == [3, 7, 0, 1, 2100, 116, 1, 0, 0, 4] and TOTP == [0] * 10, (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if aparte(a) else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert ARMAS == 10, (TOT, ARMAS)
assert cnt == {"rojo": 11, "amarillo": 14, "verde": 9}, cnt
assert (MU, HE, CU) == (16, 24, 5), (MU, HE, CU)
assert len(ENT) == 15 and len(ENT_ROJO) == 6, (ENT, ENT_ROJO)
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-24" <= x["fecha"] <= "2026-12-26", x["id"]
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 09:16 del 24; si se confirma, pasa a ARGOS 180")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 09:16 del 24, pasa a ARGOS 180")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 09:16 del 24, pasa a ARGOS 180")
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
head = head.replace("<title>ARGOS 180 — Reporte Nacional de Seguridad — 2026-12-24</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE SINALOA EL COTEJO BALÍSTICO DE LOS ATAQUES A POLICÍAS Y REFUERCE SU PROTECCIÓN FUERA DE SERVICIO</b> (@conc@, @mazp@).
      <br><b>2. SOLICITE A LA FISCALÍA DE SAN LUIS POTOSÍ EL ESTADO DE LAS DENUNCIAS PREVIAS DE AMENAZA Y EVALÚE PROTECCIÓN PARA EL ALCALDE</b> (@slpo@).
      <br><b>3. SOLICITE A LA SSC DE LA CIUDAD DE MÉXICO EL PLAN DE CONTENCIÓN DE REPRESALIAS</b> (@barb@).
      <br><b>4. SOLICITE A LAS FISCALÍAS DE TAMAULIPAS Y SINALOA EL CALENDARIO DE IDENTIFICACIÓN GENÉTICA DE LOS RESTOS</b> (@reyn@, @mata@, @mazr@).
      <br><b>5. SOLICITE A MARINA EL DÍA DE LA ACCIÓN Y LOS NÚMEROS DE SERIE DE LAS ARMAS DE CULIACÁN</b> (ARG-181-ARM-001).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], x["id"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in (D24, D25, D26)}
DETF = {"reca": 1, "sanj": 1, "mixt": 1, "zima": 1, "pint": 2}  # detenidos con comunicado o boletín leído en fichas sin renglón de armamento
NDETF = sum(DETF.values())
DETVENT = TOTV[9] + NDETF
assert DETVENT == 10, DETVENT
byid0 = {e["id"]: e for e in E}
KK = {v: k for k, v in K.items()}
# sensibilidad: hechos con cláusula de retiro (cálculo propio)
PREVK = ("ecat", "barb", "mata", "tula")  # hora o día por resumen anterior a la apertura
SR_PREV = [byid0[K[k]] for k in PREVK]
assert [e for e in E if "anterior a la apertura" in e["hecho"]] == SR_PREV
SR_24 = [byid0[K[k]] for k in ("slpo", "mesi", "mazr", "reyn", "mazp", "ecat", "barb", "mata", "muje", "auto", "expo", "chal", "tula")]  # todos los que llevan cláusula de retiro, salvo acciones
assert SR_24 == [e for e in E if (RET in e["hecho"] or RETD in e["hecho"])]
SR_P = [e for e in E if RETP in e["hecho"]]
def sm(L, k): return sum(e[k] for e in L)
def nc(L, c): return sum(1 for e in L if e["color"] == c)
def nent(L): return len(set(e["estado"] for e in E if e not in L))
def ids(L): return ", ".join([L[0]["id"]] + ["-" + e["id"][-3:] for e in L[1:]])
assert (len(SR_PREV), len(SR_24), len(SR_P)) == (4, 13, 7), (len(SR_PREV), len(SR_24), len(SR_P))
DETP = TOTV[9] + sum(v for k, v in DETF.items() if k != "reca")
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
 ptile("muertos", "Muertos por agresión", MU, "Ecatepec 2 · otros 14 hechos con 1 cada uno; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Xalapa 6 · Culiacán 4 · Irapuato 4 · León 3 · Mazatlán 3 · Ciudad de México 2 · San Luis Potosí y Gómez Palacio, 1 cada uno; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Mesillas 2 (asesinados, según titular; contados aquí, no en muertos) · Mazatlán, restos de 2 · Reynosa, restos de 1; Matamoros, sin cifra"),
 ptile("armas", "Armas aseguradas", ARMASV, "Culiacán: 7 largas y 3 cortas, con comunicado de Marina"),
 ptile("detenidos", "Detenidos", DETVENT, "con comunicado leído: Culiacán 4 · Oaxaca 3 · Tlaquepaque 2 · Acapulco 1; aparte, sin sumar: Veracruz 1 (medios) y Ciudad de México 2 (resumen); cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, f"Jalisco 4 · Yucatán 1, con comunicado leído · {NPERS} personas"),
 ptile("recup", "Recuperaciones", len(R), "Sonora; ventana de 172; fuera de totales"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>24-dic 09:16 → 26-dic 11:06 CDMX</b> (<b>{DUR}</b>) · jue 24 (desde 09:16; 14 h 44) · vie 25 (24 h) · sáb 26 (hasta 11:06; 11 h 06) · por fecha asignada (del hecho o de la publicación): jue 24 <b>{DIA[D24]}</b> · vie 25 <b>{DIA[D25]}</b> · sáb 26 <b>{DIA[D26]}</b>; reparto, <b>cálculo propio</b> · ningún hecho violento del sábado 26 con fecha en ruta o titular: <code>SIN RESULTADO INDEXADO EN VENTANA</code>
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
    <b>Sensibilidad de los totales</b> (cálculo propio): <b>Ecatepec, Ciudad de México, Matamoros y Tula</b> ({ids(SR_PREV)}) son, por resumen, anteriores a la apertura; si se confirma, pasan a 180: hechos {len(E)} → {len(E) - len(SR_PREV)}, rojos {cnt["rojo"]} → {cnt["rojo"] - nc(SR_PREV, "rojo")}, amarillos {cnt["amarillo"]} → {cnt["amarillo"] - nc(SR_PREV, "amarillo")}, muertos {MU} → {MU - sm(SR_PREV, "mu")}, heridos {HE} → {HE - sm(SR_PREV, "he")}, entidades {len(ENT)} → {nent(SR_PREV)} · si además resultan anteriores los otros {len(SR_24) - len(SR_PREV)} con cláusula ({ids([e for e in SR_24 if e not in SR_PREV])}): hechos → {len(E) - len(SR_24)}, rojos → {cnt["rojo"] - nc(SR_24, "rojo")}, amarillos → {cnt["amarillo"] - nc(SR_24, "amarillo")}, muertos → {MU - sm(SR_24, "mu")}, heridos → {HE - sm(SR_24, "he")}, cuerpos {CU} → {CU - sm(SR_24, "cu")} · si las acciones con día no publicado ({ids(SR_P)}) son anteriores: hechos {len(E)} → {len(E) - len(SR_P)}, verdes {cnt["verde"]} → {cnt["verde"] - len(SR_P)}, detenidos {DETVENT} → {DETVENT - DETP}, armas {ARMASV} → 0 · si los heridos de Xalapa son 2: heridos {HE} → {HE - 4} · si el herido de @mazp@ es expolicía: rojos {cnt["rojo"]} → {cnt["rojo"] - 1}, amarillos {cnt["amarillo"]} → {cnt["amarillo"] + 1}; si es el mismo de @expo@: rojos {cnt["rojo"]} → {cnt["rojo"] - 1}, hechos {len(E)} → {len(E) - 1} y heridos {HE} → {HE - 1}.
    <br><b>Vistos, fuera de totales</b>: <b>Ometepec, Gro.</b>: un hombre muerto y otro herido en Navidad (titulares de Azteca Guerrero y Quadratín); sin fecha en la ruta; sería 🔴 · <b>Zihuatanejo</b>, Joyas del Mar: hombre muerto; jueves o viernes, contradicho; sin fecha en la ruta · <b>Chilpancingo</b>, col. Juquila, y <b>Coyuca</b>, carretera a Zihuatanejo: un hombre muerto en cada uno; 24-dic antes de la apertura, por resumen; sin fecha en la ruta · <b>Acámbaro</b>, canal: cadáver sin causa confirmada (AM 2026/12/24) · <b>Cuernavaca</b>, Estrada Cajigal: hombre muerto; día sin acreditar · <b>Tlaquepaque</b>, Las Juntas: ciclista muerto (N+, sin fecha) · <b>Coquimatlán</b>: lunes 21, por resumen; sigue sin ruta fechada; sería 🔴 · <b>Benito Juárez, Gro.</b>: tres muertos; sábado 19, por resumen; sería 🔴 · <b>Fresnillo</b>: 23-dic, por resumen · <b>Guadalupe, NL</b>, Villa Olímpica: MVS 2026/12/22; anterior · <b>San Martín Texmelucan</b>: 5 detenidos y 2 armas (N+, sin fecha) · <b>Acapulco</b>, Las Playas: conductor de transporte público muerto (N+; sábado 26, solo por resumen); sería 🟡 · <b>Veracruz</b>, fraccionamiento: hombre muerto (XEU; viernes 25, solo por resumen); sería 🟡.
    <br><b>Seguimientos</b>: <b>Celaya</b> (ARG-179-018): primer ataque, lunes 21 ~17:50, por resumen; si se confirma, pasa a 178 · <b>Cuautitlán Izcalli</b> (ARG-180-001): por la tarde, por resumen; se analizaría un vínculo con un triple homicidio de dos días antes, por resumen · <b>penal de Acapulco</b> (ARG-179-REC-001): 18 internos trasladados y 4 servidores públicos a disposición, por resumen · <b>Ahuehuetitla</b> (ARG-180-REC-003): seis originarios de Tlapa (La Razón 2026/12/22) o dos (Quadratín Puebla), contradicho · <b>Tepetongo</b> (ARG-179-001): corporación del muerto, sin arbitrar · <b>La Salada</b>, <b>fosas de Mazatlán</b>, <b>Cuautlancingo</b>, <b>Juxtlahuaca</b>, <b>Coyuca</b>, <b>Teapa</b>, <b>Nanchital</b> y <b>Ciudad del Carmen</b>: sin novedad.
    <br><code>FE DE ERRATAS — ARGOS 180</code> (cálculo propio): detenciones del 23-dic por comunicado de la Fiscalía de Jalisco, leído, sin hora: <b>Lagos de Moreno</b>, 2 en un cateo (2375, 24-dic) · <b>Tlajomulco</b>, 1 por homicidio (2377, 25-dic); se integran con <code>FRONTERA DE VENTANA — HORA NO FIJADA</code> (si son anteriores a las 07:49, son de 179): detenidos 3 → 6 (6 → 3 si las de día no publicado son anteriores).
    <br><code>FE DE ERRATAS — ARGOS 179</code> (cálculo propio): <b>Tlajomulco</b>, Lomas del Sur, 1 detenido el 22-dic (Fiscalía de Jalisco 2372, 24-dic, leído; hora no publicada, <code>FRONTERA DE VENTANA — HORA NO FIJADA</code>): detenidos 15 → 16, sobre la cifra ya corregida en 180 (16 → 13 si las de día no publicado son anteriores).
    <br><code>FE DE ERRATAS — ARGOS 172</code> (cálculo propio), con Suaqui Grande (ARG-181-REC-001), sobre los totales ya corregidos en 173: hechos 20 → 21, rojos 8 → 9, cuerpos 1 → 6, entidades 10 → 11, con alto impacto 5 → 6; las 5 osamentas se cuentan como cuerpos; puede ser de 171.
  </p>
'''

byid = {e["id"]: e for e in E}
_r, _a2, _v = ([KK[e["id"]] for e in E if e["color"] == c] for c in ("rojo", "amarillo", "verde"))
GK = [_r[:6], _r[6:], _a2[:7], _a2[7:], _v]
COS = ["\n".join(ficha(byid[K[k]]) for k in g) for g in GK]
COS[1] += "\n" + "\n".join(ficha(r, True) for r in R)
assert sorted(re.findall(r'id="(ARG-181-0\d\d)"', "".join(COS))) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'

tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), "Culiacán"),
 tile(1, "Armas largas", tvp(1), "Culiacán"),
 tile(2, "Sin categoría", tvp(2), "ninguna"),
 tile(3, "Cartuchos", fmt(TOTV[4]), "mínimo: «más de 2,100»"),
 tile(4, "Cargadores", tvp(5), "Culiacán"),
 tile(5, "Granadas", tvp(6), "Culiacán; tipo no publicado"),
 tile(6, "AEI", tvp(7), "ninguno"),
 tile(7, "Explosivos", tvp(8), "ninguno"),
 tile(8, "Armamento especial", tvp(3), "1 aditamento lanzagranadas"),
 tile(9, "Detenidos", tvp(9), "en evento con aseguramiento"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · estados con aseguramientos: 1 · eventos contabilizados: 1, con día no publicado por Marina · cualitativos sin cantidad: 0 · drones armados: 0.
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
FED17 = os.environ.get("ARGOS_FED17") or "los del 23, 24 y 25-dic no estaban publicados en el listado de la SSPC (leído): <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>; el último es el del 22-dic, ya incorporado en ARGOS 180"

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
    <b>Lectura regional</b> (cálculo propio): {regtxt(AREGV)} · demás regiones: ninguna cifra de autoridad leída.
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
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · 5 en procedimiento abreviado · en juicio oral: 0 · absolutorias: 0 · firmes: ninguna informada · <b>pena acumulada</b>: {PENA}, cinco personas distintas · <b>multas</b>: {fmt(MULTA)} pesos y 67 días multa; no se suman · <b>reparación con monto</b>: {fmt(REPAR)} pesos en cuatro casos; <b>cálculo propio</b> los tres acumulados.</p>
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
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>20 de 32</b>: <b>5 por lectura directa</b> del portal (Oaxaca, Guerrero, Yucatán, Coahuila, Jalisco) y <b>15 por buscador</b> (BC, BCS, NL, Tamps, Dgo, Mich, Nay, Edomex, Pue, Hgo, Qro, Ver, Tab, QRoo, Chis)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>2</b>: Jalisco y Yucatán</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>3</b>: Oaxaca · Guerrero · Coahuila (su última entrada es del 31-ago)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>15</b>, las revisadas por buscador</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>12</b>: Son, Chih, Sin, SLP, Zac, Gto, Ags, Col, CDMX, Mor, Tlax, Camp</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — lectura directa</td><td>Morelos, Colima, Tamaulipas, Aguascalientes, CDMX, Chiapas, <code>gabinetedeseguridad.gob.mx</code>, <code>ssp.guerrero.gob.mx</code>, <code>seguridad.durango.gob.mx</code>, <code>sspbcs.gob.mx</code>, <code>sseguridad.edomex.gob.mx</code>, <code>fgeqroo.gob.mx</code> y <code>fiscaliatabasco.gob.mx</code> (403 del proxy); Nuevo León, API de SSP Michoacán y <code>fgenay.gob.mx</code> (403 del sitio); Chihuahua, <code>fgr.org.mx</code> y <code>fiscalia.durango.gob.mx</code> (sin respuesta) · 17 heredados de ARGOS 180, no reintentados</td></tr>
      <tr><td><b>Páginas no disponibles</b></td><td><b>19</b> (las de la fila anterior)</td></tr>
      <tr><td><b>Portales leídos</b></td><td><code>gob.mx</code> (SSPC, Defensa, Semar, Guardia Nacional), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code> y <code>fiscalia.jalisco.gob.mx</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: solo con consulta compartida en Coah, Zac, Tlax, Hgo, Qro, Camp y Yuc · <b>armamento</b>: <b>6 de 32</b>, por lectura directa (Oax, Gro, Yuc, Coah y Jal, fiscalía; Zac, SSP); Oaxaca, también por buscador · <code>NO REVISADA</code>: las otras <b>26</b></td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en {sum(1 for e in E if e["I"])} fichas ({len(E)} en total) y en {NSEN} sentencias</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel alto</b>: lo fijan los ataques a policías, los homicidios con más de una víctima y los hallazgos de cuerpos y restos.
      <br><b>2.</b> <b>Territorio</b>: el alto impacto se concentra en el Pacífico norte y alcanza el noreste, Veracruz y el valle de México.
      <br><b>3.</b> <b>Capacidad de respuesta</b>: en los hechos violentos del corte, la captura consta por titular en un caso y por resumen en otro; ninguna con comunicado leído.
      <br><b>4.</b> <b>Sostén</b>: ningún hecho violento tiene comunicado de autoridad leído; las horas constan casi siempre solo por resumen.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES CON 180: VENTANA DEL DOBLE DE HORAS. COMPARE POR HORA, CON RESERVA: 180 CERRÓ SIN HECHOS DEL 24 INDEXADOS.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. SUR DE SINALOA: LA POLICÍA MUNICIPAL ES BLANCO EN DOS MUNICIPIOS (CARGO DEL HERIDO EN MAZATLÁN, CONTRADICHO); COORDINACIÓN, HIPÓTESIS</b> (@conc@, @mazp@). Línea: <b>cotejar casquillos de ambos ataques y revisar amenazas a agentes</b>.
      <br><b>2. SAN LUIS POTOSÍ: EL ENTORNO FAMILIAR DE UN ALCALDE CON AMENAZAS REFERIDAS, ALCANZADO; MÓVIL NO PUBLICADO</b> (@slpo@). Línea: <b>revisar amenazas a ediles de la zona metropolitana</b>.
      <br><b>3. CIUDAD DE MÉXICO: RIESGO DE REPRESALIA: EL PADRE DE LA VÍCTIMA ADVIERTE VENGANZA (TITULARES)</b> (@barb@). Línea: <b>vigilar comercios y domicilios vinculados en Cuauhtémoc y Venustiano Carranza</b>.
      <br><b>4. PACÍFICO: PRODUCCIÓN A ESCALA EN TIERRA Y CARGA DE COCAÍNA EN ALTAMAR</b> (@mezc@, @chia@). Línea: <b>rastrear la compra de acetona y ácido tartárico, y los apoyos en costa</b>; vínculo entre ambos, no acreditado.
      <br><b>5. TAMAULIPAS: RESTOS EXPUESTOS AL FUEGO EN DOS MUNICIPIOS (EN MATAMOROS, POR RESUMEN), COMPATIBLES CON DESTRUCCIÓN DE EVIDENCIA (HIPÓTESIS)</b> (@reyn@, @mata@). Línea: <b>cotejar ADN con reportes de desaparición y buscar otros puntos de quema</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>Homicidio doloso, 24-dic</b>: 39 víctimas en el país; Estado de México 7 y Guerrero 5, por resumen (reporte diario preliminar del Gabinete de Seguridad, citado por La Razón 2026/12/26 y Milenio; <b>no leído en su portal</b>, <code>PORTAL NO DISPONIBLE</code>).
    <br><b>SESNSP, FGR e INEGI</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code> en lo leído.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO", COS[0])
 + page("CRIMEN ORGANIZADO (II) — ALTO IMPACTO · RECUPERACIÓN DE LA VENTANA DE 172", COS[1])
 + page("CRIMEN ORGANIZADO (III) — VIOLENCIA OPERATIVA", COS[2])
 + page("CRIMEN ORGANIZADO (IV) — VIOLENCIA OPERATIVA", COS[3])
 + page("CRIMEN ORGANIZADO (V) — ACCIONES INSTITUCIONALES", COS[4])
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
# la ventana de 181 toca tres fechas de calendario (24, 25 y 26-dic); la plantilla de 180 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1
script = script.replace("WINDOW_DAYS = 2;", "WINDOW_DAYS = 3;")
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)

# Volcado opcional de las fichas para componer el archivo de fuentes.
if os.environ.get("ARGOS_VOLCADO"):
    json.dump([{k: e[k] for k in ("id", "fecha", "title", "color", "conf", "I", "N", "R", "nac", "desl", "campo")} | {"fu": e.get("fech") or e.get("fechadas")} for e in E], open(os.environ["ARGOS_VOLCADO"], "w", encoding="utf-8"), ensure_ascii=False)
