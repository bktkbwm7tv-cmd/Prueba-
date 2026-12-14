# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 172.
Uso: python3 tools/datos-argos-172.py reports/argos-2026-12-13.html reports/argos-2026-12-14.html
Ventana: dom 13-dic 09:17 → lun 14-dic 12:32 CDMX (27 h 15 min; dom 13 · lun 14). Archivo: argos-2026-12-14.html.
La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM) desde la primera vuelta."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "172", "2026-12-14", "12:32"
CONSULTA = "2026-12-14, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "27 h 15 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 09:17 DEL 13, ES DE LA VENTANA DE ARGOS 171 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 09:17 DEL 13, ARGOS 171, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 09:17 DEL 13, SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
DNP = "<code>DÍA NO PUBLICADO EN EL AGREGADO DEL 11, 12 Y 13-DIC: APARTE, SIN SUMAR</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
GSA = "gob.mx/sspc, «El Gabinete de Seguridad… informa acciones relevantes del 11, 12 y 13 de diciembre de 2026», 14-dic 09:54 (leído)"
FG71 = "portal.fgeo.gob.mx, boletín 3,071, 13-dic 16:00 (leído)"
DEFM = "gob.mx/defensa, comunicado sobre dos detenidos en Marcos Castellanos, Mich., 13-dic 20:55 (leído)"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

E = [
 # ======================= ROJOS
 ev(1, "rojo", "MX-CHH", "Noroeste", "Chihuahua", "Chihuahua (col. Villa Juárez, calles Cuarta y Adolfo López Mateos)", "2026-12-13",
    "domingo 13, por ruta; tarde (solo por resumen); una nota se publicó a las 19:42 (resumen)", "DOM 13-DIC, POR RUTA", "domingo 13-dic, por ruta; hora solo por resumen",
    "CHIHUAHUA · CHIHUAHUA — ATAQUE ARMADO EN LA COLONIA VILLA JUÁREZ: TRES HOMBRES MUERTOS",
    "Chihuahua capital · <code>COL. VILLA JUÁREZ</code>, calles Cuarta y Adolfo López Mateos (Segunda, según La Paradoja) " + PR + " · domingo 13-DIC, por ruta (El Bordo 20261213: «Ejecutan a tres en Villa Juárez»; El Diario del Noroeste 2026/dec/13: «Video: Ataque armado en Villa Juárez deja tres hombres sin vida»; La Gaceta 2026/12/13: «Ejecutan a tres hombres en la Villa Juárez») · tarde " + PR + " · " + AP + " · " + RET + " · <b>3 hombres muertos</b>, por titular (🔴 homicidio múltiple) · " + NOD,
    "<b>3 muertos</b> en un ataque a un auto y una vivienda", ["El Bordo (20261213)", "El Diario del Noroeste (2026/dec/13)"], R=4, mu=3, hk=30, impacto="grande",
    campo="hora solo por resumen; ninguna fuente institucional",
    desl="Sin ficha previa (grep: Villa Juárez; ARG-132-001 es Navolato, otro hecho). Omnia lo sitúa el sábado (sin fecha en la ruta): las rutas lo fijan el 13. El Diario de Chihuahua y diario.mx 2026/dec/14 («Segunda masacre en menos de tres semanas»): misma casa editorial, una sola fuente de seguimiento."),
 ev(2, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Irapuato (col. Emiliano Zapata II, calle Adolfo López Mateos)", "2026-12-13",
    "domingo 13, por ruta; ~18:20 (solo por resumen)", "DOM 13-DIC, POR RUTA", "domingo 13-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · IRAPUATO — PERSIGUEN Y ATACAN A BALAZOS A DOS MILITARES: UNO MUERTO Y OTRO HERIDO",
    "Irapuato · <code>COL. EMILIANO ZAPATA II</code>, calle Adolfo López Mateos (col. Lázaro Cárdenas, según AM) " + PR + " · domingo 13-DIC, por ruta (Correo 2026/dec/13: «Persiguen y atacan a balazos a militares en Irapuato; uno muere y otro resulta herido»; AM 2026/12/13: «…Elementos de Defensa Nacional son agredidos a balazos en su día libre; uno de ellos muere»; Heraldo de México 2026/12/14: «Atacan a 2 militares en Irapuato, uno de ellos murió en la balacera; Fiscalía del Estado ya investiga») · ~18:20 " + PR + " · " + AP + " · " + RET + " · <b>1 militar muerto y 1 militar herido</b>, por titular (🔴 víctima servidor público muerto) · en su día libre, por titular de AM; en motocicleta " + PR + " · " + NOD,
    "<b>1 militar muerto y 1 herido</b>, perseguidos en motocicleta", ["Correo (2026/dec/13)", "Heraldo de México (2026/12/14)"], N=1, R=4, mu=1, he=1, hk=29, impacto="grande",
    nac="Heraldo de México", campo="hora solo por resumen; sin comunicado de la Defensa ni de la FGE",
    desl="Sin ficha previa (grep: Emiliano Zapata II). Muerte posterior del herido: no hallada (coordinador y control). Distinto de Pénjamo (ARG-172-006): otro municipio, otra nota de Correo (173851 frente a 173823). La víctima no estaba en servicio según el titular de AM: el rojo lo fija la muerte de personal de las fuerzas armadas, no un ataque en patrullaje."),
 ev(3, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Irapuato (col. Las Heras, tienda de gorras)", "2026-12-13",
    "domingo 13, ~16:00 (solo por resumen); publicado el lunes 14, por ruta", "DOM 13-DIC, POR RESUMEN", "domingo 13-dic, DÍA SOLO POR RESUMEN; publicado el 14 por ruta",
    "GUANAJUATO · IRAPUATO — ASESINAN A UN CREADOR DE CONTENIDO DURANTE UNA TRANSMISIÓN EN VIVO EN SU TIENDA; SU ACOMPAÑANTE, HERIDO (CUERPO DE NOTA)",
    "Irapuato · <code>COL. LAS HERAS, TIENDA DE GORRAS</code> " + PR + " · La Jornada 2026/12/14: «…generador de contenido… es asesinado durante transmisión en vivo en Irapuato»; Infobae 2026/12/14; La Silla Rota 2026/12/14 (titular con alias, no se reproduce) · domingo 13-DIC, ~16:00 " + PR + " · " + DSR + " · " + RETD + " · <b>1 hombre muerto</b>, por titular · <b>1 acompañante herido grave</b>, solo en el cuerpo de las notas " + PR + " (🔴 víctimas múltiples) · dos hombres en motocicleta " + PR + " · " + NOD,
    "<b>1 muerto y 1 herido</b> en una tienda, durante una transmisión", ["La Jornada (2026/12/14)", "Infobae (2026/12/14)"], N=3, R=2, mu=1, he=1, hk=28, impacto="mediano",
    nac="La Jornada · Infobae · El Universal", campo="día y hora solo por resumen; herido solo por resumen; sin comunicado",
    desl="Sin ficha previa (grep: Las Heras, Gorrería). Nombre y alias de la víctima: no se reproducen. Distinto del ataque a militares (ARG-172-002): otra colonia, otras víctimas."),
 ev(4, "rojo", "MX-CHH", "Noroeste", "Chihuahua", "Ciudad Juárez (col. José Sulaimán)", "2026-12-13",
    "noche del domingo 13: «anoche», por titular con ruta del 14", "DOM 13-DIC, POR TITULAR", "domingo 13-dic, noche: «anoche» en titular con ruta del 14",
    "CHIHUAHUA · CIUDAD JUÁREZ — ASESINAN A DOS HERMANOS JÓVENES DENTRO DE SU VIVIENDA EN LA COLONIA JOSÉ SULAIMÁN",
    "Ciudad Juárez · <code>COL. JOSÉ SULAIMÁN</code>, suroriente " + PR + " · noche del domingo 13-DIC, por titular (Calibre 800 2026/12/14: «Anoche… asesinan a dos hombres en casa de la col. José Sulaimán»; El Diario de Chihuahua 2026/dec/14: «Asesinan a dos hermanos y a su perro en Juárez») · <b>2 hombres muertos</b>, hermanos, por titular (🔴 homicidio múltiple) · ~20 detonaciones " + PR + " · " + NOD,
    "<b>2 muertos</b>, hermanos, en su vivienda", ["Calibre 800 (2026/12/14)", "El Diario de Chihuahua (2026/dec/14)"], R=4, mu=2, hk=27, impacto="mediano",
    campo="hora no publicada; ninguna fuente institucional",
    desl="Sin ficha previa (grep: Sulaimán). La Paradoja (ruta solo con mes) y Puente Libre (fecha solo en el texto del slug): mismo hecho. Edades e identidades: no se reproducen."),
 ev(5, "rojo", "MX-MIC", "Occidente", "Michoacán", "Morelia (fracc. Misión del Valle, calle Convento de las Rosas)", "2026-12-13",
    "mañana del domingo 13 (solo por resumen); publicado el domingo 13, por ruta", "DOM 13-DIC, POR RUTA", "domingo 13-dic, por ruta; hora solo por resumen",
    "MICHOACÁN · MORELIA — DISPARAN CONTRA UNA VIVIENDA EN MISIÓN DEL VALLE: UNA MUJER MUERTA Y OTRA GRAVE",
    "Morelia · <code>FRACC. MISIÓN DEL VALLE</code>, calle Convento de las Rosas " + PR + " · domingo 13-DIC, por ruta (Grupo Marmor 2026/12/13: «Balean a dos mujeres en Misión del Valle, en Morelia»; Media News 2026/12/13: «Fallece en el hospital una de las dos mujeres baleadas en Misión del Valle, Morelia») · mañana " + PR + " · " + AP + " · " + RET + " · <b>1 mujer muerta y 1 mujer herida grave</b>, por titular (🔴 víctimas múltiples) · al menos 10 impactos en la fachada " + PR + " · " + NOD,
    "<b>1 muerta y 1 herida grave</b>: dos mujeres baleadas", ["Media News (2026/12/13)", "Grupo Marmor (2026/12/13)"], R=5, mu=1, he=1, hk=26, impacto="mediano",
    campo="hora solo por resumen; ninguna fuente institucional",
    desl="Sin ficha previa (grep: Misión del Valle). Contramuro, La Voz de Michoacán y CB Televisión, sin fecha en la ruta: mismo hecho. Nombres: no se reproducen."),
 ev(6, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Pénjamo (col. Lázaro Cárdenas)", "2026-12-13",
    "publicado el domingo 13, por ruta; día y hora del hecho no fijados", "PUBL. DOM 13-DIC", "publicado el domingo 13-dic, por ruta; día del hecho no fijado",
    "GUANAJUATO · PÉNJAMO — ATAQUE ARMADO EN LA COLONIA LÁZARO CÁRDENAS: UN MUERTO Y UN HERIDO (FUENTE ÚNICA)",
    "Pénjamo · <code>COL. LÁZARO CÁRDENAS</code> · publicado el domingo 13-DIC, por ruta (Correo 2026/dec/13: «Ataque armado en Lázaro Cárdenas, Pénjamo, deja un muerto y un herido») · " + AP + " · " + RET + " · " + FU + " · <b>1 muerto y 1 herido</b>, por titular (🔴 víctimas múltiples) · " + NOD,
    "<b>1 muerto y 1 herido</b>", ["Correo (2026/dec/13)"], R=1, mu=1, he=1, hk=25, conf="★★☆☆☆",
    campo="fuente única; día y hora no fijados", desl="FUENTE ÚNICA fechada. Sin ficha previa (grep: Pénjamo, Lázaro Cárdenas)."),
 ev(7, "rojo", "MX-TAB", "Golfo", "Tabasco", "Centro (fracc. Las Mercedes, taquería)", "2026-12-13",
    "noche del sábado 12 (solo por resumen), anterior a la apertura; publicado el domingo 13, por ruta", "PUBL. DOM 13-DIC", "publicado el domingo 13-dic, por ruta; noche del sábado 12 solo por resumen",
    "TABASCO · CENTRO — ATAQUE ARMADO EN UNA TAQUERÍA DE LAS MERCEDES: UNA MUJER MUERTA Y TRES HERIDOS",
    "Centro · <code>FRACC. LAS MERCEDES</code>, taquería, cerca de la carretera Villahermosa–Teapa " + PR + " · Proceso 2026/12/13: «Ataque armado en taquería de Tabasco deja una mujer asesinada y tres personas heridas»; Quadratín, Tabasco HOY y XEVT (sin fecha en la ruta) · noche del sábado 12 " + PR + ", anterior a la apertura · " + RET + " · <b>1 mujer muerta y 3 heridos</b>, por titular (🔴 víctimas múltiples) · una menor entre los heridos, solo en titulares sin fecha en la ruta (Blog del Narco, <code>NO OFICIAL</code>; En Cambio) · Posta: «tres lesionados» en el titular y cuatro en el cuerpo " + PR + " · llegaron en motocicleta (fuente abierta) · " + NOD,
    "<b>1 muerta y 3 heridos</b> en una taquería", ["Proceso (2026/12/13)"], N=1, R=4, A=1, mu=1, he=3, hk=24, impacto="grande",
    nac="Proceso", campo="día y hora solo por resumen; comunicado de la FGE Tabasco citado, no leído",
    desl="Sin ficha previa (grep: Las Mercedes, taquer: solo otros hechos). ARGOS 171 no lo publicó: entra con cláusula y en la línea de sensibilidad. Nombre de la víctima: no se reproduce."),
 ev(8, "rojo", "MX-VER", "Golfo", "Veracruz", "Coatzintla (bar, col. Quirasco)", "2026-12-13",
    "noche del sábado 12 (solo por resumen), anterior a la apertura; publicado el domingo 13, por ruta", "PUBL. DOM 13-DIC", "publicado el domingo 13-dic, por ruta; noche del sábado 12 solo por resumen",
    "VERACRUZ · COATZINTLA — ATAQUE ARMADO EN UN BAR: DOS HOMBRES MUERTOS Y UNA MUJER HERIDA",
    "Coatzintla · <code>BAR, COL. QUIRASCO</code>, carretera a Manuel María Contreras " + PR + " · Hora Cero 2026/12/13: «Hechos violentos en Coatzintla dejan dos hombres muertos y una mujer herida»; Imagen del Golfo 20261213-0027 (titular conjunto con Tuxpan); N+: «Matan a Dos Hombres Cerca de un Bar en Coatzintla, Veracruz» (sin fecha en la ruta); e-veracruz: «Ataque armado en bar de Coatzintla deja dos hombres muertos y una mujer herida» · noche del sábado 12 " + PR + ", anterior a la apertura · " + RET + " · <b>2 hombres muertos y 1 mujer herida</b>, por titular (🔴 homicidio múltiple) · " + NOD,
    "<b>2 muertos y 1 herida</b> en un bar", ["Hora Cero (2026/12/13)", "Imagen del Golfo (20261213)"], N=1, R=5, mu=2, he=1, hk=23, impacto="mediano",
    nac="N+", campo="día y hora solo por resumen; ninguna fuente institucional",
    desl="En los vistos de ARGOS 171 («dos versiones incompatibles»): son dos hechos distintos, Coatzintla y Poza Rica (ARG-170-009, campo deportivo). La Nigua y La Opinión, sin fecha en la ruta: mismo hecho. Avi Veracruz («…un fallecido y un herido grave») es otro hecho: cantina de la col. Adolfo Ruiz Cortines, enero de 2026 (Diario Gráfico 2026/01/15)."),
 ev(9, "rojo", "MX-VER", "Golfo", "Veracruz", "Tuxpan (col. Rosa María)", "2026-12-13",
    "noche del sábado 12 (solo por resumen), anterior a la apertura; publicado el domingo 13, por ruta", "PUBL. DOM 13-DIC", "publicado el domingo 13-dic, por ruta; noche del sábado 12 solo por resumen",
    "VERACRUZ · TUXPAN — ATAQUE ARMADO EN LA COLONIA ROSA MARÍA: UN MUERTO Y UN HERIDO",
    "Tuxpan · <code>COL. ROSA MARÍA</code>, calle Segunda de Zaragoza " + PR + " · Hora Cero 2026/12/13: «Ataque armado en domicilio de Tuxpan deja dos heridos»; N+: «Ataque Armado Deja un Muerto y un Hombre Herido en Tuxpan, Veracruz» y Al Calor Político: «…deja un muerto y un herido grave» (los dos sin fecha en la ruta) · noche del sábado 12 " + PR + ", anterior a la apertura · " + RET + " · <b>1 hombre muerto y 1 herido grave</b>, por titulares sin fecha en la ruta (🔴 víctimas múltiples) · <code>SALDO EN DOS TIEMPOS</code>: las rutas fechadas del 13 dan 2 heridos; la muerte de uno, horas después, solo en titulares sin fecha y en el resumen · si no se confirma, pasa a 🟡 con 2 heridos · " + NOD,
    "<b>1 muerto y 1 herido</b> (saldo en dos tiempos)", ["Hora Cero (2026/12/13)"], N=1, R=5, mu=1, he=1, hk=22, impacto="mediano",
    nac="N+", campo="muerte solo en titulares sin fecha en la ruta; las rutas fechadas dan 2 heridos",
    desl="Sin ficha previa (grep: Rosa María). Agregados con «dos muertos» (Síntesis y otros): no se usan."),
 # ======================= AMARILLOS
 ev(10, "amarillo", "MX-NLE", "Noreste", "Nuevo León", "García (Residencial Santa Mónica, calle Santa Cecilia)", "2026-12-14",
    "madrugada del lunes 14 (resumen); publicado el 14, por ruta", "LUN 14-DIC, POR RUTA", "lunes 14-dic, por ruta; hora no fijada",
    "NUEVO LEÓN · GARCÍA — ASESINAN A BALAZOS A UN HOMBRE, PAYASO DE OFICIO, EN UNA VIVIENDA",
    "García · <code>RESIDENCIAL SANTA MÓNICA</code>, calle Santa Cecilia " + PR + " · lunes 14-DIC, por ruta (El Mañana 2026/12/14; ABC Noticias 2026/12/14: «Matan a balazos a payaso afuera de una casa en García»; MVS 2026/12/14: «Ejecutan a hombre dentro de casa en García», al menos tres disparos) · madrugada " + PR + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b> en una vivienda", ["El Mañana (2026/12/14)", "MVS (2026/12/14)"], N=1, R=3, mu=1, hk=15,
    nac="MVS", campo="hora no fijada; ninguna fuente institucional",
    desl="Sin ficha previa (grep: Santa Mónica, García). Enfoque (2026/12/14): mismo hecho. Alias: no se reproduce."),
 ev(11, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (bulevar Las Américas; col. Juan de Dios Bátiz o Lomas del Sol)", "2026-12-14",
    "mañana del lunes 14, ~09:00 hora de Sinaloa, ~10:00 CDMX (solo por resumen); publicado el 14, por ruta", "LUN 14-DIC, POR RUTA", "lunes 14-dic, por ruta; hora solo por resumen",
    "SINALOA · CULIACÁN — ASESINAN A BALAZOS A UN CONDUCTOR EN SU AUTOMÓVIL",
    "Culiacán · <code>BULEVAR LAS AMÉRICAS</code>, col. Juan de Dios Bátiz (Extraoficial) o sector Lomas del Sol (Los Noticieristas) · lunes 14-DIC, por ruta (Los Noticieristas 2026/12/14: «Ejecutan a balazos a conductor de un Versa en sector Lomas del Sol en Culiacán, Sinaloa») · ~09:00 hora local " + PR + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b>, conductor", ["Los Noticieristas (2026/12/14)"], R=2, mu=1, hk=14,
    campo="colonia contradicha; hora solo por resumen", desl="Sin ficha previa (grep: Bátiz, Lomas del Sol)."),
 ev(12, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Ramón F. Iturbe)", "2026-12-13",
    "mañana del domingo 13 (solo por resumen); publicado el 13, por ruta", "DOM 13-DIC, POR RUTA", "domingo 13-dic, por ruta; hora solo por resumen",
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN HOMBRE DENTRO DE SU VIVIENDA EN LA COLONIA RAMÓN F. ITURBE",
    "Mazatlán · <code>COL. RAMÓN F. ITURBE</code> · domingo 13-DIC, por ruta (Luz Noticias 2026-12-13: «Asesinan a balazos a un hombre dentro de su vivienda en la colonia Ramón F. Iturbe, en Mazatlán»; Línea Directa 2026-12-13) · mañana " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b> en su vivienda", ["Luz Noticias (2026-12-13)", "Línea Directa (2026-12-13)"], R=3, mu=1, hk=13,
    desl="Sin ficha previa (grep: Iturbe). Tres rutas, un solo hecho presumido; Los Noticieristas 2026/12/14 (mismo titular de colonia) no descarta un segundo hecho del 14, que no se integra."),
 ev(13, "amarillo", "MX-VER", "Golfo", "Veracruz", "Acayucan (barrio La Palma)", "2026-12-13",
    "domingo 13, ~10:30 (solo por resumen); titulares agregados del 13 y del 14", "DOM 13-DIC, POR RESUMEN", "domingo 13-dic, DÍA SOLO POR RESUMEN",
    "VERACRUZ · ACAYUCAN — ASESINAN A BALAZOS A UN HOMBRE JUNTO A SU MOTOCICLETA EN EL BARRIO LA PALMA",
    "Acayucan · <code>BARRIO LA PALMA</code>, Corregidora y Belisario Domínguez " + PR + " · e-veracruz: «Matan a balazos a mecánico en el barrio La Palma de Acayucan» (sin fecha en la ruta); Diario del Istmo 20261213 y Diario Gráfico 2026/12/14, titulares agregados («Cuatro ataques…») · domingo 13-DIC, ~10:30 " + PR + " · " + DSR + " · " + RETD + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b> junto a su motocicleta", [], R=3, mu=1, hk=12,
    campo="día y hora solo por resumen; titulares con fecha solo agregados",
    desl="Distinto del DJ de ARG-171-015 (otra víctima, sábado 12, mismo barrio). Ocupación contradicha (mecánico o albañil). Diario del Istmo 20261213-0035, titular agregado, es anterior al domingo por la tarde si su sufijo fuera hora: no se infiere hora; reserva declarada."),
 ev(14, "amarillo", "MX-VER", "Golfo", "Veracruz", "Coatzacoalcos (congregación Mundo Nuevo, billar)", "2026-12-13",
    "tarde del domingo 13 (solo por resumen); publicado el lunes 14, por ruta", "DOM 13-DIC, POR RESUMEN", "domingo 13-dic, DÍA SOLO POR RESUMEN; publicado el 14 por ruta",
    "VERACRUZ · COATZACOALCOS — ATACAN A BALAZOS A UN JOVEN EN UN BILLAR DE MUNDO NUEVO; MUERE EN EL HOSPITAL (FUENTE ÚNICA)",
    "Coatzacoalcos · <code>CONGREGACIÓN MUNDO NUEVO</code>, billar de la calle Benito Juárez " + PR + " · Diario del Istmo 20261214: «Identifican a joven asesinado en billar de Mundo Nuevo; murió en el IMSS de Coatzacoalcos» · tarde del domingo 13 " + PR + " · " + DSR + " · " + RETD + " · " + FU + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b>, atacado en un billar", ["Diario del Istmo (20261214)"], R=1, mu=1, hk=11, conf="★★☆☆☆",
    campo="fuente única; día solo por resumen", desl="FUENTE ÚNICA. Sin ficha previa (grep: Mundo Nuevo)."),
 ev(15, "amarillo", "MX-PUE", "Centro", "Puebla", "Puebla (Prolongación 27 Norte, col. La Loma o El Conde)", "2026-12-14",
    "noche del domingo 13 o madrugada del lunes 14 (solo por resumen); publicado el 14, por ruta", "PUBL. LUN 14-DIC", "publicado el lunes 14-dic, por ruta; hora no fijada",
    "PUEBLA · PUEBLA — HALLAN A UN HOMBRE ASESINADO A PUÑALADAS CERCA DE LA AUTOPISTA MÉXICO–PUEBLA",
    "Puebla capital · <code>PROLONGACIÓN 27 NORTE</code>, col. La Loma o El Conde " + PR + " · publicado el lunes 14-DIC, por ruta (Diario Puntual 2026/12/14: «Hallan a hombre asesinado cerca de la autopista México-Puebla»); Cinco Radio: «Hombre muere tras apuñalamiento en la colonia La Loma de Puebla» (sin fecha en la ruta) · <b>1 hombre muerto</b>, arma blanca, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b> a puñaladas", ["Diario Puntual (2026/12/14)"], R=5, mu=1, hk=10,
    campo="hora no fijada; ninguna fuente institucional", desl="Sin ficha previa (grep: 27 Norte). La Jornada de Oriente, Acento 21 y El Quinto Medio: mismo hecho."),
 ev(16, "amarillo", "MX-NLE", "Noreste", "Nuevo León", "Cadereyta Jiménez (domicilio)", "2026-12-14",
    "publicado el lunes 14, por ruta; hora del hallazgo no fijada", "PUBL. LUN 14-DIC", "publicado el lunes 14-dic, por ruta; hora no fijada",
    "NUEVO LEÓN · CADEREYTA — HALLAN A UN JOVEN SIN VIDA CON UN DISPARO EN LA CABEZA DENTRO DE UN DOMICILIO (FUENTE ÚNICA)",
    "Cadereyta Jiménez · <code>DOMICILIO</code> · publicado el lunes 14-DIC, por ruta (MVS 2026/12/14: «Hallan a joven sin vida con disparo en la cabeza en Cadereyta») · " + FU + " · <b>1 joven hallado sin vida</b>, con un disparo en la cabeza, por titular (🟡 hallazgo de un cuerpo) · causa no informada por autoridad",
    "<b>1 joven</b> hallado sin vida con un disparo", ["MVS (2026/12/14)"], N=1, cu=1, hk=9, conf="★★☆☆☆", nac="MVS",
    campo="fuente única; causa no informada por autoridad", desl="FUENTE ÚNICA. ARG-138-011 (Cadereyta, octubre): otro hecho."),
 ev(17, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Escuinapa (col. Pueblo Nuevo)", "2026-12-13",
    "publicado el domingo 13, por ruta; hora no fijada", "PUBL. DOM 13-DIC", "publicado el domingo 13-dic, por ruta; hora no fijada",
    "SINALOA · ESCUINAPA — ASESINAN A BALAZOS A UN HOMBRE EN LA COLONIA PUEBLO NUEVO (FUENTE ÚNICA)",
    "Escuinapa · <code>COL. PUEBLO NUEVO</code> · publicado el domingo 13-DIC, por ruta (Línea Directa 2026-12-13: «Asesinan a balazos a un hombre en la colonia Pueblo Nuevo en Escuinapa») · " + AP + " · " + RET + " · " + FU + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b>", ["Línea Directa (2026-12-13)"], R=1, mu=1, hk=8, conf="★★☆☆☆",
    campo="fuente única; hora no fijada", desl="FUENTE ÚNICA. Visto de paso por el equipo Golfo; sin ficha previa (grep: Escuinapa, Pueblo Nuevo)."),
 # ======================= VERDES
 ev(18, "verde", "MX-COL", "Occidente", "Colima", "Manzanillo (aduana)", "2026-12-13",
    "publicado el domingo 13, 16:50; día de la inspección no publicado", "PUBL. DOM 13-DIC", "publicado el domingo 13-dic; día de la inspección no publicado",
    "COLIMA · MANZANILLO — MARINA, ANAM, SSPC Y FGR ASEGURAN METANFETAMINA ADHERIDA A PIEDRAS DE MÁRMOL EN UN CONTENEDOR DE EXPORTACIÓN",
    "Manzanillo · <code>ADUANA</code> · publicado el domingo 13-DIC 16:50 (comunicado de la SSPC, leído) · " + RETP + " · Marina, ANAM, SSPC y FGR · contenedor declarado como 8 t de mármol, destino Panamá y Australia: la FGR contó <b>397 bultos, ~15 t</b>, y tomó 80 muestras · cantidad de metanfetamina pendiente de peritaje (" + CND + ") · sin armas · " + NOD,
    "<b>397 bultos, ~15 t</b> de mármol con metanfetamina adherida; sin detenidos", ["gob.mx/sspc (13-dic 16:50)", "Proceso (2026/12/13)"], I=1, N=1, R=2, hk=12, impacto="mediano",
    conf="★★★★☆", inst="SSPC (comunicado leído)", nac="Proceso", campo="día de la inspección no publicado; cantidad de droga pendiente de peritaje",
    desl="Sin ficha previa (grep: mármol). El Imparcial (2026/12/13 y 2026/12/14) y Código Qro (2026/12/13): mismo hecho."),
 ev(19, "verde", "MX-OAX", "Sureste", "Oaxaca", "El Espinal y Asunción Ixtaltepec (Istmo)", "2026-12-13",
    "publicado el domingo 13, 16:00; día de las detenciones no publicado («esa misma madrugada»)", "PUBL. DOM 13-DIC", "publicado el domingo 13-dic; día de las detenciones no publicado",
    "OAXACA · ISTMO — LA FISCALÍA DETIENE A TRES INTEGRANTES DE UNA CÉLULA LIGADA A «LOS CROMOS»",
    "El Espinal y Asunción Ixtaltepec · publicado el domingo 13-DIC 16:00 (boletín 3,071 de la FGEO, leído) · " + RETP + " · FGEO con Defensa, Semar, GN y Policía Estatal · <b>3 detenidos</b> por narcomenudeo y portación de arma de fuego · dos, investigados por dos homicidios recientes en El Espinal y Juchitán (boletín)",
    "<b>3 detenidos</b>; célula ligada a «Los Cromos»", ["portal.fgeo.gob.mx, 3,071 (13-dic 16:00)"], I=1, hk=11,
    inst="FGEO (boletín leído)", campo="comunicado institucional único; día de las detenciones no publicado",
    desl="ARG-132-006 (captura de un jefe de «Los Cromos», octubre): otro hecho. Los dos homicidios que se les investigan no están identificados en el boletín."),
 ev(20, "verde", "MX-OAX", "Sureste", "Oaxaca", "Oaxaca de Juárez (col. Trinidad de las Huertas)", "2026-12-14",
    "publicado el lunes 14, 09:00; día de la detención no publicado", "PUBL. LUN 14-DIC", "publicado el lunes 14-dic; día de la detención no publicado",
    "OAXACA · OAXACA DE JUÁREZ — DETIENEN EN FLAGRANCIA A DOS TAXISTAS POR PRÉSTAMOS «GOTA A GOTA» CON AMENAZAS",
    "Oaxaca de Juárez · <code>COL. TRINIDAD DE LAS HUERTAS</code> · publicado el lunes 14-DIC 09:00 (boletín 3,072 de la FGEO, leído) · " + RETP + " · FGEO (UPECS), GN y C5i · <b>2 detenidos en flagrancia</b>, taxistas, por fraude por usura; célula remanente vinculada a la ASAEO (boletín)",
    "<b>2 detenidos</b> por usura con amenazas", ["portal.fgeo.gob.mx, 3,072 (14-dic 09:00)"], I=1, hk=10,
    inst="FGEO (boletín leído)", campo="comunicado institucional único; día de la detención no publicado", desl="Sin ficha previa del caso."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
AF = "Arma de fuego; calibre no publicado"
F = {
 "001": dict(tipo="homicidio", lug="Cruce de las calles Cuarta y Adolfo López Mateos, col. Villa Juárez, sur de Chihuahua capital (resumen)", cuando="Dom 13-dic (ruta) · tarde (resumen)", vic="<b>3 hombres muertos</b> (titulares): dos dentro de un auto y uno en una vivienda cercana (resumen); sin sobrevivientes (titular de Omnia)", agr="Ocupantes de un vehículo gris (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra los ocupantes de un auto y una vivienda</b> (resumen)", armas="Arma de fuego; casquillos 9 mm (resumen)", aut="Policía Municipal · FGE Chihuahua · Ejército (resumen)", rsv="hora por resumen"),
 "002": dict(tipo="autoridad", lug="Calle Adolfo López Mateos, col. Emiliano Zapata II, Irapuato (resumen)", cuando="Dom 13-dic (ruta) · ~18:20 (resumen)", vic="<b>1 militar muerto</b> en el lugar · <b>1 militar herido</b> (titulares); en su día libre (titular de AM), en motocicleta (resumen)", agr="Hombres armados en motocicleta que los persiguieron y huyeron (resumen) · <b>0 detenidos</b>", modus="<b>Persecución y disparos contra dos militares en motocicleta</b> (titular de Correo)", armas=AF, aut="FGE Guanajuato investiga (titular del Heraldo de México)", rsv="hora por resumen; fuera de servicio"),
 "003": dict(tipo="homicidio", lug="Tienda de gorras, col. Las Heras, Irapuato (resumen)", cuando="Dom 13-dic, ~16:00 (resumen) · publicado el lun 14 (ruta)", vic="<b>1 hombre muerto</b>, comerciante y creador de contenido (titulares) · <b>1 acompañante herido grave</b> (cuerpo de nota, resumen)", agr="Dos hombres en motocicleta que entraron y huyeron (resumen) · <b>0 detenidos</b>", modus="<b>Disparos dentro de un comercio durante una transmisión en vivo</b>; el ataque quedó grabado (titulares)", armas=AF, aut="FGE Guanajuato; sin móvil oficial (resumen)", rsv="día y herido por resumen"),
 "004": dict(tipo="homicidio", lug="Vivienda en Atrás Quedó la Huella y Julio César Chávez, col. José Sulaimán, suroriente de Ciudad Juárez (resumen)", cuando="Dom 13-dic, noche («anoche», titular con ruta del 14)", vic="<b>2 hombres muertos</b>, hermanos de 21 y 28 años (resumen); su perro también murió (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra una vivienda</b>: ~20 detonaciones (resumen)", armas=AF, aut="FGE Chihuahua, criminalística (resumen)", rsv="hora por resumen"),
 "005": dict(tipo="homicidio", lug="Vivienda de la calle Convento de las Rosas, fracc. Misión del Valle, oriente de Morelia (resumen)", cuando="Dom 13-dic (ruta) · mañana (resumen)", vic="<b>1 mujer muerta</b> en el hospital, 26 años · <b>1 mujer herida grave</b>, 33 años (titulares; edades por resumen)", agr="Hombres armados que dispararon contra la vivienda y huyeron (resumen) · <b>0 detenidos</b>", modus="<b>Disparos contra una vivienda</b>: al menos 10 impactos en la fachada (resumen)", armas=AF, aut="Policía Municipal · FGE Michoacán (resumen)", rsv="hora por resumen"),
 "006": dict(tipo="homicidio", lug="Col. Lázaro Cárdenas, Pénjamo (titular)", cuando="Publicado el dom 13-dic (ruta) · día y hora no fijados", vic="<b>1 muerto · 1 herido</b> (titular)", agr="Personas armadas (resumen) · <b>0 detenidos</b>", modus="<b>Ataque armado contra dos personas</b> (titular)", armas=AF, aut="—", rsv="fuente única; día no fijado"),
 "007": dict(tipo="homicidio", lug="Taquería del fracc. Las Mercedes, cerca de la carretera Villahermosa–Teapa, Centro (resumen)", cuando="Sáb 12-dic, noche (resumen) · publicado el dom 13 (ruta)", vic="<b>1 mujer muerta</b>, 25 años (resumen) · <b>3 heridos</b> (titular): una menor, un comensal y un empleado (resumen; la menor, solo fuente abierta)", agr="Sicarios en motocicleta (resumen; fuente abierta) · <b>0 detenidos</b>", modus="<b>Disparos directos contra una mujer que cenaba</b> en una taquería (resumen); posible cobro de piso, no descartado (resumen de Posta)", armas=AF, aut="FGE Tabasco: el fiscal acudió con las fiscalías de Feminicidios y Homicidio Doloso (resumen)", rsv="día por resumen; heridos 3 o 4"),
 "008": dict(tipo="homicidio", lug="Bar en la col. Quirasco, carretera a Manuel María Contreras, Coatzintla (resumen)", cuando="Sáb 12-dic, noche (resumen) · publicado el dom 13 (ruta)", vic="<b>2 hombres muertos</b>, uno de ~60 años · <b>1 mujer herida</b>, ~60 años (titulares; edades por resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado en un bar</b> (titulares)", armas=AF, aut="FGE Veracruz, diligencias (resumen)", rsv="hora por resumen; visto en 171 sin ruta fechada"),
 "009": dict(tipo="homicidio", lug="Calle Segunda de Zaragoza, col. Rosa María, Tuxpan (resumen)", cuando="Sáb 12-dic, noche (resumen) · publicado el dom 13 (ruta)", vic="<b>1 hombre muerto</b>, 54 años; murió horas después · <b>1 herido grave</b> (titular de N+; edad y deceso por resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado contra dos hombres</b> (titulares)", armas=AF, aut="—", rsv="muerte sin ruta fechada; 2 heridos por ruta"),
 "010": dict(tipo="homicidio", lug="Vivienda de la calle Santa Cecilia, Residencial Santa Mónica, García (resumen)", cuando="Lun 14-dic (ruta) · madrugada (resumen)", vic="<b>1 hombre muerto</b>, payaso de oficio (titulares), 40-45 años (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Disparos dentro o a la entrada de una vivienda</b>: al menos tres (fragmento de MVS)", armas=AF, aut="FGE Nuevo León, peritos (fragmento de MVS)", rsv="hora no fijada"),
 "011": dict(tipo="homicidio", lug="Bulevar Las Américas, frente a una farmacia; col. Juan de Dios Bátiz o sector Lomas del Sol, Culiacán (titulares y resumen)", cuando="Lun 14-dic (ruta) · ~09:00 hora de Sinaloa, ~10:00 CDMX (resumen)", vic="<b>1 hombre muerto</b>, conductor de un Nissan Versa gris (titulares)", agr="Desconocidos que lo sorprendieron circulando (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra un conductor en circulación</b> (titulares)", armas=AF, aut="—", rsv="colonia contradicha"),
 "012": dict(tipo="homicidio", lug="Vivienda en la col. Ramón F. Iturbe, Mazatlán (titular)", cuando="Dom 13-dic (ruta) · mañana (resumen)", vic="<b>1 hombre muerto</b> dentro de su vivienda (titular); mecánico, 50 años (resumen)", agr="Hombres armados que dispararon repetidamente (resumen) · <b>0 detenidos</b>", modus="<b>Irrupción armada en un domicilio</b> (titular y resumen)", armas=AF, aut="—", rsv="hora por resumen; segundo hecho del 14 no descartado"),
 "013": dict(tipo="homicidio", lug="Calle Corregidora esquina Belisario Domínguez, barrio La Palma, Acayucan (resumen)", cuando="Dom 13-dic, ~10:30 (resumen)", vic="<b>1 hombre muerto</b>, 41 años; mecánico o albañil (titular y resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Al menos cuatro disparos</b>; cuerpo junto a su motocicleta (resumen)", armas=AF, aut="—", rsv="día por resumen; distinto de ARG-171-015"),
 "014": dict(tipo="homicidio", lug="Billar de la calle Benito Juárez, congregación Mundo Nuevo, Coatzacoalcos (resumen)", cuando="Dom 13-dic, tarde (resumen) · publicado el lun 14 (ruta)", vic="<b>1 hombre muerto</b>, 26 años; murió en el IMSS HGZ 36 (titular; edad por resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Disparos en un billar</b>: al menos tres en el abdomen (resumen)", armas=AF, aut="Policía Municipal · Protección Civil (resumen)", rsv="fuente única"),
 "015": dict(tipo="homicidio", lug="Prolongación 27 Norte, col. La Loma o El Conde, cerca de la autopista México–Puebla (titulares)", cuando="Dom 13 noche o lun 14 madrugada (resumen) · publicado el lun 14 (ruta)", vic="<b>1 hombre muerto</b>, 40-50 años; tres heridas punzocortantes (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Apuñalamiento</b> (titular de Cinco Radio)", armas="Arma blanca (titulares)", aut="FGE Puebla procesó el lugar (resumen)", rsv="hora no fijada"),
 "016": dict(tipo="hallazgo", lug="Domicilio en Cadereyta Jiménez (titular)", cuando="Publicado el lun 14-dic (ruta) · hora no fijada", vic="<b>1 joven sin vida</b> con un disparo en la cabeza (titular), 24 años (resumen)", agr="—", modus="<b>Hallazgo dentro de un domicilio</b> (titular)", armas="Arma de fuego (titular)", aut="—", rsv="fuente única; causa no informada"),
 "017": dict(tipo="homicidio", lug="Col. Pueblo Nuevo, Escuinapa (titular)", cuando="Publicado el dom 13-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> (titular)", armas=AF, aut="—", rsv="fuente única"),
 "018": dict(tipo="aseguramiento", lug="Aduana de Manzanillo; contenedor de exportación (comunicado)", cuando="Publicado dom 13-dic 16:50 · día de la inspección no publicado", modus="<b>Metanfetamina adherida a piedras de mármol</b> en un contenedor declarado como 8 t de mármol con destino Panamá y Australia: 397 bultos, ~15 t; revisión no intrusiva y binomio canino (El Imparcial 2026/12/14)", agr="<b>0 detenidos</b> (comunicado)", aut="Marina · ANAM · SSPC · FGR (comunicado)", rsv="cantidad de droga en peritaje"),
 "019": dict(tipo="detencion", lug="El Espinal y Asunción Ixtaltepec, Istmo de Tehuantepec (boletín)", cuando="Publicado dom 13-dic 16:00 · día no publicado («esa misma madrugada»)", agr="<b>3 detenidos</b>, célula ligada a «Los Cromos»; dos, investigados por dos homicidios recientes en El Espinal y Juchitán (boletín)", modus="<b>Narcomenudeo y portación de arma</b>: 90 dosis de cristal, insignias y equipo de corporaciones (boletín)", armas="Desglose en <a href=\"#ARG-172-ARM-001\"><code>ARG-172-ARM-001</code></a>", aut="FGEO · Defensa · Semar · GN · Policía Estatal (boletín)", rsv="día no publicado"),
 "020": dict(tipo="detencion", lug="Col. Trinidad de las Huertas, Oaxaca de Juárez (boletín)", cuando="Publicado lun 14-dic 09:00 · día no publicado", vic="Deudor a quien exigían 15,000 pesos con amenazas y golpes (boletín)", agr="<b>2 detenidos en flagrancia</b>, taxistas; célula remanente vinculada a la ASAEO (boletín)", modus="<b>Préstamos «gota a gota»: cobro con amenazas y violencia</b> (boletín)", aut="FGEO (UPECS) · GN · C5i (boletín)", rsv="día no publicado"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana.
SEN = []
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (0, 0)
# Reportadas por medios o sin comunicado leído: NO se integran.
SENMED = [
 ("Sinaloa · FGR", "Armas y drogas, Culiacán", "2", "23 años (titular)", "Línea Directa 2026-12-13: «FGR logra sentencia de 23 años contra … fueron detenidos con armas en Culiacán» (el titular nombra a los sentenciados) · hora de publicación no fijada frente a las 09:17 · listado de gob.mx/fgr sin actualizar"),
 ("Nuevo León", "Homicidio, El Carmen", "1", "25 años (titular)", "MVS 2026/12/14: «Sentencian a 25 años a homicida de El Carmen» · fiscalianl.gob.mx sin páginas indexadas"),
]

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
def A(i, est, reg, ent, mun, c, corp, nota, fecha, ftxt, nd=None, ficha=None, fuentes=None, color="verde", conf="Medio", integra=True):
    d = dict(id=f"ARG-{NUM}-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf=conf, nota=nota, integra=integra, ficha=ficha or f"ARG-{NUM}-ARM-{i:03d}", fuentes=fuentes)
    if nd: d["nd"] = nd
    return d
def aparte(a): return "EVENTO ANTERIOR" in a["fecha_txt"] or "SIN SUMAR" in a["fecha_txt"]
ARM = [
 A(1, "MX-OAX", "Sureste", "Oaxaca", "El Espinal y Asunción Ixtaltepec", [1, 0, 0, 0, 0, 1, 0, 0, 0, 3], "FGEO, Defensa, Semar, GN y Policía Estatal",
   "boletín leído; pistola 9 mm con su cargador; cartuchos de diversos calibres sin cantidad", "2026-12-13",
   "publicado dom 13-dic 16:00; día no publicado · <code>RETIRO SI ES ANTERIOR A LAS 09:17 DEL 13</code>", nd=[4], ficha="ARG-172-019", fuentes=[FG71]),
 A(2, "MX-BCN", "Noroeste", "Baja California", "Tijuana (carretera Transpeninsular)", [6, 0, 0, 0, 95, 9, 0, 0, 0, 7], "GN, SSPC y Policía Estatal",
   "agregado federal leído; 3 vehículos; medios atribuyen el operativo a la FESC en el tramo Tecate–Tijuana (resumen), sin arbitrar", "2026-12-11",
   "hecho ≤ 11-dic (Periodismo Negro 2026/12/11, publicación) · " + EAP, fuentes=[GSA]),
 A(3, "MX-ROO", "Sureste", "Quintana Roo", "Othón P. Blanco (Calderitas)", [0, 0, 7, 0, 80, 10, 0, 0, 0, 5], "GN, Ejército, Marina, Fiscalía y policías estatal y municipal",
   "agregado federal leído; la fuente repite «armas de fuego largas» (tres y cuatro): 7 armas sin categoría, cálculo propio (3 + 4); medios: 3 largas y 4 cortas (resumen), sin arbitrar; 1 lesionado según titulares", "2026-12-11",
   "hecho ≤ 11-dic (Noticaribe 2026/12/11, publicación) · " + EAP, fuentes=[GSA]),
 A(4, "MX-MIC", "Occidente", "Michoacán", "Marcos Castellanos", [0, 0, 0, 0, 0, 0, 0, 0, 0, 2], "Ejército (Fuerzas Especiales)",
   "comunicado leído; droga, cargadores, cartuchos y un vehículo sin cantidad: cualitativo; uno, con orden de detención provisional con fines de extradición", "2026-12-12",
   "sáb 12-dic (comunicado) · " + EAP, nd=[4, 5], fuentes=[DEFM], conf="Alto"),
 A(5, "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (Quilá)", [2, 2, 0, 0, 84, 5, 0, 0, 0, 4], "Ejército",
   "agregado federal leído; un menor entre los detenidos; 8 kg de fentanilo, precursores y dos centrifugadoras", "2026-12-13",
   "11, 12 o 13-dic · " + DNP, fuentes=[GSA]),
 A(6, "MX-SIN", "Noroeste", "Sinaloa", "San Ignacio", [0, 0, 0, 0, 2205, 15, 0, 0, 0, 0], "Ejército",
   "agregado federal leído; dos chalecos balísticos; sin detenidos", "2026-12-13",
   "11, 12 o 13-dic · " + DNP, fuentes=[GSA]),
 A(7, "MX-ZAC", "Noreste", "Zacatecas", "Villanueva (Tuxtuac)", [0, 0, 0, 0, 925, 29, 9, 0, 0, 0], "GN y Policía Estatal",
   "agregado federal leído; «nueve granadas para aditamento»; seis chalecos tácticos; sin detenidos", "2026-12-13",
   "11, 12 o 13-dic · " + DNP, fuentes=[GSA]),
 A(8, "MX-MIC", "Occidente", "Michoacán", "Apatzingán (La Polvareda, laboratorio)", [0, 0, 0, 0, 100, 3, 0, 0, 0, 0], "Ejército",
   "agregado federal leído; 22,100 L de precursores; sin detenidos", "2026-12-13",
   "11, 12 o 13-dic (12 solo por resumen) · " + DNP, fuentes=[GSA]),
 A(9, "MX-MEX", "Centro", "Estado de México", "Tecámac (carretera México–Pachuca)", [0, 0, 0, 0, 89, 4, 0, 0, 0, 3], "GN y Policía Estatal",
   "agregado federal leído: cifras de ARG-171-ARM-001, que salió con n/d; mismo hecho, ya contado: no se suma en ningún total de ARGOS 172", "2026-12-12",
   "sáb 12-dic · <code>ACTUALIZACIÓN DE ARG-171-ARM-001</code>", ficha="ARG-171-ARM-001", fuentes=[GSA], integra=False),
 A(10, "MX-MIC", "Occidente", "Michoacán", "Arteaga (col. 5 de Mayo)", [0, 5, 0, 0, 3250, 34, 0, 0, 0, 4], "Ejército",
   "agregado federal leído: cifras de ARG-171-ARM-002, que salió con n/d; no menciona AEI; mismo hecho, ya contado: no se suma en ningún total de ARGOS 172", "2026-12-11",
   "vie 11-dic · <code>ACTUALIZACIÓN DE ARG-171-ARM-002</code>", ficha="ARG-171-ARM-002", fuentes=[GSA], integra=False),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = []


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
HORAS = 27 + 15 / 60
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
assert TOTV == [1, 0, 0, 0, 0, 1, 0, 0, 0, 3] and TOTP == [8, 2, 7, 0, 3489, 71, 9, 0, 0, 18] and ARMASV == 1, (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if aparte(a) else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert TOT == [9, 2, 7, 0, 3489, 72, 9, 0, 0, 21] and ARMAS == 18, (TOT, ND)
assert EAPN == 17, EAPN
EAPC = [sum(a["c"][i] for a in ARM if a["integra"] and aparte(a)) for i in (4, 5, 9)]
assert EAPC == [3489, 71, 18], EAPC
assert AREG == {"Sureste": [8, 80, 11, 8], "Noroeste": [10, 2384, 29, 11], "Occidente": [0, 100, 3, 2], "Noreste": [0, 925, 29, 0]}, AREG
assert cnt == {"rojo": 9, "amarillo": 8, "verde": 3}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (20, 9, 1), (MU, HE, CU)
assert DENS == "0,73" and RPH == "0,33", (DENS, RPH)
assert (NAP, NFR, NRET) == (6, 0, 15), (NAP, NFR, NRET)
assert len(ENT) == 10 and len(ENT_ROJO) == 5, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 2, "Noreste": 0, "Occidente": 4, "Centro": 0, "Golfo": 3, "Sureste": 0}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-13" <= x["fecha"] <= "2026-12-14", x["id"]
    assert x["conf"] != "★★★☆☆" or len(x["fechadas"]) + (x["I"] + x["N"] + x["R"]) >= 2, x["id"]
    assert x["conf"] != "★★★★☆" or (x["I"] >= 1 and x["N"] >= 1), x["id"]  # ★★★★☆ = institucional + medio nacional
    assert x["conf"] != "★★☆☆☆" or "FUENTE ÚNICA" in x["desl"] or x["N"] + x["R"] <= 1, x["id"]
    assert x["conf"] != "★★★☆☆" or x["I"] == 0 or x["N"] == 0, x["id"]  # institucional sin medio nacional = ★★★☆☆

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
def svg(k, w=14):
    return f'<svg class="ico" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-2px;flex:none;">{_P[k]}</svg>'
TIPO_TXT = {"homicidio": "Homicidio", "autoridad": "Agresión a autoridad", "hallazgo": "Hallazgo de cuerpos", "agresion": "Agresión armada", "detencion": "Detención", "rescate": "Localización de víctimas", "explosivo": "Ataque con explosivos", "laboratorio": "Laboratorio clandestino", "aseguramiento": "Aseguramiento de droga"}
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 09:17 del 13; si se confirma, pasa a ARGOS 171")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 09:17 del 13, pasa a ARGOS 171")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 09:17 del 13, pasa a ARGOS 171")
    if "VENTANA DE ORIGEN" in e["hecho"]: marcas.append("ventana de origen: " + e["orig"] + "; fuera de los totales")
    if "DÍA SOLO POR RESUMEN" in e["hecho"]: marcas.append("día solo por resumen")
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
            "hecho": f'{a["mun"]}, {a["ent"]}: {c[0]} cortas, {c[1]} largas, {c[2]} sin categoría, {c[3]} especial, {c[4]} cartuchos, {c[5]} cargadores, {c[6]} granadas, {c[7]} AEI, {c[8]} explosivos, {c[9]} detenidos. {a["corp"]}. {a["nota"]}. Ficha: {a["ficha"]}. Confianza {a["conf"]}',
            "fuentes": a["fuentes"], "confianza": a["conf"], **(dict(fecha="2026-12-14", hora="publicación del agregado; día del hecho no publicado (11, 12 o 13-dic)") if "DÍA NO PUBLICADO" in a["fecha_txt"] else dict(fecha=a["fecha"], hora="publicación; día del hecho no publicado") if "día no publicado" in a["fecha_txt"] else dict(fecha=a["fecha"], hora=a["hora"]))}




# ================================================================= PÁGINAS
tpl = open(sys.argv[1], encoding="utf-8").read()
head = tpl[:tpl.index("<body>") + len("<body>")] + "\n"
head = head.replace("<title>ARGOS 171 — Reporte Nacional de Seguridad — 2026-12-13</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA DEFENSA Y A LA FISCALÍA DE GUANAJUATO EL PARTE DEL ATAQUE A LOS DOS MILITARES (HORA, ARMAS, ESTADO DEL HERIDO) Y LOS VIDEOS Y PLACAS DE LAS MOTOCICLETAS DE LOS DOS ATAQUES DE IRAPUATO</b> (ARG-172-002, -003).
      <br><b>2. SOLICITE A LA FISCALÍA DE CHIHUAHUA LA HORA Y EL COTEJO BALÍSTICO DE LOS DOS ATAQUES MÚLTIPLES DEL DOMINGO, VILLA JUÁREZ Y JOSÉ SULAIMÁN</b> (ARG-172-001, -004).
      <br><b>3. SOLICITE A LAS FISCALÍAS DE TABASCO Y VERACRUZ LA HORA DE LOS ATAQUES DE LA NOCHE DEL SÁBADO Y EL SALDO DEFINITIVO DE MUERTOS Y HERIDOS</b> (ARG-172-007, -008, -009).
      <br><b>4. SOLICITE A LA FISCALÍA DE MICHOACÁN LA HORA, LAS ARMAS Y EL ESTADO DE LA SOBREVIVIENTE DEL ATAQUE A DOS MUJERES EN MISIÓN DEL VALLE, MORELIA</b> (ARG-172-005).
      <br><b>5. SOLICITE AL GABINETE DE SEGURIDAD EL DÍA DE CADA RENGLÓN DEL AGREGADO DEL 11, 12 Y 13-DIC, Y A LA FISCALÍA DE OAXACA LOS DOS HOMICIDIOS QUE INVESTIGA A LA CÉLULA DETENIDA</b> (ARG-172-ARM-005 a -008; ARG-172-019).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-13", "2026-12-14")}
assert DIA == {"2026-12-13": 15, "2026-12-14": 5}, DIA
DETF = {"020": 2}
NDETF = sum(DETF.values())
assert NDETF == 2
DETVENT = TOTV[9] + NDETF  # los 3 de «Los Cromos» están en el renglón ARM-001: la ficha -019 no se suma aparte
assert DETVENT == 5, DETVENT
# sensibilidad: hechos con cláusula de retiro (cálculo propio)
SR_ANT = ("007", "008", "009")  # noche del sábado 12 por resumen, anterior a la apertura
SR_AP = ("001", "002", "005", "006", "012", "017")  # publicados el 13 sin hora
SR_D = ("003", "013", "014")  # día solo por resumen
def sm(ids, k): return sum(byid0[f"ARG-{NUM}-{i}"][k] for i in ids)
byid0 = {e["id"]: e for e in E}
assert (sm(SR_ANT, "mu"), sm(SR_ANT, "he"), sm(SR_D, "mu"), sm(SR_D, "he")) == (4, 5, 3, 1)
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Guanajuato (3) · Chihuahua (2) · Veracruz (2) · Michoacán · Tabasco"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (3) · Nuevo León (2) · Veracruz (2) · Puebla"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "Oaxaca (2) · Colima"),
 ptile("muertos", "Muertos por agresión", MU, "Villa Juárez 3 · José Sulaimán 2 · Coatzintla 2 · 13 hechos con 1; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Las Mercedes 3 · Irapuato (2 hechos), Morelia, Pénjamo, Coatzintla y Tuxpan 1 cada uno; el de Las Heras, solo en el cuerpo de las notas; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Cadereyta; sin causa informada por autoridad"),
 ptile("armas", "Armas aseguradas", ARMASV, f"1 pistola, con cifra de autoridad · aparte, sin sumar: {EAPN} de hechos anteriores o sin día publicado"),
 ptile("detenidos", "Detenidos", DETVENT, f"{TOTV[9]} de «Los Cromos» y 2 por usura, de la FGEO · aparte, sin sumar: {TOTP[9]} · cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, "ninguna con comunicado leído en la ventana"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>13-dic 09:17 → 14-dic 12:32 CDMX</b> (<b>{DUR}</b>) · dom 13 (desde 09:17; 14 h 43) · lun 14 (hasta 12:32; 12 h 32) · por fecha asignada: dom 13 <b>{DIA["2026-12-13"]}</b> · lun 14 <b>{DIA["2026-12-14"]}</b>; reparto, <b>cálculo propio</b> · sin recuperaciones de la ventana de 171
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
    <b>Sensibilidad de los totales</b> (cálculo propio): con la noche del sábado 12 por resumen, anterior a la apertura (ARG-172-007, -008, -009): si se retiran, rojos {cnt["rojo"]} → {cnt["rojo"] - 3}, muertos {MU} → {MU - sm(SR_ANT, "mu")}, heridos {HE} → {HE - sm(SR_ANT, "he")} · si además se retiran los de día solo por resumen (ARG-172-003, -013, -014): muertos → {MU - sm(SR_ANT, "mu") - sm(SR_D, "mu")}, heridos → {HE - sm(SR_ANT, "he") - sm(SR_D, "he")} · si el herido de ARG-172-003, solo en el cuerpo de las notas, no se confirma (por sí solo): rojos {cnt["rojo"]} → {cnt["rojo"] - 1}, heridos {HE} → {HE - 1} · si la muerte de ARG-172-009 no se confirma (por sí sola): rojos {cnt["rojo"]} → {cnt["rojo"] - 1}, muertos {MU} → {MU - 1}, heridos {HE} → {HE + 1} · publicados el domingo 13 sin hora (ARG-172-001, -002, -005, -006, -012, -017): {len(SR_AP)} hechos con cláusula · FGEO (ARG-172-019, -020) y Manzanillo (-018): día de la acción no publicado · aparte, sin sumar: {TOTP[9]} detenidos y {EAPN} armas de hechos anteriores o sin día publicado (página de armamento)
    <br><b>Vistos, fuera de totales</b>: <b>Apodaca</b>, joven apuñalado en una fiesta, «domingo por la mañana» (MVS 2026/12/13; hora por resumen, posible ventana de 171) · <b>Tijuana</b>, col. Obrera, 2 heridos en la madrugada del domingo (El Imparcial 2026/12/13; hora por resumen, anterior a la apertura) · <b>Uruapan</b>, col. 19 de Marzo, joven asesinado (sin fecha en la ruta) · <b>Salamanca</b>, hombre asesinado en el centro (agregador sin fecha) · <b>Yecapixtla, Temixco y Jiutepec</b> (Quadratín Morelos, sin fecha en la ruta) · <b>Charapan</b>, enfrentamientos «este lunes» (sin fecha en la ruta) · <b>Ciudad Juárez</b>, policía estatal asesinado (El Universal, sin fecha ni año en la ruta) · <b>Huatusco</b> y <b>Perote</b> (sin fecha en la ruta) · <b>Candelaria, Camp.</b>, segundo ejecutado (fecha no clara) · <b>Jonuta, Tab.</b>, policía municipal asesinado en un retén (portada sin nota fechada) · <b>Tlaxcala</b>: detenido un hombre por el feminicidio de ARG-171-011 (sin ruta con fecha; seguimiento) · <b>Tijuana</b>, 16,926 kg de pirotecnia; <b>Colima</b>, mujer aprehendida por homicidio calificado; <b>Centro, Tab.</b>, dos órdenes por homicidio calificado; <b>La Yesca</b>, secaderos; laboratorios de <b>Tamazula</b> y <b>Culiacán</b>: renglones del agregado federal sin día y sin armamento.
    <br><code>FE DE ERRATAS — ARGOS 171</code>: el 14-dic se corrigió la edición publicada: tarjetas de cartuchos y cargadores, de 0 a <b>n/d</b>; AEI, «ninguno en la ventana»; Valoración 4, León exceptuado · <b>ARG-171-ARM-001</b> (Tecámac) y <b>ARG-171-ARM-002</b> (Arteaga): el agregado federal publicó las cantidades (renglones ARG-172-ARM-009 y -010, sin sumar) · <b>ARG-171-020</b> (Elota): 0 detenidos, por titular de Meganoticias («Sin detenidos»), sin fecha en la ruta · <b>ARG-171-015</b> (Acayucan): la hora ~07:00 no se reproduce · <code>FE DE ERRATAS — ARGOS 170</code>: <b>ARG-170-012</b> (Topo Chico): día 9-dic por resumen (MVS 2026/12/10, «la noche anterior»): si se confirma, es de la ventana de 169 · <b>ARG-170-009</b> (Poza Rica): campo deportivo, por titular (La Jornada 2026/12/12), no bar.
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-{NUM}-{i:03d}"]) for i in (1, 2, 3, 4, 5))
co2 = "\n".join(ficha(byid[f"ARG-{NUM}-{i:03d}"]) for i in (6, 7, 8, 9))
co3 = "\n".join(ficha(byid[f"ARG-{NUM}-{i:03d}"]) for i in (10, 11, 12, 13))
co4 = "\n".join(ficha(byid[f"ARG-{NUM}-{i:03d}"]) for i in (14, 15, 16, 17))
co5 = "\n".join(ficha(byid[f"ARG-{NUM}-{i:03d}"]) for i in (18, 19, 20))
assert sorted(re.findall(r'id="(ARG-172-0\d\d)"', co1 + co2 + co3 + co4 + co5)) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
assert TOTV[4] == 0 and 4 in ARM[0]["nd"] and TOTV[5] == 1  # cartuchos: cantidad no publicada
tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), f"1 pistola 9 mm, FGEO · aparte, sin sumar: {TOTP[0]}"),
 tile(1, "Armas largas", tvp(1), f"ninguna en la ventana · aparte, sin sumar: {TOTP[1]}"),
 tile(2, "Sin categoría", tvp(2), f"ninguna en la ventana · aparte, sin sumar: {TOTP[2]} (Calderitas)"),
 tile(3, "Cartuchos", "n/d", f"FGEO: sin cantidad publicada · aparte, sin sumar: al menos {fmt(TOTP[4])}"),
 tile(4, "Cargadores", tvp(5), f"aparte, sin sumar: al menos {TOTP[5]}"),
 tile(5, "Granadas", tvp(6), f"ninguna en la ventana · aparte, sin sumar: {TOTP[6]} (Villanueva)"),
 tile(6, "AEI", tvp(7), "ninguno"),
 tile(7, "Explosivos", tvp(8), "ninguno con cifra de autoridad"),
 tile(8, "Armamento especial", tvp(3), "ninguno con cifra de autoridad"),
 tile(9, "Detenidos", tvp(9), f"en evento con aseguramiento · aparte, sin sumar: {TOTP[9]}"),
])

assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · <b>un renglón de la ventana</b> (FGEO) · <b>aparte, sin sumar</b>: tres hechos anteriores publicados en la ventana y cuatro renglones del agregado federal del 11, 12 y 13-dic sin día publicado · dos renglones que actualizan las cifras de ARGOS 171, ya contados, atenuados.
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
armrows = "\n".join(armrow(a) for a in ARM)
def pl(n, s, p): return f"{fmt(n)} {s if n == 1 else p}"
def regtxt(D): return " · ".join(f"{g} {pl(v[0], 'arma', 'armas')}, {pl(v[3], 'detenido', 'detenidos')}" for g, v in D.items())
REG = "<b>ventana</b>: " + regtxt(AREGV) + " · <b>hechos anteriores, aparte</b>: " + regtxt(AREGP) + " · cartuchos y cargadores, sin cantidad en ambos"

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
    <b>Fuente</b>: boletín 3,071 de la FGEO (13-dic 16:00), comunicado de la Defensa (13-dic 20:55) y agregado del Gabinete de Seguridad del 11, 12 y 13-dic (14-dic 09:54), <b>leídos en el portal</b>.
  </p>
  <div class="section-head" style="margin-top:10px;">REPORTADO POR MEDIOS — NO SE SUMA AL TOTAL</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Ficha</th><th>Entidad · Municipio</th><th>Cifra publicada</th><th>Quién la publica</th></tr></thead>
    <tbody>
{medrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <b>BOLETÍN FEDERAL</b>: __FED17__.
  </p>
'''

senrows = '      <tr><td colspan="12"><code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ninguna sentencia con comunicado leído y publicado dentro de la ventana</td></tr>'
senmed = "\n".join(f'      <tr><td>{m[0]}</td><td>{m[1]}</td><td>{m[2]}</td><td><b>{m[3]}</b></td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in SENMED)
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama.</p>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Entidad · Autoridad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Quién la publica</th></tr></thead>
    <tbody>
{senmed}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;"><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code> · nombres: no se reproducen.</p>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, solo por buscador: su listado en <code>gob.mx/fgr</code> sigue sin actualizarse (último visible, 2023)</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>20 de 32</b>: <b>4 por lectura directa</b> del portal (Oaxaca, Guerrero, Yucatán, Coahuila) y <b>16 por buscador</b> (el dominio devolvió páginas; ninguna en ventana)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>0</b> con comunicado leído</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>4</b>: Oaxaca · Guerrero · Yucatán · Coahuila</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>16</b>: BC, BCS, Dgo · Tamps, SLP · Ags, Gto, Jal, Nay · Edomex, Hgo, Tlax · Ver, Tab · Chis, QRoo</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>10</b>: Son, Sin (dominio sin páginas indexadas) · NL (dominio sin páginas indexadas), Zac · Mich, Col · Qro, Pue, Mor · Camp (dominio no confirmado)</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — sentencias</td><td><b>2</b>: Chih · CDMX (sin conexión)</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Defensa, Semar, GN, FGR), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code>, <code>ssp.michoacan.gob.mx</code> · <b>sin conexión</b>: <code>fgjcdmx.gob.mx</code>, <code>fiscalia.chihuahua.gob.mx</code> · los portales denegados o con fallo TLS en ARGOS 169 no se reintentaron: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: barrido por día (dom 13 desde las 09:17 y lun 14 hasta las 12:32) de los seis equipos y verificación de cada rojo por el coordinador · <b>armamento</b>: lectura directa de SSPC, Defensa, Semar, GN, FGEO, FGE Guerrero, FGE Yucatán, FGE Coahuila, SSP Zacatecas y SSP Michoacán; <b>17 de 32</b>: <b>6 por lectura directa</b> (Oax, Gro, Yuc, Coah, Zac, Mich) y <b>11 por buscador</b> · <code>NO REVISADA</code> por dominio (13): Son, Sin, Dgo · NL · Jal, Col, Nay, Gto · Edomex, Hgo, Tlax · Camp, QRoo · <code>PORTAL NO DISPONIBLE</code> (2): Chih, CDMX</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 3 fichas (20 en total) y en los 10 renglones de armamento</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel elevado: nueve hechos de alto impacto en cinco entidades</b>, tres de ellos de la noche del sábado por resumen (ARG-172-007, -008, -009).
      <br><b>2.</b> <b>Guanajuato concentra tres de los nueve rojos</b> (ARG-172-002, -003, -006); Golfo, otros tres (ARG-172-007, -008, -009).
      <br><b>3.</b> <b>Los blancos son sitios de reunión y viviendas</b>: bar, taquería, tienda y billar (ARG-172-003, -007, -008, -014) y cinco viviendas (ARG-172-001, -004, -005, -010, -012).
      <br><b>4.</b> <b>Ningún detenido por los diecisiete hechos violentos</b>; la respuesta institucional del corte es un aseguramiento en aduana y dos capturas de la FGEO.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES CON 171: VENTANA DE 27 H 15 MIN FRENTE A 24 H 41 MIN. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. PERSONAL MILITAR FUERA DE SERVICIO COMO BLANCO EN GUANAJUATO</b> (ARG-172-002). Línea: <b>solicitar a la Defensa si el personal franco de la zona tiene reportes de seguimiento o amenazas</b>.
      <br><b>2. ATAQUES MÚLTIPLES CONTRA VIVIENDAS EN CHIHUAHUA CAPITAL Y CIUDAD JUÁREZ EL MISMO DOMINGO</b> (ARG-172-001, -004). Línea: <b>solicitar a la FGE Chihuahua si las víctimas tenían antecedentes o vínculo con una misma disputa de grupos</b>.
      <br><b>3. AGRESORES EN MOTOCICLETA EN TRES HECHOS</b> (ARG-172-002, -003; -007 solo por fuente abierta). Línea: <b>vigilar el ataque en motocicleta contra comercios en Irapuato y Centro, Tab., y solicitar a la FGE Tabasco el video de la taquería</b>.
      <br><b>4. USURA «GOTA A GOTA» CON AMENAZAS Y LESIONES EN OAXACA DE JUÁREZ, CÉLULA REMANENTE</b> (ARG-172-020). Línea: <b>solicitar a la FGEO el vínculo de la célula con otras carpetas de usura y extorsión en la capital</b>.
      <br><b>5. CONTENEDORES DE EXPORTACIÓN CON METANFETAMINA OCULTA EN MÁRMOL RUMBO A AUSTRALIA</b> (ARG-172-018). Línea: <b>solicitar a la ANAM el exportador y el agente aduanal, y el resultado del peritaje de cantidad</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>SESNSP, SSPC e INEGI</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code> en lo leído: el listado de <code>gob.mx/sspc</code> no trae informe de indicadores en la ventana.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''


FED17 = os.environ.get("ARGOS_FED17", "__FED17__")
arm2 = arm2.replace("__FED17__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO", co1)
 + page("CRIMEN ORGANIZADO (II) — ALTO IMPACTO", co2)
 + page("CRIMEN ORGANIZADO (III) — VIOLENCIA OPERATIVA", co3)
 + page("CRIMEN ORGANIZADO (IV) — VIOLENCIA OPERATIVA", co4)
 + page("CRIMEN ORGANIZADO (V) — ACCIONES INSTITUCIONALES", co5)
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
# la ventana de 172 toca dos fechas de calendario (13 y 14-dic); la plantilla de 171 ya trae 2
assert script.count("WINDOW_DAYS = 2;") == 1 and "WINDOW_DAYS = 3;" not in script
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
