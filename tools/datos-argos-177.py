# -*- coding: utf-8 -*-
# Generador de datos de ARGOS 177.
# Uso: python3 tools/datos-argos-177.py reports/argos-2026-12-20.html reports/argos-2026-12-21.html
# Ventana: dom 20-dic 10:37 → lun 21-dic 13:38 CDMX (27 h 01 min; dom 20 · lun 21). Archivo: argos-2026-12-21.html.
# La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM).
# Las fichas se citan por clave (@clave@): el ARG-ID lo da el orden del arreglo.
import sys, re, json, os, html as H

NUM, FECHA, HORA = "177", "2026-12-21", "13:38"
CONSULTA = "2026-12-21, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "27 h 01 min"
ESTR = {"★★★☆☆": "🟡 Medio", "★★☆☆☆": "🟠 Bajo", "★★★★☆": "🟢 Alto"}
FLAG = {"rojo": ("alto", "ROJO"), "amarillo": ("medio", "AMARILLO"), "verde": ("bajo", "VERDE"), "rec": ("sindato", "RECUPERACIÓN")}
SEM = {"rojo": "🔴 Rojo", "amarillo": "🟡 Amarillo", "verde": "🟢 Verde"}
FR = "<code>FRONTERA DE VENTANA — HORA NO FIJADA</code>"
AP = "<code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code>"
SB = "<span class=\"muted-note\">SIN BOLETÍN</span>"
PR = " <span class=\"muted-note\">(solo por resumen)</span>"
RET = "<code>SI RESULTA ANTERIOR A LAS 10:37 DEL 20, ES DE LA VENTANA DE ARGOS 176 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 10:37 DEL 20, ARGOS 176, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 10:37 DEL 20, SE RETIRA DE ESTE TOTAL</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
DNP = "<code>DÍA NO PUBLICADO EN EL AGREGADO DEL 18, 19 Y 20-DIC: APARTE, SIN SUMAR</code>"
GSA = "gob.mx/sspc, «El Gabinete de Seguridad… informa acciones relevantes del 18, 19 y 20 de diciembre de 2026», 21-dic 08:47 (leído)"
DEFM = "gob.mx/defensa, comunicado de Mazatlán, 20-dic 20:59 (leído)"
FJ = "fiscalia.jalisco.gob.mx"
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

D20, D21 = "2026-12-20", "2026-12-21"
RUTA20, RES20, P21 = "DOM 20-DIC, POR RUTA", "DOM 20-DIC, POR RESUMEN", "PUBL. LUN 21-DIC"
OAX = "Oaxaca"
AF = "Arma de fuego; calibre no publicado"
NI = "No identificados · sin detenidos publicados"
E, F, K = [], {}, {}
# clave, color, (estado, región, entidad), municipio, fecha, hora, día, título, lugar, publicación, marcas, saldo, panel, fechadas, campos F, …
def add(k, color, geo, mun, fecha, hora, dia, title, lugar, pub, marcas, saldo, panel, fech, f, **kw):
    i = len(E) + 1
    hecho = " · ".join([lugar, pub] + marcas + [saldo] + ([] if color == "verde" or "detenid" in saldo else [NOD]))
    e = ev(i, color, *geo, mun, fecha, hora, dia, hora, title, hecho, panel, fech, hk=100 - i, **kw)
    e["F"] = f; E.append(e); K[k] = e["id"]; F[f"{i:03d}"] = f

JAL, MIC, GUA = ("MX-JAL", "Occidente", "Jalisco"), ("MX-MIC", "Occidente", "Michoacán"), ("MX-GUA", "Occidente", "Guanajuato")
NLE, VER, OA = ("MX-NLE", "Noreste", "Nuevo León"), ("MX-VER", "Golfo", "Veracruz"), ("MX-OAX", "Sureste", "Oaxaca")
PUE, MEX, SIN = ("MX-PUE", "Centro", "Puebla"), ("MX-MEX", "Centro", "Estado de México"), ("MX-SIN", "Noroeste", "Sinaloa")
CHH, GRO, ZAC, CMX = ("MX-CHH", "Noroeste", "Chihuahua"), ("MX-GRO", "Sureste", "Guerrero"), ("MX-ZAC", "Noreste", "Zacatecas"), ("MX-CMX", "Centro", "Ciudad de México")

# ======================= ROJOS
add("tlaq", "rojo", JAL, "San Pedro Tlaquepaque (col. Los Amiales)", D20, "domingo 20, por ruta; tarde (solo por resumen)", RUTA20,
    "JALISCO · TLAQUEPAQUE — ASESINAN A UN MANDO DE LA POLICÍA MUNICIPAL EN SU DÍA DE DESCANSO; SU HIJO, HERIDO",
    "Tlaquepaque · <code>COL. LOS AMIALES</code>, por titular; Extramuros y Prosperidad " + PR,
    "domingo 20-DIC, por ruta (Informador 20261220: «Asesinan a Policía de Tlaquepaque en su día de descanso»; Debate 20261221: «Asesinan a comandante de policía de Tlaquepaque tras posada navideña en la ZMG»); N+, sin fecha en la ruta: «Policía Muere en Tlaquepaque, su Hijo Herido en Ataque»",
    ["tarde " + PR, AP, RET], "<b>1 mando policial muerto y 1 herido</b>, su hijo, por titulares",
    "<b>1 mando de la policía municipal muerto</b> fuera de servicio y <b>1 herido</b>", ["Informador (20261220)", "Debate (20261221)"],
    dict(tipo="autoridad", lug="Col. Los Amiales, Tlaquepaque (titular); Extramuros y Prosperidad (resumen); San Martín de las Flores en otros medios", cuando="Dom 20-dic (ruta) · tarde (resumen)",
         vic="<b>1 mando de la policía municipal muerto</b>, en su día de descanso (titulares) · <b>1 herido</b>: su hijo (titular de N+); edad contradicha, estable (resumen)",
         agr="No identificados; huida en un vehículo amarillo (resumen) · sin detenidos publicados", modus="<b>Ataque a balazos fuera de servicio</b>, tras una posada (titular de Debate)", armas="Arma de fuego; cinco indicios balísticos (resumen); calibre no publicado", aut="Fiscalía de Jalisco investiga (resumen); sin boletín en su portal", rsv="hora por resumen"),
    N=2, R=5, mu=1, he=1, impacto="grande", nac="N+ · Milenio", campo="hora solo por resumen; ningún boletín de la Fiscalía de Jalisco en su portal (leído)",
    desl="Sin ficha previa. ARG-146-018 y ARG-158-004 (Tlaquepaque): otros hechos.")
add("indap", "rojo", MIC, "Indaparapeo (camino a Pueblo Nuevo, por resumen)", D20, "domingo 20, por ruta; noche del sábado, madrugada o mañana del domingo (solo por resumen; anterior a la apertura)", RUTA20,
    "MICHOACÁN · INDAPARAPEO — EMBOSCAN A MILITARES: UNO MUERTO Y OTRO HERIDO",
    "Indaparapeo · camino a Pueblo Nuevo, cerca de la cascada El Salto " + PR,
    "domingo 20-DIC, por ruta (Radio Fórmula 20261220: «Emboscada contra militares deja un muerto en Michoacán; Fiscalía investiga el caso»; La Razón 2026/12/20: «Reportan emboscada contra militares en Indaparapeo, Michoacán, que dejó un muerto»); Quadratín, sin fecha en la ruta: «Muere militar y otro resulta herido en emboscada en Indaparapeo»",
    ["hora con tres versiones, todas anteriores a la apertura " + PR + ": anterior a la apertura", AP, RET], "<b>1 militar muerto y 1 herido</b>, por titulares",
    "Emboscada: <b>1 militar muerto y 1 herido</b>", ["Radio Fórmula (20261220)", "La Razón (2026/12/20)"],
    dict(tipo="autoridad", lug="Camino rural a Pueblo Nuevo, cerca de la cascada El Salto, Indaparapeo (resumen)", cuando="Dom 20-dic (ruta) · noche del sábado, madrugada o mañana del domingo, según el medio (resumen)",
         vic="<b>1 militar muerto y 1 militar herido</b> (titulares); el herido, grave (titular de Videa)", agr="Grupo armado; huyó (resumen) · sin detenidos publicados", modus="<b>Emboscada a militares</b> (titulares); patrulla en reconocimiento (resumen)", armas=AF, aut="Ejército y Guardia Nacional en el operativo de búsqueda (resumen); sin comunicado", rsv="hora por resumen, versiones divergentes"),
    N=2, R=4, mu=1, he=1, impacto="grande", nac="Radio Fórmula · La Razón", campo="hora solo por resumen y divergente; sin comunicado de Defensa (listado leído)",
    desl="Sin ficha previa. ARG-140-016, ARG-144-002 y ARG-147-004 (Indaparapeo): otros hechos. Distinto de Charo: otro municipio y otro saldo.")
# ======================= AMARILLOS
add("charo", "amarillo", MIC, "Charo (San Felipe, por resumen)", D20, "domingo 20, por ruta; hora no publicada", RUTA20,
    "MICHOACÁN · CHARO — TRES PRESUNTOS SECUESTRADORES ABATIDOS EN UN ENFRENTAMIENTO CON FUERZAS DE SEGURIDAD",
    "Charo · localidad de San Felipe " + PR, "domingo 20-DIC, por ruta (Media News 2026/12/20: «Mueren tres presuntos secuestradores tras enfrentamiento con fuerzas de seguridad en Charo»); Quadratín, sin fecha en la ruta: «Repele GC agresión en Charo; mueren 3 presuntos implicados en secuestro»",
    [AP, RET, QNI], "<b>3 presuntos agresores abatidos</b>, por titulares, fuera de muertos · «armas largas, un explosivo y una camioneta», por titular de UnoTV, sin sumar",
    "<b>3 presuntos secuestradores abatidos</b>; ningún agente herido (resumen)", ["Media News (2026/12/20)"],
    dict(tipo="agresion", lug="San Felipe, municipio de Charo (resumen)", cuando="Dom 20-dic (ruta) · hora no publicada", vic="Ningún agente herido (resumen)", agr="<b>3 presuntos secuestradores abatidos</b> (titulares); ligados al secuestro de dos hombres en Morelia, ya rescatados (resumen) · sin detenidos publicados", modus="<b>Enfrentamiento</b>; la Guardia Civil repele una agresión (titular de Quadratín); operativo o patrullaje, sin determinar", armas="Armas largas y un explosivo (titular de UnoTV); tres largas (resumen)", aut="Guardia Civil · Ejército (titular de A Tiempo)", rsv="hora no publicada; inicio sin determinar"),
    N=3, R=5, nac="Milenio · UnoTV · SinEmbargo", impacto="mediano", campo="hora no publicada; quién inició y si fue operativo o patrullaje, sin determinar",
    desl="Sin ficha previa. Relación con las 7 armas de Indaparapeo y Charo del agregado federal: no acreditada.")
add("vall", "amarillo", NLE, "Vallecillo (col. El Álamo, por resumen)", D20, "domingo 20 (solo por resumen); publicado el lunes 21, por ruta", RES20,
    "NUEVO LEÓN · VALLECILLO — UN CIVIL ARMADO ABATIDO EN UN ENFRENTAMIENTO CON FUERZA CIVIL",
    "Vallecillo · col. El Álamo " + PR, "publicado el lunes 21-DIC, por ruta (MVS 2026/12/21: «Abaten a civil armado tras enfrentamiento en Vallecillo»); El Norte, sin fecha en la ruta: «Abaten a presunto delincuente tras enfrentamiento»",
    ["domingo 20 " + PR, RETD, FR, QNI], "<b>1 agresor abatido</b>, por titulares, fuera de muertos",
    "<b>1 civil armado abatido</b> por Fuerza Civil", ["MVS (2026/12/21)"],
    dict(tipo="agresion", lug="Camino a la Higuera y Camino a Sabinas, col. El Álamo, Vallecillo (resumen)", cuando="Dom 20-dic (resumen) · publicado el lun 21 (ruta)", vic="Ningún policía herido (resumen)", agr="Civiles armados · <b>1 abatido</b> (titulares) · sin detenidos publicados", modus="<b>Enfrentamiento con Fuerza Civil</b> (titular); agresión a policías que patrullaban (resumen)", armas=AF, aut="Fuerza Civil (resumen)", rsv="día y patrullaje por resumen"),
    N=2, R=1, nac="MVS · Milenio", campo="día solo por resumen; ningún titular dice quién inició",
    desl="ARG-145-004 (Vallecillo, octubre, 2 abatidos): otro hecho. Si se acredita que Fuerza Civil fue agredida en patrullaje, pasa a rojo.")
add("leon", "amarillo", GUA, "León (col. San Felipe de Jesús)", D20, "noche del domingo 20 (solo por resumen); publicado el lunes 21, por ruta", RES20,
    "GUANAJUATO · LEÓN — ATAQUE ARMADO EN SAN FELIPE DE JESÚS: UN JOVEN MUERTO",
    "León · <code>COL. SAN FELIPE DE JESÚS</code>, por titular", "publicado el lunes 21-DIC, por ruta (AM 2026/12/21: «Ataque en San Felipe de Jesús, deja un joven muerto en León»)",
    ["noche del domingo 20 " + PR, RETD, FR], "<b>1 joven muerto</b>, por titular · dos heridos " + PR + ", no se cuentan",
    "<b>1 joven muerto</b> en un ataque armado", ["AM (2026/12/21)"],
    dict(tipo="homicidio", lug="Afuera de una casa, col. San Felipe de Jesús, León (colonia, titular; casa, resumen)", cuando="Noche del dom 20-dic (resumen) · publicado el lun 21 (ruta)", vic="<b>1 joven muerto</b> (titular); 21 años y otros dos heridos (resumen): sin contar", agr="Sujetos en motocicleta (resumen) · sin detenidos publicados", modus="<b>Ataque a balazos</b> a un grupo de amigos (resumen)", armas=AF, aut="Fiscalía de Guanajuato (resumen)", rsv="una fuente; heridos por resumen"),
    R=1, mu=1, conf="★★☆☆☆", campo="una sola fuente; día, hora y heridos solo por resumen",
    desl="FUENTE ÚNICA. AM 2026/12/20 («deja dos jóvenes lesionados», misma colonia): POSIBLE DUPLICIDAD, mismo ataque o uno anterior, sin arbitrar; que sea el mismo ataque solo consta por resumen. Con heridos acreditados sería rojo.")
add("minat", "amarillo", VER, "Minatitlán (col. Bohemia)", D20, "domingo 20, por ruta; tarde o madrugada, contradicha (solo por resumen)", RUTA20,
    "VERACRUZ · MINATITLÁN — ASESINAN A BALAZOS A UNA MUJER AFUERA DE UN CENTRO NOCTURNO",
    "Minatitlán · av. Justo Sierra, col. Bohemia " + PR, "domingo 20-DIC, por ruta (Diario del Istmo 20261220: «Asesinan a mujer tras ataque armado afuera de centro nocturno en Minatitlán»; golpepolitico.com 2026/12/20: «Asesinan a balazos a mujer en la colonia Bohemia de Minatitlán»)",
    ["tarde o madrugada, según el medio " + PR, AP, RET], "<b>1 mujer muerta</b>, por titulares", "<b>1 mujer muerta</b> afuera de un centro nocturno", ["Diario del Istmo (20261220)", "golpepolitico.com (2026/12/20)"],
    dict(tipo="homicidio", lug="Afuera de un centro nocturno (titular), col. Bohemia (titulares); av. Justo Sierra (resumen)", cuando="Dom 20-dic (ruta) · tarde o madrugada, según el medio (resumen)", vic="<b>1 mujer muerta</b> (titulares); 24 años (resumen)", agr="Dos sujetos en motocicleta (resumen) · sin detenidos publicados", modus="<b>Ataque directo a balazos</b> al salir del local, al menos siete detonaciones (resumen)", armas=AF, aut="FGE Veracruz abrió carpeta (resumen)", rsv="hora por resumen, contradicha"),
    R=4, mu=1, desl="Sin ficha previa. La nota de Milenio sobre una dueña de bares es de otro caso (enero de 2025, por resumen): retirada. Diario del Istmo 20261221 lo relaciona con otro homicidio: versión sin autoridad.")
add("tehu", "amarillo", OA, "Santo Domingo Tehuantepec (col. José López Portillo, por resumen)", D20, "domingo 20, por titular; tarde (solo por resumen)", "DOM 20-DIC, POR TITULAR",
    "OAXACA · TEHUANTEPEC — ASESINAN A BALAZOS A UN HOMBRE LIGADO A UNA ORGANIZACIÓN SINDICAL",
    "Tehuantepec · col. José López Portillo " + PR, "«este domingo», por titular (Meganoticias, sin fecha en la ruta: «Violencia en Tehuantepec: ejecutan a hombre este domingo»); publicado el lunes 21-DIC, por ruta (El Gráfico 2026/12/21: «…Asesinan a un exescolta de líder sindical en la región del Istmo, en Oaxaca»)",
    ["tarde " + PR, AP, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b>, exescolta de una líder sindical (titular)", ["El Gráfico (2026/12/21)"],
    dict(tipo="homicidio", lug="Col. José López Portillo, Tehuantepec (resumen)", cuando="Dom 20-dic (titular) · tarde (resumen)", vic="<b>1 hombre muerto</b>, exescolta de una líder sindical (titular de El Gráfico)", agr=NI, modus="<b>Ataque a balazos</b> (titulares)", armas=AF, rsv="hora y colonia por resumen"),
    N=1, R=2, mu=1, nac="El Gráfico", desl="ARG-166-003 (mototaxi, 5-dic) y ARG-174-018: otros hechos.")
add("mor", "amarillo", MIC, "Morelia (col. Wenceslao Victoria)", D20, "domingo 20, por ruta; noche (solo por resumen)", RUTA20,
    "MICHOACÁN · MORELIA — ASESINAN A BALAZOS A UN HOMBRE EN LA COLONIA WENCESLAO VICTORIA",
    "Morelia · <code>COL. WENCESLAO VICTORIA</code>, por titulares; calle Esteban Páez " + PR, "domingo 20-DIC, por ruta (Red Michoacán 2026/12/20: «Asesinan a hombre en la colonia Wenceslao Victoria, Morelia»; Changoonga 2026/12/20)",
    ["noche " + PR, AP, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> a balazos", ["Red Michoacán (2026/12/20)", "Changoonga (2026/12/20)"],
    dict(tipo="homicidio", lug="Calle Esteban Páez (resumen), col. Wenceslao Victoria, Morelia (titulares)", cuando="Dom 20-dic (ruta) · noche (resumen)", vic="<b>1 hombre muerto</b> (titulares); ~30 años (resumen)", agr=NI, modus="<b>Ataque a balazos</b> (titulares)", armas="Arma de fuego; dos casquillos y un cartucho (resumen)", rsv="hora por resumen"),
    R=4, mu=1, desl="Sin ficha previa.")
add("jac", "amarillo", MIC, "Jacona (col. Revolución)", D20, "domingo 20, por ruta; tarde (solo por resumen)", RUTA20,
    "MICHOACÁN · JACONA — ASESINAN A BALAZOS A UN COMERCIANTE EN LA COLONIA REVOLUCIÓN",
    "Jacona · <code>COL. REVOLUCIÓN</code>, por titular", "domingo 20-DIC, por ruta (Media News 2026/12/20: «Comerciante es asesinado a balazos en la colonia Revolución, de Jacona»; Grupo Marmor 2026/12/20, mismo titular)",
    [AP, RET], "<b>1 hombre muerto</b>, comerciante, por titular", "<b>1 comerciante muerto</b> a balazos", ["Media News (2026/12/20)", "Grupo Marmor (2026/12/20)"],
    dict(tipo="homicidio", lug="Col. Revolución, Jacona (titular)", cuando="Dom 20-dic (ruta) · tarde (resumen)", vic="<b>1 hombre muerto</b>, comerciante (titular)", agr=NI, modus="<b>Ataque a balazos</b> (titular)", armas=AF, rsv="hora por resumen; titular replicado"),
    R=7, mu=1, campo="hora solo por resumen; titular idéntico en varios medios: corroboración débil; ninguna fuente institucional",
    desl="Distinto del hombre muerto con nueve disparos en Jacona (vistos: col. 20 de Noviembre, por resumen).")
add("mad", "amarillo", SIN, "Mazatlán (col. Francisco I. Madero)", D20, "domingo 20, por ruta; tarde (solo por resumen)", RUTA20,
    "SINALOA · MAZATLÁN — MATAN A BALAZOS A UN HOMBRE EN LA COLONIA FRANCISCO I. MADERO",
    "Mazatlán · <code>COL. FRANCISCO I. MADERO</code>, por titulares", "domingo 20-DIC, por ruta (Línea Directa 2026-12-20: «Se escucharon dos balazos: matan a un hombre en la Francisco I. Madero de Mazatlán»; Luz Noticias 2026-12-20: «Ejecutan a hombre en plena calle de la colonia Francisco I. Madero, en Mazatlán»)",
    ["tarde " + PR, AP, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> en la vía pública", ["Línea Directa (2026-12-20)", "Luz Noticias (2026-12-20)"],
    dict(tipo="homicidio", lug="Vía pública, col. Francisco I. Madero, Mazatlán (titulares)", cuando="Dom 20-dic (ruta) · tarde (resumen)", vic="<b>1 hombre muerto</b> (titulares); edad contradicha", agr="Sujetos en una camioneta blanca (resumen) · sin detenidos publicados", modus="<b>Ejecución en la calle</b>, dos disparos (titular)", armas=AF, rsv="hora por resumen; edad contradicha"),
    R=3, mu=1, desl="ARG-167-ARM-001 (misma colonia): otro hecho.")
add("lom", "amarillo", SIN, "Mazatlán (fracc. Lomas del Mar)", D20, "domingo 20, por ruta; noche (solo por resumen)", RUTA20,
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN CICLISTA EN LOMAS DEL MAR",
    "Mazatlán · <code>FRACC. LOMAS DEL MAR</code>, por titular", "domingo 20-DIC, por ruta (Línea Directa 2026-12-20: «Ciclista es asesinado a balazos en el fraccionamiento Lomas del Mar, en Mazatlán»; Luz Noticias 2026-12-20: «Muere joven ciclista tras ser atacado a balazos en Lomas del Mar, en Mazatlán»)",
    ["noche " + PR, AP, RET], "<b>1 hombre muerto</b>, ciclista, por titular", "<b>1 ciclista muerto</b> a balazos", ["Línea Directa (2026-12-20)", "Luz Noticias (2026-12-20)"],
    dict(tipo="homicidio", lug="Fracc. Lomas del Mar, Mazatlán (titular)", cuando="Dom 20-dic (ruta) · noche (resumen)", vic="<b>1 ciclista muerto</b> (titulares); 36 o unos 25 años, según el medio (resumen)", agr=NI, modus="<b>Ataque a balazos a un ciclista</b> (titular)", armas=AF, rsv="hora por resumen; edad contradicha"),
    R=2, mu=1, desl="Sin ficha previa.")
add("mal", "amarillo", SIN, "Mazatlán (malecón)", D20, "domingo 20, por ruta; ~23:00 de Sinaloa, ~00:00 CDMX del 21 (solo por resumen)", RUTA20,
    "SINALOA · MAZATLÁN — EJECUTAN A UN MESERO EN EL MALECÓN",
    "Mazatlán · <code>MALECÓN</code>, por titulares; av. del Mar e Insurgentes " + PR, "domingo 20-DIC, por ruta (Luz Noticias 2026-12-20: «Ejecutan a mesero de restaurante de playa en pleno malecón de Mazatlán»; Los Noticieristas 2026/12/21: «Asesinan a joven de 24 años a balazos en pleno malecón de Mazatlán»)",
    ["~23:00 de Sinaloa, ~00:00 CDMX " + PR, AP, RET], "<b>1 hombre muerto</b>, mesero, 24 años, por titulares", "<b>1 mesero muerto</b>, 24 años", ["Luz Noticias (2026-12-20)", "Los Noticieristas (2026/12/21)"],
    dict(tipo="homicidio", lug="Malecón de Mazatlán (titulares), av. del Mar e Insurgentes (resumen)", cuando="Dom 20-dic (ruta) · ~23:00 local, ~00:00 CDMX del 21, al salir del trabajo (resumen)", vic="<b>1 hombre muerto</b>, mesero, 24 años (titulares)", agr="Sujetos en motocicleta o vehículo, según el medio (resumen) · sin detenidos publicados", modus="<b>Interceptado y ejecutado</b> en zona turística; al menos cuatro detonaciones (resumen)", armas=AF, aut="FGE Sinaloa investiga (resumen)", rsv="hora por resumen"),
    R=5, mu=1, desl="Distinto del joven asesinado en la playa de la Zona Dorada (visto de 176).")
add("ter", "amarillo", SIN, "Mazatlán (col. Santa Teresa)", D20, "domingo 20, por ruta; mañana (solo por resumen)", RUTA20,
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN HOMBRE EN SU CASA DE LA COLONIA SANTA TERESA",
    "Mazatlán · <code>COL. SANTA TERESA</code>, por titulares", "domingo 20-DIC, por ruta (Luz Noticias 2026-12-20: «Hombre asesinado a balazos en su domicilio, en la colonia Santa Teresa, Mazatlán»; Los Noticieristas 2026/12/20: «Hallan a hombre sin vida y con impactos de bala en Mazatlán»)",
    ["mañana " + PR, AP, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> dentro de su casa", ["Luz Noticias (2026-12-20)", "Los Noticieristas (2026/12/20)"],
    dict(tipo="homicidio", lug="Domicilio de la víctima, col. Santa Teresa, Mazatlán (titulares)", cuando="Dom 20-dic (ruta) · mañana (resumen)", vic="<b>1 hombre muerto</b> (titulares); 36 años (resumen)", agr=NI, modus="<b>Ataque a balazos en la vivienda</b> (titulares)", armas=AF, rsv="hora por resumen, cercana a la apertura"),
    R=3, mu=1, desl="ARG-154-005 y ARG-169-013 (Santa Teresa): otros hechos. El Venadillo (visto de 176): otra colonia y otra edad.")
add("des", "amarillo", SIN, "Mazatlán (norte, paso a desnivel)", D21, "publicado el lunes 21, por ruta; mañana (solo por resumen)", P21,
    "SINALOA · MAZATLÁN — BALEAN A UN HOMBRE BAJO UN PASO A DESNIVEL EN EL NORTE DEL PUERTO",
    "Mazatlán · paso a desnivel, norte de la ciudad, por titulares; México 15 " + PR, "publicado el lunes 21-DIC, por ruta (Luz Noticias 2026-12-21: «Hieren a balazos a hombre de 36 años bajo paso a desnivel en el norte de Mazatlán»; Los Noticieristas 2026/12/21)",
    [FR], "<b>1 hombre herido</b>, 36 años, por titular", "<b>1 hombre herido</b>, 36 años", ["Luz Noticias (2026-12-21)", "Los Noticieristas (2026/12/21)"],
    dict(tipo="agresion", lug="Paso a desnivel, norte de Mazatlán (titulares); México 15 y av. Óscar Pérez Escobosa (resumen)", cuando="Publicado el lun 21-dic (ruta) · mañana (resumen)", vic="<b>1 hombre herido</b>, 36 años (titular)", agr=NI, modus="<b>Ataque a balazos</b> (titulares)", armas=AF, rsv="hora por resumen"),
    R=2, he=1, desl="Sin ficha previa. Muerte posterior: sin búsqueda propia.")
add("tres", "amarillo", SIN, "Culiacán (Tres Ríos)", D21, "publicado el lunes 21, por ruta; ~11:40 a 12:00 CDMX (solo por resumen)", P21,
    "SINALOA · CULIACÁN — ASESINAN A UN JOVEN JUNTO A UN CASINO EN TRES RÍOS",
    "Culiacán · <code>TRES RÍOS</code>, junto a un casino, por titulares", "publicado el lunes 21-DIC, por ruta (Luz Noticias 2026-12-21: «Asesinan a balazos a joven cuando reparaba un auto afuera de un casino en Tres Ríos, Culiacán»; Los Noticieristas 2026/12/21)",
    [FR], "<b>1 joven muerto</b>, por titulares", "<b>1 joven muerto</b> mientras reparaba un auto", ["Luz Noticias (2026-12-21)", "Los Noticieristas (2026/12/21)"],
    dict(tipo="homicidio", lug="Afuera de un casino, Tres Ríos, Culiacán (titulares)", cuando="Publicado el lun 21-dic (ruta) · ~11:40 a 12:00 CDMX (resumen)", vic="<b>1 joven muerto</b> (titulares); 19 años (resumen)", agr=NI, modus="<b>Ataque a balazos</b> cuando reparaba un auto (titular); auto con reporte de robo (resumen)", armas="Arma de fuego; caja con «cerca de 100 balas» junto al auto (titular de Extraoficial): cifra aproximada", rsv="hora por resumen"),
    R=5, mu=1, desl="Sin ficha previa.")
add("cap", "amarillo", SIN, "Culiacán (fracc. Capistrano, por titular sin fecha)", D20, "domingo 20, ~21:30 CDMX (solo por resumen); publicado el lunes 21, por ruta", RES20,
    "SINALOA · CULIACÁN — HIEREN DE BALA A UN HOMBRE AL LLEGAR A SU CASA EN CAPISTRANO",
    "Culiacán · <code>FRACC. CAPISTRANO</code>, por titular de Café Negro, sin fecha en la ruta", "publicado el lunes 21-DIC, por ruta (Los Noticieristas 2026/12/21: «Hombre de 28 años es lesionado de un balazo en Culiacán»)",
    ["domingo 20, ~21:30 CDMX " + PR, RETD, FR], "<b>1 hombre herido</b>, 28 años, por titular", "<b>1 hombre herido</b>, 28 años", ["Los Noticieristas (2026/12/21)"],
    dict(tipo="agresion", lug="Al llegar a su domicilio, fracc. Capistrano, Culiacán (titular de Café Negro)", cuando="Dom 20-dic, ~21:30 CDMX (resumen) · publicado el lun 21 (ruta)", vic="<b>1 hombre herido</b>, 28 años (titular)", agr="Sujetos en un auto gris (resumen) · sin detenidos publicados", modus="<b>Ataque a balazos al llegar a su casa</b> (titular)", armas=AF, rsv="día y hora por resumen"),
    R=2, he=1, desl="Sin ficha previa. Muerte posterior: sin búsqueda propia.")
add("gim", "amarillo", SIN, "Culiacán (col. Chapultepec, gimnasio)", D21, "publicado el lunes 21, por ruta; antes de las 10:00 CDMX (solo por resumen)", P21,
    "SINALOA · CULIACÁN — HOMBRES ARMADOS IRRUMPEN EN UN GIMNASIO Y DISPARAN CONTRA UNA CAMIONETA",
    "Culiacán · <code>COL. CHAPULTEPEC</code>, gimnasio, por titulares", "publicado el lunes 21-DIC, por ruta (Línea Directa 2026-12-21: «Hombres armados irrumpen en gimnasio y disparan contra vehículo en la colonia Chapultepec, en Culiacán»; Los Noticieristas 2026/12/21: «Asaltan gimnasio en el Tres Ríos de Culiacán; no hay lesionados»)",
    [FR], "<b>sin lesionados</b>, por titular", "Disparos contra una camioneta; <b>sin lesionados</b>", ["Línea Directa (2026-12-21)", "Los Noticieristas (2026/12/21)"],
    dict(tipo="agresion", lug="Gimnasio, col. Chapultepec, junto a Tres Ríos, Culiacán (titulares)", cuando="Publicado el lun 21-dic (ruta) · antes de las 10:00 CDMX (resumen)", vic="<b>Sin lesionados</b> (titular)", agr="Hombres armados (titular) · sin detenidos publicados", modus="<b>Irrupción, asalto y disparos contra un vehículo</b> (titulares)", armas="Arma de fuego; 13 disparos (resumen)", rsv="hora por resumen"),
    R=4, desl="Sin ficha previa.")
add("juar", "amarillo", CHH, "Juárez (fracc. Las Haciendas, por titular sin día)", D21, "madrugada, por titular; publicado el lunes 21, por ruta", "LUN 21-DIC, POR TITULAR Y RUTA",
    "CHIHUAHUA · JUÁREZ — MUERE EN EL HOSPITAL UN JOVEN BALEADO DE MADRUGADA; SEÑALAN A UN FAMILIAR",
    "Juárez · <code>LAS HACIENDAS</code>, por titular de La Paradoja (ruta solo con mes)", "lunes 21-DIC, por ruta (El Diario de Juárez 2026/dec/21: «Baleado en la madrugada fue atacado por su cuñado»; El Diario de Chihuahua 2026/dec/21: «Muere en hospital hombre baleado; lo atacó su cuñado»)",
    ["madrugada, por titular"], "<b>1 hombre muerto</b>, 20 años, por titular · un detenido, por titular de La Paradoja; fugado, según otra versión " + PR + ": contradicho, no se cuenta",
    "<b>1 joven muerto</b> en un ataque familiar", ["El Diario de Juárez (2026/dec/21)", "El Diario de Chihuahua (2026/dec/21)"],
    dict(tipo="homicidio", lug="Fracc. Las Haciendas, Juárez (titular de La Paradoja)", cuando="Madrugada del lun 21-dic (titular y ruta)", vic="<b>1 hombre muerto</b>, 20 años (titular); murió en el hospital (titular)", agr="Un familiar: cuñado o tío, según el titular; detención contradicha", modus="<b>Agresión armada en el entorno familiar</b> (titulares)", armas=AF, rsv="parentesco y detención contradichos"),
    R=4, mu=1, campo="parentesco y detención contradichos; ninguna fuente institucional", desl="Sin ficha previa. El Diario de Juárez y El Diario de Chihuahua: misma casa editorial.")
add("texm", "amarillo", PUE, "San Martín Texmelucan (col. Solidaridad, por resumen)", D21, "noche del domingo 20 o madrugada del lunes 21 (solo por resumen); publicado el lunes 21, por ruta", P21,
    "PUEBLA · SAN MARTÍN TEXMELUCAN — MATAN A UN HOMBRE DENTRO DE UNA CASA",
    "San Martín Texmelucan · col. Solidaridad " + PR, "publicado el lunes 21-DIC, por ruta (Síntesis 2026/12/21, <i>slug</i>: «asesinan-hombre-texmelucan»); Milenio, sin fecha en la ruta: «matan a hombre en casa de San Martín Texmelucan», por <i>slug</i>",
    ["noche del domingo o madrugada del lunes " + PR, RETD, FR], "<b>1 hombre muerto</b>", "<b>1 hombre muerto</b> dentro de una casa", ["Síntesis (2026/12/21)"],
    dict(tipo="homicidio", lug="Interior de una casa (ruta de Milenio), col. Solidaridad, Texmelucan (resumen)", cuando="Noche del dom 20 o madrugada del lun 21 (resumen) · publicado el lun 21 (ruta)", vic="<b>1 hombre muerto</b> (rutas)", agr=NI, modus="<b>Ataque a balazos en la vivienda</b> (resumen)", armas=AF, rsv="hora por resumen, dos versiones"),
    N=1, R=2, mu=1, nac="Milenio", desl="ARG-119-006 y ARG-146-014 (Texmelucan): otros hechos.")
add("tlal", "amarillo", MEX, "Tlalnepantla (San Lucas Patoni)", D21, "publicado el lunes 21, por ruta; hora no fijada", P21,
    "ESTADO DE MÉXICO · TLALNEPANTLA — HALLAN MUERTO A UN HOMBRE EN LA CALLE TRAS UN ATAQUE ARMADO",
    "Tlalnepantla · San Lucas Patoni, por titular; calle Zapote " + PR, "publicado el lunes 21-DIC, por ruta (El Monitor Edomex 2026/12/21: «Hallan a un hombre sin vida en calles de Tlalnepantla tras ataque armado»); La Prensa, sin fecha en la ruta: «Investigan muerte de hombre hallado con tiro en la cabeza en Tlalnepantla»",
    [RETD, FR], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> en la vía pública", ["El Monitor Edomex (2026/12/21)"],
    dict(tipo="homicidio", lug="Vía pública, San Lucas Patoni, Tlalnepantla (titular); calle Zapote (resumen)", cuando="Publicado el lun 21-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b> (titulares)", agr=NI, modus="<b>Ataque armado</b>; tiro en la cabeza (titulares); «cuerpo emplayado» en la misma colonia (titulares sin fecha): mismo u otro, sin arbitrar", armas=AF, rsv="día y hora no fijados"),
    N=1, R=2, mu=1, nac="N+", campo="día del hecho y hora no fijados; ninguna fuente institucional", desl="ARG-134-004 (misma colonia, octubre): otro hecho. «Cuerpo maniatado» en Tlalnepantla (seunonoticias 2026/12/21): mismo cuerpo u otro, sin arbitrar; no se suma. Telediario y Digitalmex, sin fecha en la ruta: «cuerpo emplayado» en San Lucas Patoni. López Dóriga: «Balacera en Tlalnepantla deja un muerto y un herido», identidad no acreditada.")
add("zuaz", "amarillo", NLE, "General Zuazua", D21, "publicado el lunes 21, por ruta; día y hora no fijados", P21,
    "NUEVO LEÓN · GENERAL ZUAZUA — BALEAN A DOS TRABAJADORES EN EL ASALTO A UNA CARNICERÍA",
    "General Zuazua · carnicería, por titular", "publicado el lunes 21-DIC, por ruta (MVS 2026/12/21: «Balean a dos trabajadores durante asalto a carnicería en Zuazua»; Enfoque Monterrey 2026/12/21, mismo hecho); N+ y Milenio, sin fecha en la ruta",
    [RETD, FR], "<b>2 heridos</b>, trabajadores, por titular", "<b>2 trabajadores heridos</b> en un asalto", ["MVS (2026/12/21)", "Enfoque Monterrey (2026/12/21)"],
    dict(tipo="agresion", lug="Carnicería en General Zuazua (titular)", cuando="Publicado el lun 21-dic (ruta) · hora no fijada", vic="<b>2 trabajadores heridos</b> (titular)", agr="Tres asaltantes (resumen) · sin detenidos publicados", modus="<b>Asalto a comercio con disparos</b> (titular)", armas=AF, rsv="día no fijado; lugar contradicho"),
    N=3, R=1, he=2, nac="MVS · N+ · Milenio", campo="día y hora no fijados; ninguna fuente institucional", desl="Sin ficha previa. Milenio (resumen) sitúa el hecho en una vivienda de Valle de Santa Elena.")
# ======================= VERDES
NODIA = "día de la acción no publicado"
add("loma", "verde", OA, "Loma Bonita (col. La Escobeta)", D21, "boletín del lunes 21, 09:00; día de la detención no publicado", P21,
    "OAXACA · LOMA BONITA — DETIENEN A UN PRESUNTO OPERADOR CRIMINAL DE LA CUENCA DEL PAPALOAPAN CON DOS ARMAS",
    "Loma Bonita · <code>COL. LA ESCOBETA</code>", "boletín FGEO 3,093, 21-DIC 09:00 (leído); mismo hecho en el agregado federal del 18, 19 y 20-DIC (leído)",
    [RETP], "<b>1 detenido</b>, objetivo prioritario, presunto operador del CJNG · 1 pistola .25, 1 arma larga .22, 1 cargador, 3 cartuchos, 1 dron, droga: en la tabla aparte, sin sumar · antecedente: orden cumplida en 2024 por desaparición cometida por particulares contra un síndico municipal",
    "<b>1 detenido</b>, objetivo prioritario; 2 armas (aparte)", ["portal.fgeo.gob.mx, boletín 3,093, 21-dic 09:00 (leído)", "Debate (20261221)"],
    dict(tipo="detencion", lug="Col. La Escobeta, Loma Bonita, Cuenca del Papaloapan (boletín)", cuando="Boletín del lun 21-dic 09:00 · día no publicado; figura en el agregado del 18 al 20", vic="Antecedente: desaparición de un síndico municipal (boletín)", agr="<b>1 detenido</b>, presunto operador del CJNG, objetivo prioritario (boletín)", modus="<b>Desaparición cometida por particulares, narcomenudeo</b> (boletín); cobro de piso (ruta de El Imparcial de Oaxaca)", armas="1 pistola .25, 1 arma larga .22, 1 cargador, 3 cartuchos, 1 dron (boletín y agregado)", aut="FGEO · Marina · Guardia Nacional · SSPC (boletín y agregado)", rsv="día no publicado; armas aparte"),
    I=2, N=1, R=2, conf="★★★★☆", inst="FGEO y Gabinete de Seguridad (leídos)", nac="Milenio (agregado)", campo=NODIA, desl="Armas y detenido, solo en la tabla aparte del agregado: no se cuentan dos veces.")
add("panix", "verde", OA, "San Miguel Panixtlahuaca", D21, "boletín del lunes 21, 11:33; día de la detención no publicado", P21,
    "OAXACA · SAN MIGUEL PANIXTLAHUACA — APREHENDEN AL REGIDOR DE SEGURIDAD EN FUNCIONES POR HOMICIDIO CALIFICADO",
    "San Miguel Panixtlahuaca", "boletín FGEO 3,094, 21-DIC 11:33 (leído)", [RETP], "<b>1 detenido</b>, regidor de Seguridad en funciones, por homicidio calificado con ventaja · hecho del 26-abr-2026, col. Piedra del Sol",
    "<b>1 detenido</b>: el regidor de Seguridad en funciones", ["portal.fgeo.gob.mx, boletín 3,094, 21-dic 11:33 (leído)", "El Heraldo de México (2026/12/21)"],
    dict(tipo="detencion", lug="San Miguel Panixtlahuaca, Costa de Oaxaca (boletín)", cuando="Boletín del lun 21-dic 11:33 · día no publicado", vic="1 muerto el 26-abr-2026, col. Piedra del Sol (boletín); fuera del corte", agr="<b>1 detenido</b>: regidor de Seguridad en funciones (boletín)", modus="<b>Homicidio calificado con ventaja</b> (boletín)", aut="FGEO · Agencia Estatal de Investigaciones · Guardia Nacional (boletín)", rsv="día de la detención no publicado"),
    I=1, N=1, R=1, conf="★★★★☆", inst="FGEO (leído)", nac="El Heraldo de México", campo=NODIA, desl="Sin ficha previa. El homicidio, de abril, no se recalifica.")
add("zap", "verde", SIN, "Municipio no publicado (El Zapote de los Moya)", D21, "comunicado del lunes 21, 06:16; día de la acción no publicado", P21,
    "SINALOA · EL ZAPOTE DE LOS MOYA — MARINA INHABILITA DOS LABORATORIOS DE METANFETAMINA",
    "<code>EL ZAPOTE DE LOS MOYA</code>, municipio no publicado", "comunicado de Marina, 21-DIC 06:16 (leído)", [RETP], "dos laboratorios en el mismo poblado · primero: ~2,500 kg y 500 L de metanfetamina en cocimiento, 1,000 L de precursor, 3,000 L y 400 kg de uso dual · segundo: ~1,125 L en cocimiento y 2 reactores · afectación de 501,526,920 pesos, según el comunicado · sin detenidos ni armas",
    "<b>2 laboratorios</b> de metanfetamina; sin detenidos", ["gob.mx/semar, 21-dic 06:16 (leído)", "Milenio (agregado, sin fecha en la ruta)"],
    dict(tipo="laboratorio", lug="Poblado El Zapote de los Moya, Sinaloa; municipio no publicado (comunicado)", cuando="Publicado el lun 21-dic 06:16 · día no publicado", agr="<b>Sin detenidos</b> (comunicado)", modus="<b>Dos laboratorios en un mismo poblado</b>: ~2,500 kg y 500 L en cocimiento en el primero; ~1,125 L y 2 reactores en el segundo (comunicado)", aut="Marina con autoridades federales (comunicado)", rsv="día y municipio no publicados"),
    I=1, N=1, conf="★★★★☆", inst="Marina (leído)", nac="Milenio", campo="día de la acción y municipio no publicados", desl="Sin ficha previa. Figura también en el agregado federal.")
add("prog", "verde", GRO, "Acapulco (col. Progreso)", D20, "domingo 20, por comunicado de las 21:55; hora de la detención no publicada", "DOM 20-DIC, POR COMUNICADO",
    "GUERRERO · ACAPULCO — APREHENDEN A UN HOMBRE POR ROBO AGRAVADO A UNA TIENDA DE CONVENIENCIA",
    "Acapulco · <code>COL. PROGRESO</code>", "comunicado de la FGE Guerrero, 20-DIC 21:55 (leído): detención «este 20 de diciembre»", [AP, RET], "<b>1 detenido</b> por robo agravado del 23-jul-2026 con arma blanca, 25 mil pesos",
    "<b>1 detenido</b> por robo agravado", ["fiscaliaguerrero.gob.mx, 20-dic 21:55 (leído)"],
    dict(tipo="detencion", lug="Col. Progreso, Acapulco (comunicado)", cuando="Dom 20-dic (comunicado) · hora no publicada", vic="Tienda de cadena comercial; 25 mil pesos (comunicado)", agr="<b>1 detenido</b> (comunicado)", modus="<b>Robo agravado a comercio</b> el 23-jul-2026 (comunicado)", armas="Arma blanca (comunicado)", aut="FGE Guerrero (comunicado)", rsv="hora de la detención no publicada"),
    I=1, inst="FGE Guerrero (leído)", campo="hora de la detención no publicada; sin medio nacional", desl="Sin ficha previa.")
add("chiq", "verde", ZAC, "Tabasco, Zac. (El Chique)", D20, "comunicado del domingo 20, 17:58; día de la detención no publicado", "PUBL. DOM 20-DIC",
    "ZACATECAS · TABASCO — DOS DETENIDOS CON DROGA EN DOSIS Y 33 PONCHALLANTAS EN EL CHIQUE",
    "Tabasco, Zacatecas · <code>EL CHIQUE</code>", "comunicado de la SSP Zacatecas, 20-DIC 17:58 (leído)", [RETP], "<b>2 detenidos</b>, de 64 y 26 años · 60 dosis de metanfetamina, 25 de marihuana y 33 ponchallantas · sin armas de fuego",
    "<b>2 detenidos</b>; 60 dosis de metanfetamina, 25 de marihuana y 33 ponchallantas", ["ssp.zacatecas.gob.mx, 20-dic 17:58 (leído)"],
    dict(tipo="detencion", lug="El Chique, municipio de Tabasco, Zacatecas (comunicado)", cuando="Publicado el dom 20-dic 17:58 · día no publicado", agr="<b>2 detenidos</b>, de 64 y 26 años, presuntos integrantes de una célula (comunicado)", modus="<b>Narcomenudeo</b>: 60 dosis de metanfetamina y 25 de marihuana (comunicado); <b>ponchallantas</b> para impedir persecuciones (uso: hipótesis)", armas="33 ponchallantas; ninguna de fuego (comunicado)", aut="FRIZ · Ejército · Guardia Nacional · PDI (comunicado)", rsv="día de la detención no publicado"),
    I=1, inst="SSP Zacatecas (leído)", campo="día de la detención no publicado; sin medio nacional", desl="ARG-163-021 (artefacto explosivo en El Chique): otro hecho.")
add("meta", "verde", CMX, "Venustiano Carranza (aduana del AICM)", D20, "comunicado del domingo 20, 11:54; día de la acción no publicado", "PUBL. DOM 20-DIC",
    "CIUDAD DE MÉXICO · AICM — ASEGURAN TRES ENVÍOS POSTALES CON METANFETAMINA A CATAR, ITALIA Y ESPAÑA",
    "Aduana del AICM, envíos postales", "comunicado de la SSPC, 20-DIC 11:54 (leído)", [RETP], "2.67 kg a Catar, 690 g a Italia y 8 soportes de caucho impregnados, 13.81 kg, a España · remitidos desde Tizayuca, Hgo., y Morelia, Mich. · sin detenidos",
    "<b>3 envíos con metanfetamina</b>; sin detenidos", ["gob.mx/sspc, 20-dic 11:54 (leído)"],
    dict(tipo="aseguramiento", lug="Aduana del AICM, Venustiano Carranza (comunicado)", cuando="Publicado el dom 20-dic 11:54 · día no publicado", agr="<b>Sin detenidos</b> (comunicado)", modus="<b>Envío postal internacional</b>: 2.67 kg a Catar, 690 g a Italia y 13.81 kg de soportes de caucho impregnados a España; origen: Tizayuca y Morelia (comunicado)", aut="SSPC, con Marina y Aduanas (comunicado)", rsv="día no publicado"),
    I=1, inst="SSPC (leído)", campo=NODIA + "; sin medio nacional", desl="El agregado federal da 13 kg de metanfetamina en el AICM: puede ser uno de estos envíos; no se suma.")
add("clob", "verde", CMX, "Venustiano Carranza (aduana del AICM)", D20, "comunicado del domingo 20, 10:55; día de la acción no publicado", "PUBL. DOM 20-DIC",
    "CIUDAD DE MÉXICO · AICM — ASEGURAN 450 COMPRIMIDOS DE UN PSICOTRÓPICO PROCEDENTES DE FRANCIA",
    "Aduana del AICM, envío postal", "comunicado de la SSPC, 20-DIC 10:55 (leído)", [RETP], "450 comprimidos de clobazam en un envío procedente de Francia · sin detenidos",
    "<b>450 comprimidos</b> de clobazam; sin detenidos", ["gob.mx/sspc, 20-dic 10:55 (leído)"],
    dict(tipo="aseguramiento", lug="Aduana del AICM, Venustiano Carranza (comunicado)", cuando="Publicado el dom 20-dic 10:55 · día no publicado", agr="<b>Sin detenidos</b> (comunicado)", modus="<b>Envío postal internacional</b> desde Francia: 450 comprimidos de clobazam (comunicado)", aut="SSPC, con Marina y Aduanas (comunicado)", rsv="día no publicado"),
    I=1, inst="SSPC (leído)", campo=NODIA + "; sin medio nacional", desl="Distinto del anterior: otro comunicado, otra sustancia y otro origen.")

def ref(s):  # @clave@ → ARG-ID
    return re.sub(r"@(\w+)@", lambda m: K[m.group(1)], s)

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana (hora del propio portal).
def sj(n, com, mun, delito, pena, multa, rep, tipo):
    return dict(id=f"ARG-{NUM}-SEN-{n:03d}", fis=f"Fiscalía de Jalisco · comunicado {com} (leído)", ent="Jalisco · " + mun, delito=delito, n=1, pena=pena, multa=multa, rep=rep, tipo=tipo, firme="no informada")
AB = "Procedimiento abreviado con sentencia condenatoria"
SEN = [
 sj(1, "2347, 20-dic 11:07", "Zapopan", "Robo calificado en una vivienda (28-ago-2021)", "7 años, 2 meses y 12 días", "4,302 pesos", "145,600 pesos", AB),
 sj(2, "2349, 20-dic 14:01", "Ixtlahuacán de los Membrillos", "Robo calificado con arma de fuego a un comercio (21-mar-2022)", "4 años y 6 meses", "ordenada; monto no publicado", "no informada", AB),
 sj(3, "2351, 21-dic 08:56", "Guadalajara", "Robo calificado de una camioneta con arma blanca (3-ago-2023)", "6 años y 9 meses", "4,668 pesos", "5,000 pesos", "Fallo condenatorio; tipo de proceso no informado"),
 sj(4, "2352, 21-dic 09:44", "Zapopan", "Abuso sexual infantil agravado (2019-2020)", "4 años, 11 meses y 29 días", "no informada", "ordenada; monto no publicado", AB),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (4, 4)
_p = [(7, 2, 12), (4, 6, 0), (6, 9, 0), (4, 11, 29)]
_d = sum(d for *_, d in _p); _m = sum(m for _, m, _ in _p) + _d // 30; PENA = (sum(a for a, *_ in _p) + _m // 12, _m % 12, _d % 30)
assert PENA == (23, 5, 11), PENA
MULTA, REPAR = 4302 + 4668, 145600 + 5000
SENMED = [("Nuevo León · Fiscalía de Nuevo León", "Homicidio, General Zuazua", "1", "25 años", "MVS 2026/12/21 (titular); ningún boletín localizado: <code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code>"),
          ("Sinaloa · autoridad no publicada", "Secuestro, Ahome (hechos de 2011 y 2012, por resumen)", "5 (resumen)", "54 años cada uno (resumen); 270 en total (<i>slug</i>)", "Espacio Sinaloa Noticias, sin fecha en la ruta; posible nota antigua: <code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code>")]

R = []  # ninguna recuperación: ningún rojo anterior a la apertura con la hora fijada por titular o comunicado
for r in R:
    r["color"] = "rec"; r["impacto"] = "grande"

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
def A(i, est, reg, ent, mun, c, corp, nota, fecha, ftxt, nd=None, ficha=None, fuentes=None, color="verde", conf="Medio", integra=True):
    d = dict(id=f"ARG-{NUM}-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf=conf, nota=nota, integra=integra, ficha=ficha or f"ARG-{NUM}-ARM-{i:03d}", fuentes=fuentes)
    if nd: d["nd"] = nd
    return d
def aparte(a): return "EVENTO ANTERIOR" in a["fecha_txt"] or "SIN SUMAR" in a["fecha_txt"]
FD = "18, 19 o 20-dic; día no publicado · " + DNP
def G(i, geo, mun, c, corp, nota, ficha=None, conf="Medio", fuentes=None): return A(i, *geo, mun, c, corp, nota, D20, FD, ficha=ficha, conf=conf, fuentes=fuentes or [GSA])
ARM = [
 G(1, ("MX-BCN", "Noroeste", "Baja California"), "San Quintín", [0, 2, 0, 0, 343, 6, 0, 0, 0, 1], "Marina · Ejército · Policía Municipal", "1 vehículo"),
 G(2, MIC, "Indaparapeo y Charo", [0, 0, 7, 1, 320, 13, 2, 0, 0, 0], "Ejército", "7 armas de fuego, «entre ellas un fusil Barrett»; especial: 1 aditamento lanzagranadas; tipo de granada no publicado; relación con las fichas @indap@ y @charo@: no acreditada"),
 G(3, OA, "Loma Bonita (col. La Escobeta)", [1, 1, 0, 0, 3, 1, 0, 0, 0, 1], "Marina · GN · SSPC · FGEO", "también en FGEO 3,093; 1 dron", ficha="@loma@"),
 G(4, SIN, "Escuinapa (Copales)", [0, 0, 0, 0, 0, 0, 2, 0, 0, 0], "Ejército", "2 granadas de fabricación artesanal; 3 baterías para dron, sin dron asegurado"),
 G(5, SIN, "Mazatlán y Concordia (El Habalito del Tubo y Mesillas)", [0, 4, 0, 0, 833, 31, 0, 0, 0, 0], "Guardia Nacional · Ejército", "sin reparto por municipio"),
 G(6, ZAC, "Jalpa (Los Santiagos)", [0, 11, 0, 0, 442, 21, 0, 0, 0, 2], "Ejército", "3 chalecos, 4 placas y 1 vehículo; día 20 ~17:00, solo por resumen de un medio"),
 A(7, *SIN, "Mazatlán (cateo)", [0, 1, 0, 0, 30, 1, 0, 0, 0, 1], "Ejército · Guardia Nacional · FGR", "presunto operador financiero; droga, 11 teléfonos y 1 vehículo; ventana de ARGOS 176", "2026-12-19", "19-dic (comunicado de Defensa, 20-dic 20:59); hora no publicada · " + EAP, fuentes=[DEFM, GSA]),
]
for a in ARM: a["ficha"], a["nota"] = ref(a["ficha"]), ref(a["nota"])
MED = [("@charo@", "Michoacán", "Charo (San Felipe)", "armas largas, 1 explosivo y 1 camioneta (titular); tres largas (resumen)", "UnoTV (titular, sin fecha en la ruta) · Milenio; ningún comunicado leído"),
       ("@tres@", "Sinaloa", "Culiacán (Tres Ríos)", "«cerca de 100 balas» en una caja: <code>CANTIDAD NO DETERMINADA</code>", "Extraoficial (titular, sin fecha en la ruta); no consta el aseguramiento por autoridad")]
MED = [(ref(m[0]),) + m[1:] for m in MED]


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
HORAS = 27 + 1 / 60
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
assert TOTV == [0] * 10 and TOTP == [1, 19, 7, 1, 1971, 73, 4, 0, 0, 5], (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if aparte(a) else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert TOT == TOTP and ARMAS == 27, (TOT, ARMAS)
assert cnt == {"rojo": 2, "amarillo": 19, "verde": 7}, cnt
assert (MU, HE, CU) == (15, 6, 0), (MU, HE, CU)
assert len(ENT) == 13 and len(ENT_ROJO) == 2, (ENT, ENT_ROJO)
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-20" <= x["fecha"] <= "2026-12-21", x["id"]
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 10:37 del 20; si se confirma, pasa a ARGOS 176")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 10:37 del 20, pasa a ARGOS 176")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 10:37 del 20, pasa a ARGOS 176")
    if "VENTANA DE ORIGEN" in e["hecho"]: marcas.append("ventana de origen: " + e["orig"] + "; fuera de los totales")
    if "DÍA SOLO POR RESUMEN" in e["hecho"]: marcas.append("día sin titular que lo fije")
    if "POSIBLE DUPLICIDAD" in e["desl"]: marcas.append("posible duplicidad: nota de AM del 20")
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
    <span>Corte: Vespertino</span>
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
head = head.replace("<title>ARGOS 176 — Reporte Nacional de Seguridad — 2026-12-20</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE JALISCO LA HORA, EL VEHÍCULO DE HUIDA Y LOS INDICIOS BALÍSTICOS DEL ATAQUE DE TLAQUEPAQUE</b> (@tlaq@).
      <br><b>2. SOLICITE A DEFENSA EL COTEJO BALÍSTICO DEL ARMAMENTO DE INDAPARAPEO Y CHARO CON LA EMBOSCADA Y EL ENFRENTAMIENTO</b> (@indap@, @charo@, ARG-177-ARM-002).
      <br><b>3. SOLICITE A LA FISCALÍA DE SINALOA EL COTEJO BALÍSTICO DE LOS ATAQUES DE MAZATLÁN</b> (@mad@, @lom@, @mal@, @ter@).
      <br><b>4. SOLICITE AL GABINETE DE SEGURIDAD EL DÍA DE CADA ASEGURAMIENTO DE SU BOLETÍN DE TRES DÍAS</b> (ARG-177-ARM-001 a -006).
      <br><b>5. SOLICITE A LA FISCALÍA DE OAXACA EL DÍA DE LAS DETENCIONES DE LOMA BONITA Y PANIXTLAHUACA</b> (@loma@, @panix@).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], x["id"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in (D20, D21)}
DETF = {"panix": 1, "prog": 1, "chiq": 2}  # detenidos con comunicado o boletín leído en fichas sin renglón de armamento
NDETF = sum(DETF.values())
DETVENT = TOTV[9] + NDETF
assert DETVENT == 4, DETVENT
byid0 = {e["id"]: e for e in E}
KK = {v: k for k, v in K.items()}
# sensibilidad: hechos con cláusula de retiro (cálculo propio)
SR_AP = [e for e in E if AP in e["hecho"] and e["color"] != "verde"]
SR_D = [e for e in E if RETD in e["hecho"]]
SR_P = [e for e in E if RETP in e["hecho"]]
def sm(L, k): return sum(e[k] for e in L)
def ids(L): return ", ".join([L[0]["id"]] + ["-" + e["id"][-3:] for e in L[1:]])
assert (len(SR_AP), len(SR_D), len(SR_P)) == (11, 6, 6), (len(SR_AP), len(SR_D), len(SR_P))
RAP = sum(1 for e in SR_AP if e["color"] == "rojo")
DETP = DETF["panix"] + DETF["chiq"]
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'

ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora · cálculo propio"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Jalisco y Michoacán: víctimas de la fuerza pública"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (8) · Michoacán (3) · Nuevo León (2) · Guanajuato · Veracruz · Oaxaca · Chihuahua · Puebla · Estado de México"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "Oaxaca (2) · AICM (2) · Sinaloa · Guerrero · Zacatecas"),
 ptile("muertos", "Muertos por agresión", MU, "15 hechos con 1 muerto cada uno: Mazatlán 4 · Michoacán 3 · otros 8; los 4 abatidos de Charo y Vallecillo, fuera; cálculo propio"),
 ptile("heridos", "Heridos", HE, "General Zuazua 2 · Tlaquepaque, Indaparapeo, Mazatlán y Culiacán, 1 cada uno; León, dos sin acreditar en el mismo ataque, fuera; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "ninguno con día fijado en la ventana"),
 ptile("armas", "Armas aseguradas", ARMASV, f"ninguna con día fijado en la ventana · aparte, sin sumar: {sum(TOTP[:3])} (boletín federal del 18 al 20) · cálculo propio"),
 ptile("detenidos", "Detenidos", DETVENT, f"con comunicado leído: Tabasco, Zac. 2 · Acapulco 1 · Panixtlahuaca 1 · aparte, con armas: {TOTP[9]} · cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, f"Jalisco 4, con comunicado leído · {NPERS} personas"),
 ptile("recup", "Recuperaciones", len(R), "ninguna de la ventana de 176"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
MA, HA, CA = sm(SR_AP, "mu"), sm(SR_AP, "he"), len([e for e in SR_AP if e["color"] == "amarillo"])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>20-dic 10:37 → 21-dic 13:38 CDMX</b> (<b>{DUR}</b>) · dom 20 (desde 10:37; 13 h 23) · lun 21 (hasta 13:38; 13 h 38) · por fecha asignada (del hecho, del titular o de la publicación): dom 20 <b>{DIA[D20]}</b> · lun 21 <b>{DIA[D21]}</b>; reparto, <b>cálculo propio</b>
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
    <b>Sensibilidad de los totales</b> (cálculo propio): si resultan anteriores a las 10:37 los publicados o fechados el dom 20 sin hora ({ids(SR_AP)}): muertos {MU} → {MU - MA}, heridos {HE} → {HE - HA}, rojos {cnt["rojo"]} → {cnt["rojo"] - RAP} · si además los de día solo por resumen o no fijado ({ids(SR_D)}): muertos → {MU - MA - sm(SR_D, "mu")}, heridos → {HE - HA - sm(SR_D, "he")} · si los verdes con día no publicado ({ids(SR_P)}) son anteriores: detenidos {DETVENT} → {DETVENT - DETP} · si además Acapulco (@prog@): detenidos → 0 · si se suma el agregado federal del 18 al 20, hoy aparte: armas 0 → {sum(TOTP[:3]) - 1}, detenidos {DETVENT} → {DETVENT + TOTP[9] - 1} (sin el cateo de Mazatlán del 19) · con los heridos de León acreditados: heridos → {HE + 2} y rojos → {cnt["rojo"] + 1} · si en Vallecillo (@vall@) se acredita agresión a un patrullaje: rojos → {cnt["rojo"] + 1}.
    <br><b>Vistos, fuera de totales</b>: <b>Ecatepec</b>, col. Granjas: ataque a una reunión familiar; el titular dice dos jóvenes muertos (El Gráfico 2026/12/20; Cúspide México 2026/12/21) y el resumen, un muerto y un herido; día no fijado; sería 🔴 · <b>Acapulco</b>: mujer muerta a tiros y restos humanos en bolsas (El Sur y Quadratín, sin fecha en la ruta; lunes 21 solo por resumen); los restos serían 🔴 · <b>Jacona</b>: hombre muerto con al menos nueve disparos (Quadratín, sin fecha en la ruta) · <b>Zamora</b>, La Estancia: joven baleado y atropellado (Quadratín, sin fecha en la ruta) · <b>Acayucan</b>: disparos contra un negocio, sin víctimas informadas (Diario del Istmo 20261221) · <b>Culiacán</b>: un detenido «este domingo», sin autoridad vista (Línea Directa 2026-12-21 1754041) · <b>Juárez, Chih.</b>, plaza Las Misiones: tres detenidos, día de la captura no fijado (UnoTV, titular) · <b>Cancún</b>: extranjero buscado por el FBI, detenido, sin día · <b>Puebla</b>, San Diego Manzanilla: mujer asesinada el sábado 19 (El Popular 2026/12/21); posible mismo visto de 176 · <b>Ensenada</b> y <b>Tijuana</b>: dos hechos con mensaje del sábado 19 (Ensenada, día por resumen), hora no fijada (Zeta; El Imparcial 2026/12/19) · <b>Cócorit, Son.</b>: un muerto y un herido, sin fecha · <b>Sinaloa</b>: los medios dan cuatro o siete muertos el domingo (resumen); ARGOS ficha cuatro.
    <br><b>Seguimientos</b>: <b>Atoyac</b> (ARG-176-001): un segundo agente herido, solo por resumen · <b>Apatzingán</b> (ARG-176-003): uno o dos agentes heridos, según el medio; «mina antipersona», por titular de Zócalo · <b>Terminal de Mazatlán</b> (ARG-176-005): identidad con otras dos notas, sin arbitrar · <b>Tehuantepec</b> (ARG-174-018): sigue la <code>POSIBLE DUPLICIDAD</code>; el boletín FGEO 3,091 (tres detenidos el 17-dic en el Istmo) es otro hecho, anterior a la ventana · <b>Mazatlán, fosas</b> (ARG-173-005) y <b>La Salada</b> (ARG-173-006): sin cifra de autoridad · <b>Cuautlancingo</b> (ARG-173-015) y <b>Nuevo Imperio</b> (ARG-174-017): sin novedad.
    <br><code>FE DE ERRATAS — ARGOS 176</code>: <b>ARG-176-008</b>: el municipio, no publicado en 176, es Tamazula, Durango (agregado federal, leído) · <b>ARG-176-009</b>: el municipio, no publicado en 176, es Aguascalientes (agregado federal, leído) · <b>vistos de Mazatlán</b>: El Venadillo y el motociclista del Centro dejan de ser fuente única (Los Noticieristas 166911 y 166879); también Esthela Ortiz, Culiacán (Luz Noticias 320118) · <b>plaza de Juárez</b>: ataque el viernes 18 y hallazgo el domingo 20 (resumen; titular de El Heraldo: «dos días dentro de una camioneta»): deja de ser contradicción · ningún total de 176 cambia.
    <br><b>Discrepancias entre emisores, no conciliadas</b>: ARG-176-008, el agregado da 8 reactores (1 + 7, suma propia) y el comunicado de Marina, 9 · ARG-176-009, el agregado nombra homicidio calificado y secuestro; el comunicado de Marina, secuestro agravado y desaparición.
  </p>
'''

byid = {e["id"]: e for e in E}
GK = [("tlaq", "indap"), ("charo", "vall", "leon", "minat", "tehu", "mor", "jac"), ("mad", "lom", "mal", "ter", "des", "tres", "cap", "gim"), ("juar", "texm", "tlal", "zuaz"), ("loma", "panix", "zap", "prog", "chiq", "meta", "clob")]
COS = ["\n".join(ficha(byid[K[k]]) for k in g) for g in GK]
assert sorted(re.findall(r'id="(ARG-177-0\d\d)"', "".join(COS))) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'

tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), f"aparte: {TOTP[0]}"),
 tile(1, "Armas largas", tvp(1), f"aparte: {TOTP[1]} (Jalpa 11)"),
 tile(2, "Sin categoría", tvp(2), f"aparte: {TOTP[2]}, un Barrett entre ellas"),
 tile(3, "Cartuchos", fmt(TOTV[4]), f"aparte: {fmt(TOTP[4])}"),
 tile(4, "Cargadores", tvp(5), f"aparte: {TOTP[5]}"),
 tile(5, "Granadas", tvp(6), f"aparte: {TOTP[6]}, dos artesanales"),
 tile(6, "AEI", tvp(7), "ninguno"),
 tile(7, "Explosivos", tvp(8), "Charo: solo medios"),
 tile(8, "Armamento especial", tvp(3), f"aparte: {TOTP[3]} aditamento lanzagranadas"),
 tile(9, "Detenidos", tvp(9), f"en evento con aseguramiento · aparte: {TOTP[9]}"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · <b>ningún aseguramiento con cifra de autoridad tiene el día fijado dentro de la ventana</b> · <b>aparte, sin sumar</b>: {len(ARM)} renglones, 6 del agregado federal del 18 al 20 sin día y 1 hecho del 19 · <b>estados con aseguramientos</b>: 0 (aparte: 5) · <b>eventos contabilizados</b>: 0 (aparte: {len(ARM)}) · <b>cualitativos sin cantidad</b>: 0 · drones armados: 0 · cálculo propio.
  </p>
  <div class="conteo">
{tiles}
  </div>
  <div class="panel" style="margin-top:8px;">
    <div class="panel-title"><span>MAPA DE ASEGURAMIENTOS — SEMÁFORO ARGOS</span><span>GIS POR ENTIDAD</span></div>
    <div class="map-box" id="argos-map-arm"></div>
    <div class="map-caption">Pase el cursor sobre un estado. Aseguramientos aparte, con día no publicado o anterior.</div>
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
REG = "ventana, ninguno · <b>aparte</b>: " + regtxt(AREGP)
FED17 = os.environ.get("ARGOS_FED17") or "agregado del 18, 19 y 20-dic, publicado el 21-dic 08:47 (leído): ningún renglón da el día · renglones sin armas: Culiacán, 6 áreas con 7,730 L y 175 kg de químicos · Tamazula, laboratorio (ARG-176-008) · Pichilingue, 4 kg de metanfetamina y 1 detenido · AICM, 13 kg de metanfetamina · Centro, Tab., 3 aprehendidos por extorsión · Benito Juárez, QRoo, 1 extranjero detenido (probablemente del 19 o anterior, por ruta de un medio) · Aguascalientes (ARG-176-009) · Donato Guerra (ARG-175-019) · fuera de totales"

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
    <b>Fuente</b>: agregado del Gabinete de Seguridad (SSPC, 21-dic 08:47), FGEO 3,093 y Defensa (20-dic 20:59), leídos · Meganoticias publica «cinco armas largas y 863 cartuchos» en Mazatlán y Concordia: es la suma de ARG-177-ARM-005 y -007, no se cuenta otra vez · <b>lectura regional</b> (cálculo propio): {REG}.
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

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
senmed = "\n".join(f'      <tr><td>{m[0]}</td><td>{m[1]}</td><td>{m[2]}</td><td><b>{m[3]}</b></td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in SENMED)
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · 3 en procedimiento abreviado · absolutorias: 0 · firmes: ninguna informada · <b>pena acumulada</b>: {PENA[0]} años, {PENA[1]} meses y {PENA[2]} días, cuatro personas distintas; <b>cálculo propio</b>, meses de 30 días · <b>multas con monto</b>: {fmt(MULTA)} pesos · <b>reparación con monto</b>: {fmt(REPAR)} pesos; sumas, cálculo propio · fecha de cada sentencia: no publicada; se asignan por la hora del comunicado.</p>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;"><b>Ventana de ARGOS 176, fuera de este total</b>: Jalisco, comunicado 2340 (19-dic 08:57, leído): 3 sentenciados por robo calificado a un repartidor, 7 años y 4 meses, multa de 4,618 pesos y reparación de 140 mil pesos.</p>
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
      <tr><td><b>FGR revisada</b></td><td><b>Sí, solo por buscador</b>: ningún resultado en ventana; su portal no se leyó</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>22 de 32</b>: <b>5 por lectura directa</b> del portal (Oaxaca, Guerrero, Yucatán, Coahuila, Jalisco) y <b>17 por buscador</b> (Tamps, SLP, Zac, Ver, Tab, CDMX, Edomex, Mor, Pue, Tlax, Hgo, Qro, Chis, QRoo, Col, Nay, Mich)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Jalisco</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>4</b>: Oaxaca · Guerrero · Coahuila · Yucatán (cuatro boletines del 21-dic, ninguno de sentencia)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>17</b>, las revisadas por buscador</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>10</b>: NL · Sin · BC · BCS · Son · Chih · Dgo · Gto · Ags · Camp</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — lectura directa</td><td>Morelos, Colima, Tamaulipas, Aguascalientes, CDMX, Chiapas, <code>gabinetedeseguridad.gob.mx</code> y <code>ssp.guerrero.gob.mx</code> (403 del proxy), Nuevo León y API de SSP Michoacán (403 del sitio), Chihuahua (sin respuesta) · nuevos en 177: <code>seguridad.durango.gob.mx</code> y <code>sspbcs.gob.mx</code> (403 del proxy) y <code>fgenay.gob.mx</code> (403 del sitio)</td></tr>
      <tr><td><b>Páginas no disponibles</b></td><td><b>14</b> (las de la fila anterior)</td></tr>
      <tr><td><b>Portales leídos (200)</b></td><td><code>gob.mx</code> (SSPC, Defensa, Semar, Guardia Nacional), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code> y, por primera vez con hora de publicación, <code>fiscalia.jalisco.gob.mx</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: barrido por día de seis equipos y verificación del coordinador; sin consulta propia en Tamps, Nay y Ags · <b>armamento</b>: <b>15 de 32</b>: <b>6 por lectura directa</b> (Oax, Gro, Yuc, Coah y Jal, fiscalía; Zac, SSP) y <b>9 por buscador</b> (NL, Tamps, SLP, Ver, Tab, Col, Gto, Dgo, BCS) · <code>NO REVISADA</code> (17): BC, Son, Chih, Sin, Nay, Ags, Mich, CDMX, Edomex, Mor, Pue, Tlax, Hgo, Qro, Chis, Camp, QRoo; el agregado federal leído cubre BC, Sin y Mich</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 7 fichas ({len(E)} en total) y en {NSEN} sentencias</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel alto</b>: lo fijan las agresiones letales contra personal de seguridad (@tlaq@, @indap@).
      <br><b>2.</b> <b>Criterio de los amarillos</b>: homicidio único sin agravante, agresión armada sin muertos o confrontación con inicio no determinado (@charo@ a @zuaz@).
      <br><b>3.</b> <b>Ningún rojo tiene detenido ni comunicado de autoridad leído</b> (@tlaq@, @indap@).
      <br><b>4.</b> <b>Capacidad de respuesta</b>: detenciones, laboratorios y aduana; ninguna alcanza a los autores de los rojos (@loma@ a @clob@).
      <br><b>5.</b> <code>TOTALES NO COMPARABLES CON 176: OTRA DURACIÓN DE VENTANA, HECHOS SIN HORA FRENTE A LA APERTURA Y VERDES SIN DÍA PUBLICADO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. ORIENTE DE MICHOACÁN: EMBOSCADA A MILITARES Y ENFRENTAMIENTO CON PRESUNTOS SECUESTRADORES EN MUNICIPIOS VECINOS, DONDE EL EJÉRCITO REPORTA UN BARRETT Y GRANADAS (SIN DÍA)</b> (@indap@, @charo@, ARG-177-ARM-002). Línea: <b>vigilar los caminos rurales entre Indaparapeo y Charo; vínculo entre los hechos, no acreditado (hipótesis)</b>.
      <br><b>2. MANDOS MUNICIPALES: UN CASO APUNTA A VULNERABILIDAD EN EL DESCANSO Y EL ENTORNO FAMILIAR (HIPÓTESIS)</b> (@tlaq@). Línea: <b>vigilar rutinas y domicilios de mandos en días de descanso</b>.
      <br><b>3. CULIACÁN: DOS ATAQUES EN EL ENTORNO DE TRES RÍOS LA MAÑANA DEL LUNES (HORA POR RESUMEN)</b> (@tres@, @gim@). Línea: <b>vigilar gimnasios, casinos y estacionamientos de ese sector</b>.
      <br><b>4. PODER DE FUEGO: ONCE LARGAS EN JALPA Y 833 CARTUCHOS ENTRE MAZATLÁN Y CONCORDIA (COMUNICADO, SIN DÍA)</b> (ARG-177-ARM-005, -006). Línea: <b>vigilar el sur de Zacatecas y la sierra de Concordia como puntos de acopio (hipótesis)</b>.
      <br><b>5. OAXACA: UN CASO DE AUTORIDAD CIVIL DE SEGURIDAD MUNICIPAL COMO IMPUTADA</b> (@panix@). Línea: <b>solicitar a la Fiscalía de Oaxaca los antecedentes del caso y sus posibles vínculos en el municipio</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>SSPC</b> (comunicado conjunto, 21-dic 13:34, leído): 77,188 personas detenidas por delitos de alto impacto de octubre de 2024 al 30 de noviembre de 2026; acumulado, no es dato del corte.
    <br><b>SESNSP e INEGI</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code> en lo leído.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO", COS[0])
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA", COS[1])
 + page("CRIMEN ORGANIZADO (III) — VIOLENCIA OPERATIVA: SINALOA", COS[2])
 + page("CRIMEN ORGANIZADO (IV) — VIOLENCIA OPERATIVA: OTRAS ENTIDADES", COS[3])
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
# la ventana de 176 toca dos fechas de calendario (19 y 20-dic); la plantilla de 175 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1  # sin cambio: dos fechas, como en 175
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)

