# -*- coding: utf-8 -*-
# Generador de datos de ARGOS 183.
# Uso: ARGOS_CONSULTA=HH:MM python3 tools/datos-argos-183.py reports/argos-2026-12-27.html reports/argos-2026-12-30.html
# Ventana: dom 27-dic 10:56 → mié 30-dic 12:04 CDMX (73 h 08 min; 27, 28, 29 y 30). Archivo: argos-2026-12-30.html.
# Las fichas se citan por clave (@clave@): el ARG-ID lo da el orden del arreglo.
import sys, re, json, os, html as H

NUM, FECHA, HORA = "183", "2026-12-30", "12:04"
CONSULTA = "2026-12-30, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "73 h 08 min"
ESTR = {"★★★☆☆": "🟡 Medio", "★★☆☆☆": "🟠 Bajo", "★★★★☆": "🟢 Alto"}
FLAG = {"rojo": ("alto", "ROJO"), "amarillo": ("medio", "AMARILLO"), "verde": ("bajo", "VERDE"), "rec": ("sindato", "RECUPERACIÓN")}
SEM = {"rojo": "🔴 Rojo", "amarillo": "🟡 Amarillo", "verde": "🟢 Verde"}
FR = "<code>FRONTERA DE VENTANA — HORA NO FIJADA</code>"
AP = "<code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code>"
SB = "<span class=\"muted-note\">SIN BOLETÍN</span>"
PR = " <span class=\"muted-note\">(solo por resumen)</span>"
RET = "<code>SI RESULTA ANTERIOR A LAS 10:56 DEL 27, ES DE LA VENTANA DE ARGOS 182 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO. SI FUE ANTES DE LAS 10:56 DEL 27: EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE. VA EN SUBTOTAL APARTE</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 10:56 DEL 27, SE RETIRA DE ESTE TOTAL</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

D27, D28, D29, D30 = "2026-12-27", "2026-12-28", "2026-12-29", "2026-12-30"
RUTA27, RUTA28, RUTA29, RUTA30 = "DOM 27-DIC, POR RUTA", "LUN 28-DIC, POR RUTA", "MAR 29-DIC, POR RUTA", "MIÉ 30-DIC, POR RUTA"
P27, P28, P29, P30 = "PUBL. DOM 27-DIC", "PUBL. LUN 28-DIC", "PUBL. MAR 29-DIC", "PUBL. MIÉ 30-DIC"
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
QRO, COA = ("MX-QUE", "Centro", "Querétaro"), ("MX-COA", "Noreste", "Coahuila")
SON = ("MX-SON", "Noroeste", "Sonora")

def q(k, color, geo, mun, fecha, hora, dia, title, pub, panel, fech, f, marcas=(), **kw):
    add(k, color, geo, mun, fecha, hora, dia, title, f["lug"], pub, list(marcas), panel, panel, fech, f, **kw)
BF28, BF29 = "gob.mx/sspc, boletín del 28-dic, 29-dic 09:01 (leído)", "gob.mx/sspc, boletín del 29-dic, 30-dic 08:41 (leído)"
BFA = "gob.mx/sspc, agregado del 23 al 27-dic, 28-dic 09:58 (leído)"
AGR = "Agregado del 23 al 27-dic (publicado el 28, 09:58) · día no publicado"
# ======================= ROJOS
q("mzl28", "rojo", SIN, "Mazatlán (varias colonias)", D28, "lunes 28, por ruta; a lo largo del día", RUTA28,
  "SINALOA · MAZATLÁN — LUNES 28: DOCE PERSONAS ASESINADAS EN ATAQUES DISTINTOS, CINCO DE ELLAS MUJERES",
  "lunes 28-DIC, por ruta (Los Noticieristas 2026/12/28, nota 167604; La Razón 2026/12/29)", "<b>12 muertos</b> (5 mujeres) y 1 herido, en ataques distintos", ["Los Noticieristas (2026/12/28)", "La Razón (2026/12/29)", "Línea Directa (2026-12-28)", "Luz Noticias (2026-12-28)"],
  dict(tipo="homicidio", lug="Mazatlán: Jaripillo y Valles del Ejido (titular); Los Laureles, 12 de Mayo y Rafael Buelna, entre otras (resumen)", cuando="Lun 28-dic (ruta) · a lo largo del día", vic="<b>12 muertos, 5 de ellos mujeres</b> (titulares); otros recuentos: 9, 11 y 13 · <b>1 adolescente herido</b> (titular), de 17 años (resumen)", agr=NI, modus="<b>Ataques a balazos separados</b>: una pareja en motocicleta, un repartidor frente a una pizzería, una mujer en su vivienda y un hombre afuera de un expendio (resumen)", armas=AF, rsv="recuento de medios, no oficial"),
  N=2, R=5, mu=12, he=1, impacto="grande", nac="La Razón · MVS", campo="recuento de medios; ningún agregado de autoridad para el municipio", desl="Una ficha agrupa la jornada, como la publican los medios: no es un solo ataque ni consta coordinación. No incluye a Escuinapa ni a Culiacán.")
q("sfe", "rojo", SIN, "Mazatlán (fracc. Santa Fe)", D29, "martes 29, por ruta; ~11:00 (solo por resumen)", RUTA29,
  "SINALOA · MAZATLÁN — ASESINAN A UN MATRIMONIO Y A SUS DOS HIJAS EN SU VIVIENDA",
  "martes 29-DIC, por ruta (Radio Fórmula 20261229-0036; Diario de Yucatán 2026/12/29)", "<b>4 muertos</b> de una familia, 2 de ellas menores de edad", ["Radio Fórmula (20261229)", "Diario de Yucatán (2026/12/29)", "Revista Espejo (2026/12/29)"],
  dict(tipo="homicidio", lug="Vivienda del fracc. Santa Fe, sur de Mazatlán (titulares)", cuando="Mar 29-dic (ruta) · ~11:00 (resumen)", vic="<b>4 muertos: padre, madre y dos hijas</b>, de 10 y 12 años (titulares)", agr=NI, modus="<b>Ataque dentro del domicilio</b>, mientras dormían (titular)", armas=AF, rsv="hora por resumen"),
  N=3, R=5, mu=4, impacto="grande", nac="Radio Fórmula · N+ · Animal Político", campo=HR, desl="Se cuenta aquí y no en la ficha del resto de la jornada del martes. Edad de la mayor: 12 o «menor de 15», según el medio.")
q("mzl29", "rojo", SIN, "Mazatlán (varias colonias)", D29, "martes 29, por ruta; a lo largo del día", RUTA29,
  "SINALOA · MAZATLÁN — MARTES 29: OTROS NUEVE MUERTOS Y DOCE HERIDOS EN ATAQUES DISTINTOS",
  "martes 29-DIC, por ruta (Los Noticieristas 2026/12/29 y 2026/12/30, nota 167729); Meganoticias: «Ataques dejan al menos 13 muertos y 12 heridos en Mazatlán»", "<b>9 muertos</b> (13 del día menos 4 de @sfe@) y 12 heridos", ["Los Noticieristas (2026/12/30)", "Luz Noticias (2026-12-29)", "Línea Directa (2026-12-29)"],
  dict(tipo="homicidio", lug="Mazatlán: Olímpica, Santa Teresa y otras (titulares)", cuando="Mar 29-dic (ruta) · a lo largo del día", vic="<b>9 muertos</b> (13 del día, por titular, menos los 4 de Santa Fe; cálculo propio) · <b>12 heridos</b> (titular) · entre los muertos, <b>una niña</b>; su padre, herido (titular)", agr=NI, modus="<b>Ataques a balazos separados</b>, varios contra viviendas (titulares)", armas=AF, rsv="recuento de medios, no oficial"),
  N=1, R=6, mu=9, he=12, impacto="grande", nac="MVS", campo="recuento de medios; ningún agregado de autoridad para el municipio", desl="Misma agrupación que la ficha del lunes. Otro recuento da 16 heridos (resumen). Olímpica: 1 o 2 muertos, según el medio.")
q("escu", "rojo", SIN, "Escuinapa (Centro y col. Azteca)", D28, "lunes 28, por ruta; ~01:30 y tarde, locales (solo por resumen)", RUTA28,
  "SINALOA · ESCUINAPA — ASESINAN A CUATRO HOMBRES EN DOS ATAQUES, TRES DE ELLOS JUNTOS",
  "lunes 28-DIC, por ruta (La Silla Rota 2026/12/28, nota 543415); Meganoticias: «Asesinan a cuatro hombres en menos de un día en Escuinapa»", "<b>4 hombres muertos</b> en dos ataques", ["Diario de Yucatán (2026/12/28)", "La Silla Rota (2026/12/28)", "La Razón (2026/12/29)"],
  dict(tipo="homicidio", lug="Escuinapa: Centro (titular) y col. Azteca (resumen)", cuando="Lun 28-dic (ruta) · ~01:30 local, 02:30 CDMX, y por la tarde (resumen)", vic="<b>4 hombres muertos</b> (titular): 3 en el Centro (titular) y 1 en la col. Azteca (resumen)", agr=NI, modus="<b>Ataque a tres hombres sentados en la vía pública</b> y, horas después, a un motociclista (resumen)", armas=AF, rsv="mecánica por resumen"),
  N=2, R=4, mu=4, impacto="grande", nac="La Silla Rota · La Razón", campo=HR, desl="Dos ataques en una ficha, como los publican los medios; vínculo no acreditado. ARG-180-003 (Escuinapa): otro hecho.")
q("ario", "rojo", MIC, "Ario (Las Escobillas)", D27, "domingo 27, por ruta; ~20:00 (solo por resumen)", RUTA27,
  "MICHOACÁN · ARIO — EMBOSCAN Y MATAN A TRES HOMBRES QUE VOLVÍAN A CABALLO DE UN JARIPEO",
  "domingo 27-DIC, por ruta (Media News 2026/12/27: «Asesinan a balazos a tres caballerangos en Las Escobillas, Ario de Rosales»)", "<b>3 hombres muertos</b>", ["Media News (2026/12/27)", "Changoonga (2026/12/27)", "El Independiente (2026/12/30)"],
  dict(tipo="homicidio", lug="Las Escobillas, Ario de Rosales (titulares); en una brecha (resumen)", cuando="Dom 27-dic (ruta) · ~20:00 (resumen)", vic="<b>3 hombres muertos</b> (titulares)", agr=NI, modus="<b>Ataque a balazos a jinetes en una brecha</b>, al regresar de un jaripeo (titulares)", armas=AF, aut="Fiscalía de Michoacán (citada por medios); sin comunicado leído", rsv="hora por resumen"),
  N=1, R=7, mu=3, impacto="grande", nac="El Independiente", campo=HR, desl="Sin ficha previa. Distinto de Opopeo, aunque los medios los agregan (5 muertos en dos municipios).")
q("opop", "rojo", MIC, "Salvador Escalante (Opopeo)", D28, "publicado el lunes 28, por ruta; noche del domingo 27 (solo por resumen)", P28,
  "MICHOACÁN · SALVADOR ESCALANTE — ASESINAN A UN HOMBRE Y A SU HIJA EN OPOPEO",
  "publicado el lunes 28-DIC, por ruta (Grupo Marmor 2026/12/28: «Padre e hija son asesinados por sujetos armados en Opopeo»)", "<b>2 muertos</b>, padre e hija", ["Grupo Marmor (2026/12/28)", "El Independiente (2026/12/30)"],
  dict(tipo="homicidio", lug="Opopeo (titulares); la joven, en la brecha a El Tepetate (resumen)", cuando="Publicado el lun 28-dic (ruta) · noche del dom 27 (resumen)", vic="<b>2 muertos: un hombre y su hija</b> (titulares)", agr="Sujetos armados (titular) · sin detenidos publicados", modus="<b>Ataque a balazos</b>; la joven fue privada de la libertad y hallada muerta en otro punto (resumen)", armas=AF, aut="Fiscalía de Michoacán (citada por medios); sin comunicado leído", rsv="hora por resumen"),
  N=1, R=8, mu=2, impacto="grande", nac="El Independiente", campo=HR, desl="Sin ficha previa. ARG-109-001 (Opopeo, agosto): otro hecho.")
q("leon", "rojo", GUA, "León (Ampliación San Francisco)", D28, "publicado el lunes 28, por ruta; domingo 27, ~18:00 (solo por resumen)", P28,
  "GUANAJUATO · LEÓN — IRRUMPEN EN UNA VIVIENDA Y MATAN A TRES PERSONAS",
  "publicado el lunes 28-DIC, por ruta (Diario de Yucatán 2026/12/28: «Dos familias son atacadas a balazos en viviendas de León, Guanajuato; reportan cinco muertos»)", "<b>3 muertos</b> en su vivienda (resumen)", ["Diario de Yucatán (2026/12/28)", "Síntesis (2026/12/29)", "El Heraldo de SLP (2026/12/29)", "El Vigía (2026/12/29)"],
  dict(tipo="homicidio", lug="Vivienda en Ampliación San Francisco, León (resumen)", cuando="Publicado el lun 28-dic (ruta) · dom 27, ~18:00 (resumen)", vic="<b>3 muertos</b>: 2 hombres y 1 mujer (resumen); los titulares dan 5 entre dos viviendas; la otra es ARG-182-002 y no se cuenta aquí", agr=NI, modus="<b>Irrupción armada en una vivienda</b> (titulares)", armas=AF, rsv="reparto por vivienda, resumen"),
  N=2, R=5, mu=3, impacto="grande", nac="El Universal · López-Dóriga", campo="hora, colonia y reparto de víctimas solo por resumen", desl="La otra vivienda es ARG-182-002: sus muertos no se cuentan aquí. La pareja de esa vivienda murió, según titular de Noticias Vespertinas. Otro medio titula tres hombres.")
q("sala", "rojo", GUA, "Salamanca (Campos Nuevos)", D27, "domingo 27, por ruta; ~16:30 (solo por resumen)", RUTA27,
  "GUANAJUATO · SALAMANCA — ATAQUE EN CAMPOS DE FUTBOL: UN MUERTO Y UN HERIDO",
  "domingo 27-DIC, por ruta (La Silla Rota 2026/12/27, nota 543316: «Nuevo ataque en campos de futbol de Salamanca deja un muerto»)", "<b>1 muerto y 1 herido</b> en campos de futbol", ["La Silla Rota (2026/12/27)", "Correo (2026/dec/27)", "MVS (2026/12/28)", "Correo (2026/dec/29)"],
  dict(tipo="homicidio", lug="Campos Nuevos, Salamanca (titulares)", cuando="Dom 27-dic (ruta) · ~16:30 (resumen)", vic="<b>1 hombre muerto y 1 herido</b> (titulares)", agr=NI, modus="<b>Disparos durante partidos de futbol</b>; la autoridad municipal descarta a un grupo armado (titular) y habla de riña (resumen)", armas=AF, aut="Seguridad Pública de Salamanca (citada por medios)", rsv="ataque o riña, contradicho"),
  N=2, R=3, mu=1, he=1, impacto="mediano", nac="Milenio · MVS", campo="mecánica contradicha; hora solo por resumen", desl="Sin ficha previa. Si se confirma la riña, el color no cambia: hay muerto y herido.")
q("leonp", "rojo", GUA, "León (Santa María de Cementos)", D28, "lunes 28, por ruta; hora no fijada", RUTA28,
  "GUANAJUATO · LEÓN — MATAN AL PADRE DE UNA POLICÍA MUNICIPAL Y HIEREN A UN MOTOCICLISTA",
  "lunes 28-DIC, por ruta (Correo 2026/dec/28, nota 174934: «Matan a padre de policía y hieren a motociclista en Santa María de Cementos»)", "<b>1 muerto y 1 herido</b>", ["Correo (2026/dec/28)", "AM (2026/12/29)", "Debate (20261229)"],
  dict(tipo="homicidio", lug="Santa María de Cementos, León (titulares)", cuando="Lun 28-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b>, padre de una policía municipal, <b>y 1 motociclista herido</b> (titulares)", agr=NI, modus="<b>Ataque armado</b> (titulares)", armas=AF, rsv="hora no publicada"),
  N=1, R=2, mu=1, he=1, impacto="mediano", nac="Debate", campo="hora no fijada; ninguna fuente institucional", desl="La víctima no es autoridad; que el parentesco sea el móvil no consta.")
q("apas", "rojo", GUA, "Apaseo el Alto (San Vicente–Ojo de Agua)", D30, "publicado el miércoles 30, por ruta; noche del martes 29 (solo por resumen)", P30,
  "GUANAJUATO · APASEO EL ALTO — MATAN A TRES HOMBRES EN UN CAMINO RURAL",
  "publicado el miércoles 30-DIC, por ruta (AM 2026/12/30, nota 1882572: «Ataque armado en camino rural de Apaseo el Alto deja tres hombres muertos»)", "<b>3 hombres muertos</b>", ["AM (2026/12/30)", "Infobae (2026/12/30)"],
  dict(tipo="homicidio", lug="Camino rural de Apaseo el Alto (titulares), entre San Vicente y Ojo de Agua (resumen)", cuando="Publicado el mié 30-dic (ruta) · noche del mar 29 (resumen)", vic="<b>3 hombres muertos</b> (titulares)", agr="Huyeron (resumen) · sin detenidos publicados", modus="<b>Ataque armado en un camino rural</b> (titulares)", armas=AF, rsv="hora por resumen"),
  N=2, R=4, mu=3, impacto="grande", nac="Infobae · Telediario", campo=HR, desl="El triple homicidio del autolavado (19-feb-2026, mismo municipio) es otro hecho.")
q("cate", "rojo", VER, "Catemaco", D28, "lunes 28, por ruta; ~19:20 (solo por resumen)", RUTA28,
  "VERACRUZ · CATEMACO — ASESINAN A BALAZOS A UN HOMBRE Y A SU ESPOSA",
  "lunes 28-DIC, por ruta (La Silla Rota 2026/12/28, nota 543449; Imagen del Golfo 20261229-0011)", "<b>2 muertos</b>, un hombre y su esposa", ["La Silla Rota (2026/12/28)", "Imagen del Golfo (20261229)", "Radio Fórmula (20261229)", "El Financiero (2026/12/29)"],
  dict(tipo="homicidio", lug="Catemaco (titulares); carretera federal (resumen)", cuando="Lun 28-dic (ruta) · ~19:20 (resumen)", vic="<b>2 muertos: un hombre y su esposa</b> (titulares); dos menores, ilesos (titular)", agr=NI, modus="<b>Ataque armado contra su vehículo</b> (resumen)", armas=AF, aut="Fiscalía de Veracruz (citada por medios); sin comunicado leído", rsv="hora y mecánica, resumen"),
  N=6, R=4, mu=2, impacto="grande", nac="Reforma · Excélsior · El Financiero · Radio Fórmula", campo=HR, desl="Sin ficha previa. Rutas con alias: se citan por emisor y número.")
q("apod", "rojo", NLE, "Apodaca (col. Metroplex)", D28, "lunes 28, por ruta; ~16:55 (solo por resumen)", RUTA28,
  "NUEVO LEÓN · APODACA — MATAN A UN HOMBRE Y A UN NIÑO DE SEIS AÑOS; UNA MUJER, HERIDA",
  "lunes 28-DIC, por ruta (MVS 2026/12/28, nota 758279: «Ataque armado deja sin vida a niño de 6 años y a un hombre en Apodaca»)", "<b>2 muertos</b>, un hombre y un niño de 6 años, <b>y 1 herida</b>", ["MVS (2026/12/28)", "Infobae (2026/12/30)"],
  dict(tipo="homicidio", lug="Apodaca (titulares), col. Metroplex (titular)", cuando="Lun 28-dic (ruta) · ~16:55 (resumen)", vic="<b>2 muertos: un hombre y un niño de 6 años</b> (titulares); <b>1 mujer herida</b> (titulares)", agr="Vehículo contradicho: motocicleta o automóvil (resumen) · sin detenidos publicados", modus="<b>Ataque a balazos</b> (titular) contra un automóvil (resumen)", armas=AF, rsv="hora y vehículo, resumen"),
  N=4, R=3, mu=2, he=1, impacto="grande", nac="MVS · Excélsior · N+ · Infobae", campo=HR, desl="Sin ficha previa.")
q("vill", "rojo", ZAC, "Villanueva (Tuxtuac)", D29, "publicado el martes 29, por ruta; lunes 28, ~21:30 (solo por resumen)", P29,
  "ZACATECAS · VILLANUEVA — BALEAN EN CARRETERA A UN GRUPO MUSICAL: UN MUERTO Y UN HERIDO",
  "publicado el martes 29-DIC, por ruta (Infobae 2026/12/29; Debate 20261229-0149)", "<b>1 muerto y 1 herido</b> de un grupo musical", ["Infobae (2026/12/29)", "Debate (20261229)", "Tribuna (2026/12/29)", "Heraldo de México (2026/12/29)"],
  dict(tipo="homicidio", lug="Carretera en Villanueva (titulares), Tuxtuac (resumen)", cuando="Publicado el mar 29-dic (ruta) · lun 28, ~21:30 (resumen)", vic="<b>1 músico muerto y 1 herido</b> (titular); «varios heridos», según otro", agr=NI, modus="<b>Disparos contra la camioneta de un grupo que volvía de tocar</b> (titulares)", armas=AF, aut="Fiscalía de Zacatecas (citada por medios); sin comunicado leído", rsv="heridos: uno o varios"),
  N=3, R=4, mu=1, he=1, impacto="mediano", nac="Infobae · Debate · Heraldo de México", campo="heridos contradichos; hora solo por resumen", desl="Se cuenta el mínimo de heridos. ARG-163-021, -022, ARG-167-001 y ARG-174-001 (mismo municipio): otros hechos.")
q("tepa", "rojo", PUE, "Tepanco de López", D30, "publicado el miércoles 30, por ruta; noche del martes 29 (solo por resumen)", P30,
  "PUEBLA · TEPANCO DE LÓPEZ — MATAN A DOS TRABAJADORES DE UNA TAQUERÍA EN LA CARRETERA FEDERAL",
  "publicado el miércoles 30-DIC, por ruta (Síntesis 2026/12/30); Diario Cambio: «Doble asesinato en Tepanco: ejecutan a taquero y a mesera en la federal México-Veracruz»", "<b>2 muertos</b>, un taquero y una mesera", ["Síntesis (2026/12/30)"],
  dict(tipo="homicidio", lug="Taquería en la federal México–Veracruz, Tepanco de López (titulares)", cuando="Publicado el mié 30-dic (ruta) · noche del mar 29 (resumen)", vic="<b>2 muertos: un hombre y una mujer</b>, trabajadores del negocio (titulares); él, de 17 años, según un titular; edades contradichas", agr=NI, modus="<b>Ataque armado en un comercio de carretera</b> (titulares)", armas=AF, rsv="hora por resumen"),
  N=3, R=5, mu=2, impacto="grande", nac="Milenio · N+ · UnoTV", campo=HR, desl="Sin ficha previa.")
q("juar", "rojo", CHH, "Ciudad Juárez (Praderas de Oriente)", D28, "lunes 28, por ruta; hora no fijada", RUTA28,
  "CHIHUAHUA · CIUDAD JUÁREZ — MATAN A BALAZOS A DOS HOMBRES EN UNA VIVIENDA",
  "lunes 28-DIC, por ruta (Somos Juárez 2026/12/28: «Matan a dos dentro de vivienda en Praderas de Oriente»; El Diario 2026/dec/28, nota 1155060)", "<b>2 hombres muertos</b> en una vivienda", ["Somos Juárez (2026/12/28)", "El Diario (2026/dec/28)", "El Diario de Chihuahua (2026/dec/28)"],
  dict(tipo="homicidio", lug="Vivienda en Praderas de Oriente, Ciudad Juárez (titulares)", cuando="Lun 28-dic (ruta) · noche (resumen)", vic="<b>2 hombres muertos</b> (titulares)", agr=NI, modus="<b>Ataque a balazos en una vivienda</b> (titulares)", armas=AF, rsv="hora por resumen"),
  R=7, mu=2, impacto="grande", campo=HR, desl="Sin ficha previa.")
q("maza", "rojo", CHP, "Mazatán (San José Los Llanos)", D29, "publicado el martes 29, por ruta; noche del lunes 28 (solo por resumen)", P29,
  "CHIAPAS · MAZATÁN — MATAN A UNA MUJER Y HIEREN A SU HIJO ADOLESCENTE",
  "publicado el martes 29-DIC, por ruta (El Orbe 2026/12/29: «Ataque armado deja una persona sin vida y un herido en Mazatán»)", "<b>1 mujer muerta y 1 adolescente herido</b>", ["El Orbe (2026/12/29)", "Diario de Yucatán (2026/12/29)"],
  dict(tipo="homicidio", lug="Mazatán (titulares); cantón San José Los Llanos (resumen)", cuando="Publicado el mar 29-dic (ruta) · noche del lun 28 (resumen)", vic="<b>1 mujer muerta y su hijo adolescente herido</b> (titulares)", agr="Presuntamente, la pareja de la víctima; huyó (resumen) · sin detenidos publicados", modus="<b>Ataque a balazos</b> (titulares); violencia de pareja, hipótesis", armas=AF, aut="Fiscalía de Chiapas, protocolo de feminicidio (citada por medios)", rsv="agresor, solo por resumen"),
  N=2, R=4, mu=1, he=1, impacto="mediano", nac="Telediario · El Universal", campo="hora y agresor solo por resumen", desl="Mazatán, Chiapas; no confundir con Mazatlán. ARG-173-021: otro hecho. Una nota de El Orbe del 28 habla de dos muertos en Mazatán: sin arbitrar.")
q("herm", "rojo", SON, "Hermosillo y Santa Ana", D27, "domingo 27, por ruta; hora no publicada", RUTA27,
  "SONORA · HERMOSILLO Y SANTA ANA — BUSCADORAS LOCALIZAN RESTOS HUMANOS EN DOS SITIOS",
  "domingo 27-DIC, por ruta (Infoson 2026/12/27: «Localizan restos humanos en Hermosillo y Santa Ana»)", "<b>Restos humanos</b> en dos sitios; número de personas no publicado", ["Infoson (2026/12/27)"],
  dict(tipo="hallazgo", lug="Hermosillo y Santa Ana (titular); carretera 26 y ejido El Claro (resumen)", cuando="Dom 27-dic (ruta) · hora no publicada", vic="<b>Restos humanos</b> (titular); número de personas no publicado", modus="<b>Hallazgo de un colectivo de búsqueda</b>: una fosa y una osamenta (resumen)", rsv="sin dictamen pericial publicado"),
  ["hora no publicada", FR, RET], R=3, impacto="mediano", campo="hora no publicada; sin dictamen", desl="No suma a cuerpos: cantidad no publicada. Dos sitios en una ficha, como los publica el medio.")
# ======================= AMARILLOS
q("nay", "amarillo", NAY, "Tuxpan", D28, "publicado el lunes 28, por ruta; noche del domingo 27 (solo por resumen)", P28,
  "NAYARIT · TUXPAN — AGENTES SIGUEN A PRESUNTOS SECUESTRADORES Y SON AGREDIDOS: DOS AGRESORES MUERTOS",
  "publicado el lunes 28-DIC, por ruta (Infobae 2026/12/28; El Independiente 2026/12/29)", "<b>2 agresores muertos</b> en enfrentamiento", ["Infobae (2026/12/28)", "El Independiente (2026/12/29)"],
  dict(tipo="autoridad", lug="Tuxpan, Nayarit (titulares)", cuando="Publicado el lun 28-dic (ruta) · noche del dom 27 (resumen)", vic="Ninguna entre los agentes (resumen)", agr="<b>2 muertos</b> (titulares); iban en dos vehículos (resumen)", modus="<b>Agresión a balazos a agentes que atendían un intento de secuestro</b> (titulares)", armas="Armas largas y un presunto explosivo artesanal asegurados, sin cifra (resumen)", aut="Fiscalía de Nayarit (citada por medios); sin comunicado leído", rsv="hora por resumen"),
  N=4, R=5, impacto="mediano", nac="Infobae · UnoTV · El Independiente · POSTA", campo=HR, desl="La autoridad inició la intervención: amarillo. Los 2 agresores no se suman a muertos por agresión.")
q("adol", "amarillo", SIN, "Mazatlán (autolavado)", D27, "domingo 27, por ruta; hora no publicada", RUTA27,
  "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN ADOLESCENTE EN UN AUTOLAVADO",
  "domingo 27-DIC, por ruta (Los Noticieristas 2026/12/27, nota 167475: «Asesinan a balazos a adolescente en un autolavado en Mazatlán»)", "<b>1 adolescente muerto</b>", ["Los Noticieristas (2026/12/27)"],
  dict(tipo="homicidio", lug="Autolavado en Mazatlán (titular)", cuando="Dom 27-dic (ruta) · hora no publicada", vic="<b>1 adolescente muerto</b> (titular), de 16 años (resumen)", agr=NI, modus="<b>Ataque a balazos en un comercio</b> (titular)", armas=AF, rsv="fuente única; sin hora"),
  ["hora no publicada", FR, RET], R=1, mu=1, conf="★★☆☆☆", campo="un solo medio; hora no publicada", desl="FUENTE ÚNICA. No se suma a la jornada del lunes 28.")
q("lope", "amarillo", SIN, "Culiacán (col. Adolfo López Mateos)", D29, "martes 29, por ruta; ~14:00 local, 15:00 CDMX (solo por resumen)", RUTA29,
  "SINALOA · CULIACÁN — ASESINAN A BALAZOS A UN HOMBRE AFUERA DE UN DOMICILIO",
  "martes 29-DIC, por ruta (Luz Noticias 2026-12-29, nota 321333: «Asesinan a balazos a un hombre en la colonia Adolfo López Mateos en Culiacán»)", "<b>1 hombre muerto</b>", ["Luz Noticias (2026-12-29)", "Línea Directa (2026-12-29)"],
  dict(tipo="homicidio", lug="Col. Adolfo López Mateos, Culiacán (titulares)", cuando="Mar 29-dic (ruta) · ~14:00 local, 15:00 CDMX (resumen)", vic="<b>1 hombre muerto</b> (titulares), de 50 años (titular)", agr=NI, modus="<b>Ataque a balazos afuera de un domicilio</b> (titular)", armas=AF, rsv="hora por resumen"),
  N=1, R=4, mu=1, impacto="mediano", nac="N+", campo=HR, desl="Ruta con nombre (Línea Directa 1756511): se cita por emisor y número.")
q("prad", "amarillo", SIN, "Culiacán (Prados del Sol)", D29, "martes 29, por ruta; madrugada (solo por resumen)", RUTA29,
  "SINALOA · CULIACÁN — ASESINAN A UN TRABAJADOR DE UN DEPÓSITO DE CERVEZA",
  "martes 29-DIC, por ruta (Los Noticieristas 2026/12/29, nota 167608: «Trabajador de depósito de cerveza es asesinado a balazos en el fraccionamiento Prados del Sol en Culiacán»)", "<b>1 hombre muerto</b> en su trabajo", ["Los Noticieristas (2026/12/29)"],
  dict(tipo="homicidio", lug="Depósito de cerveza, fracc. Prados del Sol, Culiacán (titulares)", cuando="Mar 29-dic (ruta) · madrugada (resumen)", vic="<b>1 hombre muerto</b>, trabajador del comercio (titular), de 63 años (titular)", agr=NI, modus="<b>Ataque a balazos en un comercio</b> (titulares)", armas=AF, rsv="hora por resumen"),
  R=2, mu=1, impacto="mediano", campo=HR, desl="Sin ficha previa.")
q("km29", "amarillo", CHH, "Ciudad Juárez (Km 29)", D28, "publicado el lunes 28, por ruta; día del hecho no fijado", P28,
  "CHIHUAHUA · CIUDAD JUÁREZ — ASESINAN A BALAZOS A UN HOMBRE EN EL KILÓMETRO 29",
  "publicado el lunes 28-DIC, por ruta (El Bordo 20261228-128783)", "<b>1 hombre muerto</b>", ["El Bordo (20261228)"],
  dict(tipo="homicidio", lug="Km 29, Ciudad Juárez (ruta)", cuando="Publicado el lun 28-dic (ruta) · día del hecho no fijado", vic="<b>1 hombre muerto</b> (ruta)", agr=NI, modus="<b>Ataque a balazos</b> (ruta)", armas=AF, rsv="fuente única; día no fijado"),
  R=1, mu=1, conf="★★☆☆☆", campo="un solo medio; día del hecho no fijado", desl="FUENTE ÚNICA. Distinto de Praderas de Oriente.")
q("coat", "amarillo", VER, "Coatzacoalcos (col. Ciudad Olmeca)", D28, "lunes 28, por ruta; ~22:00 (solo por resumen)", RUTA28,
  "VERACRUZ · COATZACOALCOS — MUERE UN JOVEN DE 18 AÑOS TRAS UN ATAQUE ARMADO",
  "lunes 28-DIC, por ruta (La Silla Rota 2026/12/28, nota 543393); XEU 1445287: «Muere joven de 18 años tras ataque armado en Coatzacoalcos»", "<b>1 hombre muerto</b>, de 18 años", ["La Silla Rota (2026/12/28)", "La Aldea (2026/12/29)"],
  dict(tipo="homicidio", lug="Coatzacoalcos (titulares); col. Ciudad Olmeca (resumen)", cuando="Lun 28-dic (ruta) · ~22:00 (resumen)", vic="<b>1 hombre muerto</b>, de 18 años (titular)", agr=NI, modus="<b>Ataque a balazos</b> (titulares)", armas=AF, rsv="hora por resumen"),
  R=4, mu=1, impacto="mediano", campo=HR, desl="ARG-182-001 (bar, 26-dic): otro hecho. Ruta con nombre: se cita por emisor y número.")
q("tuxv", "amarillo", VER, "Tuxpan", D29, "publicado el martes 29, por ruta; lunes 28 (solo por resumen)", P29,
  "VERACRUZ · TUXPAN — BALEAN A UN HOMBRE; INGRESA GRAVE A UN HOSPITAL",
  "publicado el martes 29-DIC, por ruta (La Aldea 2026/12/29: «…y otro ingresa grave a hospital en Tuxpan»)", "<b>1 hombre herido</b>, grave", ["La Aldea (2026/12/29)"],
  dict(tipo="agresion", lug="Tuxpan, Veracruz (titular)", cuando="Publicado el mar 29-dic (ruta) · lun 28 (resumen)", vic="<b>1 hombre herido</b>, grave (titular)", agr=NI, modus="<b>Ataque a balazos</b> (resumen)", armas=AF, rsv="texto compartido; sin hora"),
  R=1, he=1, conf="★★☆☆☆", campo="un solo texto, replicado por dos medios", desl="FUENTE ÚNICA: El Piñero y La Aldea comparten texto.")
q("cdmx", "amarillo", CMX, "Cuauhtémoc (La Lagunilla)", D29, "martes 29, por ruta; hora no fijada", RUTA29,
  "CIUDAD DE MÉXICO · CUAUHTÉMOC — ASESINAN A BALAZOS A UN JOVEN EN LA LAGUNILLA",
  "martes 29-DIC, por ruta (Telediario: «Hombre es asesinado a balazos en La Lagunilla hoy 29 de diciembre 2026»; N+)", "<b>1 hombre muerto</b>, de 20 años", ["Telediario (29-de-diciembre-2026)", "N+ (29-diciembre-2026)"],
  dict(tipo="homicidio", lug="La Lagunilla, límite con Tepito, alcaldía Cuauhtémoc (titulares)", cuando="Mar 29-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b>, de 20 años (titular)", agr=NI, modus="<b>Ataque a balazos</b> (titulares)", armas=AF, rsv="hora no publicada"),
  N=2, R=1, mu=1, impacto="mediano", nac="N+ · Telediario", campo="hora no fijada; ninguna fuente institucional", desl="La balacera de la col. Guerrero, mismo día según N+, va en vistos: sin fecha en la ruta.")
# ======================= VERDES
q("apat", "verde", MIC, "Apatzingán (Agua Buena)", D29, "boletín federal del martes 29", "MAR 29-DIC, BOLETÍN",
  "MICHOACÁN · APATZINGÁN — DETIENEN A UN HOMBRE CON TRES ARMAS Y 678 CARTUCHOS",
  "boletín federal del 29-DIC (leído)", "<b>1 detenido</b>; 2 armas largas, 1 corta, 22 cargadores, 678 cartuchos", [BF29, "Heraldo de México (2026/12/30)"],
  dict(tipo="armamento", lug="Agua Buena, Apatzingán (boletín)", cuando="Mar 29-dic (boletín)", agr="<b>1 detenido</b> (boletín)", modus="<b>Posesión de armamento y 1 kg de marihuana</b> (boletín)", armas="<b>2 largas, 1 corta, 22 cargadores, 678 cartuchos</b> (boletín)", aut="Guardia Nacional (boletín)", rsv="hora no publicada"),
  I=1, N=1, R=2, conf="★★★★☆", impacto="mediano", inst="SSPC (leído)", nac="Heraldo de México", campo="hora no publicada", desl="Sin ficha previa.")
q("cami", "verde", SIN, "Culiacán (Caminaguato)", D29, "boletín federal del martes 29", "MAR 29-DIC, BOLETÍN",
  "SINALOA · CULIACÁN — DOS DETENIDOS CON ARMAS LARGAS Y MARIHUANA EN CAMINAGUATO",
  "boletín federal del 29-DIC (leído)", "<b>2 detenidos</b>; 2 armas largas, 4 cargadores, 7 kg de marihuana", [BF29],
  dict(tipo="detencion", lug="Caminaguato, Culiacán (boletín)", cuando="Mar 29-dic (boletín)", agr="<b>2 detenidos</b> (boletín)", modus="<b>Posesión de armas y 7 kg de marihuana</b> (boletín)", armas="<b>2 largas y 4 cargadores</b> (boletín)", aut="SSPC (boletín)", rsv="sin medio que lo corrobore"),
  I=1, inst="SSPC (leído)", impacto="mediano", campo="fuente oficial única", desl="Sin ficha previa.")
q("hmo", "verde", SON, "Hermosillo (Sacramento y Privadas del Real)", D29, "boletín federal del martes 29", "MAR 29-DIC, BOLETÍN",
  "SONORA · HERMOSILLO — CUATRO DETENIDOS CON ARMAS CORTAS Y DROGA",
  "boletín federal del 29-DIC (leído)", "<b>4 detenidos</b>; 2 armas cortas, 1 cargador, 3 cartuchos, 30 dosis", [BF29],
  dict(tipo="detencion", lug="Sacramento y Privadas del Real, Hermosillo (boletín)", cuando="Mar 29-dic (boletín)", agr="<b>4 detenidos</b> (boletín)", modus="<b>Posesión de armas y droga en dosis</b>: 25 y 5 (boletín)", armas="<b>2 cortas, 1 cargador, 3 cartuchos</b> (boletín)", aut="Marina y Policía Estatal (boletín)", rsv="sin medio que lo corrobore"),
  I=1, inst="SSPC (leído)", campo="fuente oficial única", desl="30 dosis: suma propia. Sin ficha previa.")
q("leox", "verde", GUA, "León (col. Los Andrade)", D28, "boletín federal del lunes 28", "LUN 28-DIC, BOLETÍN",
  "GUANAJUATO · LEÓN — TRES DETENIDOS POR EXTORSIÓN EN UN CATEO",
  "boletín federal del 28-DIC (leído)", "<b>3 detenidos</b> por extorsión", [BF28],
  dict(tipo="detencion", lug="Col. Los Andrade, León (boletín)", cuando="Lun 28-dic (boletín)", agr="<b>3 detenidos</b> (boletín)", modus="<b>Extorsión</b>; cateo (boletín)", aut="Guardia Nacional, FGR y Fiscalía estatal (boletín)", rsv="sin medio que lo corrobore"),
  I=1, inst="SSPC (leído)", impacto="mediano", campo="fuente oficial única", desl="Vínculo con los homicidios de León, no acreditado.")
q("acag", "verde", GRO, "Acapulco (La Poza)", D28, "lunes 28, por comunicado", "LUN 28-DIC, COMUNICADO",
  "GUERRERO · ACAPULCO — APREHENDEN A UN HOMBRE POR EL HOMICIDIO DE UNA PERSONA MENOR DE EDAD",
  "FGE Guerrero 7868, 28-DIC 18:08 (leído)", "<b>1 detenido</b> por homicidio calificado", ["fiscaliaguerrero.gob.mx, 7868, 28-dic 18:08 (leído)", BF28],
  dict(tipo="detencion", lug="Col. La Poza (Fiscalía) o Progreso (boletín federal), Acapulco", cuando="Lun 28-dic (comunicado)", vic="1 persona menor de edad; hecho del 22-ago, fuera del corte (comunicado)", agr="<b>1 detenido</b> (comunicado)", modus="<b>Homicidio calificado</b> (comunicado)", aut="Fiscalía de Guerrero (comunicado) · SSPC (boletín)", rsv="colonia difiere entre emisores"),
  I=2, inst="FGE Guerrero y SSPC (leídos)", campo="colonia contradicha; sin medio nacional", desl="POSIBLE DUPLICIDAD entre emisores: se cuenta una sola detención.")
q("jalp", "verde", JAL, "Guadalajara", D28, "lunes 28, por comunicado", "LUN 28-DIC, COMUNICADO",
  "JALISCO · GUADALAJARA — APREHENDEN A UN HOMBRE POR DISPARAR CONTRA POLICÍAS DE TLAJOMULCO",
  "Fiscalía de Jalisco 2392, 29-DIC 15:06 (leído)", "<b>1 detenido</b> por ataque a policías", ["fiscalia.jalisco.gob.mx, 2392, 29-dic 15:06 (leído)"],
  dict(tipo="detencion", lug="Guadalajara (comunicado)", cuando="Lun 28-dic (comunicado)", vic="Policías de Tlajomulco; hecho del 14-dic, fuera del corte (comunicado)", agr="<b>1 detenido</b> (comunicado)", modus="<b>Disparos contra policías</b> (comunicado)", aut="Fiscalía de Jalisco (comunicado)", rsv="sin medio que lo corrobore"),
  I=1, inst="Fiscalía de Jalisco (leído)", impacto="mediano", campo="fuente oficial única", desl="Se cuenta la detención, no el ataque previo.")
q("irap", "verde", GUA, "Irapuato (San Juan de Retana)", D28, "boletín federal del lunes 28", "LUN 28-DIC, BOLETÍN",
  "GUANAJUATO · IRAPUATO — ASEGURAN 105 KILOS DE MARIHUANA",
  "boletín federal del 28-DIC (leído)", "<b>105 kg de marihuana</b> y 300 g de metanfetamina; ningún detenido publicado", [BF28],
  dict(tipo="aseguramiento", lug="San Juan de Retana, Irapuato (boletín)", cuando="Lun 28-dic (boletín)", modus="<b>105 kg de marihuana, 300 g de metanfetamina y 1 vehículo</b> (boletín)", aut="Guardia Nacional y Policía Estatal (boletín)", rsv="sin medio que lo corrobore"),
  I=1, inst="SSPC (leído)", campo="fuente oficial única", desl="Los 12 kg de metanfetamina de Rincón de los Arcos (2 detenidos) son del 23-dic, según medios: en seguimientos.")
q("salt", "verde", COA, "Saltillo (col. Saltillo 2000)", D29, "boletín federal del martes 29", "MAR 29-DIC, BOLETÍN",
  "COAHUILA · SALTILLO — CATEO CON 80 KILOS DE MARIHUANA",
  "boletín federal del 29-DIC (leído)", "<b>80 kg de marihuana</b>; ningún detenido publicado", [BF29],
  dict(tipo="aseguramiento", lug="Col. Saltillo 2000, Saltillo (boletín)", cuando="Mar 29-dic (boletín)", modus="<b>80 kg de marihuana</b> en un cateo (boletín)", aut="Gabinete de Seguridad (boletín)", rsv="sin medio que lo corrobore"),
  I=1, inst="SSPC (leído)", campo="fuente oficial única", desl="Sin ficha previa.")
q("tres", "verde", VER, "Tres Valles (Campo Texas)", D28, "boletín federal del lunes 28", "LUN 28-DIC, BOLETÍN",
  "VERACRUZ · TRES VALLES — LOCALIZAN CUATRO TRACTOCAMIONES Y DOS CAJAS ROBADAS",
  "boletín federal del 28-DIC (leído)", "<b>4 tractocamiones, 2 cajas secas robadas y 1 dolly</b>; ningún detenido publicado", [BF28],
  dict(tipo="autotransporte", lug="Campo Texas, Tres Valles (boletín)", cuando="Lun 28-dic (boletín)", modus="<b>Acopio de autotransporte robado</b>, hipótesis: 4 tractocamiones, 2 cajas con reporte de robo y 1 dolly (boletín)", aut="Marina y Policía Estatal (boletín)", rsv="sin medio que lo corrobore"),
  I=1, inst="SSPC (leído)", campo="fuente oficial única", desl="Sin ficha previa.")
q("cerr", "verde", VER, "Cerro Azul (col. Deportiva)", D29, "boletín federal del martes 29", "MAR 29-DIC, BOLETÍN",
  "VERACRUZ · CERRO AZUL — DOS DETENIDOS CON 1,200 KILOS DE PIROTECNIA",
  "boletín federal del 29-DIC (leído)", "<b>2 detenidos</b>; 1,200 kg de pirotecnia", [BF29],
  dict(tipo="pirotecnia", lug="Col. Deportiva, Cerro Azul (boletín)", cuando="Mar 29-dic (boletín)", agr="<b>2 detenidos</b> (boletín)", modus="<b>1,200 kg de pirotecnia</b> (boletín)", aut="Gabinete de Seguridad (boletín)", rsv="sin medio que lo corrobore"),
  I=1, inst="SSPC (leído)", campo="fuente oficial única", desl="La pirotecnia no se cuenta como explosivo del módulo de armamento. Acayucan (81 kg): otro sitio, sin ficha.")
q("sanj", "verde", QRO, "San Juan del Río (Centro)", D28, "agregado federal publicado el 28, 09:58; día no publicado", P28,
  "QUERÉTARO · SAN JUAN DEL RÍO — CATEO CON 14 ARMAS, DOS GRANADAS Y 1,022 CARTUCHOS",
  "agregado federal del 23 al 27-DIC (leído)", "<b>13 armas largas, 1 corta, 2 granadas, 56 cargadores, 1,022 cartuchos</b>; ningún detenido publicado", [BFA, "Expreso (2026/12/28)", "Código Qro (2026/12/28)"],
  dict(tipo="armamento", lug="Inmueble en el Centro de San Juan del Río (boletín)", cuando=AGR, modus="<b>Cateo a un depósito de armas</b> (boletín)", armas="<b>13 largas, 1 corta, 2 granadas, 56 cargadores, 1,022 cartuchos</b>, 3 culatas y 3 cañones (boletín)", aut="Ejército, Fiscalía y Policía Estatal (boletín)", rsv="día no publicado"),
  [RETP], I=1, R=5, inst="SSPC (leído)", impacto="grande", campo=NODIA, desl="Por el inmueble no se halló hecho violento previo. Distinto de los 8 detenidos del 24-dic en el mismo municipio.")
q("rosa", "verde", SIN, "El Rosario (col. La Cruz)", D28, "agregado federal publicado el 28, 09:58; día no publicado", P28,
  "SINALOA · EL ROSARIO — EJÉRCITO ASEGURA 109 PIEZAS DE QUÍMICOS EXPLOSIVOS",
  "agregado federal del 23 al 27-DIC (leído)", "<b>109 piezas de químicos explosivos</b> y 1 arma larga; ningún detenido publicado", [BFA, "Los Noticieristas (2026/12/28)"],
  dict(tipo="armamento", lug="Col. La Cruz, El Rosario (boletín)", cuando=AGR, modus="<b>Acopio de material explosivo</b> (boletín)", armas="<b>109 piezas de químicos explosivos, 1 larga</b> y 2 chalecos (boletín)", aut="Ejército (boletín)", rsv="día no publicado"),
  [RETP], I=1, R=2, inst="SSPC (leído)", impacto="grande", campo=NODIA, desl="Un resumen dice lunes 28: incompatible con el agregado, que cierra el 27. Tipo de químico, no publicado.")
q("reyn", "verde", TAM, "Reynosa (ej. Pancho Villa)", D28, "agregado federal publicado el 28, 09:58; sábado 26 (solo por resumen)", P28,
  "TAMAULIPAS · REYNOSA — ASEGURAN CUATRO ARMAS LARGAS Y UN VEHÍCULO CON BLINDAJE ARTESANAL",
  "agregado federal del 23 al 27-DIC (leído)", "<b>4 armas largas, 25 cargadores, 120 cartuchos</b> y 1 vehículo con blindaje artesanal; ningún detenido publicado", [BFA, "El Diario (2026/dec/27)", "Luces del Siglo (2026/12/28)"],
  dict(tipo="armamento", lug="Ejido Pancho Villa, Reynosa (boletín)", cuando=AGR + " · sáb 26 (resumen)", modus="<b>Vehículo con blindaje artesanal y armamento</b> (boletín)", armas="<b>4 largas, 25 cargadores, 120 cartuchos</b> (boletín)", aut="Ejército (boletín)", rsv="evento anterior, por resumen"),
  [RETP], I=1, N=1, R=2, conf="★★★★☆", inst="SSPC (leído)", nac="El Diario", impacto="mediano", campo=NODIA, desl="Medios lo atribuyen al Cártel del Golfo (titular). ARG-182-004 (cisterna): otro hecho.")
q("vcar", "verde", PUE, "Venustiano Carranza (México–Tuxpan)", D28, "agregado federal publicado el 28, 09:58; sábado 26 (solo por resumen)", P28,
  "PUEBLA · VENUSTIANO CARRANZA — UN DETENIDO CON ARMA CORTA Y DROGA EN LA MÉXICO–TUXPAN",
  "agregado federal del 23 al 27-DIC (leído)", "<b>1 detenido</b>; 1 arma corta y 35 dosis", [BFA],
  dict(tipo="detencion", lug="Carretera México–Tuxpan, Venustiano Carranza (boletín)", cuando=AGR + " · sáb 26 (resumen)", agr="<b>1 detenido</b> (boletín)", modus="<b>Posesión de arma y droga en dosis</b>: 30 y 5 (boletín)", armas="<b>1 corta</b> (boletín)", aut="Marina y Policía Estatal (boletín)", rsv="evento anterior, por resumen"),
  [RETP], I=1, R=3, inst="SSPC (leído)", campo=NODIA, desl="35 dosis: suma propia. El vínculo con el detenido que publican medios de Puebla es probable, no confirmado.")
q("juch", "verde", OA, "Juchitán (Novena Sección)", D27, "publicado el domingo 27, por ruta; día no publicado", P27,
  "OAXACA · JUCHITÁN — CINCO DETENIDOS CON 147 CARTUCHOS Y METANFETAMINA",
  "publicado el domingo 27-DIC, por ruta (La Jornada 2026/12/27); FGEO 3,115 y agregado federal (leídos)", "<b>5 detenidos</b>; 147 cartuchos y 3 kg de metanfetamina", ["portal.fgeo.gob.mx, 3,115, 28-dic 08:30 (leído)", "La Jornada (2026/12/27)", BFA],
  dict(tipo="detencion", lug="Novena Sección (Fiscalía) o Centro (boletín federal), Juchitán", cuando="Publicado el dom 27-dic (ruta) · día no publicado", agr="<b>5 detenidos</b>, presuntos integrantes de una célula local (titular)", modus="<b>Posesión de munición y 3 kg de metanfetamina</b> (boletín)", armas="<b>147 cartuchos 9 mm</b> (Fiscalía)", aut="Marina, SSPC y Fiscalía de Oaxaca (boletines)", rsv="día no publicado"),
  [RETP], I=2, N=2, R=3, conf="★★★★☆", inst="FGEO y SSPC (leídos)", nac="La Jornada · El Universal", impacto="mediano", campo=NODIA, desl="Un solo hecho en tres emisores (5 detenidos y 147 cartuchos en los dos leídos). Peso de la droga: 3 kg (federal) o 2 kg (Fiscalía, resumen).")
q("huey", "verde", PUE, "Hueyapan (rancho El Italiano)", D28, "agregado federal publicado el 28, 09:58; día no publicado", P28,
  "PUEBLA · HUEYAPAN — ASEGURAN 26,900 LITROS DE PRECURSORES QUÍMICOS",
  "agregado federal del 23 al 27-DIC (leído)", "<b>26,900 litros de precursores</b>; ningún detenido", [BFA, "Síntesis (2026/12/28)"],
  dict(tipo="laboratorio", lug="Rancho El Italiano, Hueyapan (boletín)", cuando=AGR + " · dom 27 (resumen)", agr="Ningún detenido (titular)", modus="<b>26,900 litros de precursores químicos</b> (boletín)", aut="Marina, Guardia Nacional y Policía Estatal (boletín)", rsv="día no publicado"),
  [RETP], I=1, R=4, inst="SSPC (leído)", impacto="grande", campo=NODIA, desl="Sin ficha previa.")
q("cara", "verde", MIC, "Carácuaro", D28, "comunicado del lunes 28, 12:11; día no publicado", P28,
  "MICHOACÁN · CARÁCUARO — APREHENDEN A DOS PERSONAS POR EXTORSIÓN AGRAVADA",
  "Semar, 28-DIC 12:11 (leído)", "<b>2 detenidos</b> por extorsión agravada", ["gob.mx/semar, 28-dic 12:11 (leído)"],
  dict(tipo="detencion", lug="Carretera Morelia–Huetamo, Carácuaro (comunicado)", cuando="Comunicado del lun 28-dic 12:11 · día no publicado", agr="<b>2 detenidos</b>, señalados como operadores de La Nueva Familia Michoacana (comunicado)", modus="<b>Extorsión agravada</b>; orden de un juez de Toluca (comunicado)", aut="Marina (comunicado)", rsv="día no publicado"),
  [RETP], I=1, inst="Semar (leído)", impacto="mediano", campo=NODIA, desl="Sin ficha previa.")
q("adua", "verde", ("MX-COL", "Occidente", "Colima"), "Manzanillo (aduana)", D28, "comunicado del lunes 28, 11:46; día no publicado", P28,
  "COLIMA · MANZANILLO — ASEGURAN 294 KILOS DE PRESUNTA METANFETAMINA CON DESTINO A MALASIA",
  "SSPC, 28-DIC 11:46 (leído)", "<b>294 kg de presunta metanfetamina</b> en 320 paquetes; ningún detenido publicado", ["gob.mx/sspc, 28-dic 11:46 (leído)", "Crónica (2026/12/28)", "Debate (20261228)"],
  dict(tipo="contrabando", lug="Aduana de Manzanillo (comunicado)", cuando="Comunicado del lun 28-dic 11:46 · día no publicado", modus="<b>294 kg en 320 paquetes ocultos en mosaicos</b>, con destino a Malasia (comunicado)", aut="SSPC (comunicado)", rsv="día no publicado"),
  [RETP], I=1, N=2, conf="★★★★☆", inst="SSPC (leído)", nac="Crónica · Debate", impacto="grande", campo=NODIA, desl="Sin ficha previa.")
q("oaxa", "verde", OA, "Oaxaca de Juárez (Centro)", D27, "boletín del domingo 27, 11:00; día no publicado", P27,
  "OAXACA · OAXACA DE JUÁREZ — APREHENDEN A UNA PERSONA POR UN HOMICIDIO EN SAN PABLO ETLA",
  "boletín FGEO 3,113, 27-DIC 11:00 (leído)", "<b>1 detenido</b> por homicidio", ["portal.fgeo.gob.mx, 3,113, 27-dic 11:00 (leído)"],
  dict(tipo="detencion", lug="Centro de Oaxaca de Juárez (boletín)", cuando="Boletín del dom 27-dic 11:00 · día no publicado", vic="Homicidio del 20-sep en San Pablo Etla; fuera del corte (boletín)", agr="<b>1 detenido</b> (boletín)", modus="<b>Homicidio</b>; orden de aprehensión (boletín)", aut="FGEO (boletín)", rsv="día no publicado"),
  [RETP], I=1, inst="FGEO (leído)", campo=NODIA, desl="Publicado 4 minutos después de la apertura: la detención es probablemente anterior.")
q("oaxv", "verde", VER, "Carretera Veracruz–Xalapa", D29, "boletín del martes 29, 17:30; día no publicado", P29,
  "VERACRUZ · CARRETERA VERACRUZ–XALAPA — APREHENDEN A UNA PERSONA BUSCADA POR HOMICIDIO EN OAXACA",
  "boletín FGEO 3,120, 29-DIC 17:30 (leído)", "<b>1 detenido</b> por homicidio", ["portal.fgeo.gob.mx, 3,120, 29-dic 17:30 (leído)"],
  dict(tipo="detencion", lug="Carretera Veracruz–Xalapa, Veracruz (boletín)", cuando="Boletín del mar 29-dic 17:30 · día no publicado", vic="Homicidio de 2020 en San Felipe Usila, Oaxaca; fuera del corte (boletín)", agr="<b>1 detenido</b> (boletín)", modus="<b>Homicidio</b>; orden de aprehensión (boletín)", aut="FGEO (boletín)", rsv="día no publicado"),
  [RETP], I=1, inst="FGEO (leído)", campo=NODIA, desl="Sin ficha previa.")


def ref(s):  # @clave@ → ARG-ID
    return re.sub(r"@(\w+)@", lambda m: K[m.group(1)], s)
for _e in E:  # las fichas se citan entre sí: se resuelven aquí para que el JS no lleve claves
    for _k in ("hecho", "desl", "panel"): _e[_k] = ref(_e[_k])
    for _k in _e["F"]: _e["F"][_k] = ref(_e["F"][_k])

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana (hora del propio portal).
def sj(n, com, mun, delito, pena, multa, rep, tipo, per=1, conf="Medio", fis="Fiscalía de Jalisco", ent="Jalisco"):
    return dict(id=f"ARG-{NUM}-SEN-{n:03d}", fis=f"{fis} · comunicado {com} (leído)", ent=ent + " · " + mun, delito=delito, n=per, conf=conf, pena=pena, multa=multa, rep=rep, tipo=tipo, firme="no informada")
AB = "Condenatoria, procedimiento abreviado; fecha de la resolución no publicada"
CN = "Condenatoria; tipo de proceso y fecha de la resolución no publicados"
FO = dict(fis="Fiscalía de Oaxaca", ent="Oaxaca")
SEN = [
 sj(1, "2383, 28-dic 09:16", "Tlaquepaque", "Robo calificado (10-jul-2023)", "4 años 9 meses", "1,659 pesos", "20,000 pesos", AB),
 sj(2, "2387, 29-dic 08:49", "Tlajomulco", "Robo calificado a una secundaria (27-feb-2021)", "4 años 2 meses", "1,075 pesos", "60,000 pesos", AB),
 sj(3, "2393, 30-dic 08:40", "El Salto", "Homicidio calificado en tentativa (21-feb-2025)", "12 años", "no informada", "71,695 pesos", AB),
 sj(4, "2395, 30-dic 10:45", "Guadalajara", "Homicidio calificado (26-ago-2019)", "18 años", "no informada", "427,519 pesos", AB),
 sj(5, "3,119, 29-dic 11:35", "Soledad Etla", "Violencia familiar (2022-2023)", "8 años", "ordenada, sin monto", "ordenada, sin monto", "Condenatoria, fallo del Tribunal de Enjuiciamiento; fecha no publicada", **FO),
 sj(6, "3,119, 29-dic 11:35", "Trinidad de Viguera", "Homicidio en tentativa (12-abr-2016)", "12 años 8 meses", "no informada", "76,390.95 pesos", CN, **FO),
 sj(7, "3,122, 30-dic 11:30", "Santa Cruz Xoxocotlán", "Homicidio y homicidio en tentativa (1-oct-2012)", "58 años 4 meses (35 años y 23 años 4 meses; suma del emisor)", "no informada", "140,019.60 y 5,317.20 pesos", CN, **FO),
 sj(8, "del 29-dic, sin número", "Akil", "Violencia familiar y violación de órdenes de protección", "3 años 6 meses", "no informada", "ordenada, sin monto", AB, fis="Fiscalía de Yucatán", ent="Yucatán"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (8, 8)
_m = [(4, 9), (4, 2), (12, 0), (18, 0), (8, 0), (12, 8), (58, 4), (3, 6)]
assert divmod(sum(a * 12 + b for a, b in _m), 12) == (121, 5)
PENA, MULTA, REPAR = "121 años y 5 meses", 1659 + 1075, round(20000 + 60000 + 71695 + 427519 + 76390.95 + 140019.60 + 5317.20, 2)
PEND = ": <code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code>"
SENMED = [("Querétaro · Fiscalía estatal (resumen)", "Feminicidio, Querétaro", "1 (titular)", "30 años, o 30 años 9 meses (titulares)", "Código Qro (2026/12/29) y Al Minuto (2026/12/29); fallo del 16-oct, por resumen" + PEND),
          ("Hidalgo · FGR (titular)", "Robo de tractocamión, Tepeji", "1 (titular)", "15 años (titular)", "Debate (20261228); Criterio Hidalgo" + PEND),
          ("Coahuila · autoridad federal, no confirmada", "Introducción de armas y cartuchos, Piedras Negras", "1 (titular)", "7 años (titular)", "Debate (20261229); La Prensa de Coahuila (2026/12/29)" + PEND),
          ("Michoacán · autoridad federal, no confirmada", "Armas de uso exclusivo, Apatzingán", "1 (titular)", "más de 8 años (titular)", "Debate (20261228)" + PEND)]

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
def aparte(a): return "día no publicado" in a["fecha_txt"]
F29, FAG = "29-dic-2026 (boletín del día)", "día no publicado (agregado del 23 al 27-dic)"
ARM = [
 A(1, "MX-MIC", "Occidente", "Michoacán", "Apatzingán", [1, 2, 0, 0, 678, 22, 0, 0, 0, 1], "Guardia Nacional", "1 kg de marihuana", D29, F29, ficha="@apat@", fuentes=["Boletín SSPC del 29-dic (leído)"], conf="Alto"),
 A(2, "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (Caminaguato)", [0, 2, 0, 0, 0, 4, 0, 0, 0, 2], "SSPC", "7 kg de marihuana", D29, F29, ficha="@cami@", fuentes=["Boletín SSPC del 29-dic (leído)"]),
 A(3, "MX-SON", "Noroeste", "Sonora", "Hermosillo", [2, 0, 0, 0, 3, 1, 0, 0, 0, 4], "Marina y Policía Estatal", "30 dosis de droga", D29, F29, ficha="@hmo@", fuentes=["Boletín SSPC del 29-dic (leído)"]),
 A(4, "MX-QUE", "Centro", "Querétaro", "San Juan del Río", [1, 13, 0, 0, 1022, 56, 2, 0, 0, 0], "Ejército, Fiscalía y Policía Estatal", "3 culatas y 3 cañones", D28, FAG, nd=[9], ficha="@sanj@", fuentes=["Agregado SSPC del 23 al 27-dic (leído)"]),
 A(5, "MX-SIN", "Noroeste", "Sinaloa", "El Rosario", [0, 1, 0, 0, 0, 0, 0, 0, 109, 0], "Ejército", "109 piezas de químicos explosivos; 2 chalecos", D28, FAG, nd=[9], ficha="@rosa@", fuentes=["Agregado SSPC del 23 al 27-dic (leído)"]),
 A(6, "MX-TAM", "Noreste", "Tamaulipas", "Reynosa", [0, 4, 0, 0, 120, 25, 0, 0, 0, 0], "Ejército", "1 vehículo con blindaje artesanal; sábado 26, por resumen", D28, FAG, nd=[9], ficha="@reyn@", fuentes=["Agregado SSPC del 23 al 27-dic (leído)"]),
 A(7, "MX-PUE", "Centro", "Puebla", "Venustiano Carranza", [1, 0, 0, 0, 0, 0, 0, 0, 0, 1], "Marina y Policía Estatal", "35 dosis; sábado 26, por resumen", D28, FAG, ficha="@vcar@", fuentes=["Agregado SSPC del 23 al 27-dic (leído)"]),
 A(8, "MX-OAX", "Sureste", "Oaxaca", "Juchitán", [0, 0, 0, 0, 147, 0, 0, 0, 0, 5], "Marina, SSPC y Fiscalía", "calibre 9 mm; 3 kg de metanfetamina", D27, FAG, ficha="@juch@", fuentes=["FGEO 3,115 (leído)", "Agregado SSPC del 23 al 27-dic (leído)"], conf="Alto"),
]
for a in ARM: a["ficha"] = ref(a["ficha"])
MED = [("@nay@", "Nayarit", "Tuxpan", "<b>Armas largas, cargadores y un presunto explosivo artesanal</b>, sin cifra (resumen)", "Infobae (2026/12/28); cita a la Fiscalía de Nayarit, sin comunicado leído"),
       ("—", "Jalisco", "Sayula (col. Las Palmitas)", "<b>1 arma larga, 8 cargadores y 74 cartuchos</b> (resumen)", "Informador (20261230): cateo; día no publicado; fuente única"),
       ("—", "Veracruz", "23 municipios, sin nombrar", "<b>Armas sin cifra</b>; 33 detenidos en 33 cateos (titular)", "Debate (20261229); agregado de la Fiscalía del 21 al 27-dic, por resumen: casi todo, anterior a la ventana")]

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
HORAS = 73 + 8 / 60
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
assert TOTV == [3, 4, 0, 0, 681, 27, 0, 0, 0, 7] and TOTP == [2, 18, 0, 0, 1289, 81, 2, 0, 109, 6], (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if aparte(a) else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert ARMAS == 27, (TOT, ARMAS)
assert cnt == {"rojo": 17, "amarillo": 8, "verde": 20}, cnt
assert (MU, HE, CU) == (58, 19, 0), (MU, HE, CU)
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["fechadas"], x["id"]  # ruta fechada o comunicado leído
    assert len(x["F"]["rsv"].split()) <= 5, (x["id"], x["F"]["rsv"])
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-27" <= x["fecha"] <= "2026-12-30", x["id"]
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
_P["armamento"] = _P["armas"]; _P["autotransporte"] = _P["pirotecnia"] = _P["aseguramiento"]
_P["vehiculos"] = '<path d="M3 16v-4l2-5h12l3 5v4zM3 12h17"/><circle cx="7" cy="17" r="2"/><circle cx="16" cy="17" r="2"/>'
_P["motin"] = '<path d="M4 3h16v18H4zM8 3v18M12 3v18M16 3v18"/>'
def svg(k, w=14):
    return f'<svg class="ico" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-2px;flex:none;">{_P[k]}</svg>'
TIPO_TXT = {"homicidio": "Homicidio", "autoridad": "Agresión a autoridad", "hallazgo": "Hallazgo de cuerpos", "agresion": "Agresión armada", "detencion": "Detención", "rescate": "Localización de víctimas", "explosivo": "Ataque con explosivos", "laboratorio": "Laboratorio clandestino", "aseguramiento": "Aseguramiento de droga", "municion": "Aseguramiento de munición", "vehiculos": "Quema de vehículos", "contrabando": "Contrabando", "motin": "Motín", "armamento": "Aseguramiento de armamento", "autotransporte": "Autotransporte robado", "pirotecnia": "Aseguramiento de pirotecnia"}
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 10:56 del 27; si se confirma, pasa a ARGOS 182")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 10:56 del 27, pasa a ARGOS 182")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 10:56 del 27, pasa a ARGOS 182")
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
head = head.replace("<title>ARGOS 182 — Reporte Nacional de Seguridad — 2026-12-27</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE SINALOA EL RECUENTO OFICIAL POR VÍCTIMA Y EL COTEJO BALÍSTICO ENTRE COLONIAS</b> (@mzl28@, @sfe@, @mzl29@).
      <br><b>2. SOLICITE A DEFENSA EL TIPO, EL ORIGEN Y EL DESTINO DEL MATERIAL EXPLOSIVO DEL SUR DE SINALOA</b> (@rosa@).
      <br><b>3. COTEJE CON LA FISCALÍA DE MICHOACÁN LOS CASQUILLOS DE ARIO Y OPOPEO</b> (@ario@, @opop@).
      <br><b>4. VIGILE LOS TRAMOS CARRETEROS Y CAMINOS RURALES EN HORARIO NOCTURNO</b> (@vill@, @apas@, @cate@, @tepa@).
      <br><b>5. SOLICITE EL RASTREO DE SERIE DE LAS ARMAS DEL DEPÓSITO DE QUERÉTARO</b> (@sanj@).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], x["id"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in (D27, D28, D29, D30)}
assert sum(DIA.values()) == len(E)
DETF = {"leox": 3, "acag": 1, "jalp": 1, "cerr": 2}  # con día publicado, sin renglón de armamento
DETFP = {"cara": 2, "oaxa": 1, "oaxv": 1}  # día no publicado
DETVENT = TOTV[9] + sum(DETF.values())
DETP = TOTP[9] + sum(DETFP.values())
assert (DETVENT, DETP) == (14, 10), (DETVENT, DETP)
byid0 = {e["id"]: e for e in E}
KK = {v: k for k, v in K.items()}
SR_24 = [e for e in E if RET in e["hecho"]]
SR_P = [e for e in E if RETP in e["hecho"]]
def sm(L, k): return sum(e[k] for e in L)
def nc(L, c): return sum(1 for e in L if e["color"] == c)
def nent(L): return len(set(e["estado"] for e in E if e not in L))
def ids(L): return ", ".join([L[0]["id"]] + ["-" + e["id"][-3:] for e in L[1:]])
assert {KK[e["id"]] for e in SR_24} == {"herm", "adol"}
assert {KK[e["id"]] for e in SR_P} == {"sanj", "rosa", "reyn", "vcar", "juch", "huey", "cara", "adua", "oaxa", "oaxv"}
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
 ptile("muertos", "Muertos por agresión", MU, "Mazatlán 26: 12 del lunes, 13 del martes y 1 del domingo (un medio titula 26 solo para lunes y martes); aparte, 2 agresores en Nayarit; cálculo propio"),
 ptile("heridos", "Heridos", HE, "mínimo; Mazatlán 13; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Sonora: restos en dos sitios, sin número de personas"),
 ptile("armas", "Armas aseguradas", ARMASV, f"con día en la ventana; aparte, {sum(TOTP[:3])} con día no publicado"),
 ptile("detenidos", "Detenidos", DETVENT, f"con día en la ventana; aparte, {DETP} con día no publicado; solo fichas con boletín leído"),
 ptile("sentencia", "Sentencias", NSEN, "Jalisco 4 · Oaxaca 3 · Yucatán 1; comunicado leído · 8 personas"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>27-dic 10:56 → 30-dic 12:04 CDMX</b> (<b>{DUR}</b>) · por fecha asignada (del hecho o de la publicación): dom 27 <b>{DIA[D27]}</b> · lun 28 <b>{DIA[D28]}</b> · mar 29 <b>{DIA[D29]}</b> · mié 30 <b>{DIA[D30]}</b>; reparto, <b>cálculo propio</b>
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
    <b>Sensibilidad de los totales</b> (cálculo propio): si {ids(SR_24)} resultan anteriores a la apertura: hechos {len(E)} → {len(E) - len(SR_24)}, rojos {cnt["rojo"]} → {cnt["rojo"] - nc(SR_24, "rojo")}, amarillos {cnt["amarillo"]} → {cnt["amarillo"] - nc(SR_24, "amarillo")}, muertos {MU} → {MU - sm(SR_24, "mu")} · si lo son las {len(SR_P)} acciones con día no publicado ({ids(SR_P)}): verdes {cnt["verde"]} → {cnt["verde"] - len(SR_P)}, entidades {len(ENT)} → {nent(SR_P)}; armas y detenidos no cambian: ya van aparte · las jornadas de Mazatlán (@mzl28@, @mzl29@) agrupan ataques distintos: el número de hechos es un mínimo.
    <br><b>Vistos, fuera de totales</b>: <b>Coatzacoalcos</b>: dos detenidos por el ataque al bar (ARG-182-001), titular de N+ sin fecha en la ruta · <b>Acapulco</b>, blvd. Vicente Guerrero: uno o dos choferes muertos y una pasajera herida; domingo 27, ~19:30 (resumen); sin fecha en la ruta; sería 🔴 · <b>Acapulco</b>, La Popular: hombre muerto; día contradicho · <b>Purísima del Rincón</b>: cuerpo de un hombre; 27-dic, por resumen; fuente única · <b>Culiacán</b>, Alturas del Sur: joven muerto; sin fecha en la ruta; otros 2 muertos el lunes 28, sin detalle · <b>CDMX</b>, col. Guerrero: un muerto; 29-dic, según N+; sin fecha en la ruta · <b>Morelia</b>, <b>Tonalá</b> y <b>Zapopan</b>: homicidios del martes 29, por resumen; sin fecha en la ruta · <b>Guadalupe, NL</b>: hombre baleado afuera de su casa; sin fecha en la ruta · <b>Tijuana</b>, Zona Centro: tres heridos; día por resumen · <b>Huimanguillo</b>: 13 internos trasladados a penales federales (Diario de Tabasco 2026/12/28).
    <br><b>Seguimientos</b>: <b>Irapuato</b>, Rincón de los Arcos (boletín leído): 2 detenidos y 12 kg de metanfetamina; 23-dic, por resumen: ventana de ARGOS 180 · <b>Viesca, Coah.</b>: 55 fosas, balance hasta el 18-dic (Infobae 2026/12/30) · <b>Acapulco</b> (ARG-181-026), <b>Tepetongo</b> (ARG-179-001), <b>Reynosa</b> (ARG-182-004) y <b>La Salada</b> (ARG-173-006): sin novedad.
    <br><code>FE DE ERRATAS — ARGOS 182</code> (cálculo propio): <b>Coatzacoalcos</b> (ARG-182-001): son 2 muertos (La Silla Rota 2026/12/27; Imagen del Golfo 20261227-0033) · <b>León</b>, Villas de San Juan (ARG-182-002): murió también el esposo; cinco muertos en dos viviendas (El Vigía 2026/12/29) · muertos 7 → 9; heridos, 1 como mínimo: los titulares hablan de «varios» en Coatzacoalcos, sin número.
    <br><code>FE DE ERRATAS — ARGOS 181</code>: <b>Culiacán</b> (ARG-181-027): el boletín precisa 2,192 cartuchos; se publicó «más de 2,100».
  </p>
'''

byid = {e["id"]: e for e in E}
_r, _a2, _v = ([KK[e["id"]] for e in E if e["color"] == c] for c in ("rojo", "amarillo", "verde"))
GK = [_r[:4], _r[4:9], _r[9:13], _r[13:], _a2[:4], _a2[4:], _v[:5], _v[5:10], _v[10:15], _v[15:]]
COS = ["\n".join(ficha(byid[K[k]]) for k in g) for g in GK]
assert sorted(re.findall(r'id="(ARG-183-0\d\d)"', "".join(COS))) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'

tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), f"aparte, {TOTP[0]} sin día"),
 tile(1, "Armas largas", tvp(1), f"aparte, {TOTP[1]} sin día"),
 tile(2, "Sin categoría", tvp(2), "ninguna"),
 tile(3, "Cartuchos", fmt(TOTV[4]), f"aparte, {fmt(TOTP[4])} sin día"),
 tile(4, "Cargadores", tvp(5), f"aparte, {TOTP[5]} sin día"),
 tile(5, "Granadas", tvp(6), f"aparte, {TOTP[6]} sin día"),
 tile(6, "AEI", tvp(7), "1 presunto por medios, sin sumar"),
 tile(7, "Explosivos", tvp(8), f"aparte, {TOTP[8]} piezas sin día"),
 tile(8, "Armamento especial", tvp(3), "ninguno"),
 tile(9, "Detenidos", tvp(9), f"en evento con aseguramiento; aparte, {TOTP[9]} sin día"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>, con día en la ventana: 3 eventos en 3 estados · <b>aparte, con día no publicado</b> (agregado federal del 23 al 27-dic): 5 eventos en 5 estados · <b>con ambos</b>: {ARMAS} armas ({TOT[0]} cortas y {TOT[1]} largas), {fmt(TOT[4])} cartuchos, {TOT[5]} cargadores, {TOT[6]} granadas y {TOT[8]} piezas de químicos explosivos · cualitativos sin cantidad: 0 · drones armados: 0 · cálculo propio.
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
FED17 = ("leídos el agregado del 23 al 27-dic y los del 28 y 29-dic. <b>Otros renglones, sin ficha ni suma</b>: Manzanillo, 1 aprehendido por delitos contra la salud · Ecatepec, 1 estadounidense buscado por la justicia de Kentucky · CDMX y Guanajuato, 4 detenidos por extorsión y delitos contra la salud · Puebla, paquetería con 1 kg de marihuana y 50 g de hongos · Acayucan, 81 kg de pirotecnia. "
         "<b>Aduanas</b> (comunicados leídos, día no publicado): AICM, 3.32 kg de ketamina y 3.12 kg de presunta metanfetamina · Lázaro Cárdenas, 8.3 millones de cigarrillos presuntamente apócrifos, de Corea del Sur (el de ARG-179-027 tiene otro origen) · Guadalajara, 14.50 kg de pepino de mar")
def _lr(D): return " · ".join(f"{g}: {v[0]} arma{'' if v[0] == 1 else 's'}, {fmt(v[1])} cartuchos, {v[2]} cargadores" for g, v in sorted(D.items()))
LECT = "con día en la ventana, " + _lr(AREGV) + ". <b>Con día no publicado</b>, " + _lr(AREGP)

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
    <b>Lectura regional</b> (cálculo propio): {LECT}.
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
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · 5 en procedimiento abreviado · 1 fallo de Tribunal de Enjuiciamiento · 2 sin tipo de proceso publicado · absolutorias: 0 · firmes: ninguna informada · <b>pena acumulada</b>: {PENA} · <b>multas</b>: {fmt(MULTA)} pesos · <b>reparación con monto</b>: {fmt(REPAR)} pesos.</p>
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
      <tr><td><b>FGR revisada</b></td><td><b>No</b>: <code>NO REVISADA</code> en su portal; sus boletines solo se vieron por resumen y no se integran</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>23 de 32</b>: <b>5 por lectura directa</b> (Oaxaca, Guerrero, Yucatán, Coahuila, Jalisco) y <b>18 por buscador</b> (BC, BCS, NL, Dgo, Tamps, SLP, Zac, Mich, Gto, Ags, Edomex, Pue, Hgo, Qro, Ver, Tab, Chis y QRoo)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>3</b>: Jalisco · Oaxaca · Yucatán</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>2</b>: Guerrero · Coahuila (su última entrada es del 31-ago)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>18</b>, las revisadas por buscador</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>9</b>: Son, Sin, Chih, Col, Nay, CDMX, Mor, Tlax, Camp; en Sonora y Campeche la consulta no devolvió ninguna página</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — lectura directa</td><td><b>21</b>, heredados de ARGOS 182 y no reintentados: Morelos, Colima, Tamaulipas, Aguascalientes, CDMX, Chiapas, <code>gabinetedeseguridad.gob.mx</code>, <code>ssp.guerrero.gob.mx</code>, <code>seguridad.durango.gob.mx</code>, <code>sspbcs.gob.mx</code>, <code>sseguridad.edomex.gob.mx</code>, <code>fgeqroo.gob.mx</code>, <code>fiscaliatabasco.gob.mx</code>, Nuevo León, API de SSP Michoacán, <code>fgenay.gob.mx</code>, Chihuahua, <code>fgr.org.mx</code>, <code>fiscalia.durango.gob.mx</code>, <code>fiscaliasinaloa.mx</code> y <code>comunicacion.fiscaliaveracruz.gob.mx</code></td></tr>
      <tr><td><b>Portales leídos</b></td><td><b>10</b>: <code>gob.mx</code> (SSPC, Defensa, Semar, Guardia Nacional), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code> y <code>fiscalia.jalisco.gob.mx</code></td></tr>
      <tr><td><b>Armamento, portales estatales</b></td><td><b>14 de 32</b>: 6 por lectura directa (Oax, Gro, Yuc, Coah y Jal, fiscalía; Zac, SSP) y 8 por buscador (Mich, Ags, Edomex, Qro, Ver, Tab, Chis, QRoo) · <code>NO REVISADA</code>: <b>18</b> (BC, BCS, Son, Sin, Chih, NL, Tamps, SLP, Dgo, Gto, Col, Nay, CDMX, Mor, Pue, Tlax, Hgo, Camp); lo que figura de ellas procede del boletín federal o de medios</td></tr>
      <tr><td><b>Alto impacto</b></td><td>Consulta propia en 16 entidades; el resto, solo por consulta regional. El miércoles 30 tuvo consulta general, no por entidad</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en {sum(1 for e in E if e["I"])} fichas de {len(E)} y en {NSEN} sentencias</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel muy alto</b>: lo fija la concentración de homicidios en el sur de Sinaloa en dos días seguidos.
      <br><b>2.</b> <b>Territorio</b>: segundo foco en Guanajuato y Michoacán; el resto del alto impacto está disperso.
      <br><b>3.</b> <b>Víctimas</b>: menores de edad muertos en Sinaloa y Nuevo León; parientes muertos en un mismo ataque en Sinaloa, Michoacán y Veracruz.
      <br><b>4.</b> <b>Capacidad de respuesta</b>: ningún homicidio del corte tiene captura publicada; el armamento asegurado procede de otros hechos.
      <br><b>5.</b> <b>Límite</b>: los recuentos de Mazatlán son de medios, sin cifra municipal de autoridad.
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. MAZATLÁN: ATAQUES DISPERSOS EN MUCHAS COLONIAS, CON MUJERES Y MENORES ENTRE LAS VÍCTIMAS; ESCALADA DELIBERADA CONTRA FAMILIAS, HIPÓTESIS</b> (@mzl28@, @sfe@, @mzl29@). Línea: <b>revisar parentesco de las víctimas con personas detenidas o desaparecidas</b>.
      <br><b>2. SUR DE SINALOA: HOMICIDIOS EN ESCUINAPA Y ACOPIO DE MATERIAL EXPLOSIVO EN EL ROSARIO (DÍA NO PUBLICADO), MUNICIPIOS CONTIGUOS</b> (@escu@, @rosa@). Línea: <b>buscar el punto de armado de artefactos</b>; vínculo, no acreditado.
      <br><b>3. ARIO Y SALVADOR ESCALANTE: CINCO MUERTOS EN DOS ATAQUES EN MUNICIPIOS VECINOS, MISMA NOCHE POR RESUMEN</b> (@ario@, @opop@). Línea: <b>revisar amenazas y agravios previos entre comunidades y las rutas de brecha</b>; mismo autor, no acreditado.
      <br><b>4. ATAQUES SOBRE VÍA DE TRÁNSITO: MÚSICOS, COMERCIO DE CARRETERA, PAREJA EN VEHÍCULO (RESUMEN) Y CAMINO RURAL</b> (@vill@, @tepa@, @cate@, @apas@). Línea: <b>pedir cámaras de peaje y revisar cobro de piso a comercios y espectáculos</b>.
      <br><b>5. SAN JUAN DEL RÍO: DEPÓSITO CON PIEZAS DE REPUESTO; PUNTO DE ACOPIO, HIPÓTESIS</b> (@sanj@). Línea: <b>revisar el arrendamiento del inmueble y el origen de las culatas y los cañones</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>Homicidio doloso, 27 a 29-dic</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>; <code>gabinetedeseguridad.gob.mx</code> sigue <code>PORTAL NO DISPONIBLE</code>. Medios citan 8 homicidios en Sinaloa el lunes 28 en el reporte federal preliminar (titular de Meganoticias), frente a 17 o 18 en recuentos periodísticos (titulares).
    <br><b>SESNSP, FGR e INEGI</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code> en lo leído.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + "".join(page(f"CRIMEN ORGANIZADO ({r}) — {t}", c) for r, t, c in zip(("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"), ["ALTO IMPACTO"] * 4 + ["VIOLENCIA OPERATIVA"] * 2 + ["ACCIONES INSTITUCIONALES"] * 4, COS))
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
# la ventana de 183 toca cuatro fechas de calendario (27 a 30-dic); la plantilla de 182 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1
script = script.replace("WINDOW_DAYS = 2;", "WINDOW_DAYS = 4;")
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)

# Volcado opcional de las fichas para componer el archivo de fuentes.
if os.environ.get("ARGOS_VOLCADO"):
    json.dump([{k: e[k] for k in ("id", "fecha", "title", "color", "conf", "I", "N", "R", "nac", "desl", "campo")} | {"fu": e.get("fech") or e.get("fechadas")} for e in E], open(os.environ["ARGOS_VOLCADO"], "w", encoding="utf-8"), ensure_ascii=False)
