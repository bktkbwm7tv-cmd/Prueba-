# -*- coding: utf-8 -*-
# Generador de datos de ARGOS 178.
# Uso: python3 tools/datos-argos-178.py reports/argos-2026-12-21.html reports/argos-2026-12-22.html
# Ventana: lun 21-dic 13:38 → mar 22-dic 08:12 CDMX (18 h 34 min; lun 21 · mar 22). Archivo: argos-2026-12-22.html.
# La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM).
# Las fichas se citan por clave (@clave@): el ARG-ID lo da el orden del arreglo.
import sys, re, json, os, html as H

NUM, FECHA, HORA = "178", "2026-12-22", "08:12"
CONSULTA = "2026-12-22, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "18 h 34 min"
ESTR = {"★★★☆☆": "🟡 Medio", "★★☆☆☆": "🟠 Bajo", "★★★★☆": "🟢 Alto"}
FLAG = {"rojo": ("alto", "ROJO"), "amarillo": ("medio", "AMARILLO"), "verde": ("bajo", "VERDE"), "rec": ("sindato", "RECUPERACIÓN")}
SEM = {"rojo": "🔴 Rojo", "amarillo": "🟡 Amarillo", "verde": "🟢 Verde"}
FR = "<code>FRONTERA DE VENTANA — HORA NO FIJADA</code>"
AP = "<code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code>"
SB = "<span class=\"muted-note\">SIN BOLETÍN</span>"
PR = " <span class=\"muted-note\">(solo por resumen)</span>"
RET = "<code>SI RESULTA ANTERIOR A LAS 13:38 DEL 21, ES DE LA VENTANA DE ARGOS 177 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 13:38 DEL 21, ARGOS 177, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 13:38 DEL 21, SE RETIRA DE ESTE TOTAL</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

D21, D22 = "2026-12-21", "2026-12-22"
RUTA21, P21 = "LUN 21-DIC, POR RUTA", "PUBL. LUN 21-DIC"
NODIA = "día de la acción no publicado"
OAX = "Oaxaca"
AF = "Arma de fuego; calibre no publicado"
NI = "No identificados · sin detenidos publicados"
E, F, K = [], {}, {}
# clave, color, (estado, región, entidad), municipio, fecha, hora, día, título, lugar, publicación, marcas, saldo, panel, fechadas, campos F, …
def add(k, color, geo, mun, fecha, hora, dia, title, lugar, pub, marcas, saldo, panel, fech, f, **kw):
    i = len(E) + 1
    hecho = " · ".join([lugar, pub] + marcas + [saldo] + ([] if color == "verde" or "detenid" in saldo or "detención" in saldo else [NOD]))
    e = ev(i, color, *geo, mun, fecha, hora, dia, hora, title, hecho, panel, fech, hk=100 - i, **kw)
    e["F"] = f; E.append(e); K[k] = e["id"]; F[f"{i:03d}"] = f

JAL, MIC, GUA = ("MX-JAL", "Occidente", "Jalisco"), ("MX-MIC", "Occidente", "Michoacán"), ("MX-GUA", "Occidente", "Guanajuato")
NLE, VER, OA = ("MX-NLE", "Noreste", "Nuevo León"), ("MX-VER", "Golfo", "Veracruz"), ("MX-OAX", "Sureste", "Oaxaca")
PUE, MEX, SIN = ("MX-PUE", "Centro", "Puebla"), ("MX-MEX", "Centro", "Estado de México"), ("MX-SIN", "Noroeste", "Sinaloa")
GRO, CMX = ("MX-GRO", "Sureste", "Guerrero"), ("MX-CMX", "Centro", "Ciudad de México")
BCN, TLA = ("MX-BCN", "Noroeste", "Baja California"), ("MX-TLA", "Centro", "Tlaxcala")

# ======================= ROJOS
add("centro", "rojo", CMX, "Cuauhtémoc (Centro Histórico)", D21, "lunes 21, por ruta; tarde (solo por resumen)", RUTA21,
    "CIUDAD DE MÉXICO · CENTRO HISTÓRICO — MATAN A UN HOMBRE EN PLENA ZONA COMERCIAL; HAY OTRA PERSONA HERIDA",
    "Cuauhtémoc · <code>CORREGIDORA Y JESÚS MARÍA</code>, por titular", "lunes 21-DIC, por ruta (La Razón 2026/12/21: «Asesinan a un hombre en la colonia Centro; ataque directo deja otra persona lesionada»; adn40 2026-12-21: «matan a un hombre en Corregidora y Jesús María»)",
    ["tarde" + PR, AP, RET], "<b>1 hombre muerto y 1 persona herida</b>, por titulares · N+ titula «segundo herido»: no se suma",
    "<b>1 hombre muerto y 1 herido</b> ajeno al ataque", ["La Razón (2026/12/21)", "adn40 (2026-12-21)", "Radio Fórmula (20261221)", "La Jornada (2026/12/22)"],
    dict(tipo="homicidio", lug="Corregidora y Jesús María, col. Centro (titular)", cuando="Lun 21-dic (ruta) · tarde (resumen)", vic="<b>1 hombre muerto</b>, 25 años (titular) · <b>1 persona herida</b>, ajena a los hechos (titular)", agr="Dos hombres (titular); no detenidos, según lo publicado · sin detenidos publicados", modus="<b>Ataque directo a balazos</b> entre comerciantes y clientes (titulares)", armas=AF, aut="SSC CDMX (citada por medios); sin comunicado leído", rsv="hora por resumen; segundo herido"),
    N=5, R=2, mu=1, he=1, impacto="grande", nac="La Razón · adn40 · Radio Fórmula", campo="hora solo por resumen; ningún comunicado de la SSC leído",
    desl="Sin ficha previa. Mujer lesionada en Circunvalación (N+): no se une ni se suma; mismo hecho, no acreditado.")
add("tlax", "rojo", TLA, "Tlaxco (Xaloztoc)", D21, "publicado el lunes 21, por ruta; día y hora del hecho no fijados", P21,
    "TLAXCALA · TLAXCO — ASESINAN A MADRE E HIJA EN XALOZTOC",
    "Tlaxco · <code>XALOZTOC</code>, por titular", "publicado el lunes 21-DIC, por ruta (Gentetlx 2026/12/21: «Asesinan a madre e hija en Xaloztoc, Tlaxco; hay dos detenidos, uno menor de edad»)",
    ["hora contradicha: ~21:48 o por la mañana" + PR, RETD], "<b>2 mujeres muertas</b>, madre e hija, por titulares · los detenidos van en ficha propia (@tlaxdet@)",
    "<b>2 mujeres muertas</b>, madre e hija", ["Gentetlx (2026/12/21)"],
    dict(tipo="homicidio", lug="Xaloztoc, Tlaxco (titular); camino de terracería (resumen)", cuando="Publicado el lun 21-dic (ruta) · día no fijado; hora contradicha (resumen)", vic="<b>2 mujeres muertas</b>, madre e hija (titular); una murió en el hospital (resumen)", agr="Ver detención (@tlaxdet@)", modus="<b>Ataque armado</b> (titular); «en huida de sus captores», un solo titular: privación de la libertad no confirmada", armas=AF, rsv="día y hora no fijados"),
    N=1, R=5, mu=2, impacto="grande", nac="Excélsior (sin fecha en la ruta)", campo="día y hora del hecho no fijados; ninguna fuente institucional", desl="Sin ficha previa. Las primeras notas daban una muerta y una herida; la actualización, dos muertas.")
add("tij", "rojo", BCN, "Tijuana (Aguaje de la Tuna)", D21, "lunes 21, por ruta; 16:09 de Tijuana, 18:09 CDMX (solo por resumen)", RUTA21,
    "BAJA CALIFORNIA · TIJUANA — ATAQUE ARMADO EN AGUAJE DE LA TUNA: UN MUERTO Y UN ADOLESCENTE HERIDO",
    "Tijuana · <code>AGUAJE DE LA TUNA</code>, por titulares", "lunes 21-DIC, por ruta (El Imparcial 2026/12/21: «Ataque armado deja un hombre sin vida y un adolescente herido en Aguaje de la Tuna»; Periodismo Negro 2026/12/21)",
    ["reporte a las 16:09 locales, 18:09 CDMX" + PR, AP, RET], "<b>1 hombre muerto y 1 adolescente herido</b>, por titulares",
    "<b>1 hombre muerto y 1 adolescente herido</b>", ["El Imparcial (2026/12/21)", "Periodismo Negro (2026/12/21)"],
    dict(tipo="homicidio", lug="Aguaje de la Tuna, Tijuana (titulares)", cuando="Lun 21-dic (ruta) · 16:09 local, 18:09 CDMX (resumen)", vic="<b>1 hombre muerto</b> y <b>1 adolescente herido</b> (titulares); 17 años (resumen)", agr=NI, modus="<b>Ataque armado</b>, uno solo según los titulares; el resumen habla de dos hechos sin relación confirmada", armas=AF, rsv="hora por resumen; ¿dos hechos?"),
    R=4, mu=1, he=1, impacto="mediano", campo="hora solo por resumen; un ataque o dos, contradicho; ninguna fuente institucional", desl="Sin ficha previa. Tres capturas por tentativa de homicidio (Periodismo Negro 2026/12/21): no vinculadas a este hecho.")
add("sat", "rojo", SIN, "Culiacán (col. Villa Satélite)", D21, "lunes 21, por ruta; ~16:30 a 17:00 de Sinaloa, ~17:30 a 18:00 CDMX (solo por resumen)", RUTA21,
    "SINALOA · CULIACÁN — ATAQUE EN UN TALLER DE VILLA SATÉLITE: UN MUERTO Y UN EXAGENTE MINISTERIAL HERIDO",
    "Culiacán · <code>VILLA SATÉLITE</code>, por titulares", "lunes 21-DIC, por ruta (Línea Directa 2026-12-21: «Ataque armado en taller deja un muerto y un exministerial herido en Villa Satélite, Culiacán»; Los Noticieristas 2026/12/21)",
    ["~16:30 a 17:00 de Sinaloa, ~17:30 a 18:00 CDMX" + PR, AP, RET], "<b>1 hombre muerto y 1 herido</b>, por titulares",
    "<b>1 mecánico muerto y 1 exagente ministerial herido</b>", ["Línea Directa (2026-12-21)", "Los Noticieristas (2026/12/21)", "Luz Noticias (2026-12-21)"],
    dict(tipo="homicidio", lug="Taller, Villa Satélite, Culiacán (titulares)", cuando="Lun 21-dic (ruta) · ~16:30 a 17:00 local, ~17:30 a 18:00 CDMX (resumen)", vic="<b>1 mecánico muerto</b> y <b>1 exagente ministerial herido</b> (titulares)", agr=NI, modus="<b>Ataque a balazos en un taller</b> (titular)", armas=AF, rsv="hora por resumen"),
    N=1, R=6, mu=1, he=1, impacto="mediano", nac="El Universal (sin fecha en la ruta)", campo="hora solo por resumen; ninguna fuente institucional", desl="Sin ficha previa. El herido es exagente: no cuenta como autoridad en funciones.")
add("sal", "rojo", GUA, "Salamanca (zona centro, por resumen)", D21, "lunes 21, por ruta; entre 12:30 y 13:30 (solo por resumen; anterior a la apertura)", RUTA21,
    "GUANAJUATO · SALAMANCA — ATENTADO CONTRA UN PRECANDIDATO A LA ALCALDÍA; REPORTAN DOS MUJERES HERIDAS",
    "Salamanca · blvd. Faja de Oro" + PR, "lunes 21-DIC, por ruta (Ríodoce 2026/12/21: «Balean a precandidato del PAN en Salamanca; dos mujeres resultan heridas»; La Razón 2026/12/21)",
    ["entre 12:30 y 13:30" + PR + ": anterior a la apertura", AP, RET], "<b>3 personas heridas</b> (1 + 2, suma propia); las 2 mujeres, por un solo titular; otra versión, 1 (solo por resumen) · la detención va en ficha propia (@saldet@)",
    "Atentado: <b>1 precandidato herido</b>; reportan <b>2 mujeres heridas</b> (otra versión: 1)", ["Ríodoce (2026/12/21)", "La Razón (2026/12/21)", "Proceso (2026/12/21)", "Radio Fórmula (20261221)", "Infobae (2026/12/22)"],
    dict(tipo="agresion", lug="Blvd. Faja de Oro, zona centro de Salamanca (resumen)", cuando="Lun 21-dic (ruta) · entre 12:30 y 13:30 (resumen)", vic="<b>1 precandidato del PAN herido</b> (titulares); estable (titular) o grave (resumen) · <b>2 mujeres heridas</b> (un solo titular); otra versión, 1 (resumen)", agr="Huyeron en motocicleta (resumen) · ver detención (@saldet@)", modus="<b>Atentado a balazos</b> contra un precandidato, secuestrado antes (titulares)", armas=AF, rsv="heridas contradichas; hora previa (resumen)"),
    N=6, R=3, he=3, conf="★★☆☆☆", impacto="grande", nac="La Razón · Radio Fórmula · Proceso · El Universal", campo="2 mujeres heridas por un solo titular, contradicho (1 por resumen); hora solo por resumen y anterior a la apertura; ningún comunicado leído",
    desl="Sin ficha previa. FUENTE ÚNICA en las dos mujeres heridas (Ríodoce). Nacionales: La Razón, Radio Fórmula, Infobae, El Universal, Proceso y La Jornada. Fecha del secuestro anterior: contradicha.")
# ======================= AMARILLOS
add("zam", "amarillo", MIC, "Zamora (col. Miguel Regalado)", D21, "lunes 21, por ruta; tarde (solo por resumen)", RUTA21,
    "MICHOACÁN · ZAMORA — ASESINAN A BALAZOS A UN HOMBRE EN LA COLONIA MIGUEL REGALADO",
    "Zamora · <code>COL. MIGUEL REGALADO</code>, por titular", "lunes 21-DIC, por ruta (Red Michoacán 2026/12/21); Contramuro, sin fecha en la ruta: «Asesinan a balazos a hombre en la colonia Miguel Regalado de Zamora» (según la ruta)",
    ["tarde" + PR, AP, RET], "<b>1 hombre muerto</b>, por titulares", "<b>1 hombre muerto</b> a balazos", ["Red Michoacán (2026/12/21)"],
    dict(tipo="homicidio", lug="Col. Miguel Regalado, Zamora (titular)", cuando="Lun 21-dic (ruta) · tarde (resumen)", vic="<b>1 hombre muerto</b> (ruta); 35 a 40 años (resumen)", agr=NI, modus="<b>Ataque a balazos</b> (ruta)", armas=AF, rsv="hora por resumen"),
    R=5, mu=1, desl="Sin ficha previa. Zamora, La Estancia (visto de 177): otro hecho.")
add("tall", "amarillo", SIN, "Mazatlán (taller de motocicletas)", D21, "publicado el lunes 21, por ruta; hora no publicada", P21,
    "SINALOA · MAZATLÁN — BALEAN A UN HOMBRE EN UN TALLER DE MOTOCICLETAS",
    "Mazatlán · taller de motocicletas, por titular", "publicado el lunes 21-DIC, por ruta (Los Noticieristas 2026/12/21: «Atacan a balazos a un sujeto en un taller de motocicletas en Mazatlán; resultó gravemente herido»)",
    [AP, RET], "<b>1 hombre herido</b>, grave, por titular", "<b>1 hombre herido</b>, grave", ["Los Noticieristas (2026/12/21)"],
    dict(tipo="agresion", lug="Taller de motocicletas, Mazatlán (titular)", cuando="Publicado el lun 21-dic (ruta) · hora no publicada", vic="<b>1 hombre herido</b>, grave (titular); 24 años (resumen)", agr=NI, modus="<b>Ataque a balazos en un taller</b> (titular)", armas=AF, rsv="hora no publicada; posible duplicidad"),
    R=2, he=1, campo="hora no publicada; ninguna fuente institucional", desl="POSIBLE DUPLICIDAD con el ataque a un taller de motocicletas de la col. Francisco Villa (Los Noticieristas 2026/12/22, 167038): una sola ficha.")
# ======================= VERDES
add("gng", "verde", GRO, "Acapulco", D21, "comunicado del lunes 21, 19:02; día de la detención no publicado", P21,
    "GUERRERO · ACAPULCO — APREHENDEN AL PRESUNTO ENCARGADO DE UN GRUPO DELICTIVO POR EL HOMICIDIO DE UN UNIVERSITARIO",
    "Acapulco", "comunicado FGE Guerrero 7815, 21-DIC 19:02 (leído)", [RETP], "<b>1 detenido</b>, presunto encargado del grupo «GNG», por homicidio calificado · hecho del 31-may-2026, col. Palomares",
    "<b>1 detenido</b>, presunto encargado del grupo «GNG»", ["fiscaliaguerrero.gob.mx, 21-dic 19:02 (leído)"],
    dict(tipo="detencion", lug="Acapulco (comunicado)", cuando="Comunicado del lun 21-dic 19:02 · día no publicado", vic="Un estudiante de la UAGro, muerto el 31-may-2026 (comunicado); fuera del corte", agr="<b>1 detenido</b>, presunto encargado del grupo «GNG» (comunicado)", modus="<b>Homicidio calificado</b>; el grupo, relacionado con venta de droga, extorsión a transportistas y homicidios en cinco colonias (comunicado)", aut="FGE Guerrero · Defensa · Guardia Nacional · SSP Guerrero (comunicado)", rsv="día de detención no publicado"),
    I=1, N=1, conf="★★★★☆", inst="FGE Guerrero (leído)", nac="TV Azteca (sin fecha en la ruta)", campo=NODIA, desl="ARG-112-006 (dos presuntos integrantes del mismo grupo, 30-ago): otro hecho.")
add("tona", "verde", OA, "Santa María Tonameca", D21, "boletín del lunes 21, 14:30; día de la detención no publicado", P21,
    "OAXACA · SANTA MARÍA TONAMECA — APREHENDEN A UN HOMBRE POR VIOLACIÓN CONTRA UNA MENOR",
    "Santa María Tonameca", "boletín FGEO 3,095, 21-DIC 14:30 (leído)", [RETP], "<b>1 detenido</b> por orden de aprehensión · hecho denunciado del 21-may-2026",
    "<b>1 detenido</b> por violación contra una menor", ["portal.fgeo.gob.mx, boletín 3,095, 21-dic 14:30 (leído)"],
    dict(tipo="detencion", lug="Santa María Tonameca, Costa de Oaxaca (boletín)", cuando="Boletín del lun 21-dic 14:30 · día no publicado", vic="1 menor de edad (boletín)", agr="<b>1 detenido</b> (boletín)", modus="<b>Violación</b>, por orden de aprehensión (boletín)", aut="FGEO · Agencia Estatal de Investigaciones (boletín)", rsv="día de detención no publicado"),
    I=1, inst="FGEO (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa.")
add("apas", "verde", OA, "Magdalena Apasco", D21, "boletín del lunes 21, 17:30; día de la detención no publicado", P21,
    "OAXACA · MAGDALENA APASCO — APREHENDEN A UN HOMBRE POR VIOLENCIA FAMILIAR",
    "Magdalena Apasco", "boletín FGEO 3,096, 21-DIC 17:30 (leído)", [RETP], "<b>1 detenido</b> por orden de aprehensión · hecho del 22-ago-2026",
    "<b>1 detenido</b> por violencia familiar", ["portal.fgeo.gob.mx, boletín 3,096, 21-dic 17:30 (leído)"],
    dict(tipo="detencion", lug="Magdalena Apasco, Valles Centrales (boletín)", cuando="Boletín del lun 21-dic 17:30 · día no publicado", vic="1 mujer lesionada el 22-ago-2026 (boletín); fuera del corte", agr="<b>1 detenido</b> (boletín)", modus="<b>Violencia familiar</b> con violencia física, con un pico (boletín)", aut="FGEO · Agencia Estatal de Investigaciones (boletín)", rsv="día de detención no publicado"),
    I=1, inst="FGEO (leído)", campo=NODIA + "; sin medio nacional", desl="Sin ficha previa.")
add("saldet", "verde", GUA, "Salamanca", D21, "lunes 21, por ruta; hora de la detención no publicada", RUTA21,
    "GUANAJUATO · SALAMANCA — UN DETENIDO POR EL ATENTADO CONTRA EL PRECANDIDATO",
    "Salamanca", "lunes 21-DIC, por ruta (La Razón 2026/12/21: «Detienen a uno tras ataque armado a aspirante del PAN a la alcaldía de Salamanca»)", [AP, RET], "<b>1 detenido</b>, por titulares · sin comunicado leído: fuera del total de detenidos",
    "<b>1 detenido</b>, por titulares", ["La Razón (2026/12/21)", "ABC Noticias (2026/12/21)", "Infobae (2026/12/22)"],
    dict(tipo="detencion", lug="Salamanca (titulares)", cuando="Lun 21-dic (ruta) · hora no publicada", vic="Ver el atentado (@sal@)", agr="<b>1 detenido</b>, presunto participante (titulares)", modus="<b>Detención tras un ataque armado</b> (titulares)", aut="«Seguridad confirma un detenido» (titular); corporación contradicha (resumen)", rsv="hora y corporación no fijadas"),
    N=5, R=2, nac="La Razón · Infobae · Radio Fórmula", campo="hora no publicada; corporación solo por resumen; ningún comunicado leído", desl="Detención del mismo caso que @sal@: dos eventos, dos fichas.")
add("tlaxdet", "verde", TLA, "Tlaxco", D21, "publicado el lunes 21, por ruta; día y hora de la detención no fijados", P21,
    "TLAXCALA · TLAXCO — DOS DETENIDOS POR EL ASESINATO DE XALOZTOC, UNO MENOR DE EDAD",
    "Tlaxco", "publicado el lunes 21-DIC, por ruta (Gentetlx 2026/12/21); 385 Grados, sin fecha en la ruta: «SSC y Policía Municipal capturan a implicados en agresión contra mujeres en Tlaxco»", [RETD], "<b>2 detenidos</b>, por titulares · sin comunicado leído: fuera del total de detenidos",
    "<b>2 detenidos</b>, uno menor de edad, por titulares", ["Gentetlx (2026/12/21)"],
    dict(tipo="detencion", lug="Tlaxco (titulares)", cuando="Publicado el lun 21-dic (ruta) · día y hora no fijados", vic="Ver el homicidio (@tlax@)", agr="<b>2 detenidos</b>, uno menor de edad (titular)", modus="<b>Detención tras un homicidio</b> (titulares)", aut="SSC Tlaxcala y Policía Municipal (titular)", rsv="día y hora no fijados"),
    N=1, R=4, nac="Excélsior (sin fecha en la ruta)", campo="día y hora no fijados; ningún comunicado leído", desl="Detención del mismo caso que @tlax@: dos eventos, dos fichas.")

def ref(s):  # @clave@ → ARG-ID
    return re.sub(r"@(\w+)@", lambda m: K[m.group(1)], s)
for _e in E:  # las fichas se citan entre sí: se resuelven aquí para que el JS no lleve claves
    for _k in ("hecho", "desl", "panel"): _e[_k] = ref(_e[_k])
    for _k in _e["F"]: _e["F"][_k] = ref(_e["F"][_k])

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana (hora del propio portal).
def sj(n, com, mun, delito, pena, multa, rep, tipo):
    return dict(id=f"ARG-{NUM}-SEN-{n:03d}", fis=f"Fiscalía de Jalisco · comunicado {com} (leído)", ent="Jalisco · " + mun, delito=delito, n=1, pena=pena, multa=multa, rep=rep, tipo=tipo, firme="no informada")
SEN = []  # ninguna sentencia con comunicado leído dentro de la ventana
NSEN = NPERS = 0
PEND = ": <code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code>"
SENMED = [("Sinaloa · autoridad no vista en titular", "Secuestro, Ahome", "5 (titular)", "270 años en conjunto (titular); 54 cada uno (resumen)", "Línea Directa 2026-12-21 (1754191) · Luz Noticias 2026-12-21 (320287) · Los Noticieristas 2026/12/21 (166981); hora no fijada, sin boletín localizado" + PEND),
          ("Guerrero · FGR (resumen)", "Portación de arma de uso exclusivo, San Marcos", "1 (titular)", "4 años (resumen)", "Quadratín Guerrero, sin fecha en la ruta: «Condenan a hombre detenido en San Marcos por portar arma de uso exclusivo»" + PEND)]

R = []  # ninguna recuperación: ningún rojo anterior a la apertura del 21 con la hora fijada por titular o comunicado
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
MED = [("—", "Sinaloa", "municipio no publicado en el titular", "«armas, drogas y municiones»: <code>CANTIDAD NO DETERMINADA — NO SE INTEGRA AL TOTAL NUMÉRICO</code>", "Línea Directa 2026-12-21 (1754437): «Aseguran armas, drogas y municiones durante este lunes en Sinaloa; saldo preliminar»; ningún comunicado leído")]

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
HORAS = 18 + 34 / 60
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
assert cnt == {"rojo": 5, "amarillo": 2, "verde": 5}, cnt
assert (MU, HE, CU) == (6, 7, 0), (MU, HE, CU)
assert len(ENT) == 8 and len(ENT_ROJO) == 5, (ENT, ENT_ROJO)
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-21" <= x["fecha"] <= "2026-12-22", x["id"]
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 13:38 del 21; si se confirma, pasa a ARGOS 177")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 13:38 del 21, pasa a ARGOS 177")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 13:38 del 21, pasa a ARGOS 177")
    if "VENTANA DE ORIGEN" in e["hecho"]: marcas.append("ventana de origen: " + e["orig"] + "; fuera de los totales")
    if "DÍA SOLO POR RESUMEN" in e["hecho"]: marcas.append("día sin titular que lo fije")
    if "POSIBLE DUPLICIDAD" in e["desl"]: marcas.append("posible duplicidad: otra nota de un taller, del 22")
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
head = head.replace("<title>ARGOS 177 — Reporte Nacional de Seguridad — 2026-12-21</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA SSC DE LA CIUDAD DE MÉXICO LAS CÁMARAS Y LA RUTA DE HUIDA DEL ATAQUE DEL CENTRO HISTÓRICO</b> (@centro@).
      <br><b>2. SOLICITE A LA FISCALÍA DE GUANAJUATO LA AUTORÍA INTELECTUAL Y UN ANÁLISIS DE RIESGO PARA ASPIRANTES EN SALAMANCA</b> (@sal@, @saldet@).
      <br><b>3. SOLICITE A LA FISCALÍA DE TLAXCALA EL DÍA, LA HORA Y EL MÓVIL DEL CASO DE XALOZTOC</b> (@tlax@, @tlaxdet@).
      <br><b>4. SOLICITE A LA FISCALÍA DE SINALOA LOS INDICIOS BALÍSTICOS Y EL MÓVIL DE LOS ATAQUES EN TALLERES</b> (@sat@, @tall@).
      <br><b>5. SOLICITE A DEFENSA PRECISAR LA HORA DEL ATAQUE DE INDAPARAPEO Y SU RELACIÓN CON CHARO</b> (ARG-177-002, ARG-177-003).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], x["id"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in (D21, D22)}
DETF = {"gng": 1, "tona": 1, "apas": 1}  # detenidos con comunicado o boletín leído en fichas sin renglón de armamento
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
assert (len(SR_AP), len(SR_D), len(SR_P)) == (6, 2, 3), (len(SR_AP), len(SR_D), len(SR_P))
RAP = sum(1 for e in SR_AP if e["color"] == "rojo")
DETP = sum(DETF.values())
RD = sum(1 for e in SR_D if e["color"] == "rojo")
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'

ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora · cálculo propio"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Ciudad de México · Tlaxcala · Baja California · Sinaloa · Guanajuato"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Michoacán · Sinaloa"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "Oaxaca (2) · Guerrero · Guanajuato · Tlaxcala"),
 ptile("muertos", "Muertos por agresión", MU, "Tlaxco 2 · Centro Histórico, Tijuana, Culiacán y Zamora, 1 cada uno; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Salamanca 3 (2 por un solo titular, contradicho) · Centro Histórico, Tijuana, Culiacán y Mazatlán, 1 cada uno; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "ninguno con día fijado en la ventana"),
 ptile("armas", "Armas aseguradas", ARMASV, "ninguna cifra de autoridad con día en la ventana"),
 ptile("detenidos", "Detenidos", DETVENT, "con comunicado leído: Oaxaca 2 · Acapulco 1 · aparte, solo por titulares: Tlaxco 2 y Salamanca 1; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, "ninguna con comunicado leído en la ventana"),
 ptile("recup", "Recuperaciones", len(R), "ninguna de la ventana de 177"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
MA, HA, CA = sm(SR_AP, "mu"), sm(SR_AP, "he"), len([e for e in SR_AP if e["color"] == "amarillo"])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>21-dic 13:38 → 22-dic 08:12 CDMX</b> (<b>{DUR}</b>) · lun 21 (desde 13:38; 10 h 22) · mar 22 (hasta 08:12; 8 h 12) · por fecha asignada (del hecho o de la publicación): lun 21 <b>{DIA[D21]}</b> · mar 22 <b>{DIA[D22]}</b>; reparto, <b>cálculo propio</b> · madrugada del 22: <code>SIN RESULTADO INDEXADO EN VENTANA</code>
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
    <b>Sensibilidad de los totales</b> (cálculo propio): si resultan anteriores a las 13:38 los publicados el lun 21 sin hora ({ids(SR_AP)}): muertos {MU} → {MU - MA}, heridos {HE} → {HE - HA}, rojos {cnt["rojo"]} → {cnt["rojo"] - RAP} · si además Tlaxco (@tlax@), sin día fijado: muertos → {MU - MA - sm(SR_D, "mu")}, rojos → {cnt["rojo"] - RAP - RD} · si solo se retira Salamanca (@sal@), con hora anterior por resumen: heridos → {HE - 3}, rojos → {cnt["rojo"] - 1} · si en Salamanca fue 1 mujer herida y no 2: heridos → {HE - 1} · si los verdes con día no publicado ({ids(SR_P)}) son anteriores: detenidos {DETVENT} → {DETVENT - DETP} · si se suman los detenidos solo por titulares: {DETVENT} → {DETVENT + 3} · si en Tijuana (@tij@) fueran dos hechos: rojos → {cnt["rojo"] - 1}.
    <br><b>Vistos, fuera de totales</b>: <b>Coquimatlán, Col.</b>, col. Elías Zamora: un muerto y una menor lesionada (Meganoticias 800240 y Colima Noticias, sin fecha en la ruta); lunes 21 solo por resumen; sería 🔴 · <b>Cuernavaca</b>: un policía y un presunto delincuente muertos (Diario de Morelos, sin fecha en la ruta); fuente única y año sin fijar; sería 🔴 · <b>Zapopan</b>, San Juan de Ocotán: conductora baleada tras llamar al 911 (Mural, sin fecha en la ruta) · <b>Acapulco</b>: mujer muerta a tiros y restos en bolsas: siguen sin día, y el año tampoco consta; otro hombre, con huellas de tortura (Quadratín, sin fecha) · <b>Tlalnepantla</b>: cuerpo envuelto (Cúspide México 2026/12/22); puede ser el de ARG-177-020 · <b>Jojutla</b>: hombre asesinado en un evento musical, sin día · <b>Buenavista, Mich.</b>: joven hallado muerto (resumen), sin día · <b>Tehuantepec</b>, col. José López Portillo: posible segundo homicidio, sin arbitrar con ARG-177-007 · <b>Ojinaga, Chih.</b>: un detenido con pistola (resumen), sin fecha en la ruta · <b>Ecatepec</b>, col. Granjas: sigue sin día.
    <br><b>Seguimientos</b>: <b>La Salada</b> (ARG-173-006): «suman 13 restos óseos recuperados en 9 fosas de Ascensión: FGE» (titular, Circuito Frontera 2026/12/21); balance, no hallazgo nuevo · <b>León</b> (ARG-177-005): el mismo ataque que dejó dos heridos según AM del 20, probable pero no acreditado; si se confirma, rojo · <b>Vallecillo</b> (ARG-177-004): agresión durante recorridos de vigilancia, solo por resumen; si se acredita, rojo · <b>Minatitlán</b> (ARG-177-006): un medio lo relaciona con otro homicidio (Diario del Istmo 20261221) · <b>Juárez</b> (ARG-177-018): detención del familiar, no acreditada · <b>Jalisco</b>: 24 personas localizadas del 14 al 20-dic, 4 sin vida (Fiscalía, comunicado 2354, leído); dato semanal · <b>Mazatlán, fosas</b> (ARG-173-005), <b>Cuautlancingo</b> (ARG-173-015) y <b>Nuevo Imperio</b> (ARG-174-017): sin novedad.
    <br><code>FE DE ERRATAS — ARGOS 177</code>: <b>ARG-177-002</b> (Indaparapeo): ya hay comunicado de Defensa (21-dic 17:21, leído): el 20-dic, en Pueblo Nuevo, personal que atendía un reporte de la Policía Municipal fue agredido; 1 militar y 3 agresores muertos; sin hora; no menciona heridos: el militar herido consta solo por medios · <b>ARG-177-ARM-002</b>: el día es el 20-dic; pasan de la tabla aparte al total de 177, con <code>FRONTERA DE VENTANA — HORA NO FIJADA</code>, 7 largas (1 Barrett y 6 más; suma propia), 320 cartuchos, 13 cargadores y 1 aditamento lanzagranadas; las 2 granadas siguen aparte: Defensa no las menciona, ni a Charo · totales de 177 (cálculo propio): armas y largas 0 → 7, cartuchos 0 → 320, cargadores 0 → 13, especial 0 → 1, eventos y estados 0 → 1 · aparte: armas 27 → 20, sin categoría 7 → 0, cartuchos 1,971 → 1,651, cargadores 73 → 60, especial 1 → 0 · lectura regional: las 7 armas y 320 cartuchos de Occidente pasan de aparte a la ventana · sensibilidad de 177, «armas 0 → 26»: léase 7 → 26 · <b>ARG-177-003</b> (Charo): <code>POSIBLE DUPLICIDAD</code> con los 3 abatidos de Indaparapeo, no acreditada; no se suman · <b>sentencia de Ahome</b>: no es nota antigua, tiene tres rutas del 21-dic; sigue pendiente de boletín.
  </p>
'''

byid = {e["id"]: e for e in E}
GK = [("centro", "tlax", "tij", "sat", "sal"), ("zam", "tall"), ("gng", "tona", "apas", "saldet", "tlaxdet")]
COS = ["\n".join(ficha(byid[K[k]]) for k in g) for g in GK]
assert sorted(re.findall(r'id="(ARG-178-0\d\d)"', "".join(COS))) == sorted(byid)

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
    <b>Total nacional del corte</b>: en la página de panorama · <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ningún aseguramiento con cifra de autoridad tiene el día dentro de la ventana · estados con aseguramientos: 0 · eventos contabilizados: 0 · cualitativos sin cantidad: 1, solo en medios · drones armados: 0.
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
FED17 = os.environ.get("ARGOS_FED17") or "<code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: el listado de <code>gob.mx/sspc</code>, leído a las 08:29, no trae el boletín del 21-dic; su última entrada es del 21-dic a las 13:34. El agregado del 18 al 20-dic ya consta en ARGOS 177"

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
    <b>Indaparapeo, 20-dic</b>: el armamento que publicó Defensa el 21-dic es de la ventana de ARGOS 177; se corrige en la fe de erratas y no se suma aquí · <b>lectura regional</b>: sin aseguramientos en ninguna región.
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
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ninguna sentencia condenatoria ni absolutoria con comunicado leído en la ventana.</p>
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
      <tr><td><b>FGR revisada</b></td><td><b>Sí, solo por buscador</b>: listados sin fecha verificable; <code>fgr.org.mx</code> no respondió y el archivo de <code>gob.mx/fgr</code> termina en 2023</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>31 de 32</b>: <b>5 por lectura directa</b> del portal (Oaxaca, Guerrero, Yucatán, Coahuila, Jalisco) y <b>26 por buscador</b> (BC, BCS, Son, Chih, Sin, NL, Tamps, SLP, Zac, Dgo, Gto, Mich, Col, Nay, Ags, CDMX, Edomex, Mor, Pue, Tlax, Hgo, Ver, Tab, Camp, QRoo, Chis)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>0</b> constatadas</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>5</b>: Oaxaca · Guerrero · Jalisco · Yucatán (ningún boletín de sentencia) · Coahuila (su última entrada es del 31-ago)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>26</b>, las revisadas por buscador</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>1</b>: Querétaro</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — lectura directa</td><td>Morelos, Colima, Tamaulipas, Aguascalientes, CDMX, Chiapas, <code>gabinetedeseguridad.gob.mx</code>, <code>ssp.guerrero.gob.mx</code>, <code>seguridad.durango.gob.mx</code> y <code>sspbcs.gob.mx</code> (403 del proxy); Nuevo León, API de SSP Michoacán y <code>fgenay.gob.mx</code> (403 del sitio); Chihuahua (sin respuesta) · nuevos en 178: <code>sseguridad.edomex.gob.mx</code> (403 del proxy), <code>fgr.org.mx</code> y <code>fiscalia.durango.gob.mx</code> (sin respuesta)</td></tr>
      <tr><td><b>Páginas no disponibles</b></td><td><b>17</b> (las de la fila anterior)</td></tr>
      <tr><td><b>Portales leídos</b></td><td><code>gob.mx</code> (SSPC, Defensa, Semar, Guardia Nacional, FGR), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code> y <code>fiscalia.jalisco.gob.mx</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: sin consulta propia en BCS, Ags, Hgo y Qro; solo compartida en Coah, Nay, Camp y Yuc · <b>armamento</b>: <b>27 de 32</b>: <b>6 por lectura directa</b> (Oax, Gro, Yuc, Coah y Jal, fiscalía; Zac, SSP) y <b>21 por buscador</b> (BC, BCS, Son, Chih, Sin, Tamps, SLP, Gto, Mich, Col, Nay, CDMX, Edomex, Mor, Pue, Tlax, Ver, Tab, Camp, QRoo, Chis) · <code>NO REVISADA</code> (5): NL, Dgo, Ags, Hgo, Qro</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 3 fichas ({len(E)} en total)</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel alto</b>: lo fijan los homicidios con más de una víctima y el atentado contra un precandidato (@centro@ a @sal@).
      <br><b>2.</b> <b>Perfil de víctimas</b>: civiles, entre ellos un aspirante a una alcaldía y un adolescente; ninguna autoridad en funciones.
      <br><b>3.</b> <b>Capacidad de respuesta</b>: dos de los rojos tienen detenidos publicados, solo por medios (@saldet@, @tlaxdet@).
      <br><b>4.</b> <b>Sostén</b>: ningún rojo tiene comunicado de autoridad leído; las horas constan solo por resumen.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES CON 177: VENTANA MÁS CORTA, HECHOS SIN HORA FRENTE A LA APERTURA Y VERDES SIN DÍA PUBLICADO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. ESPACIO PÚBLICO: EN EL CENTRO HISTÓRICO EL FUEGO ALCANZÓ A UNA PERSONA AJENA AL ATAQUE</b> (@centro@). Línea: <b>vigilar los corredores comerciales en la temporada decembrina</b>.
      <br><b>2. SALAMANCA: RIESGO PARA ASPIRANTES ANTES DE LAS CAMPAÑAS; LA VÍCTIMA YA HABÍA SIDO SECUESTRADA, SEGÚN MEDIOS</b> (@sal@). Línea: <b>investigar el vínculo entre ambos hechos (hipótesis) y vigilar a otros aspirantes</b>.
      <br><b>3. TALLERES COMO BLANCO: DOS ATAQUES PUBLICADOS EL MISMO DÍA EN CULIACÁN Y MAZATLÁN</b> (@sat@, @tall@). Línea: <b>revisar si hay cobro de piso o ajuste entre grupos (hipótesis); sin indicio común publicado</b>.
      <br><b>4. ACAPULCO: LA FISCALÍA RELACIONA AL «GNG» CON VENTA DE DROGA, EXTORSIÓN A TRANSPORTISTAS Y HOMICIDIOS EN CINCO COLONIAS</b> (@gng@). Línea: <b>vigilar La Mira, Potrerillo, Palomares, Barra de Coyuca y Luces del Mar por posible relevo de mando (hipótesis)</b>.
      <br><b>5. TLAXCO: UN MENOR DE EDAD ENTRE LOS DETENIDOS DE UN DOBLE HOMICIDIO</b> (@tlaxdet@). Línea: <b>investigar posible reclutamiento de adolescentes (hipótesis) y si hubo privación de la libertad, no confirmada</b>.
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
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO", COS[0])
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
# la ventana de 178 toca dos fechas de calendario (21 y 22-dic); la plantilla de 177 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1  # sin cambio: dos fechas, como en 177
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)

# Volcado opcional de las fichas para componer el archivo de fuentes.
if os.environ.get("ARGOS_VOLCADO"):
    json.dump([{k: e[k] for k in ("id", "fecha", "title", "color", "conf", "I", "N", "R", "nac", "desl", "campo")} | {"fu": e.get("fech") or e.get("fechadas")} for e in E], open(os.environ["ARGOS_VOLCADO"], "w", encoding="utf-8"), ensure_ascii=False)
