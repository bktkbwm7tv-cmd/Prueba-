# -*- coding: utf-8 -*-
# Generador de datos de ARGOS 179.
# Uso: python3 tools/datos-argos-179.py reports/argos-2026-12-22.html reports/argos-2026-12-23.html
# Ventana: mar 22-dic 08:12 → mié 23-dic 07:49 CDMX (23 h 37 min; mar 22 · mié 23). Archivo: argos-2026-12-23.html.
# La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM).
# Las fichas se citan por clave (@clave@): el ARG-ID lo da el orden del arreglo.
import sys, re, json, os, html as H

NUM, FECHA, HORA = "179", "2026-12-23", "07:49"
CONSULTA = "2026-12-23, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "23 h 37 min"
ESTR = {"★★★☆☆": "🟡 Medio", "★★☆☆☆": "🟠 Bajo", "★★★★☆": "🟢 Alto"}
FLAG = {"rojo": ("alto", "ROJO"), "amarillo": ("medio", "AMARILLO"), "verde": ("bajo", "VERDE"), "rec": ("sindato", "RECUPERACIÓN")}
SEM = {"rojo": "🔴 Rojo", "amarillo": "🟡 Amarillo", "verde": "🟢 Verde"}
FR = "<code>FRONTERA DE VENTANA — HORA NO FIJADA</code>"
AP = "<code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code>"
SB = "<span class=\"muted-note\">SIN BOLETÍN</span>"
PR = " <span class=\"muted-note\">(solo por resumen)</span>"
RET = "<code>SI RESULTA ANTERIOR A LAS 08:12 DEL 22, ES DE LA VENTANA DE ARGOS 178 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 08:12 DEL 22, ARGOS 178, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 08:12 DEL 22, SE RETIRA DE ESTE TOTAL</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

D21, D22, D23 = "2026-12-21", "2026-12-22", "2026-12-23"
RUTA22, P22 = "MAR 22-DIC, POR RUTA", "PUBL. MAR 22-DIC"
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
MOR, CAM = ("MX-MOR", "Centro", "Morelos"), ("MX-CAM", "Sureste", "Campeche")
HR = "hora solo por resumen; ninguna fuente institucional"

# ======================= ROJOS
add("tepe", "rojo", ZAC, "Tepetongo (Víboras)", D22, "martes 22, por ruta; mediodía (solo por resumen)", RUTA22,
    "ZACATECAS · TEPETONGO — EMBOSCADA A POLICÍAS: UN AGENTE MUERTO Y DOS HERIDOS",
    "Tepetongo · Víboras" + PR, "martes 22-DIC, por ruta (Debate 20261222-0233: «Emboscada en Zacatecas deja un policía muerto y dos heridos; cierran carretera tras ataque»)",
    ["mediodía" + PR, AP, RET], "<b>1 policía muerto y 2 heridos</b>, por titulares",
    "Emboscada: <b>1 policía muerto y 2 heridos</b>", ["Debate (20261222)", "El Heraldo SLP (2026/12/22)", "Quinto Poder (2026/12/22)", "Infobae (2026/12/23)", "La Jornada (2026/12/23)"],
    dict(tipo="autoridad", lug="Comunidad de Víboras, Tepetongo; carretera federal 23 (resumen)", cuando="Mar 22-dic (ruta) · mediodía (resumen)", vic="<b>1 policía muerto</b> y <b>2 policías heridos</b> (titulares), graves (titular)", agr="No identificados; medios lo atribuyen a un grupo criminal, sin autoridad que lo confirme · sin detenidos publicados", modus="<b>Emboscada a policías</b> (titular); la carretera quedó cerrada (titular)", armas=AF, aut="Mesa Estatal de Construcción de Paz (citada por medios); víctima: policía estatal o mando municipal, contradicho", rsv="hora por resumen; corporación contradicha"),
    N=6, R=9, mu=1, he=2, impacto="grande", nac="Reforma · Infobae · La Jornada · N+", campo="hora solo por resumen; corporación de la víctima contradicha; ningún comunicado leído",
    desl="Sin ficha previa. ARG-150-010 (Las Víboras, Culiacán): otro hecho.")
add("conc", "rojo", SIN, "Concordia (Mesillas)", D22, "martes 22, por ruta; mañana (solo por resumen)", RUTA22,
    "SINALOA · CONCORDIA — ATACAN A MILITARES EN MESILLAS; REPORTAN DE DOS A SIETE AGRESORES ABATIDOS",
    "Concordia · <code>MESILLAS</code>, por titulares", "martes 22-DIC, por ruta (El Diario de Chihuahua 2026/dec/22: «Atacan a militares en Sinaloa; reportan abatidos»; Línea Directa 2026-12-22; Los Noticieristas 2026/12/22)",
    ["mañana" + PR, AP, RET], "<b>agresores abatidos: 2, 6 o 7</b>, según el titular; fuera de muertos · ningún militar herido publicado",
    "Ataque a militares; <b>2, 6 o 7 agresores abatidos</b>, según el titular", ["Línea Directa (2026-12-22)", "Los Noticieristas (2026/12/22)", "Debate (20261223)", "El Diario de Chihuahua (2026/dec/22)"],
    dict(tipo="autoridad", lug="Mesillas, Concordia (titulares)", cuando="Mar 22-dic (ruta) · mañana (resumen)", vic="Ningún militar herido publicado", agr="Civiles armados · <b>abatidos: 2 en el primer parte, luego 6 o 7</b> (titulares) · sin detenidos publicados", modus="<b>Ataque a personal militar, repelido</b> (titulares); otros titulan «enfrentamiento»; el Ejército hacía trabajos de seguridad (resumen)", armas="Armas aseguradas (titular); 10 largas (resumen)", aut="Ejército · SSP Sinaloa (citada por medios); sin comunicado leído", rsv="hora por resumen; abatidos contradichos"),
    N=2, R=5, impacto="grande", nac="Reforma · Excélsior (sin fecha en la ruta)", campo="número de abatidos contradicho; hora solo por resumen; ningún comunicado leído",
    desl="Sin ficha previa. ARG-170-ARM-008 y ARG-177-ARM-005 (Mesillas, aseguramientos): otros hechos.")
add("papa", "rojo", GRO, "Coyuca de Benítez (El Papayo)", D22, "martes 22, por ruta; entre poco antes del mediodía y las 13:00 (solo por resumen)", RUTA22,
    "GUERRERO · COYUCA DE BENÍTEZ — HALLAN A SEIS HOMBRES ASESINADOS CON HUELLAS DE TORTURA EN EL PAPAYO",
    "Coyuca de Benítez · <code>EL PAPAYO</code>, por titulares", "martes 22-DIC, por ruta (Debate 20261222-0219: «Hallan seis cuerpos con huellas de tortura en Coyuca de Benítez, Guerrero»; El Diario de Chihuahua 2026/dec/22)",
    ["entre poco antes del mediodía y las 13:00" + PR, AP, RET], "<b>6 hombres hallados muertos</b>, por titulares",
    "<b>6 hombres hallados muertos</b>, con huellas de tortura", ["Debate (20261222)", "El Diario de Chihuahua (2026/dec/22)"],
    dict(tipo="hallazgo", lug="Camino rural de El Papayo, Coyuca de Benítez (titulares)", cuando="Mar 22-dic (ruta) · hallazgo entre poco antes del mediodía y las 13:00 (resumen)", vic="<b>6 hombres muertos</b> (titulares)", agr=NI, modus="<b>Homicidio múltiple y abandono de los cuerpos</b>, a tiros y con huellas de tortura (titulares)", armas=AF, aut="FGE y SSP Guerrero (citadas por medios); sin comunicado leído", rsv="hora por resumen"),
    N=3, R=7, cu=6, impacto="grande", nac="N+ · UnoTV · 24 Horas (sin fecha en la ruta)", campo="hora solo por resumen; ningún comunicado leído", desl="Sin ficha previa. Hermanos asesinados en Rancho Alegre (16-dic, por resumen): otro hecho.")
add("cuer", "rojo", MOR, "Cuernavaca (col. Universo)", D22, "martes 22, por ruta; madrugada (solo por resumen; anterior a la apertura)", RUTA22,
    "MORELOS · CUERNAVACA — MATAN A DOS POLICÍAS ESTATALES EN UNA PERSECUCIÓN; UN AGRESOR ABATIDO",
    "Cuernavaca · <code>COL. UNIVERSO</code>, por titular", "martes 22-DIC, por ruta (El Heraldo SLP 2026/12/22: «Matan a dos policías estatales en Cuernavaca, Morelos; abaten a presunto agresor»; La Razón 2026/12/23)",
    ["madrugada, ~01:00 o ~03:00" + PR + ": anterior a la apertura", AP, RET], "<b>2 policías muertos y 1 herido</b>; <b>1 agresor abatido</b>, fuera de muertos",
    "<b>2 policías estatales muertos y 1 herido</b>; 1 agresor abatido", ["La Silla Rota (2026/12/22)", "El Heraldo SLP (2026/12/22)", "La Razón (2026/12/23)"],
    dict(tipo="autoridad", lug="Col. Universo, Cuernavaca (titular)", cuando="Mar 22-dic (ruta) · madrugada (resumen)", vic="<b>2 policías estatales muertos</b> (titulares) · <b>1 policía herido</b> (titular), estable (resumen)", agr="<b>1 presunto agresor abatido</b> (titulares), en motocicleta (resumen)", modus="<b>Enfrentamiento durante una persecución</b> (titular)", armas=AF, aut="SSPC Morelos, que confirma las muertes (titular); sin comunicado leído", rsv="hora previa, por resumen"),
    N=6, R=9, mu=2, he=1, impacto="grande", nac="La Razón · La Silla Rota · UnoTV · N+", campo="hora solo por resumen y anterior a la apertura; ningún comunicado leído",
    desl="Visto de ARGOS 178, entonces sin día: el primer parte daba un policía muerto. ARG-174-012 (col. Universo, Mazatlán): otro hecho.")
add("poch", "rojo", OA, "San Pedro Pochutla (Río Escondido)", D22, "martes 22, por ruta; tarde (solo por resumen)", RUTA22,
    "OAXACA · SAN PEDRO POCHUTLA — ASESINAN A UN EXCANDIDATO A LA ALCALDÍA DE SAN MATEO PIÑAS; SU ESPOSA, HERIDA",
    "San Pedro Pochutla · Río Escondido" + PR, "martes 22-DIC, por ruta (Primera Línea 2026/12/22: «Asesinan a tiros a ex candidato a la alcaldía de San Mateo Piñas, Oaxaca; tres ataques de alto impacto en un año y medio en esa zona»)",
    ["tarde" + PR, AP, RET], "<b>1 hombre muerto y 1 mujer herida</b>, por titulares",
    "<b>1 excandidato muerto y su esposa herida</b>", ["Primera Línea (2026/12/22)"],
    dict(tipo="homicidio", lug="Paraje Río Escondido, San Pedro Pochutla (resumen)", cuando="Mar 22-dic (ruta) · tarde (resumen)", vic="<b>1 hombre muerto</b>, excandidato a la alcaldía (titulares) · <b>1 mujer herida</b>, su esposa (titular), grave (resumen)", agr=NI, modus="<b>Ataque a tiros</b> (titular) contra el vehículo en que viajaban (resumen)", armas=AF, aut="Vicefiscalía de la Costa (citada por medios); sin comunicado leído", rsv="hora por resumen"),
    N=1, R=7, mu=1, he=1, impacto="grande", nac="El Universal (sin fecha en la ruta)", campo=HR, desl="Sin ficha previa.")
add("coat", "rojo", MEX, "Coatepec Harinas (Piedras Anchas)", D22, "martes 22, por ruta; hora de la quema no fijada", RUTA22,
    "ESTADO DE MÉXICO · COATEPEC HARINAS — INCENDIAN DIEZ TAXIS Y BLOQUEAN CAMINOS TRAS LA DETENCIÓN DE 27 PERSONAS",
    "Coatepec Harinas · Piedras Anchas" + PR, "martes 22-DIC, por ruta (Radio Fórmula 20261222-0067: «Incendian 10 taxis en el Edomex tras la detención de 27 supuestos ‘halcones’; no hay lesionados»; Infobae 2026/12/22)",
    ["hora no fijada", AP, RET], "<b>10 taxis incendiados</b>, por titulares; sin lesionados · los detenidos van en ficha propia (@coatdet@)",
    "<b>10 taxis incendiados</b> y bloqueos; sin lesionados", ["Radio Fórmula (20261222)", "Infobae (2026/12/22)", "El Financiero (2026/12/22)", "El Heraldo Edomex (2026/12/22)"],
    dict(tipo="vehiculos", lug="Piedras Anchas, Coatepec Harinas (resumen)", cuando="Mar 22-dic (ruta) · hora no fijada", vic="Sin lesionados (titular)", agr="Pobladores, según medios · ver detención (@coatdet@)", modus="<b>Quema de 10 taxis y bloqueos</b> (titulares), que pobladores atribuían a informantes de un grupo criminal (titular)", aut="Secretaría de Seguridad del Estado de México (citada por medios); sin comunicado leído", rsv="hora; autoría de la quema"),
    N=6, R=4, impacto="grande", nac="El Universal · Milenio · Infobae · El Financiero", campo="hora de la quema no fijada; ningún comunicado leído", desl="Sin ficha previa.")
add("coyo", "rojo", CMX, "Coyoacán (col. Adolfo Ruiz Cortines)", D22, "martes 22, por ruta; hora no publicada", RUTA22,
    "CIUDAD DE MÉXICO · COYOACÁN — RIÑA VECINAL A BALAZOS: UN MUERTO Y DOS HERIDOS",
    "Coyoacán · <code>COL. ADOLFO RUIZ CORTINES</code>, por titulares", "martes 22-DIC, por ruta (La Razón 2026/12/22: «Balacera por riña entre vecinos deja un muerto y dos heridos en Santa Úrsula, Coyoacán»; adn40 2026-12-22)",
    ["hora no publicada", AP, RET], "<b>1 hombre muerto y 2 heridos</b>, por titulares · la detención va en ficha propia (@coyodet@)",
    "<b>1 hombre muerto y 2 heridos</b>", ["La Razón (2026/12/22)", "adn40 (2026-12-22)", "Cúspide México (2026/12/22)"],
    dict(tipo="homicidio", lug="Col. Adolfo Ruiz Cortines, Coyoacán (titulares)", cuando="Mar 22-dic (ruta) · hora no publicada", vic="<b>1 hombre muerto</b> y <b>2 personas heridas</b> (titulares); edad contradicha", agr="Ver detención (@coyodet@)", modus="<b>Riña vecinal con disparos</b> (titulares)", armas=AF, aut="SSC CDMX (citada por medios); sin comunicado leído", rsv="hora no publicada"),
    N=4, R=4, mu=1, he=2, impacto="mediano", nac="La Razón · adn40 · Excélsior · N+", campo="hora no publicada; ningún comunicado leído", desl="Sin ficha previa.")
add("mont", "rojo", SIN, "Mazatlán (col. Montuosa)", D22, "martes 22, por ruta; ~12:00 a 12:30 de Sinaloa, ~13:00 a 13:30 CDMX (solo por resumen)", RUTA22,
    "SINALOA · MAZATLÁN — ASESINAN A UN REPARTIDOR EN LA COLONIA MONTUOSA; HAY OTRO HERIDO",
    "Mazatlán · <code>COL. MONTUOSA</code>, por titular", "martes 22-DIC, por ruta (Línea Directa 2026-12-22: «Asesinan a repartidor de comida en la colonia Montuosa, en Mazatlán; hay otro herido»; Los Noticieristas 2026/12/22)",
    ["~12:00 a 12:30 de Sinaloa, ~13:00 a 13:30 CDMX" + PR, AP, RET], "<b>1 hombre muerto y 1 herido</b>, por titulares", "<b>1 repartidor muerto y 1 hombre herido</b>", ["Línea Directa (2026-12-22)", "Los Noticieristas (2026/12/22)"],
    dict(tipo="homicidio", lug="Col. Montuosa, Mazatlán (titular)", cuando="Mar 22-dic (ruta) · ~12:00 a 12:30 local, ~13:00 a 13:30 CDMX (resumen)", vic="<b>1 repartidor de comida muerto</b> y <b>1 hombre herido</b> (titulares)", agr=NI, modus="<b>Ataque a balazos</b> (titular)", armas=AF, rsv="hora por resumen"),
    R=4, mu=1, he=1, impacto="mediano", campo=HR, desl="Sin ficha previa.")
add("pulm", "rojo", SIN, "Mazatlán (av. del Mar)", D22, "martes 22, por ruta; tarde (solo por resumen)", RUTA22,
    "SINALOA · MAZATLÁN — MATAN A UN CONDUCTOR DE PULMONÍA EN EL MALECÓN Y HIEREN A UNA MUJER",
    "Mazatlán · <code>AVENIDA DEL MAR</code>, por titular", "martes 22-DIC, por ruta (Línea Directa 2026-12-22: «Asesinan a balazos a pulmonero y lesionan a pasajera en la avenida del Mar en Mazatlán»; Luz Noticias 2026-12-22)",
    ["tarde" + PR, AP, RET], "<b>1 hombre muerto y 1 mujer herida</b>, por titulares", "<b>1 conductor de transporte turístico muerto y 1 mujer herida</b>", ["Línea Directa (2026-12-22)", "Los Noticieristas (2026/12/22)", "Luz Noticias (2026-12-22)"],
    dict(tipo="homicidio", lug="Malecón, avenida del Mar, Mazatlán (titulares)", cuando="Mar 22-dic (ruta) · tarde (resumen)", vic="<b>1 conductor de pulmonía muerto</b> y <b>1 mujer herida</b> (titulares); pasajera o persona ajena, contradicho", agr="En motocicleta (titular) · sin detenidos publicados", modus="<b>Ataque a balazos en zona turística</b> (titulares)", armas=AF, rsv="hora por resumen"),
    N=1, R=6, mu=1, he=1, impacto="mediano", nac="El Universal (sin fecha en la ruta)", campo=HR, desl="Sin ficha previa.")
add("nanc", "rojo", VER, "Nanchital", D22, "martes 22, por ruta; madrugada (solo por resumen; anterior a la apertura)", RUTA22,
    "VERACRUZ · NANCHITAL — ASESINAN A DOS JUBILADOS DE PEMEX; REPORTAN USO DE EXPLOSIVO",
    "Nanchital", "martes 22-DIC, por ruta (Imagen del Golfo 20261222-0063: «Nanchital: Mueren jubilados de Pemex tras ataque con explosivos»; Golpe Político 2026/12/22: «Asesinaron a balazos a dos jubilados de Pemex en Nanchital»)",
    ["madrugada" + PR + ": anterior a la apertura", AP, RET], "<b>2 hombres muertos</b>, por titulares", "<b>2 jubilados de Pemex muertos</b>; reportan explosivo", ["Imagen del Golfo (20261222)", "Golpe Político (2026/12/22)", "La Silla Rota (2026/12/22)", "Plumas Libres (2026/12/22)"],
    dict(tipo="homicidio", lug="Nanchital (titulares); colonia contradicha (resumen)", cuando="Mar 22-dic (ruta) · madrugada (resumen)", vic="<b>2 hombres muertos</b>, jubilados de Pemex (titulares)", agr=NI, modus="<b>Ataque a balazos</b>, con lanzamiento de un explosivo (titulares)", armas="Arma de fuego y artefacto explosivo (titulares), sin autoridad que lo confirme", aut="FGE Veracruz (citada por medios); sin comunicado leído", rsv="hora previa, por resumen"),
    N=3, R=10, mu=2, impacto="grande", nac="La Silla Rota · Milenio · N+", campo="hora solo por resumen y anterior a la apertura; explosivo sin autoridad que lo confirme", desl="Sin ficha previa. Un lesionado y un negocio baleado (Plumas Libres): solo en ese titular; no se suman.")
add("acam", "rojo", GUA, "Acámbaro", D22, "publicado el martes 22, por ruta; noche del lunes 21 (solo por resumen; anterior a la apertura)", P22,
    "GUANAJUATO · ACÁMBARO — TRES MUERTOS EN UNA VIVIENDA; SEÑALAN A UN FAMILIAR",
    "Acámbaro", "publicado el martes 22-DIC, por ruta (El Mañana 2026/12/22: «Masacre en Guanajuato: Hombre mata a balazos a sus padres y esposa»; Proyecto Puente 2026/12/22)",
    ["~23:00 del lunes 21" + PR + ": anterior a la apertura", RETD], "<b>3 personas muertas</b>, por titulares", "<b>3 muertos</b>: los padres y la esposa del presunto agresor", ["El Mañana (2026/12/22)", "Debate (20261222)", "Proyecto Puente (2026/12/22)", "El Otro Enfoque (2026/12/22)"],
    dict(tipo="homicidio", lug="Vivienda, col. Velasco Ibarra, Acámbaro (titular)", cuando="Publicado el mar 22-dic (ruta) · ~23:00 del lun 21 (resumen)", vic="<b>3 personas muertas</b>: padre, madre y esposa del presunto agresor (titulares)", agr="Un familiar, prófugo en motocicleta (titular) · sin detenidos publicados", modus="<b>Homicidio múltiple en el ámbito familiar</b>, a balazos (titulares)", armas=AF, aut="FGE Guanajuato (citada por medios); sin comunicado leído", rsv="hora previa, por resumen"),
    N=1, R=8, mu=3, impacto="grande", nac="El Universal (sin fecha en la ruta)", campo="día y hora solo por resumen, anteriores a la apertura; ningún comunicado leído", desl="Sin ficha previa. Móvil contradicho: discusión familiar o robo.")
# ======================= AMARILLOS
add("juxt", "amarillo", OA, "Santiago Juxtlahuaca (La Sabana Copala)", D22, "martes 22, por ruta; mañana (solo por resumen)", RUTA22,
    "OAXACA · SANTIAGO JUXTLAHUACA — ASESINAN A UN DIRIGENTE O EXDIRIGENTE TRIQUI DE LA UBISORT",
    "Santiago Juxtlahuaca · La Sabana Copala" + PR, "martes 22-DIC, por ruta (La Silla Rota 2026/12/22, nota 542843); Quadratín, sin fecha en la ruta: «Reportan asesinato de líder triqui de la Ubisort en Juxtlahuaca»",
    ["mañana" + PR, AP, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 dirigente o exdirigente triqui muerto</b> a balazos", ["La Silla Rota (2026/12/22)"],
    dict(tipo="homicidio", lug="La Sabana Copala, Juxtlahuaca (resumen)", cuando="Mar 22-dic (ruta) · mañana (resumen)", vic="<b>1 hombre muerto</b>, dirigente o exdirigente de la UBISORT (titulares)", agr=NI, modus="<b>Ataque a balazos</b> al salir de su domicilio (titular)", armas=AF, rsv="hora; cargo de la víctima"),
    N=2, R=5, mu=1, impacto="mediano", nac="La Silla Rota · Milenio", campo="hora solo por resumen; cargo contradicho; ninguna fuente institucional", desl="Sin ficha previa. Si se acredita que era persona defensora, pasa a rojo.")
add("gley", "amarillo", SIN, "Culiacán (col. Gabriel Leyva)", D22, "martes 22, por ruta; ~15:30 de Sinaloa, ~16:30 CDMX (solo por resumen)", RUTA22,
    "SINALOA · CULIACÁN — ASESINAN A UN REPARTIDOR EN LA COLONIA GABRIEL LEYVA",
    "Culiacán · <code>COL. GABRIEL LEYVA</code>, por titulares", "martes 22-DIC, por ruta (Los Noticieristas 2026/12/22: «Identifican a joven ejecutado en la colonia Gabriel Leyva de Culiacán»)",
    ["~15:30 de Sinaloa, ~16:30 CDMX" + PR, AP, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 repartidor muerto</b> a balazos", ["Los Noticieristas (2026/12/22)"],
    dict(tipo="homicidio", lug="Col. Gabriel Leyva, Culiacán (titulares)", cuando="Mar 22-dic (ruta) · ~15:30 local, ~16:30 CDMX (resumen)", vic="<b>1 repartidor muerto</b> (titular); 26 años (resumen)", agr="En motocicleta (resumen) · sin detenidos publicados", modus="<b>Homicidio a balazos</b> (titular)", armas=AF, rsv="hora por resumen"),
    R=2, mu=1, campo=HR, desl="ARG-161-016 (Gabriel Leyva, Mazatlán): otro hecho.")
add("gam", "amarillo", CMX, "Gustavo A. Madero (Calzada de Guadalupe)", D22, "martes 22, por ruta; poco después de las 18:00 (solo por resumen)", RUTA22,
    "CIUDAD DE MÉXICO · GUSTAVO A. MADERO — ASESINAN A UN COMERCIANTE EN CALZADA DE GUADALUPE",
    "Gustavo A. Madero · <code>CALZADA DE GUADALUPE</code>, por titulares", "martes 22-DIC, por ruta (El Heraldo de México 2026/12/22: «Motociclistas asesinan a balazos a hombre en Calzada de Guadalupe»; La Jornada 2026/12/23)",
    ["poco después de las 18:00" + PR, AP, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 comerciante muerto</b> a balazos", ["El Heraldo de México (2026/12/22)", "La Jornada (2026/12/23)"],
    dict(tipo="homicidio", lug="Calzada de Guadalupe, Gustavo A. Madero (titulares)", cuando="Mar 22-dic (ruta) · poco después de las 18:00 (resumen)", vic="<b>1 hombre muerto</b>, comerciante (titular); edad contradicha (resumen)", agr="En motocicleta (titular) · sin detenidos publicados", modus="<b>Ataque directo desde una motocicleta</b> (titular)", armas=AF, rsv="hora por resumen"),
    N=4, R=1, mu=1, nac="El Heraldo de México · La Jornada · Milenio · N+", campo=HR, desl="Sin ficha previa. Hombre de 62 años en la misma alcaldía (Quadratín, sin fecha): otra edad; sin arbitrar.")
add("silao", "amarillo", GUA, "Silao (col. Santa Clara de Marines)", D22, "publicado el martes 22, por ruta; ~17:00 (solo por resumen)", P22,
    "GUANAJUATO · SILAO — UN HOMBRE MUERTO EN UN ATAQUE A BALAZOS EN SANTA CLARA DE MARINES",
    "Silao · <code>COL. SANTA CLARA DE MARINES</code>, por titular", "publicado el martes 22-DIC, por ruta (AM 2026/12/22: «Ataque a balazos en Silao deja un hombre muerto en colonia Santa Clara de Marines»)",
    ["~17:00" + PR, AP, RET], "<b>1 hombre muerto</b>, por titular", "<b>1 hombre muerto</b> a balazos", ["AM (2026/12/22)"],
    dict(tipo="homicidio", lug="Col. Santa Clara de Marines, Silao (titular)", cuando="Publicado el mar 22-dic (ruta) · ~17:00 (resumen)", vic="<b>1 hombre muerto</b> (titular)", agr="Dos, en motocicleta (resumen) · sin detenidos publicados", modus="<b>Ataque a balazos</b> (titular)", armas=AF, rsv="fuente única; hora por resumen"),
    R=1, mu=1, conf="★★☆☆☆", campo="un solo medio; hora solo por resumen", desl="Sin ficha previa. FUENTE ÚNICA.")
add("oluta", "amarillo", VER, "Oluta (Barrio Tercero)", D22, "publicado el martes 22, por ruta; hora no publicada", P22,
    "VERACRUZ · OLUTA — ASESINAN A UN HOMBRE DENTRO DE UNA CUARTERÍA",
    "Oluta · cuartería, por titulares", "publicado el martes 22-DIC, por ruta (Diario del Istmo 20261222-0032: «Asesinan a balazos a un hombre en una cuartería de Oluta»; Imagen de Veracruz 20261222-0086)",
    ["hora no publicada", AP, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> en una cuartería", ["Diario del Istmo (20261222)", "Imagen de Veracruz (20261222)"],
    dict(tipo="homicidio", lug="Cuartería en Oluta (titulares); Barrio Tercero (resumen)", cuando="Publicado el mar 22-dic (ruta) · hora no publicada", vic="<b>1 hombre muerto</b> (titulares)", agr=NI, modus="<b>Homicidio a balazos en un cuarto de renta</b> (titulares)", armas=AF, rsv="hora no publicada"),
    R=3, mu=1, campo="hora no publicada; ninguna fuente institucional", desl="Sin ficha previa.")
add("carm", "amarillo", CAM, "Carmen (Ciudad del Carmen, col. Aviación)", D22, "publicado el martes 22, por ruta; primeras horas del día (solo por resumen; anterior a la apertura)", P22,
    "CAMPECHE · CIUDAD DEL CARMEN — ASESINAN A UN TRABAJADOR DE UN AUTOLAVADO",
    "Ciudad del Carmen · <code>COL. AVIACIÓN</code>, por ruta", "publicado el martes 22-DIC, por ruta (Por Esto 2026/12/22: asesinan a un trabajador de un autolavado de la colonia Aviación, según la ruta)",
    ["primeras horas del día" + PR + ": anterior a la apertura", AP, RET], "<b>1 hombre muerto</b>, por ruta", "<b>1 trabajador de autolavado muerto</b>", ["Por Esto (2026/12/22)"],
    dict(tipo="homicidio", lug="Autolavado, col. Aviación, Ciudad del Carmen (ruta)", cuando="Publicado el mar 22-dic (ruta) · primeras horas (resumen)", vic="<b>1 trabajador muerto</b> (ruta)", agr=NI, modus="<b>Homicidio en un autolavado</b> (ruta), presunta riña (titular)", armas="Arma blanca (titular)", rsv="hora previa, por resumen"),
    R=2, mu=1, campo="hora solo por resumen y anterior a la apertura; ninguna fuente institucional", desl="Sin ficha previa. La identidad del caso entre los dos medios consta por resumen.")
add("cela", "amarillo", GUA, "Celaya (Nororiente y Crespo)", D22, "publicado el martes 22, por ruta; lunes 21, ~17:50 (solo por resumen; anterior a la apertura)", P22,
    "GUANAJUATO · CELAYA — DOS ATAQUES ARMADOS DEJAN DOS HOMBRES HERIDOS",
    "Celaya · eje Nororiente y Crespo" + PR, "publicado el martes 22-DIC, por ruta (AM 2026/12/22: «Ataques armados en Celaya dejan dos hombres heridos; no hay detenidos»)",
    ["lunes 21, ~17:50" + PR + ": anterior a la apertura", AP, RET], "<b>2 hombres heridos</b>, por titular; otro titular da 3 (1 + 2)", "Dos ataques: <b>2 heridos</b>, o 3 según otro titular", ["AM (2026/12/22)", "Noticieros en Línea (2026/dec/22)"],
    dict(tipo="agresion", lug="Eje Nororiente y Crespo, Celaya (resumen)", cuando="Publicado el mar 22-dic (ruta) · lun 21, ~17:50 (resumen)", vic="<b>2 hombres heridos</b> (titular); 3, según otro titular", agr="Sin detenidos (titular)", modus="<b>Dos ataques armados</b> (titular), casi simultáneos (resumen)", armas=AF, rsv="hora previa; heridos contradichos"),
    R=3, he=2, campo="heridos contradichos; día y hora solo por resumen, anteriores a la apertura", desl="Sin ficha previa. Dos ataques en una sola ficha: el saldo se publica junto.")
add("zdor", "amarillo", SIN, "Mazatlán (Zona Dorada)", D22, "publicado el martes 22, por ruta; noche (solo por resumen)", P22,
    "SINALOA · MAZATLÁN — BALEAN A UN HOMBRE CANADIENSE EN LA ZONA DORADA",
    "Mazatlán · <code>ZONA DORADA</code>, por titular", "publicado el martes 22-DIC, por ruta (Luz Noticias 2026-12-22: «Balean a canadiense en plaza de restaurantes en plena Zona Dorada de Mazatlán», según la ruta)",
    ["noche" + PR, AP, RET], "<b>1 hombre herido</b>, por titulares", "<b>1 hombre extranjero herido</b> en una plaza de restaurantes", ["Luz Noticias (2026-12-22)", "Los Noticieristas (2026/12/22)"],
    dict(tipo="agresion", lug="Plaza de restaurantes, Zona Dorada, Mazatlán (ruta)", cuando="Publicado el mar 22-dic (ruta) · noche (resumen)", vic="<b>1 hombre canadiense herido</b> (ruta); estado no publicado", agr=NI, modus="<b>Disparos en zona turística</b> (titulares), durante una riña (titular)", armas=AF, rsv="hora por resumen"),
    R=2, he=1, impacto="mediano", campo=HR, desl="Sin ficha previa.")
add("pres", "amarillo", BCN, "Tijuana (Infonavit Presidentes)", D22, "publicado el martes 22, por ruta; ~18:30 de Tijuana, ~20:30 CDMX (solo por resumen)", P22,
    "BAJA CALIFORNIA · TIJUANA — ATAQUE ARMADO DEJA HERIDO A UN JOVEN DE 18 AÑOS",
    "Tijuana · <code>INFONAVIT PRESIDENTES</code>, por titulares", "publicado el martes 22-DIC, por ruta (El Imparcial 2026/12/22: «Ataque armado deja a joven de 18 años herido en Infonavit Presidentes»; Periodismo Negro 2026/12/23)",
    ["~18:30 de Tijuana, ~20:30 CDMX" + PR, AP, RET], "<b>1 hombre herido</b>, por titulares", "<b>1 joven de 18 años herido</b>", ["El Imparcial (2026/12/22)", "Periodismo Negro (2026/12/23)"],
    dict(tipo="agresion", lug="Infonavit Presidentes, Tijuana (titulares)", cuando="Publicado el mar 22-dic (ruta) · ~18:30 local, ~20:30 CDMX (resumen)", vic="<b>1 joven de 18 años herido</b> (titulares)", agr=NI, modus="<b>Ataque armado</b> (titulares)", armas=AF, rsv="hora por resumen"),
    R=3, he=1, campo=HR, desl="Sin ficha previa.")
add("cant", "amarillo", SIN, "Culiacán", D22, "martes 22, por ruta; noche, 20:00 o 21:26 de Sinaloa, 21:00 o 22:26 CDMX (solo por resumen)", RUTA22,
    "SINALOA · CULIACÁN — BALEAN AL CANTANTE DE UNA AGRUPACIÓN NORTEÑA",
    "Culiacán", "martes 22-DIC, por ruta (Los Noticieristas 2026/12/22, nota 167129; El Heraldo de México 2026/12/23)",
    ["20:00 o 21:26 de Sinaloa, 21:00 o 22:26 CDMX" + PR, AP, RET], "<b>1 hombre herido</b>, por titulares", "<b>1 cantante herido</b> de bala", ["Los Noticieristas (2026/12/22)", "El Heraldo de México (2026/12/23)"],
    dict(tipo="agresion", lug="Culiacán (titulares); col. 6 de Enero (resumen)", cuando="Mar 22-dic (ruta) · 20:00 o 21:26 local, 21:00 o 22:26 CDMX (resumen)", vic="<b>1 cantante de música norteña herido</b> (titulares)", agr=NI, modus="<b>Ataque a balazos</b> (titulares)", armas=AF, rsv="hora por resumen, contradicha"),
    N=2, R=2, he=1, nac="El Heraldo de México · N+", campo="hora solo por resumen, con dos versiones; ninguna fuente institucional", desl="Sin ficha previa.")
# ======================= VERDES
add("coatdet", "verde", MEX, "Coatepec Harinas", D22, "martes 22, por ruta; madrugada (solo por resumen; anterior a la apertura)", RUTA22,
    "ESTADO DE MÉXICO · COATEPEC HARINAS — VEINTISIETE DETENIDOS POR PRESUNTA EXTORSIÓN Y HALCONEO",
    "Coatepec Harinas", "martes 22-DIC, por ruta (Infobae 2026/12/22: «Detención de 27 personas por extorsión y halconeo termina con narcobloqueos en Coatepec», según la ruta; Radio Fórmula 20261222-0067)",
    ["madrugada" + PR + ": anterior a la apertura", AP, RET], "<b>27 detenidos</b>, por titulares · sin comunicado leído: fuera del total de detenidos", "<b>27 detenidos</b>, por titulares", ["Infobae (2026/12/22)", "Radio Fórmula (20261222)", "El Financiero (2026/12/22)"],
    dict(tipo="detencion", lug="Coatepec Harinas (titulares)", cuando="Mar 22-dic (ruta) · madrugada (resumen)", agr="<b>27 detenidos</b>, presuntos informantes de «La Familia Michoacana» (titular); entre ellos, taxistas (resumen)", modus="<b>Presunta extorsión y halconeo</b> (titulares)", aut="Secretaría de Seguridad del Estado de México (citada por medios); sin comunicado leído", rsv="hora previa, por resumen"),
    N=6, R=4, impacto="grande", nac="El Universal · Milenio · Infobae · El Financiero", campo="hora solo por resumen y anterior a la apertura; ningún comunicado leído", desl="Mismo caso que @coat@: dos eventos, dos fichas.")
add("coyodet", "verde", CMX, "Coyoacán", D22, "martes 22, por ruta; hora no publicada", RUTA22,
    "CIUDAD DE MÉXICO · COYOACÁN — DETENIDOS POR LA RIÑA A BALAZOS: UNO O DOS, SEGÚN EL MEDIO",
    "Coyoacán", "martes 22-DIC, por ruta (La Razón 2026/12/22); Excélsior, sin fecha en la ruta: «Riña vecinal en Coyoacán deja un muerto, dos heridos y un detenido»; El Clarín: «dos detenidos»",
    ["hora no publicada", AP, RET], "<b>1 o 2 detenidos</b>, contradicho entre titulares · sin comunicado leído: fuera del total de detenidos", "<b>1 o 2 detenidos</b>, según el titular", ["La Razón (2026/12/22)"],
    dict(tipo="detencion", lug="Coyoacán (titulares)", cuando="Mar 22-dic (ruta) · hora no publicada", vic="Ver el homicidio (@coyo@)", agr="<b>1 o 2 detenidos</b> (titulares contradichos)", modus="<b>Detención tras un homicidio</b> (titulares)", aut="SSC CDMX (citada por medios); sin comunicado leído", rsv="número de detenidos contradicho"),
    N=2, R=2, nac="La Razón · Excélsior", campo="número de detenidos contradicho; hora no publicada; ningún comunicado leído", desl="Mismo caso que @coyo@: dos eventos, dos fichas.")
add("mixt", "verde", OA, "Región Mixteca (municipio no publicado)", D22, "boletín del martes 22, 08:28; día de la detención no publicado", P22,
    "OAXACA · MIXTECA — DETIENEN A UN PRÓFUGO BUSCADO POR HOMICIDIO EN ESTADOS UNIDOS",
    "Región Mixteca", "boletín FGEO 3,097, 22-DIC 08:28 (leído)", [RETP], "<b>1 detenido</b>, prófugo desde 2020", "<b>1 detenido</b>, buscado por homicidio en Washington", ["portal.fgeo.gob.mx, boletín 3,097, 22-dic 08:28 (leído)"],
    dict(tipo="detencion", lug="Región Mixteca (boletín); municipio no publicado", cuando="Boletín del mar 22-dic 08:28 · día no publicado", agr="<b>1 detenido</b>, prófugo desde 2020 (boletín)", modus="<b>Homicidio involuntario en primer grado</b> en el estado de Washington (boletín)", aut="FGEO · SSPC/INTERPOL · U.S. Marshals (boletín)", rsv="día y municipio no publicados"),
    I=1, N=1, R=2, conf="★★★★☆", nac="24 Horas (sin fecha en la ruta)", inst="FGEO (leído)", campo=NODIA + "; municipio no publicado", desl="Sin ficha previa.")
add("jica", "verde", OA, "San Pedro Jicayán (La Chuparrosa)", D22, "boletín del martes 22, 11:39; día de la detención no publicado", P22,
    "OAXACA · SAN PEDRO JICAYÁN — APREHENDEN A UN HOMBRE POR LESIONES CON ESCOPETA CONTRA UNA MUJER",
    "San Pedro Jicayán", "boletín FGEO 3,098, 22-DIC 11:39 (leído)", [RETP], "<b>1 detenido</b> por orden de aprehensión · hecho del 18-may-2024", "<b>1 detenido</b> por lesiones calificadas", ["portal.fgeo.gob.mx, boletín 3,098, 22-dic 11:39 (leído)"],
    dict(tipo="detencion", lug="La Chuparrosa, San Pedro Jicayán (boletín)", cuando="Boletín del mar 22-dic 11:39 · día no publicado", vic="1 mujer lesionada el 18-may-2024 (boletín); fuera del corte", agr="<b>1 detenido</b> (boletín)", modus="<b>Lesiones calificadas con ventaja</b> (boletín)", armas="Escopeta (boletín), en el hecho de 2024", aut="FGEO · Agencia Estatal de Investigaciones (boletín)", rsv="día de detención no publicado"),
    I=1, inst="FGEO (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa.")
add("etla", "verde", OA, "San Agustín Etla", D22, "boletín del martes 22, 17:30; día de la detención no publicado", P22,
    "OAXACA · SAN AGUSTÍN ETLA — APREHENDEN A UN HOMBRE POR VIOLACIÓN AGRAVADA CONTRA UN MENOR",
    "San Agustín Etla", "boletín FGEO 3,099, 22-DIC 17:30 (leído)", [RETP], "<b>1 detenido</b> por orden de aprehensión · hechos desde septiembre de 2008", "<b>1 detenido</b> por violación agravada contra un menor", ["portal.fgeo.gob.mx, boletín 3,099, 22-dic 17:30 (leído)"],
    dict(tipo="detencion", lug="San Agustín Etla, Valles Centrales (boletín)", cuando="Boletín del mar 22-dic 17:30 · día no publicado", vic="1 menor de edad (boletín); hechos desde 2008, fuera del corte", agr="<b>1 detenido</b> (boletín)", modus="<b>Equiparado a la violación agravada y abuso sexual agravado</b> (boletín)", aut="FGEO · Agencia Estatal de Investigaciones (boletín)", rsv="día de detención no publicado"),
    I=1, inst="FGEO (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa.")
add("ciga", "verde", MIC, "Lázaro Cárdenas (aduana)", D22, "comunicado del martes 22, 17:48; día del aseguramiento no publicado", P22,
    "MICHOACÁN · LÁZARO CÁRDENAS — ASEGURAN 8.29 MILLONES DE CIGARROS PRESUNTAMENTE APÓCRIFOS EN LA ADUANA",
    "Lázaro Cárdenas, aduana", "comunicado conjunto Marina, ANAM, FGR y SSPC, 22-DIC 17:48 (leído)", [RETP], "<b>8,290,000 cigarros</b> en 829 bultos; contenedor procedente de Camboya · detenidos: no menciona", "<b>8,290,000 cigarros</b> presuntamente apócrifos", ["gob.mx/sspc, 22-dic 17:48 (leído)", "Línea Directa (2026-12-22)", "ABC Noticias (2026/12/22)"],
    dict(tipo="contrabando", lug="Aduana de Lázaro Cárdenas (comunicado)", cuando="Comunicado del mar 22-dic 17:48 · día no publicado", agr="No menciona detenidos (comunicado)", modus="<b>Contrabando en contenedor</b> procedente de Camboya: 829 bultos (comunicado)", aut="Marina · ANAM · FGR · SSPC (comunicado)", rsv="día del aseguramiento no publicado"),
    I=1, R=2, impacto="mediano", inst="SSPC · Marina · ANAM · FGR (leído)", campo="día del aseguramiento no publicado; sin medio nacional", desl="Sin ficha previa.")

def ref(s):  # @clave@ → ARG-ID
    return re.sub(r"@(\w+)@", lambda m: K[m.group(1)], s)
for _e in E:  # las fichas se citan entre sí: se resuelven aquí para que el JS no lleve claves
    for _k in ("hecho", "desl", "panel"): _e[_k] = ref(_e[_k])
    for _k in _e["F"]: _e["F"][_k] = ref(_e["F"][_k])

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana (hora del propio portal).
def sj(n, com, mun, delito, pena, multa, rep, tipo):
    return dict(id=f"ARG-{NUM}-SEN-{n:03d}", fis=f"Fiscalía de Jalisco · comunicado {com} (leído)", ent="Jalisco · " + mun, delito=delito, n=1, pena=pena, multa=multa, rep=rep, tipo=tipo, firme="no informada")
AB = "Condenatoria, procedimiento abreviado"
SEN = [
 sj(1, "2357, 22-dic 10:03", "San Pedro Tlaquepaque", "Robo calificado a una tienda, col. San Francisco (17-may-2024)", "4 años y 6 meses", "1,629 pesos", "2,050 pesos, cubierta", AB),
 sj(2, "2357, 22-dic 10:03", "Guadalajara", "Robo calificado a un comercio, col. Jardines del Sur (30-jul-2025)", "4 años", "1,471 pesos", "no fijada a la empresa; 3,000 pesos a cada una de 2 personas por afectación psicológica", AB),
 sj(3, "2357, 22-dic 10:03", "San Pedro Tlaquepaque", "Robo calificado a una tienda, col. Lomas de San Pedrito (19-abr-2025)", "4 años, 9 meses y 18 días", "1,810 pesos", "9,023 pesos", AB),
 sj(4, "2358, 22-dic 10:48", "Zapopan", "Robo calificado de una camioneta, con navaja (5-jun-2020)", "7 años, 2 meses y 12 días", "4,170 pesos", "derechos a salvo para ejecución", AB),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (4, 4)
_p = [(4, 6, 0), (4, 0, 0), (4, 9, 18), (7, 2, 12)]
_d = sum(d for *_, d in _p); _m = sum(m for _, m, _ in _p) + _d // 30; PENA = (sum(a for a, *_ in _p) + _m // 12, _m % 12, _d % 30)
assert PENA == (20, 6, 0), PENA
MULTA, REPAR = 1629 + 1471 + 1810 + 4170, 2050 + 9023
PEND = ": <code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code>"
SENMED = [("Sinaloa · autoridad no vista en titular", "Secuestro, Ahome", "5 (titular)", "270 años en conjunto (titular); 54 cada uno (resumen)", "Línea Directa 2026-12-21 (1754191) y otros dos medios; ya consta en ARGOS 177 y 178, sin boletín localizado" + PEND),
          ("Sinaloa · FGR (titular)", "Armas y droga, Dautillos, Navolato", "4 (titular)", "hasta 19 años y 2 meses (resumen)", "Línea Directa 2026-12-21 (1754374); anterior a la ventana" + PEND),
          ("Quintana Roo · FGR (resumen)", "Armas y droga, Cancún", "1 (titular)", "11 años (titular)", "Noticaribe 2026/12/21; anterior a la ventana" + PEND),
          ("Zacatecas · FGR (titular)", "Portación de fusiles, Jalpa", "2 (titular)", "10 años (titular)", "Express Zacatecas e Imagen de Zacatecas, sin fecha en la ruta" + PEND)]

R = [
 dict(id="ARG-179-REC-001", estado="MX-GRO", region="Sureste", fecha="2026-12-21", hora="madrugada del lunes 21 (solo por resumen); operativo nocturno, por titular", orig="ARGOS 177", col_orig="rojo", mu=1, he=0, cu=0,
  ent="Guerrero", mun="Acapulco (penal de Las Cruces)", dia="LUN 21-DIC, POR RUTA",
  fecha_txt="madrugada del lunes 21: ventana de ARGOS 177",
  title="GUERRERO · ACAPULCO — MOTÍN E INCENDIO EN EL PENAL DE LAS CRUCES: UN INTERNO MUERTO Y DOS FUGADOS",
  hecho="<code>VENTANA DE ORIGEN: ARGOS 177</code> · Acapulco · penal de Las Cruces · Zócalo, sin fecha en la ruta: «Operativo nocturno desata motín e incendio en penal de Acapulco»; La Razón 2026/12/21: «Reportan motín tras requisa en penal de Las Cruces» · <b>1 interno muerto y 2 fugados</b>, por titulares · heridos: 18, 28 o 32, contradicho entre titulares · no entra en los totales de este corte",
  panel="<b>1 interno muerto y 2 fugados</b>; 18, 28 o 32 heridos, según el titular", inst=SB, nac="La Razón · Proceso · Excélsior · Milenio",
  conf="★★★☆☆", campo="hora exacta no publicada; heridos contradichos; ningún comunicado leído", I=0, N=5, R=11, A=0,
  fechadas=["La Razón (2026/12/21)", "Línea Directa (2026-12-21)", "Proceso (2026/12/21)", "Quinto Poder (2026/12/21)"], estatus="Parcialmente corroborado",
  desl="No figura en ARGOS 177 ni en 178. El gobierno estatal habla de requisa.",
  F=dict(tipo="motin", lug="Penal de Las Cruces, Acapulco (titulares)", cuando="Lun 21-dic (ruta) · operativo nocturno (titular); ~03:00 (resumen)", vic="<b>1 interno muerto</b> (titulares) · heridos: 18, 28 o 32 (titulares contradichos), en su mayoría personal de seguridad (resumen)", agr="Internos · <b>2 fugados</b> (titulares)", modus="<b>Motín e incendio</b> durante una requisa y el traslado de 18 internos (titulares)", aut="Fuerzas federales y estatales (titular) · SSP Guerrero (citada por medios)", rsv="hora exacta; heridos contradichos")),
]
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
ARM = []  # ninguna cifra de armamento de autoridad con el día dentro de la ventana
MED = [("@conc@", "Sinaloa", "Concordia (Mesillas)", "armas aseguradas, sin cifra (titular); <b>10 largas</b> y cartuchos sin cifra (resumen)", "Los Noticieristas 2026/12/22 (167132): «hay armas aseguradas»; ningún comunicado leído"),
       ("—", "Nuevo León", "Guadalupe", "<b>1 corta</b>, 1 cargador, 3 cartuchos; 3 detenidos (resumen)", "MVS 2026/12/22 (757770); día de la captura no publicado"),
       ("—", "Nuevo León", "Allende", "arma larga (titular), <b>1</b>; 1 detenido (resumen)", "MVS 2026/12/22 (757713); día de la captura no publicado")]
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
HORAS = 23 + 37 / 60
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
assert cnt == {"rojo": 11, "amarillo": 10, "verde": 6}, cnt
assert (MU, HE, CU) == (18, 13, 6), (MU, HE, CU)
assert len(ENT) == 12 and len(ENT_ROJO) == 9, (ENT, ENT_ROJO)
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-22" <= x["fecha"] <= "2026-12-23", x["id"]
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 08:12 del 22; si se confirma, pasa a ARGOS 178")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 08:12 del 22, pasa a ARGOS 178")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 08:12 del 22, pasa a ARGOS 178")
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
head = head.replace("<title>ARGOS 178 — Reporte Nacional de Seguridad — 2026-12-22</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE ZACATECAS LOS INDICIOS BALÍSTICOS, LOS VEHÍCULOS Y LA RUTA DE HUIDA DE TEPETONGO</b> (@tepe@).
      <br><b>2. SOLICITE A LA FISCALÍA DE GUERRERO LA IDENTIDAD DE LAS VÍCTIMAS DE EL PAPAYO Y EL SITIO DONDE FUERON PRIVADAS DE LA VIDA</b> (@papa@).
      <br><b>3. SOLICITE A DEFENSA EL PARTE DE MESILLAS: HORA, SALDO Y ARMAMENTO</b> (@conc@).
      <br><b>4. SOLICITE A LA FISCALÍA DE SINALOA EL COTEJO BALÍSTICO DE LOS ATAQUES CONTRA REPARTIDORES Y CHOFERES</b> (@mont@, @pulm@, @gley@).
      <br><b>5. SOLICITE A LAS FISCALÍAS DE MORELOS, VERACRUZ Y GUANAJUATO LA HORA OFICIAL DE CUERNAVACA, NANCHITAL Y ACÁMBARO</b> (@cuer@, @nanc@, @acam@).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], x["id"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in (D22, D23)}
DETF = {"mixt": 1, "jica": 1, "etla": 1}  # detenidos con comunicado o boletín leído en fichas sin renglón de armamento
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
assert (len(SR_AP), len(SR_D), len(SR_P)) == (20, 1, 4), (len(SR_AP), len(SR_D), len(SR_P))
RAP = sum(1 for e in SR_AP if e["color"] == "rojo")
DETP = sum(DETF.values())
RD = sum(1 for e in SR_D if e["color"] == "rojo")
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'

ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora · cálculo propio"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Sinaloa (3) · Guerrero · Zacatecas · Morelos · Oaxaca · Edomex · CDMX · Veracruz · Guanajuato"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (3) · Guanajuato (2) · Oaxaca · CDMX · Veracruz · Campeche · Baja California"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "Oaxaca (3) · Edomex · CDMX · Michoacán"),
 ptile("muertos", "Muertos por agresión", MU, "Acámbaro 3 · Cuernavaca 2 · Nanchital 2 · otros 11 hechos, 1 cada uno; abatidos y los 6 cuerpos, fuera; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Tepetongo 2 · Coyoacán 2 · Celaya 2 · otros 7 hechos, 1 cada uno; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Coyuca de Benítez; por titulares"),
 ptile("armas", "Armas aseguradas", ARMASV, "ninguna cifra de autoridad con día en la ventana"),
 ptile("detenidos", "Detenidos", DETVENT, "con boletín leído: Oaxaca 3 · aparte, solo por titulares: Coatepec Harinas 27 y Coyoacán 1 o 2; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, f"Jalisco 4, con comunicado leído · {NPERS} personas"),
 ptile("recup", "Recuperaciones", len(R), "motín en Acapulco, ventana de 177; fuera de totales"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
PREV = [byid0[K[k]] for k in ("cuer", "nanc", "acam", "carm", "cela")]  # hora por resumen anterior a la apertura
MA, HA, CA = sm(SR_AP, "mu"), sm(SR_AP, "he"), len([e for e in SR_AP if e["color"] == "amarillo"])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>22-dic 08:12 → 23-dic 07:49 CDMX</b> (<b>{DUR}</b>) · mar 22 (desde 08:12; 15 h 48) · mié 23 (hasta 07:49; 7 h 49) · por fecha asignada (del hecho o de la publicación): mar 22 <b>{DIA[D22]}</b> · mié 23 <b>{DIA[D23]}</b>; reparto, <b>cálculo propio</b> · madrugada del 23: <code>SIN RESULTADO INDEXADO EN VENTANA</code>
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
    <b>Sensibilidad de los totales</b> (cálculo propio): <b>Cuernavaca, Nanchital, Acámbaro, Ciudad del Carmen y Celaya</b> ({ids(PREV)}), y las detenciones de Coatepec Harinas (@coatdet@) son, por resumen, anteriores a la apertura; si se confirma, pasan a 178: hechos {len(E)} → {len(E) - 6}, rojos {cnt["rojo"]} → {cnt["rojo"] - 3}, amarillos {cnt["amarillo"]} → {cnt["amarillo"] - 2}, verdes {cnt["verde"]} → {cnt["verde"] - 1}, muertos {MU} → {MU - sm(PREV, "mu")}, heridos {HE} → {HE - sm(PREV, "he")} · si resultan anteriores a las 08:12 todos los publicados el mar 22 sin hora ({ids(SR_AP)}) y Acámbaro: muertos → {MU - MA - sm(SR_D, "mu")}, heridos → {HE - HA}, cuerpos → 0, rojos → {cnt["rojo"] - RAP - RD} · si Mesillas (@conc@) fue enfrentamiento por operativo y la quema de Coatepec Harinas (@coat@) se toma como protesta: rojos → {cnt["rojo"] - 2} · si en Juxtlahuaca (@juxt@) se acredita persona defensora: rojos → {cnt["rojo"] + 1} · si en Celaya fueron 3: heridos → {HE + 1} · si las detenciones con día no publicado (@mixt@, @jica@, @etla@) son anteriores: detenidos {DETVENT} → {DETVENT - DETP} · si se suman los detenidos solo por titulares: {DETVENT} → {DETVENT + 28} o {DETVENT + 29}.
    <br><b>Vistos, fuera de totales</b>: <b>Iztapalapa</b>, Santiago Acahualtepec: hombre extranjero muerto a tiros (resumen de un recuento, La Silla Rota 2026/12/22) · <b>Tlalpan</b>: hombre muerto tras un ataque (Azteca Puebla, titular con fecha del 22); un solo medio, sin lugar · <b>Tecámac</b>, Ojo de Agua: un herido (resumen) · <b>Guadalupe, NL</b>, Villa Olímpica: hombre muerto (Info7, sin fecha en la ruta) · <b>Juárez</b>, col. San Antonio: hombre muerto en transporte de personal (N+, sin fecha) · <b>Tlaquepaque y Tonalá</b>: dos hombres muertos (Quiero TV 2026/12/23), recuento sin horas · <b>Zapopan</b>, San Juan de Ocotán: conductora muerta; noche del 21, por resumen · <b>Teapa–Villahermosa</b>: dos cuerpos en una camioneta (XEVT 457181); 21 por resumen; sería 🔴 · <b>Coquimatlán</b>: sigue sin día; sería 🔴 · <b>Ahuehuetitla, Pue.</b>: cinco cuerpos (La Silla Rota 2026/12/20); anterior a la ventana; sería 🔴 · <b>Tehuantepec</b> y <b>Acapulco</b> (mujer y restos; hombre con tortura): siguen sin día.
    <br><b>Seguimientos</b>: <b>Tlaxco</b> (ARG-178-002): lunes 21 por la mañana, solo por resumen · <b>Defensa</b> (22-dic 15:11, leído): 15 áreas de precursores y 18,645 litros en Culiacán y Cosalá, del 13 al 21-dic; agregado anterior, no se suma · <b>Salamanca</b> (ARG-178-005): el precandidato, estable (titular, Proyecto Puente 2026/12/22) · <b>Tijuana</b> (ARG-178-003): un titular da un solo hecho, robo de motocicleta (Punto Norte 2026/12/22) · <b>Vallecillo</b> (ARG-177-004), <b>León</b> (ARG-177-005) y <b>Charo</b> (ARG-177-003): sin acreditar · <b>fosas de Mazatlán</b> (ARG-173-005): «16 cuerpos», cifra de colectivos (Proceso 2026/12/19) · <b>La Salada</b> (ARG-173-006) y <b>Cuautlancingo</b> (ARG-173-015): sin novedad.
    <br><code>FE DE ERRATAS — ARGOS 178</code>: el boletín federal del 21-dic (SSPC, 22-dic 09:31, leído) trae seis renglones del 21 sin hora; se integran a 178 con <code>FRONTERA DE VENTANA — HORA NO FIJADA</code> (si son anteriores a las 13:38, son de 177): <b>Iztapalapa</b>, 1 larga y 3 detenidos · <b>Tempoal</b>, 6 largas, 26 cargadores, 250 cartuchos y 1 granada · <b>Mazatlán</b>, Ejército 14 cargadores y 1,480 cartuchos, Marina 547 cartuchos · <b>Tehuacán</b>, 66 kg de cocaína y 1 detenido · <b>Culiacán</b>, 2,260 litros y 425 kg de químicos · <b>Querétaro</b>, 20,000 litros, 1,000 kg y 5 detenidos · totales de 178 (cálculo propio): armas y largas 0 → 7, cartuchos 0 → 2,277, cargadores 0 → 40, granadas 0 → 1, eventos con armamento 0 → 4, estados 0 → 3, detenidos 3 → 12, de ellos 0 → 3 en evento con aseguramiento de armas · lectura regional de 178: Golfo 6 armas y 250 cartuchos; Noroeste 2,027 cartuchos; Centro 1 arma y 3 detenidos · sensibilidad de 178, detenidos «3 → 0» y «3 → 6»: léase 12 → 9 y 12 → 15 · <b>ARG-178-007</b>: la posible duplicidad con el taller de la col. Francisco Villa pierde sostén: allí no hubo heridos (resumen).
    <br><code>FE DE ERRATAS — ARGOS 177</code> (cálculo propio): con el motín de Acapulco (ARG-179-REC-001): hechos 28 → 29, rojos 2 → 3, entidades con alto impacto 2 → 3; el interno muerto no se suma a muertos por agresión: causa no publicada; heridos, contradichos, tampoco.
  </p>
'''

byid = {e["id"]: e for e in E}
GK = [("tepe", "conc", "cuer", "papa"), ("poch", "coat", "coyo", "mont", "pulm", "nanc", "acam"), ("juxt", "gley", "gam", "silao", "oluta", "carm", "cela", "zdor", "pres", "cant"), ("coatdet", "coyodet", "mixt", "jica", "etla", "ciga")]
COS = ["\n".join(ficha(byid[K[k]]) for k in g) for g in GK]
COS[1] += "\n" + "\n".join(ficha(r, True) for r in R)
assert sorted(re.findall(r'id="(ARG-179-0\d\d)"', "".join(COS))) == sorted(byid)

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
FED17 = os.environ.get("ARGOS_FED17") or "el del 21-dic (SSPC, 22-dic 09:31, leído) corresponde al corte anterior y consta en la fe de erratas de ARGOS 178, en la página de panorama; el del 22-dic no estaba publicado: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>"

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

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
SINSEN = '      <tr><td colspan="12"><code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code></td></tr>'
senmed = "\n".join(f'      <tr><td>{m[0]}</td><td>{m[1]}</td><td>{m[2]}</td><td><b>{m[3]}</b></td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in SENMED)
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · 4 en procedimiento abreviado · absolutorias: 0 · firmes: ninguna informada · <b>pena acumulada</b>: {PENA[0]} años y {PENA[1]} meses, cuatro personas distintas; <b>cálculo propio</b>, meses de 30 días · <b>multas</b>: {fmt(MULTA)} pesos · <b>reparación con monto</b>: {fmt(REPAR)} pesos, más 6,000 por afectación psicológica; sumas, cálculo propio · fecha de cada sentencia: no publicada; se asignan por la hora del comunicado.</p>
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
      <tr><td><b>FGR revisada</b></td><td><b>Sí, solo por buscador</b>: listados sin fecha verificable; el archivo de <code>gob.mx/fgr</code> termina en 2023</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>28 de 32</b>: <b>5 por lectura directa</b> del portal (Oaxaca, Guerrero, Yucatán, Coahuila, Jalisco) y <b>23 por buscador</b> (BC, BCS, Son, Chih, NL, Dgo, Tamps, SLP, Zac, Ags, Gto, Mich, Col, Nay, Edomex, Mor, Tlax, Hgo, Qro, Ver, Tab, QRoo, Chis)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Jalisco</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>4</b>: Oaxaca · Guerrero · Yucatán (ningún boletín de sentencia) · Coahuila (su última entrada es del 31-ago)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>23</b>, las revisadas por buscador</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>4</b>: Sinaloa, CDMX, Puebla, Campeche</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — lectura directa</td><td>Morelos, Colima, Tamaulipas, Aguascalientes, CDMX, Chiapas, <code>gabinetedeseguridad.gob.mx</code>, <code>ssp.guerrero.gob.mx</code>, <code>seguridad.durango.gob.mx</code>, <code>sspbcs.gob.mx</code> y <code>sseguridad.edomex.gob.mx</code> (403 del proxy); Nuevo León, API de SSP Michoacán y <code>fgenay.gob.mx</code> (403 del sitio); Chihuahua, <code>fgr.org.mx</code> y <code>fiscalia.durango.gob.mx</code> (sin respuesta) · heredados de 178, no reintentados</td></tr>
      <tr><td><b>Páginas no disponibles</b></td><td><b>17</b> (las de la fila anterior)</td></tr>
      <tr><td><b>Portales leídos</b></td><td><code>gob.mx</code> (SSPC, Defensa, Semar, Guardia Nacional), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code> y <code>fiscalia.jalisco.gob.mx</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: solo con consulta amplia o conjunta en Nay, Camp, Yuc, Coah, SLP y Pue · <b>armamento</b>: <b>26 de 32</b>: <b>6 por lectura directa</b> (Oax, Gro, Yuc, Coah y Jal, fiscalía; Zac, SSP) y <b>20 por buscador</b> (BC, BCS, Chih, NL, Dgo, Tamps, SLP, Ags, Mich, Col, Gto, CDMX, Pue, Tlax, Hgo, Qro, Ver, Tab, Camp, Chis) · <code>NO REVISADA</code> (6): Son, Sin, Nay, Edomex, Mor, QRoo</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 4 fichas ({len(E)} en total) y en {NSEN} sentencias</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel alto</b>: lo fijan los ataques a fuerzas de seguridad, los homicidios con más de una víctima y la quema de vehículos (@tepe@ a @acam@).
      <br><b>2.</b> <b>Perfil de víctimas</b>: policías y militares en funciones, liderazgos políticos y sociales, y trabajadores de reparto y transporte.
      <br><b>3.</b> <b>Capacidad de respuesta</b>: solo dos de los rojos tienen detenidos publicados, y solo por medios (@coatdet@, @coyodet@).
      <br><b>4.</b> <b>Sostén</b>: ningún rojo tiene comunicado de autoridad leído; las horas constan solo por resumen o no se publicaron.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES CON 178: VENTANA MÁS LARGA Y HECHOS QUE PUEDEN SER DE ESE CORTE.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. SUR DE ZACATECAS: UNA EMBOSCADA A POLICÍAS APUNTA A CAPACIDAD PARA ESPERAR A LA FUERZA PÚBLICA EN RUTA</b> (@tepe@). Línea: <b>vigilar los traslados por la carretera federal 23 y evitar rutas y horarios fijos</b>.
      <br><b>2. SINALOA: DOS REPARTIDORES Y UN CHOFER DE TRANSPORTE TURÍSTICO, MUERTOS EN TRES ATAQUES</b> (@mont@, @pulm@, @gley@). Línea: <b>investigar cobro de piso o castigo por vigilancia entre grupos (hipótesis); sin indicio común publicado</b>.
      <br><b>3. COATEPEC HARINAS: TRANSPORTE PÚBLICO SEÑALADO COMO RED DE INFORMANTES Y RESPUESTA VIOLENTA DE POBLADORES</b> (@coat@, @coatdet@). Línea: <b>auditar concesiones y bases de taxi, y vigilar represalias contra las comunidades</b>.
      <br><b>4. OAXACA: DOS LIDERAZGOS LOCALES ASESINADOS, UNO POLÍTICO Y OTRO TRIQUI</b> (@poch@, @juxt@). Línea: <b>vigilar la sierra de San Mateo Piñas y la zona triqui por posibles réplicas (hipótesis); sin vínculo publicado</b>.
      <br><b>5. COSTA GRANDE DE GUERRERO: ABANDONO CONJUNTO DE VÍCTIMAS CON TORTURA, COMPATIBLE CON UN MENSAJE ENTRE GRUPOS (HIPÓTESIS)</b> (@papa@). Línea: <b>vigilar el corredor El Papayo–Coyuca y cotejar a las víctimas con reportes de desaparición</b>.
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
 + page("CRIMEN ORGANIZADO (I) — ATAQUES A AUTORIDADES Y HALLAZGO DE CUERPOS", COS[0])
 + page("CRIMEN ORGANIZADO (II) — ALTO IMPACTO · RECUPERACIÓN DE LA VENTANA DE 177", COS[1])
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
# la ventana de 179 toca dos fechas de calendario (22 y 23-dic); la plantilla de 178 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1  # sin cambio: dos fechas, como en 178
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)

# Volcado opcional de las fichas para componer el archivo de fuentes.
if os.environ.get("ARGOS_VOLCADO"):
    json.dump([{k: e[k] for k in ("id", "fecha", "title", "color", "conf", "I", "N", "R", "nac", "desl", "campo")} | {"fu": e.get("fech") or e.get("fechadas")} for e in E], open(os.environ["ARGOS_VOLCADO"], "w", encoding="utf-8"), ensure_ascii=False)
