# -*- coding: utf-8 -*-
# Generador de datos de ARGOS 184.
# Uso: ARGOS_CONSULTA=HH:MM python3 tools/datos-argos-184.py reports/argos-2026-12-30.html reports/argos-2026-12-31.html
# Ventana: mié 30-dic 12:04 → jue 31-dic 08:27 CDMX (20 h 23 min; 30 y 31). Archivo: argos-2026-12-31.html.
# Las fichas se citan por clave (@clave@): el ARG-ID lo da el orden del arreglo.
import sys, re, json, os, html as H

NUM, FECHA, HORA = "184", "2026-12-31", "08:27"
CONSULTA = "2026-12-30, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "20 h 23 min"
ESTR = {"★★★☆☆": "🟡 Medio", "★★☆☆☆": "🟠 Bajo", "★★★★☆": "🟢 Alto"}
FLAG = {"rojo": ("alto", "ROJO"), "amarillo": ("medio", "AMARILLO"), "verde": ("bajo", "VERDE"), "rec": ("sindato", "RECUPERACIÓN")}
SEM = {"rojo": "🔴 Rojo", "amarillo": "🟡 Amarillo", "verde": "🟢 Verde"}
FR = "<code>FRONTERA DE VENTANA — HORA NO FIJADA</code>"
AP = "<code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code>"
SB = "<span class=\"muted-note\">SIN BOLETÍN</span>"
PR = " <span class=\"muted-note\">(solo por resumen)</span>"
RET = "<code>SI RESULTA ANTERIOR A LAS 12:04 DEL 30, ES DE LA VENTANA DE ARGOS 183 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO. SI FUE ANTES DE LAS 12:04 DEL 30: EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE. VA EN SUBTOTAL APARTE</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 12:04 DEL 30, SE RETIRA DE ESTE TOTAL</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

D30, D31 = "2026-12-30", "2026-12-31"
RUTA30, RUTA31 = "MIÉ 30-DIC, POR RUTA", "JUE 31-DIC, POR RUTA"
P30, P31 = "PUBL. MIÉ 30-DIC", "PUBL. JUE 31-DIC"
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
# ======================= ROJOS
q("mz30", "rojo", SIN, "Mazatlán (varias colonias)", D30, "miércoles 30, por ruta; a lo largo del día", RUTA30,
  "SINALOA · MAZATLÁN — MIÉRCOLES 30: AL MENOS CINCO HOMBRES ASESINADOS EN ATAQUES DISTINTOS",
  "miércoles 30-DIC, por ruta (Línea Directa 2026-12-30, notas 1756762, 1756860 y 1756947; Luz Noticias 2026-12-30, notas 321577 y 321586)", "<b>al menos 5 muertos y 1 herida</b>, en ataques distintos", ["Línea Directa (2026-12-30)", "Luz Noticias (2026-12-30)", "Los Noticieristas (2026/12/30)", "Radio Fórmula (20261230)"],
  dict(tipo="homicidio", lug="Mazatlán: Francisco Villa, Urbivilla del Real, un motel de la salida norte y un predio frente a Villas del Rey (titulares); camión urbano (titular)", cuando="Mié 30-dic (ruta) · ~10:00 local, 11:00 CDMX, taller; tarde, Urbivilla; 16:30 local, 17:30 CDMX, camión; noche, motel y predio (resumen)", vic="<b>al menos 5 hombres muertos</b> (cinco titulares; suma propia); otro medio titula «suman 9 víctimas hoy» · <b>1 adulta mayor herida</b> en la Benito Juárez (titular)", agr="Motociclistas en Urbivilla del Real (titular) · sin detenidos publicados", modus="<b>Ataques separados</b>: a un carrocero en su taller, a un peatón, a un pasajero de camión urbano y a un hombre en un motel (titulares); el del predio, con «aparentes huellas de tortura», según un titular", armas=AF, rsv="otro medio cuenta nueve"),
  ["el homicidio del taller, ~11:00 CDMX (resumen), pasa a ARGOS 183 si se confirma"],
  N=2, R=5, mu=5, he=1, impacto="grande", nac="Radio Fórmula · N+", campo="recuento sumado de titulares; Radio Fórmula titula 9; ningún agregado de autoridad", desl="Una ficha agrupa la jornada: no es un solo ataque ni consta coordinación. El del taller, ~11:00 CDMX (resumen), es anterior a la apertura y pasaría a ARGOS 183; la herida no tiene hora. El herido de Casa Redonda va en @casa@.")
q("cost", "rojo", SIN, "Culiacán (Costa Rica)", D30, "miércoles 30, por ruta; hallazgo por la mañana: anterior a la apertura (solo por resumen)", RUTA30,
  "SINALOA · CULIACÁN — HALLAN A DOS HOMBRES ASESINADOS JUNTO A UNA CARRETERA EN COSTA RICA",
  "miércoles 30-DIC, por ruta (Línea Directa 2026-12-30, nota 1756696; El Diario 2026/dec/30, nota 1155246)", "<b>2 hombres muertos</b>", ["Línea Directa (2026-12-30)", "El Diario (2026/dec/30)"],
  dict(tipo="homicidio", lug="Sindicatura de Costa Rica, sur de Culiacán (titulares); carretera La 12 o La 19, según el medio", cuando="Mié 30-dic (ruta) · hallazgo por la mañana (resumen)", vic="<b>2 hombres muertos</b> (titulares)", agr=NI, modus="<b>Abandono de víctimas en carretera</b>, con huellas de tortura (titular) e impactos de bala (resumen); una habría sido privada de la libertad horas antes (resumen)", armas=AF, rsv="hora por resumen"),
  ["anterior a la apertura, por resumen", RET], N=2, R=6, mu=2, impacto="grande", nac="Reforma · N+", campo=HR, desl="Los dos cuerpos del trébol de Costa Rica son del 28-dic (resumen): otro hecho.")
q("barr", "rojo", SIN, "Culiacán (col. El Barrio)", D30, "miércoles 30, por ruta; ~10:30 a 10:50 local, 11:30 a 11:50 CDMX: anterior a la apertura (solo por resumen)", RUTA30,
  "SINALOA · CULIACÁN — MATAN A UN HOMBRE FRENTE A UN SUPERMERCADO, DEJAN UN MENSAJE Y HIEREN A UN TRABAJADOR",
  "miércoles 30-DIC, por ruta (Ríodoce 2026/12/30: «Ejecutan a adulto mayor frente a supermercado en Culiacán; le dejan mensaje en una cartulina»)", "<b>1 muerto y 1 herido</b>", ["Ríodoce (2026/12/30)", "VNoticias (2026/12/30)", "Luz Noticias (2026-12-30)"],
  dict(tipo="homicidio", lug="Col. El Barrio, frente a un supermercado, Culiacán (titulares)", cuando="Mié 30-dic (ruta) · ~10:30 a 10:50 local, 11:30 a 11:50 CDMX (resumen)", vic="<b>1 adulto mayor muerto y 1 trabajador de una tortillería herido</b> (titular)", agr=NI, modus="<b>Homicidio en vía pública con mensaje en cartulina</b>; disparos contra comercios (titulares)", armas=AF, rsv="hora por resumen"),
  ["anterior a la apertura, por resumen", RET], R=8, mu=1, he=1, impacto="mediano", campo=HR, desl="Un medio describe el cuerpo envuelto en plástico: mismo sitio y mismo día; se cuenta un solo muerto.")
q("penj", "rojo", GUA, "Pénjamo (Lindavista y Las Praderas)", D30, "publicado el jueves 31, por ruta; miércoles 30, ~20:20 y ~21:00 (solo por resumen)", "MIÉ 30-DIC, POR RESUMEN · " + P31,
  "GUANAJUATO · PÉNJAMO — DOS ATAQUES EN MEDIA HORA DEJAN TRES MUERTOS",
  "publicado el jueves 31-DIC, por ruta (AM 2026/12/31, notas 1882862 y 1882866); Ágora: «En media hora, dos ataques y tres personas sin vida»", "<b>3 muertos</b>, 2 hombres y 1 mujer, en dos ataques", ["AM (2026/12/31), nota 1882862", "AM (2026/12/31), nota 1882866"],
  dict(tipo="homicidio", lug="Camino Viejo a Churipitzeo, Lindavista (titular), y salida a Tierras Negras: Las Praderas o Los Alférez, según el medio (resumen)", cuando="Publicado el jue 31-dic (ruta) · mié 30, ~20:20 y ~21:00 (resumen)", vic="<b>3 muertos</b> (titular): una pareja en motocicleta (titular) y 1 hombre de 44 años (edad por resumen); otro medio titula dos muertos y una mujer herida", agr="Huyeron (titular) · sin detenidos publicados", modus="<b>Dos ataques a balazos con media hora de diferencia</b> (titular): a una pareja en motocicleta y a un hombre en la calle (titulares)", armas=AF, rsv="saldo contradicho entre medios"),
  R=3, mu=3, impacto="grande", campo="saldo contradicho (tres muertos, o dos y una herida); hora solo por resumen", desl="Dos ataques en una ficha, como los publica un medio; mismo autor, no acreditado. Primer Plano Irapuato (2026/12/31) titula dos muertos y una mujer herida; que ella muriera después en el hospital consta por resumen. El del 29 en el mismo municipio es @moto@.")
q("pnvo", "rojo", GUA, "Pueblo Nuevo", D30, "publicado el miércoles 30, por ruta; por la mañana: anterior a la apertura (solo por resumen)", P30,
  "GUANAJUATO · PUEBLO NUEVO — MATAN A UNA MUJER QUE LLEVABA A UN HERIDO AL HOSPITAL",
  "publicado el miércoles 30-DIC, por ruta (AM 2026/12/30, nota 1882673); Notus: «Hombres armados matan a mujer y hieren a hombre en Pueblo Nuevo»", "<b>1 mujer muerta y 1 hombre herido</b>", ["AM (2026/12/30)"],
  dict(tipo="homicidio", lug="Pueblo Nuevo, Guanajuato (titulares); cerca de un sanatorio (resumen)", cuando="Publicado el mié 30-dic (ruta) · por la mañana (resumen)", vic="<b>1 mujer muerta y 1 hombre herido</b> (titulares)", agr="Hombres armados (titular) · sin detenidos publicados", modus="<b>Persecución hasta el sanatorio</b> al que ella lo había llevado (titular)", armas=AF, rsv="hora por resumen"),
  ["anterior a la apertura, por resumen", RET], R=2, mu=1, he=1, impacto="mediano", campo=HR, desl="Sin ficha previa. Notus sitúa el ataque en la calle, no junto al sanatorio. Vínculo con los ataques de Pénjamo (@penj@), no acreditado.")
q("busc", "rojo", SIN, "Mazatlán (zona sur)", D30, "miércoles 30, por ruta; hora no publicada", RUTA30,
  "SINALOA · MAZATLÁN — BUSCADORAS LOCALIZAN LOS CUERPOS DE DOS HOMBRES AL SUR DEL MUNICIPIO",
  "miércoles 30-DIC, por ruta (Los Noticieristas 2026/12/30, nota 167850: «Suman 21 cuerpos localizados por buscadoras al sur de Mazatlán; hallan a dos hombres»)", "<b>2 cuerpos</b> localizados por buscadoras", ["Los Noticieristas (2026/12/30)"],
  dict(tipo="hallazgo", lug="Sur de Mazatlán (titular); entre Lomas de Monterrey y Escamillas (resumen)", cuando="Mié 30-dic (ruta) · hora no publicada", vic="<b>2 cuerpos de hombres</b> (titular); con ellos, 21 en la zona según el colectivo (titular)", modus="<b>Hallazgo por búsqueda ciudadana</b> (titular), en la zona de las fosas del 16-dic (resumen)", aut="Ninguna citada en lo hallado", rsv="fuente única; sin hora"),
  ["hora no publicada", FR, RET], R=1, cu=2, conf="★★☆☆☆", impacto="mediano", campo="un solo medio; hora no publicada", desl="FUENTE ÚNICA. Misma zona que ARG-173-005 (resumen): solo se cuentan los 2 del miércoles, no los 21 acumulados.")
# ======================= AMARILLOS
q("chap", "amarillo", SIN, "Culiacán (col. Chapultepec)", D30, "miércoles 30, por ruta; ~15:40 local, 16:40 CDMX (solo por resumen)", RUTA30,
  "SINALOA · CULIACÁN — ATACAN UNA RESIDENCIA Y MUERE UNA TRABAJADORA DEL HOGAR",
  "miércoles 30-DIC, por ruta (Luz Noticias 2026-12-30, nota 321534; Línea Directa 2026-12-30, nota 1756908)", "<b>1 mujer muerta</b>", ["Luz Noticias (2026-12-30)", "Línea Directa (2026-12-30)"],
  dict(tipo="homicidio", lug="Domicilio de la col. Chapultepec, Culiacán (titulares)", cuando="Mié 30-dic (ruta) · ~15:40 local, 16:40 CDMX (resumen)", vic="<b>1 mujer muerta</b>, trabajadora del hogar (titular), de 43 años (resumen)", agr=NI, modus="<b>Disparos desde el exterior contra una residencia</b> (titular; dirección del ataque, por resumen)", armas="Arma larga (resumen); calibre no publicado", rsv="hora por resumen"),
  N=1, R=4, mu=1, impacto="mediano", nac="N+", campo=HR, desl="Sin ficha previa. Que ella no fuera el objetivo es inferencia, no dato.")
q("mira", "amarillo", SIN, "Culiacán (El Mirador)", D31, "jueves 31, por ruta; ~06:30 local, 07:30 CDMX (solo por resumen)", RUTA31,
  "SINALOA · CULIACÁN — PERSIGUEN Y MATAN A UN HOMBRE QUE IBA EN AUTOMÓVIL",
  "jueves 31-DIC, por ruta (Los Noticieristas 2026/12/31, nota 167864: «Tras persecución ejecutan a un hombre en El Mirador en Culiacán»)", "<b>1 hombre muerto</b>", ["Los Noticieristas (2026/12/31)"],
  dict(tipo="homicidio", lug="El Mirador, Culiacán (titular)", cuando="Jue 31-dic (ruta) · ~06:30 local, 07:30 CDMX (resumen)", vic="<b>1 hombre muerto</b> (titulares)", agr=NI, modus="<b>Persecución en vehículo y disparos</b> (titulares)", armas="Arma larga (resumen); calibre no publicado", rsv="hora por resumen"),
  R=2, mu=1, impacto="mediano", campo=HR, desl="Otro homicidio en el mismo sector, del 27-dic (resumen), es distinto.")
q("casa", "amarillo", SIN, "Mazatlán (col. Casa Redonda)", D30, "miércoles 30, por ruta; ~00:05 local, 01:05 CDMX: anterior a la apertura (solo por resumen)", RUTA30,
  "SINALOA · MAZATLÁN — BALEAN A UN HOMBRE EN CASA REDONDA; LOCALIZAN DOS PRESUNTOS EXPLOSIVOS",
  "miércoles 30-DIC, por ruta (Los Noticieristas 2026/12/30, nota 167749: «Localizan a persona herida de bala y dos explosivos en Mazatlán»)", "<b>1 herido</b> y 2 presuntos explosivos", ["Los Noticieristas (2026/12/30)", "El Diario (2026/dec/30)"],
  dict(tipo="agresion", lug="Col. Casa Redonda, Mazatlán (titulares); en una vivienda (resumen)", cuando="Mié 30-dic (ruta) · ~00:05 local, 01:05 CDMX (resumen)", vic="<b>1 hombre herido de bala</b> (titulares)", agr="Llegaron en motocicleta (resumen) · sin detenidos publicados", modus="<b>Ataque a balazos</b> (titulares); dos presuntos artefactos hallados en el sector (resumen)", armas="Arma de fuego y <b>2 presuntos explosivos</b> localizados (titular); tipo no publicado", aut="Ejército (resumen)", rsv="hora por resumen"),
  ["anterior a la apertura, por resumen", RET], N=1, R=4, he=1, impacto="mediano", nac="Reforma", campo=HR, desl="Artefactos localizados, no usados. No se cuenta en la jornada (@mz30@).")
q("play", "amarillo", ROO, "Playa del Carmen (col. Gonzalo Guerrero)", D30, "miércoles 30, por ruta; ~22:00 local, 21:00 CDMX (solo por resumen)", RUTA30,
  "QUINTANA ROO · PLAYA DEL CARMEN — BALEAN A UNA PAREJA EN UN VEHÍCULO ESTACIONADO",
  "miércoles 30-DIC, por ruta (Noticaribe 2026/12/30: «Balean a pareja a bordo de un vehículo estacionado en Playa del Carmen»)", "<b>2 heridos</b>, un hombre y una mujer", ["Noticaribe (2026/12/30)", "Por Esto (2026/12/30)"],
  dict(tipo="agresion", lug="Playa del Carmen (titulares), calle 30, col. Gonzalo Guerrero (resumen)", cuando="Mié 30-dic (ruta) · ~22:00 local, 21:00 CDMX (resumen)", vic="<b>2 heridos: una pareja</b> (titulares)", agr="1 agresor, huyó (ruta) · sin detenidos publicados", modus="<b>Disparos contra un vehículo estacionado</b> (titular)", armas=AF, aut="Seguridad municipal (citada por medios)", rsv="hora por resumen"),
  R=3, he=2, impacto="mediano", campo=HR, desl="ARG-181-023 y ARG-182-009 (mismo municipio): otros hechos.")
q("tiju", "amarillo", BCN, "Tijuana (Hacienda Las Delicias)", D30, "miércoles 30, por ruta; por la tarde (solo por resumen)", RUTA30,
  "BAJA CALIFORNIA · TIJUANA — HALLAN MUERTO, CON LESIONES, A UN HOMBRE FRENTE A UNA VIVIENDA",
  "miércoles 30-DIC, por ruta (Punto Norte 2026/12/30: «Asesinan a hombre en la zona este de Tijuana»)", "<b>1 hombre muerto</b>", ["Punto Norte (2026/12/30)"],
  dict(tipo="homicidio", lug="Zona este de Tijuana (titular), Hacienda Las Delicias (resumen)", cuando="Mié 30-dic (ruta) · por la tarde (resumen)", vic="<b>1 hombre muerto</b> (titular)", agr=NI, modus="<b>Homicidio, presuntamente a golpes</b> (resumen)", rsv="fuente única"),
  R=1, mu=1, conf="★★☆☆☆", campo="un solo medio; mecánica por resumen", desl="FUENTE ÚNICA. Sin ficha previa.")
q("ixhu", "amarillo", VER, "Ixhuatlán del Sureste", D30, "miércoles 30, por ruta; madrugada: anterior a la apertura (solo por resumen)", RUTA30,
  "VERACRUZ · IXHUATLÁN DEL SURESTE — CATEO POR EL HOMICIDIO DE UNA PERIODISTA DEJA UN MUERTO Y DOS AGENTES HERIDOS",
  "miércoles 30-DIC, por ruta (Proceso 2026/12/30, nota 386406; Imagen del Golfo 20261230-0043)", "<b>1 presunto agresor muerto</b>, 2 agentes heridos y 2 detenidos", ["Proceso (2026/12/30)", "Debate (20261230)", "Imagen del Golfo (20261230)"],
  dict(tipo="autoridad", lug="Ixhuatlán del Sureste (titulares)", cuando="Mié 30-dic (ruta) · madrugada (resumen)", vic="<b>2 agentes ministeriales heridos</b> (titular)", agr="<b>1 muerto</b>, exescolta del exalcalde (titulares) · <b>2 detenidos</b>, familiares del muerto (titulares)", modus="<b>Cateo repelido a tiros</b>, según la Fiscalía (resumen); otra versión pide aclarar la actuación de los agentes (resumen)", armas="1 arma 9 mm asegurada (resumen)", aut="Fiscalía de Veracruz (citada por medios); sin comunicado leído", rsv="versión oficial sin comunicado"),
  ["anterior a la apertura, por resumen", RET], N=6, R=5, he=2, impacto="mediano", nac="Proceso · Excélsior · Milenio", campo=HR, desl="El muerto no se suma a los muertos por agresión. Parentesco de los detenidos contradicho: esposa e hijo, o esposa e hija. Los 2 detenidos no se suman al total: sin comunicado leído. Rutas con nombre: se citan por emisor y número.")
q("vsan", "amarillo", GUA, "Valle de Santiago (col. Emiliano Zapata)", D30, "publicado el miércoles 30, por ruta; noche del martes 29: anterior a la apertura (solo por resumen)", P30,
  "GUANAJUATO · VALLE DE SANTIAGO — ASESINAN A UN HOMBRE",
  "publicado el miércoles 30-DIC, por ruta (AM 2026/12/30, nota 1882579)", "<b>1 hombre muerto</b>", ["AM (2026/12/30)"],
  dict(tipo="homicidio", lug="Frente al monumento a Zapata, Valle de Santiago (titular); col. Emiliano Zapata (resumen)", cuando="Publicado el mié 30-dic (ruta) · noche del mar 29 (resumen)", vic="<b>1 hombre muerto</b> (titular)", agr=NI, modus="<b>Ataque armado</b> (titular)", armas=AF, rsv="fuente única"),
  ["anterior a la apertura, por resumen", RET], R=1, mu=1, conf="★★☆☆☆", campo="un solo medio; hora por resumen", desl="FUENTE ÚNICA. Sin ficha previa.")
q("cela", "amarillo", GUA, "Celaya (San Juan de la Vega)", D30, "publicado el miércoles 30, por ruta; medianoche del martes 29: anterior a la apertura (solo por resumen)", P30,
  "GUANAJUATO · CELAYA — BALEAN A UN HOMBRE EN SAN JUAN DE LA VEGA",
  "publicado el miércoles 30-DIC, por ruta (Correo 2026/dec/30, nota 175029)", "<b>1 hombre herido</b>", ["Correo (2026/dec/30)"],
  dict(tipo="agresion", lug="San Juan de la Vega, Celaya (resumen)", cuando="Publicado el mié 30-dic (ruta) · medianoche del mar 29 (resumen)", vic="<b>1 hombre herido</b> (resumen)", agr=NI, modus="<b>Ataque armado</b> (resumen)", armas=AF, rsv="fuente única"),
  ["anterior a la apertura, por resumen", RET], R=1, he=1, conf="★★☆☆☆", campo="un solo medio; hora por resumen", desl="FUENTE ÚNICA. Sin ficha previa.")
q("more", "amarillo", MIC, "Morelia (col. Francisca Xaviera Villegas)", D30, "publicado el miércoles 30, por ruta; martes 29: anterior a la apertura (solo por resumen)", P30,
  "MICHOACÁN · MORELIA — ASESINAN A BALAZOS A UN JOVEN",
  "publicado el miércoles 30-DIC, por ruta (Grupo Marmor 2026/12/30: «Identifican a joven asesinado a balazos en la colonia Francisca Xaviera Villegas, en Morelia»)", "<b>1 hombre muerto</b>", ["Grupo Marmor (2026/12/30)"],
  dict(tipo="homicidio", lug="Col. Francisca Xaviera Villegas, Morelia (titular)", cuando="Publicado el mié 30-dic (ruta) · mar 29 (resumen)", vic="<b>1 joven muerto</b> (titular)", agr=NI, modus="<b>Ataque a balazos</b> (titular)", armas=AF, rsv="fuente única"),
  ["anterior a la apertura, por resumen", RET], R=1, mu=1, conf="★★☆☆☆", campo="un solo medio; día por resumen", desl="FUENTE ÚNICA. Puede ser el homicidio de Morelia que ARGOS 183 dejó en vistos.")
q("moto", "amarillo", GUA, "Pénjamo (cerca de La Loma)", D30, "publicado el miércoles 30, por ruta; martes 29: anterior a la apertura (solo por resumen)", P30,
  "GUANAJUATO · PÉNJAMO — ASESINAN A UN MOTOCICLISTA; MUERE AL LLEGAR AL HOSPITAL",
  "publicado el miércoles 30-DIC, por ruta (AM 2026/12/30, nota 1882649: «Asesinan a motociclista en Pénjamo; muere al llegar al hospital»)", "<b>1 hombre muerto</b>", ["AM (2026/12/30)"],
  dict(tipo="homicidio", lug="Pénjamo (titular), cerca de la col. La Loma (resumen)", cuando="Publicado el mié 30-dic (ruta) · mar 29 (resumen)", vic="<b>1 motociclista muerto</b> (titular)", agr=NI, modus="<b>Ataque a un motociclista</b> (titular)", armas=AF, rsv="fuente única"),
  ["anterior a la apertura, por resumen", RET], R=1, mu=1, conf="★★☆☆☆", campo="un solo medio; día por resumen", desl="FUENTE ÚNICA. Distinto de los dos ataques del 30 (@penj@).")
q("sane", "amarillo", MIC, "Salvador Escalante (Santa Juana)", D30, "publicado el miércoles 30, por ruta; martes 29: anterior a la apertura (solo por resumen)", P30,
  "MICHOACÁN · SALVADOR ESCALANTE — UN DETENIDO TRAS UN TIROTEO CON LA GUARDIA CIVIL Y TRES MÁS EN OTRA ACCIÓN",
  "publicado el miércoles 30-DIC, por ruta (Tus Buenas Noticias 2026/12/30, nota 69015); A Tiempo: detienen a cuatro hombres tras tiroteo y operativos", "<b>1 detenido</b> tras un tiroteo y <b>3 detenidos</b> en otra acción", ["Tus Buenas Noticias (2026/12/30)"],
  dict(tipo="autoridad", lug="Santa Juana y San Gregorio, Salvador Escalante (resumen)", cuando="Publicado el mié 30-dic (ruta) · mar 29 (resumen)", agr="<b>4 detenidos</b> (titulares): 1 tras el tiroteo (titular) y 3 en otra acción (resumen)", modus="<b>Agresión armada repelida por la Guardia Civil</b> (titulares); quién inició, no determinado; una camioneta robada (resumen)", armas="1 escopeta calibre 20 (resumen)", aut="Seguridad Pública de Michoacán (citada por medios); sin comunicado leído", rsv="quién inició, no determinado"),
  ["anterior a la apertura, por resumen", RET, QNI], R=4, impacto="mediano", campo="contexto de la agresión y día solo por resumen", desl="Vínculo con ARG-183-006 (Opopeo, mismo municipio), no acreditado. Los 4 detenidos no se suman al total: sin comunicado leído.")
# ======================= VERDES
q("circ", "verde", SIN, "Mazatlán", D30, "miércoles 30, por comunicado; hora no publicada", "MIÉ 30-DIC, COMUNICADO",
  "SINALOA · MAZATLÁN — DETIENEN A UN PRESUNTO JEFE OPERATIVO DE UNA FACCIÓN DEL CÁRTEL DE SINALOA",
  "Semar, 31-DIC 05:18, y SSPC, 31-DIC 06:08 (leídos)", "<b>1 detenido</b>, con armamento y droga sin cantidad publicada", ["gob.mx/semar, 31-dic 05:18 (leído)", "gob.mx/sspc, 31-dic 06:08 (leído)", "Infobae (2026/12/31)", "El Financiero (2026/12/31)"],
  dict(tipo="detencion", lug="Mazatlán (comunicado); colonia no publicada", cuando="Mié 30-dic (comunicado) · hora no publicada", agr="<b>1 detenido</b>, presunto jefe operativo regional de «Los Chapos» en el sur de Sinaloa (comunicado)", modus="<b>Línea oficial</b>: posible participación en la planeación de agresiones ligadas a homicidios recientes en el puerto (comunicado)", armas="Armamento, sin cantidad (comunicado)", aut="Marina, SSPC y FGR (comunicado)", rsv="hora y cantidades no publicadas"),
  [FR, RET], I=2, N=5, R=3, conf="★★★★☆", inst="Semar y SSPC (leídos)", nac="Infobae · El Financiero · La Razón · Heraldo · Radio Fórmula", impacto="grande", campo="hora y cantidades no publicadas", desl="Vínculo con ARG-183-001 a -003 y con @mz30@: línea de investigación oficial, no acreditada. Distinto del presunto jefe operativo detenido el 4-dic en el mismo municipio.")
q("vild", "verde", ZAC, "Villanueva", D30, "miércoles 30 (solo por resumen); hora no publicada", "MIÉ 30-DIC, POR RESUMEN",
  "ZACATECAS · VILLANUEVA — DOS DETENIDOS POR EL ATAQUE AL GRUPO MUSICAL; UNO TENÍA FICHA DE BÚSQUEDA",
  "seguimiento de ARG-183-013 · publicado el jueves 31-DIC, por ruta (Debate 20261231-0010 y -0049; Informador 20261231-0018)", "<b>2 detenidos</b> por el ataque a un grupo musical (seguimiento de ARG-183-013)", ["Debate (20261231)", "Informador (20261231)"],
  dict(tipo="detencion", lug="Villanueva, Zacatecas (resumen)", cuando="Publicado el jue 31-dic (ruta) · mié 30, sin hora (resumen)", agr="<b>2 detenidos</b>, jóvenes de Jalisco (titulares), de 18 y 19 años (resumen)", modus="<b>Uno era buscado como desaparecido; se denuncia reclutamiento forzado</b> (titular), con contacto en una central camionera de Tlaquepaque (titular)", aut="Mesa de Construcción de Paz de Zacatecas (citada por medios); sin comunicado leído", rsv="día por resumen; sin comunicado"),
  [FR, RET], N=2, R=7, impacto="mediano", nac="El Universal · Debate", campo="día solo por resumen; ningún comunicado leído", desl="Seguimiento de ARG-183-013: el muerto y el herido se contaron allí. La confusión de objetivo y el nexo con el CJNG son hipótesis de la autoridad (resumen).")
q("fres", "verde", ZAC, "Fresnillo (col. Manuel M. Ponce)", D30, "comunicado del miércoles 30, 21:23; hora de la detención no publicada", "MIÉ 30-DIC, COMUNICADO",
  "ZACATECAS · FRESNILLO — TRES DETENIDOS POR PROBABLE NARCOMENUDEO Y ROBO EQUIPARADO",
  "SSP Zacatecas 26049, 30-DIC 21:23 (leído)", "<b>3 detenidos</b>; 1 motocicleta con reporte de robo", ["ssp.zacatecas.gob.mx, 26049, 30-dic 21:23 (leído)", "La Jornada Zacatecas (30/12/2026)"],
  dict(tipo="detencion", lug="Col. Manuel M. Ponce, Fresnillo (comunicado)", cuando="Comunicado del mié 30-dic 21:23 · hora de la detención no publicada", agr="<b>3 detenidos</b>: 2 hombres y 1 mujer (comunicado)", modus="<b>Probable narcomenudeo y robo equiparado</b>: envoltorios y 1 motocicleta con reporte de robo (comunicado)", armas="1 réplica; no cuenta como arma (comunicado)", aut="Policía Estatal y Municipal (comunicado)", rsv="hora no publicada"),
  [FR, RET], I=1, R=1, inst="SSP Zacatecas (leído)", campo="hora no publicada; sin medio nacional", desl="Sin ficha previa.")
q("guad", "verde", NLE, "Guadalupe (col. Tamaulipas)", D30, "publicado el miércoles 30, por ruta; día de la detención no publicado", P30,
  "NUEVO LEÓN · GUADALUPE — DETIENEN A UN PRESUNTO IMPLICADO EN EL HOMICIDIO DE LA COLONIA TAMAULIPAS",
  "publicado el miércoles 30-DIC, por ruta (MVS 2026/12/30, nota 758494: «Detienen a presunto implicado en balacera de la colonia Tamaulipas en Guadalupe»)", "<b>1 detenido</b>", ["MVS (2026/12/30)"],
  dict(tipo="detencion", lug="Guadalupe, Nuevo León (titular)", cuando="Publicado el mié 30-dic (ruta) · día no publicado", vic="1 hombre muerto el dom 27-dic; fuera del corte (resumen)", agr="<b>1 detenido</b> (titular)", modus="<b>Homicidio a balazos</b> (titular y resumen)", aut="Policía municipal (resumen)", rsv="fuente única; sin día"),
  [FR, RET], N=1, conf="★★☆☆☆", nac="MVS", campo="un solo medio; día no publicado", desl="FUENTE ÚNICA. El homicidio del 27-dic no se cuenta. Un segundo detenido consta solo en un resumen.")
q("tuxt", "verde", CHP, "Tuxtla Gutiérrez (col. El Bosque)", D30, "boletín del miércoles 30, 17:30; madrugada del 30, por boletín", P30,
  "CHIAPAS · TUXTLA GUTIÉRREZ — APREHENDEN A UNA PAREJA POR EXTORSIÓN AGRAVADA EN MATÍAS ROMERO, OAXACA",
  "FGEO 3,123, 30-DIC 17:30 (leído)", "<b>2 detenidos</b> por extorsión agravada", ["portal.fgeo.gob.mx, 3,123, 30-dic 17:30 (leído)", "Infobae (2026/12/31)", "Primera Línea (2026/12/30)"],
  dict(tipo="detencion", lug="Col. El Bosque, Tuxtla Gutiérrez (boletín)", cuando="Madrugada del mié 30-dic (boletín)", vic="Una familia de Matías Romero, Oaxaca (titular); amenazas desde agosto (boletín)", agr="<b>2 detenidos</b>: un hombre y una mujer que se ostentaban como integrantes del CJNG (boletín)", modus="<b>Extorsión por amenazas</b>: 270,000 pesos en dos entregas (boletín)", aut="Fiscalía de Oaxaca (boletín)", rsv="anterior a la ventana"),
  [EAP], I=1, N=1, R=2, conf="★★★★☆", inst="FGEO (leído)", nac="Infobae", impacto="mediano", campo="acción anterior a la ventana, publicada dentro", desl="La pertenencia al CJNG es lo que decían ser, no un hecho acreditado.")
q("jalg", "verde", JAL, "Guadalajara (Lomas de la Independencia)", D30, "comunicado del miércoles 30, 12:24; aprehensión del martes 29", P30,
  "JALISCO · GUADALAJARA — APREHENDEN A UN HOMBRE POR UN HOMICIDIO EN TONALÁ",
  "Fiscalía de Jalisco 2397, 30-DIC 12:24 (leído)", "<b>1 detenido</b> por homicidio", ["fiscalia.jalisco.gob.mx, 2397, 30-dic 12:24 (leído)"],
  dict(tipo="detencion", lug="Lomas de la Independencia, Guadalajara (comunicado)", cuando="Mar 29-dic (comunicado)", vic="Homicidio a balazos del 29-ago en Tonalá; fuera del corte (comunicado)", agr="<b>1 detenido</b> (comunicado)", modus="<b>Homicidio</b>; orden de aprehensión (comunicado)", aut="Fiscalía de Jalisco (comunicado)", rsv="anterior a la ventana"),
  [EAP], I=1, inst="Fiscalía de Jalisco (leído)", campo="acción anterior a la ventana, publicada dentro", desl="Sin ficha previa.")
q("jalz", "verde", JAL, "Zapopan (Tesistán)", D30, "comunicado del miércoles 30, 13:36; aprehensión del martes 29", P30,
  "JALISCO · ZAPOPAN — APREHENDEN A UN HOMBRE POR ABUSO SEXUAL INFANTIL Y CORRUPCIÓN DE MENORES",
  "Fiscalía de Jalisco 2399, 30-DIC 13:36 (leído)", "<b>1 detenido</b> por abuso sexual infantil", ["fiscalia.jalisco.gob.mx, 2399, 30-dic 13:36 (leído)"],
  dict(tipo="detencion", lug="Tesistán, Zapopan (comunicado)", cuando="Mar 29-dic (comunicado)", agr="<b>1 detenido</b> (comunicado)", modus="<b>Abuso sexual infantil agravado y corrupción de menores</b> (comunicado)", aut="Fiscalía de Jalisco (comunicado)", rsv="anterior a la ventana"),
  [EAP], I=1, inst="Fiscalía de Jalisco (leído)", campo="acción anterior a la ventana, publicada dentro", desl="Sin ficha previa.")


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
 sj(1, "2398, 30-dic 12:37", "Puerto Vallarta", "Abuso sexual infantil agravado (26-feb-2015)", "16 años 6 meses", "no informada", "8,000 pesos", CN),
 sj(2, "2401, 30-dic 17:30", "Tlajomulco", "Abuso sexual infantil agravado (mediados de 2023)", "10 años 8 meses", "no informada", "ordenada, por definir en ejecución", AB),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (2, 2)
_m = [(16, 6), (10, 8)]
assert divmod(sum(a * 12 + b for a, b in _m), 12) == (27, 2)
PENA, REPAR = "27 años y 2 meses", 8000
PEND = ": <code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code>"
SENMED = [("Tamaulipas · FGR (resumen)", "Homicidio calificado y asociación delictuosa (2020)", "1 (resumen)", "45 años (resumen)", "Debate (20261230-0076)" + PEND),
          ("Guerrero y Morelos · FGR (ruta)", "Delincuencia organizada, secuestro y armas (2015)", "3 (ruta)", "más de 200 años cada uno (titular)", "LJA (2026/12, sin día) y El Universal" + PEND),
          ("Aguascalientes · FGR (resumen)", "Droga y armas", "2 (titular)", "más de 12 y casi 9 años (titular)", "Debate (20261230-0187)" + PEND),
          ("Aguascalientes · FGR (resumen)", "Introducción de un arma desde Houston", "1 (resumen)", "5 años 7 meses (resumen)", "Debate (20261230-0188)" + PEND),
          ("Aguascalientes · FGR (resumen)", "Portación de arma de uso exclusivo", "1 (resumen)", "4 años (resumen)", "Debate (20261230-0189)" + PEND),
          ("Quintana Roo · FGE (resumen)", "Extorsión a una taquería, Cancún (2023)", "2 (titular)", "18 años (titular)", "Sipse y Ruptura360, sin fecha en la ruta" + PEND)]

R = [
 dict(id="ARG-184-REC-001", estado="MX-OAX", region="Sureste", fecha="2026-12-29", hora="antes de las 06:00 (solo por resumen)", orig="ARGOS 183", mu=1, he=0, cu=0,
  ent="Oaxaca", mun="Pinotepa de Don Luis", dia="MAR 29-DIC, POR RUTA", fecha_txt="martes 29, por ruta: ventana de ARGOS 183",
  title="OAXACA · PINOTEPA DE DON LUIS — ASESINAN A UN POLICÍA MUNICIPAL CUANDO IBA A SU TURNO",
  hecho="<code>VENTANA DE ORIGEN: ARGOS 183</code> · Pinotepa de Don Luis · Primera Línea 2026/12/29: «Confirman autoridades asesinato a tiros de policía municipal de Pinotepa de Don Luis, en la Costa» · <b>1 policía muerto</b> · no entra en los totales de este corte",
  panel="<b>1 policía municipal muerto</b>", inst=SB, nac="—",
  conf="★★★☆☆", campo="hora solo por resumen; ningún comunicado leído", I=0, N=0, R=4, A=0,
  fechadas=["Primera Línea (2026/12/29)"], estatus="Parcialmente corroborado",
  desl="Sin ficha previa. ARG-100-004 y ARG-128-001 son de Pinotepa Nacional, otro municipio.",
  F=dict(tipo="autoridad", lug="Pinotepa de Don Luis, Costa de Oaxaca (titular)", cuando="Mar 29-dic (ruta) · antes de las 06:00 (resumen)", vic="<b>1 policía municipal muerto</b> (titulares), de 45 años (resumen)", agr=NI, modus="<b>Ataque a balazos en el trayecto al trabajo</b> (titular); se investiga un posible conflicto personal (titular)", armas=AF, aut="Vicefiscalía de la Costa (citada por medios); sin comunicado leído", rsv="hora por resumen")),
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
def aparte(a): return "día no publicado" in a["fecha_txt"]
ARM = [
 A(1, "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán", [0, 0, 0, 0, 0, 0, 0, 0, 0, 1], "Marina, SSPC y FGR", "evento cualitativo: el comunicado dice «armamento», sin cantidad", D30, "30-dic-2026 (comunicado)", nd=list(range(9)), ficha="@circ@", fuentes=["Semar, 31-dic 05:18 (leído)", "SSPC, 31-dic 06:08 (leído)"]),
]
for a in ARM: a["ficha"] = ref(a["ficha"])
MED = [("@casa@", "Sinaloa", "Mazatlán (Casa Redonda)", "<b>2 presuntos explosivos</b> (titular)", "Los Noticieristas (2026/12/30) y Reforma; tipo no publicado"),
       ("@ixhu@", "Veracruz", "Ixhuatlán del Sureste", "<b>1 arma 9 mm</b> (resumen)", "Cambio Digital, sin fecha en la ruta; anterior a la apertura, por resumen"),
       ("@sane@", "Michoacán", "Salvador Escalante", "<b>1 escopeta calibre 20</b> y cartuchos sin cifra clara (resumen); 4 detenidos (titular)", "Tus Buenas Noticias (2026/12/30) y A Tiempo; 29-dic, por resumen"),
       ("—", "Chihuahua", "Chihuahua (Cerro de la Cruz)", "<b>1 arma corta 9 mm, 1 cargador y 9 cartuchos</b>; 1 detenido (resumen)", "Al Instante Chihuahua (2026/12/30); cita a la SSPE; día no publicado; fuente única"),
       ("—", "Veracruz", "13 municipios, sin nombrar", "<b>1 arma larga, 1 corta y 1 artesanal</b>; 25 detenidos (resumen)", "Hoy Xalapa (2026/12/30); operativos del 28 y 29-dic: anteriores a la ventana"),
       ("—", "Zacatecas", "Tepetongo", "<b>3 armas largas, 24 cargadores y 550 cartuchos</b> (resumen)", "NTR Zacatecas (2026/12, sin día); acción del 27-dic, por resumen: anterior a la ventana"),
       ("—", "Nuevo León", "Aduana Colombia", "<b>14 armas, 5,617 cartuchos y 101 cargadores</b>; 2 detenidos (comunicado)", "SSPC, 15-dic (leído): cifra oficial, anterior a la ventana; no se integra")]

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
HORAS = 20 + 23 / 60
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
assert TOTV == [0] * 9 + [1] and TOTP == [0] * 10, (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if aparte(a) else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert ARMAS == 0, (TOT, ARMAS)
assert cnt == {"rojo": 6, "amarillo": 11, "verde": 7}, cnt
assert (MU, HE, CU) == (18, 9, 2), (MU, HE, CU)
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["fechadas"], x["id"]  # ruta fechada o comunicado leído
    assert len(x["F"]["rsv"].split()) <= 5, (x["id"], x["F"]["rsv"])
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-30" <= x["fecha"] <= "2026-12-31", x["id"]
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
    if "seguimiento de ARG-183-013" in e["hecho"]: marcas.append("seguimiento de ARG-183-013")
    if "homicidio del taller" in e["hecho"]: marcas.append("el homicidio del taller, por resumen anterior a la apertura, pasa a ARGOS 183 si se confirma")
    if "EVENTO ANTERIOR PUBLICADO" in e["hecho"]: marcas.append("evento anterior publicado durante el corte")
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 12:04 del 30; si se confirma, pasa a ARGOS 183")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 12:04 del 30, pasa a ARGOS 183")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 12:04 del 30, pasa a ARGOS 183")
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
head = head.replace("<title>ARGOS 183 — Reporte Nacional de Seguridad — 2026-12-30</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FGR LA EXPLOTACIÓN DE TELÉFONOS Y ARMAS DEL DETENIDO EN MAZATLÁN Y SU COTEJO BALÍSTICO</b> (@circ@, @mz30@).
      <br><b>2. SOLICITE LAS CÁMARAS Y EL GPS DEL TRANSPORTE URBANO DEL PUERTO</b> (@mz30@).
      <br><b>3. SOLICITE A LA FISCALÍA DE GUANAJUATO EL COTEJO DE CASQUILLOS DE PÉNJAMO Y PUEBLO NUEVO</b> (@penj@, @pnvo@, @moto@).
      <br><b>4. SOLICITE A JALISCO Y ZACATECAS CRUZAR FICHAS DE BÚSQUEDA CON DETENIDOS RECIENTES</b> (@vild@).
      <br><b>5. SOLICITE A LA FISCALÍA DE SINALOA CUSTODIA E IDENTIFICACIÓN FORENSE EN LA ZONA SUR DE MAZATLÁN</b> (@busc@).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], x["id"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in (D30, D31)}
assert sum(DIA.values()) == len(E)
DETF = {"fres": 3}  # comunicado leído, sin renglón de armamento
DETFP = {"tuxt": 2, "jalg": 1, "jalz": 1}  # evento anterior publicado durante el corte
DETVENT = TOTV[9] + sum(DETF.values())
DETP = TOTP[9] + sum(DETFP.values())
assert (DETVENT, DETP) == (4, 4), (DETVENT, DETP)
byid0 = {e["id"]: e for e in E}
KK = {v: k for k, v in K.items()}
SR_PREV = [e for e in E if "anterior a la apertura, por resumen" in e["hecho"]]
SR_24 = [e for e in E if RET in e["hecho"] and e not in SR_PREV]
SR_P = [e for e in E if EAP in e["hecho"]]
def sm(L, k): return sum(e[k] for e in L)
def nc(L, c): return sum(1 for e in L if e["color"] == c)
def nent(L): return len(set(e["estado"] for e in E if e not in L))
def ids(L): return ", ".join([L[0]["id"]] + ["-" + e["id"][-3:] for e in L[1:]])
assert {KK[e["id"]] for e in SR_PREV} == {"cost", "barr", "casa", "pnvo", "ixhu", "vsan", "cela", "more", "moto", "sane"}
assert {KK[e["id"]] for e in SR_24} == {"busc", "circ", "vild", "fres", "guad"}
assert {KK[e["id"]] for e in SR_P} == {"tuxt", "jalg", "jalz"}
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
 ptile("muertos", "Muertos por agresión", MU, "Mazatlán 5 · Pénjamo 4 · Culiacán 5 · otros 4; aparte, 1 presunto agresor en Veracruz; cálculo propio"),
 ptile("heridos", "Heridos", HE, "2 de ellos, agentes ministeriales; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Mazatlán, por buscadoras; fuente única"),
 ptile("armas", "Armas aseguradas", ARMASV, "ninguna con cantidad publicada por autoridad; 1 evento sin cifra"),
 ptile("detenidos", "Detenidos", DETVENT, f"por comunicado leído; aparte, {DETP} en acciones anteriores a la ventana y 9 solo por medios"),
 ptile("sentencia", "Sentencias", NSEN, "Jalisco 2; comunicado leído · 2 personas"),
 ptile("recup", "Recuperaciones", len(R), "Oaxaca, ventana de ARGOS 183; fuera de totales"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>30-dic 12:04 → 31-dic 08:27 CDMX</b> (<b>{DUR}</b>) · por fecha asignada (del hecho o de la publicación): mié 30 <b>{DIA[D30]}</b> · jue 31 <b>{DIA[D31]}</b>; reparto, <b>cálculo propio</b>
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
    <b>Sensibilidad de los totales</b> (cálculo propio): las {len(SR_PREV)} fichas con hora o día anterior a la apertura, por resumen ({ids(SR_PREV)}), pasan a 183 si se confirma: hechos {len(E)} → {len(E) - len(SR_PREV)}, rojos {cnt["rojo"]} → {cnt["rojo"] - nc(SR_PREV, "rojo")}, amarillos {cnt["amarillo"]} → {cnt["amarillo"] - nc(SR_PREV, "amarillo")}, muertos {MU} → {MU - sm(SR_PREV, "mu")}, heridos {HE} → {HE - sm(SR_PREV, "he")}, entidades {len(ENT)} → {nent(SR_PREV)} · {len(SR_24)} no tienen hora ({ids(SR_24)}): si también son anteriores, hechos → {len(E) - len(SR_PREV) - len(SR_24)}, rojos → {cnt["rojo"] - nc(SR_PREV + SR_24, "rojo")}, muertos → {MU - sm(SR_PREV + SR_24, "mu")} · {len(SR_P)} acciones son anteriores a la ventana y se publicaron dentro ({ids(SR_P)}) · la jornada de Mazatlán (@mz30@) agrupa ataques distintos: el número de hechos es un mínimo; el homicidio del taller, ~11:00 CDMX (resumen), también pasaría a 183: un muerto menos.
    <br><b>Vistos, fuera de totales</b>: <b>Tetepango, Hgo.</b>: hombre muerto en una camioneta, noche del 30 (resumen); sin fecha en la ruta · <b>Chiautempan, Tlax.</b>: hombre muerto en su casa, 30-dic (resumen); sin fecha en la ruta · <b>Santiago Jamiltepec, Oax.</b>: una pareja muerta en carretera, martes 29 (resumen); sin fecha en la ruta; sería 🔴 · <b>Tonalá, Jal.</b>, Santa Paula: hombre muerto, 30-dic (resumen); sin fecha en la ruta · <b>Ciudad Serdán, Pue.</b>: integrante de la Guardia Nacional, franco, muerto en una riña en una fiesta, noche del 28 al 29 (resumen); Reto Diario 2026/12/29 · <b>Uruapan</b>: disparo en un intento de despojo, sin heridos · <b>Acapulco</b>, blvd. Vicente Guerrero: choferes; domingo 27 (resumen); sin fecha en la ruta; sería 🔴.
    <br><b>Seguimientos</b>: <b>Coatzacoalcos</b> (ARG-182-001): dos detenidos, domingo 27 (resumen; Diario del Istmo 20261228) · <b>Mazatlán</b>, turistas desaparecidos en febrero: 13 vinculados a proceso, tres de ellos funcionarios (resumen; Los Noticieristas 2026/12/30); no es sentencia · <b>Viesca, Coah.</b>: 55 fosas; la búsqueda sigue en enero (resumen) · <b>Aduana Colombia, NL</b> (SSPC, 15-dic, leído): cifras en la tabla de armamento, fuera del total · <b>Tepanco</b> (ARG-183-014), <b>Catemaco</b> (ARG-183-011) y <b>Tuxpan, Nay.</b> (ARG-183-018): sin detenidos ni comunicado nuevos.
    <br><code>FE DE ERRATAS — ARGOS 183</code> (cálculo propio): <b>Apaseo el Alto</b> (ARG-183-010): hubo además una mujer herida (Correo 2026/dec/30; La Silla Rota 2026/12/30), heridos 19 → 20; una versión sitúa el ataque en una vivienda · con @REC1@: hechos 45 → 46, rojos 17 → 18, muertos 58 → 59, entidades con alto impacto 10 → 11.
  </p>
'''

byid = {e["id"]: e for e in E}
_r, _a2, _v = ([KK[e["id"]] for e in E if e["color"] == c] for c in ("rojo", "amarillo", "verde"))
GK = [_r[:3], _r[3:], _a2[:4], _a2[4:8], _a2[8:], _v[:4], _v[4:]]
COS = ["\n".join(ficha(byid[K[k]]) for k in g) for g in GK]
assert sorted(re.findall(r'id="(ARG-184-0\d\d)"', "".join(COS))) == sorted(byid)
COS[1] += "\n" + "\n".join(ficha(r, True) for r in R)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'

tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), "ninguna con cifra oficial"),
 tile(1, "Armas largas", tvp(1), "ninguna con cifra oficial"),
 tile(2, "Sin categoría", tvp(2), "ninguna"),
 tile(3, "Cartuchos", fmt(TOTV[4]), "ninguno con cifra oficial"),
 tile(4, "Cargadores", tvp(5), "ninguno con cifra oficial"),
 tile(5, "Granadas", tvp(6), "ninguna"),
 tile(6, "AEI", tvp(7), "ninguno"),
 tile(7, "Explosivos", tvp(8), "2 presuntos por medios, sin sumar"),
 tile(8, "Armamento especial", tvp(3), "ninguno"),
 tile(9, "Detenidos", tvp(9), "en evento con aseguramiento"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <code>SIN TOTAL NACIONAL VERIFICABLE DURANTE EL CORTE</code>: ninguna autoridad publicó cantidades en lo leído · eventos con cantidad: 0 · <b>cualitativos sin cantidad: 1</b> (Mazatlán, @circ@) · estados con aseguramiento: 1 · drones armados: 0.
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
FED17 = ("<code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: el del 30-dic no estaba publicado al cierre. El del 29-dic se integró en ARGOS 183")
def _lr(D): return " · ".join(f"{g}: {v[0]} arma{'' if v[0] == 1 else 's'}, {fmt(v[1])} cartuchos, {v[2]} cargadores" for g, v in sorted(D.items()))
LECT = "Noroeste, 1 evento sin cantidad y 1 detenido; en las demás regiones, ninguno con cifra de autoridad"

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
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · 1 en procedimiento abreviado · 1 sin tipo de proceso publicado · absolutorias: 0 · firmes: ninguna informada · <b>pena acumulada</b>: {PENA} · <b>multas</b>: ninguna informada · <b>reparación con monto</b>: {fmt(REPAR)} pesos.</p>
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
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>19 de 32</b>: <b>5 por lectura directa</b> (Oaxaca, Guerrero, Yucatán, Coahuila, Jalisco) y <b>14 por buscador</b> (BC, BCS, Chih, Sin, Dgo, Tamps, Mich, Gto, Col, Nay, CDMX, Mor, Tlax y Ver)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Jalisco</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>4</b>: Oaxaca · Guerrero · Yucatán · Coahuila (su última entrada es del 31-ago)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>14</b>, las revisadas por buscador</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>13</b>: Son, NL, SLP, Zac, Ags, Edomex, Pue, Hgo, Qro, Tab, Chis, QRoo y Camp</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — lectura directa</td><td><b>21</b>, heredados de ARGOS 183 y no reintentados: Morelos, Colima, Tamaulipas, Aguascalientes, CDMX, Chiapas, <code>gabinetedeseguridad.gob.mx</code>, <code>ssp.guerrero.gob.mx</code>, <code>seguridad.durango.gob.mx</code>, <code>sspbcs.gob.mx</code>, <code>sseguridad.edomex.gob.mx</code>, <code>fgeqroo.gob.mx</code>, <code>fiscaliatabasco.gob.mx</code>, Nuevo León, API de SSP Michoacán, <code>fgenay.gob.mx</code>, Chihuahua, <code>fgr.org.mx</code>, <code>fiscalia.durango.gob.mx</code>, <code>fiscaliasinaloa.mx</code> y <code>comunicacion.fiscaliaveracruz.gob.mx</code></td></tr>
      <tr><td><b>Portales leídos</b></td><td><b>10</b>: <code>gob.mx</code> (SSPC, Defensa, Semar, Guardia Nacional), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code> y <code>fiscalia.jalisco.gob.mx</code></td></tr>
      <tr><td><b>Armamento, portales estatales</b></td><td><b>19 de 32</b>: 6 por lectura directa (Oax, Gro, Yuc, Coah y Jal, fiscalía; Zac, SSP) y 13 por buscador (BCS, Chih, Sin, CDMX, Edomex, Mor, Pue, Tlax, Hgo, Mich, Gto, Camp y Ver) · <code>NO REVISADA</code>: <b>13</b> (BC, Son, NL, Tamps, SLP, Dgo, Col, Nay, Ags, Qro, Tab, Chis y QRoo)</td></tr>
      <tr><td><b>Alto impacto</b></td><td>Consulta propia en 19 entidades (Sin, NL, Tamps, Coah, Zac, CDMX, Edomex, Mor, Pue, Mich, Gto, Col, Nay, Ver, Tab, Gro, Oax, Chis y QRoo); el resto, solo por consulta regional</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en {sum(1 for e in E if e["I"])} fichas de {len(E)} y en {NSEN} sentencias</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel muy alto</b>: lo sostiene la violencia homicida en Sinaloa, ahora también en Culiacán.
      <br><b>2.</b> <b>Territorio</b>: segundo foco en el suroeste de Guanajuato; fuera de esas dos entidades no hay alto impacto dentro de la ventana, en lo hallado.
      <br><b>3.</b> <b>Víctimas</b>: trabajadores y personas en tránsito, alcanzados en su actividad diaria.
      <br><b>4.</b> <b>Capacidad de respuesta</b>: la respuesta apunta al mando regional; su efecto sobre la violencia, no acreditado.
      <br><b>5.</b> <b>Límite</b>: buena parte de las horas consta solo por resumen; el corte es corto y el recuento, un mínimo.
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. MAZATLÁN: EL MISMO DÍA, CAPTURA DE UN PRESUNTO JEFE OPERATIVO Y NUEVOS HOMICIDIOS; ORDEN HORARIO NO DETERMINADO</b> (@circ@, @mz30@). Línea: <b>vigilar quién asume el mando y comparar armas antes y después de la captura</b>.
      <br><b>2. MAZATLÁN: TALLER, CAMIÓN URBANO Y MOTEL: SEGUIMIENTO PREVIO DE LAS VÍCTIMAS, HIPÓTESIS</b> (@mz30@). Línea: <b>buscar vigilancia previa y puntos de aviso en rutas y negocios</b>.
      <br><b>3. CULIACÁN: MENSAJE JUNTO A UN CUERPO Y DOS VÍCTIMAS ABANDONADAS EN CARRETERA; EXHIBICIÓN DELIBERADA, HIPÓTESIS</b> (@barr@, @cost@). Línea: <b>peritar la cartulina y revisar privaciones de la libertad de las horas previas</b>.
      <br><b>4. PUEBLO NUEVO: LOS AGRESORES PERSIGUEN A LA VÍCTIMA HASTA EL SANATORIO; FALTA DE CUSTODIA HOSPITALARIA, HIPÓTESIS</b> (@pnvo@). Línea: <b>custodiar hospitales tras cada ingreso por arma de fuego</b>.
      <br><b>5. VILLANUEVA: UN DETENIDO ERA BUSCADO COMO DESAPARECIDO; RECLUTAMIENTO FORZADO DESDE JALISCO, HIPÓTESIS</b> (@vild@). Línea: <b>revisar cámaras y ofertas laborales en la central camionera de Tlaquepaque</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>Homicidio doloso, 30-dic</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>; <code>gabinetedeseguridad.gob.mx</code> sigue <code>PORTAL NO DISPONIBLE</code>.
    <br><b>Sinaloa, octubre a diciembre</b> (Semar y SSPC, 31-dic, leído; cifras preliminares): los homicidios dolosos bajaron 45.9 % en Mazatlán y 47.1 % en el estado; es balance del emisor, no dato del corte.
    <br><b>SESNSP, FGR e INEGI</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code> en lo leído.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + "".join(page(f"CRIMEN ORGANIZADO ({r}) — {t}", c) for r, t, c in zip(("I", "II", "III", "IV", "V", "VI", "VII"), ["ALTO IMPACTO", "ALTO IMPACTO · RECUPERACIÓN DE LA VENTANA DE 183"] + ["VIOLENCIA OPERATIVA"] * 3 + ["ACCIONES INSTITUCIONALES"] * 2, COS))
 + page("CONTEO NACIONAL DE ARMAMENTO Y ARTEFACTOS EXPLOSIVOS ASEGURADOS", arm1 + arm2)
 + page("RASTREO NACIONAL DE SENTENCIAS Y RESULTADOS JUDICIALES", sent)
 + page("VALORACIÓN ARGOS, CONCLUSIONES E INDICADORES", cierre)
 + "\n")
body = ref(body.replace("@REC1@", R[0]["id"]))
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
# la ventana de 184 toca dos fechas de calendario (30 y 31-dic); la plantilla de 183 trae 4
assert script.count("WINDOW_DAYS = 4;") == 1
script = script.replace("WINDOW_DAYS = 4;", "WINDOW_DAYS = 2;")
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)

# Volcado opcional de las fichas para componer el archivo de fuentes.
if os.environ.get("ARGOS_VOLCADO"):
    json.dump([{k: e[k] for k in ("id", "fecha", "title", "color", "conf", "I", "N", "R", "nac", "desl", "campo")} | {"fu": e.get("fech") or e.get("fechadas")} for e in E], open(os.environ["ARGOS_VOLCADO"], "w", encoding="utf-8"), ensure_ascii=False)
