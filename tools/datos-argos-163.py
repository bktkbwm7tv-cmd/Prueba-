# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 163.
Uso: python3 tools/datos-argos-163.py reports/argos-2026-12-01.html reports/argos-2026-12-03.html
Ventana: 1-dic 08:11 → 3-dic 06:28 CDMX (46 h 17 min; mar 1 · mié 2 · jue 3). Archivo: argos-2026-12-03.html.
La hora de «Consulta» se fija al cierre de procedencia-cifras R2 con la variable ARGOS_CONSULTA (HH:MM)."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "163", "2026-12-03", "06:28"
CONSULTA = "2026-12-03, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "46 h 17 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 08:11 DEL 1, ES DE LA VENTANA DE ARGOS 162 Y SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
E = [
 # ======================= ROJOS
 dict(id="ARG-162-001", estado="MX-GUA", region="Occidente", color="rojo", impacto="grande", fecha="2026-11-30", hora="~17:00 a ~17:15 (solo por resumen)", mu=1, he=5, cu=0, hk=17,
  ent="Guanajuato", mun="Salamanca (col. San Juan de la Presa)", dia="LUN 30-NOV, POR RUTA",
  fecha_txt="lunes 30-nov, por ruta; ~17:00, solo por resumen",
  title="GUANAJUATO · SALAMANCA — ATAQUE ARMADO EN UN TALLER DE SAN JUAN DE LA PRESA: UN MUERTO Y CINCO HERIDOS, ENTRE ELLOS UNA MENOR",
  hecho="Salamanca · <code>COL. SAN JUAN DE LA PRESA</code>, por titular · lunes 30-NOV, por ruta (AM 2026/11/30: «Ataque armado en Salamanca deja un muerto y cinco heridos, incluida una menor») · ~17:00 a ~17:15, " + RES + " (dos reproducciones del resumen, ninguna por titular) · <b>1 hombre muerto y 5 heridos, una de ellas menor de edad</b>, por titular (🔴 víctimas múltiples) · primer parte: 1 muerto y 2 heridos (El Sol de Salamanca): <code>SALDO CONTRADICHO — 5 O 2 HERIDOS</code> · " + NOD,
  panel="<b>1 muerto y 5 heridos</b>, una menor, en un taller", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen; ninguna fuente institucional", I=0, N=0, R=5, A=0,
  fechadas=["AM (2026/11/30)"], estatus="Parcialmente corroborado", arm=None,
  desl="San Juan de la Presa no figura en ediciones previas; los hechos de Salamanca publicados son ARG-137-015, ARG-143-003 y ARG-149-001, otros lugares y fechas. «Retumba balacera en San Juan de la Presa» (AM 2026/06/14): junio, otro hecho. Milenio «asesinan a hombre a balazos en San Juan de la Presa», sin fecha: no se usa. Identidades: no publicadas."),
 dict(id="ARG-162-002", estado="MX-GUA", region="Occidente", color="amarillo", impacto="mediano", fecha="2026-11-30", hora="poco antes de las 21:00 (solo por resumen)", mu=1, he=1, cu=0, hk=21,
  ent="Guanajuato", mun="León (col. San José de Cementos)", dia="LUN 30-NOV, POR RESUMEN; RUTA DEL 1-DIC",
  fecha_txt="lunes 30-nov, poco antes de las 21:00, solo por resumen; ruta del 1-dic",
  title="GUANAJUATO · LEÓN — DOS EN MOTOCICLETA DISPARAN CONTRA DOS HOMBRES EN SAN JOSÉ DE CEMENTOS: UN MUERTO Y UN HERIDO",
  hecho="León · <code>COL. SAN JOSÉ DE CEMENTOS</code>, calle Historiadores, por titular y resumen · publicado el martes 1-DIC, por ruta (AM 2026/12/01: «Ataque a balazos en San José de Cementos, León, deja un hombre muerto y otro herido») · lunes 30, poco antes de las 21:00, " + RES + " · <b>1 hombre muerto y 1 herido</b>, por titular (🟡 homicidio doloso único con un herido, criterio de ediciones previas) · " + NOD,
  panel="<b>1 muerto y 1 herido</b> afuera de una vivienda", inst=SB, nac="Milenio", conf="★★★☆☆",
  campo="día y hora solo por resumen; ninguna fuente institucional", I=0, N=1, R=2, A=0,
  fechadas=["AM (2026/12/01)"], estatus="Parcialmente corroborado", arm=None,
  desl="Otros hechos en la misma colonia: 16-feb y 26-mar-2026 (fuera de ventana); ARG-155-006 es Santa María de Cementos, otro lugar. Identidades: no publicadas."),
 dict(id="ARG-162-003", estado="MX-GRO", region="Sureste", color="rojo", impacto="grande", fecha="2026-11-30", hora="publicado el 30; ataque la noche del domingo 29 (solo por resumen)", mu=0, he=1, cu=0, hk=22,
  ent="Guerrero", mun="Tecpan de Galeana (sierra)", dia="PUBL. LUN 30-NOV; HECHO DOM 29, POR RESUMEN",
  fecha_txt="publicado el lunes 30-nov, por ruta; ataque la noche del domingo 29, solo por resumen",
  title="GUERRERO · TECPAN DE GALEANA — LANZAN EXPLOSIVOS DESDE DRONES CONTRA LA VIVIENDA DONDE PERNOCTABA UN SACERDOTE DEFENSOR",
  hecho="Sierra de Tecpan de Galeana · publicado el lunes 30-NOV, por ruta (La Silla Rota 2026/11/30: «Atacan con drones a sacerdote que denunció secuestro de 8 en Guerrero»; Proceso 2026/11/30: «Atacan vivienda donde se encontraba el sacerdote y defensor Filiberto Velázquez en Guerrero») · día no fijado por titular; noche del domingo 29, " + RES + " (si un titular lo fija, es recuperación de la ventana de 161) · " + RET + " · <b>artefactos explosivos lanzados desde drones</b>, por titular (Quadratín Guerrero: «Atacan con explosivos en la Sierra de Tecpan, denuncia sacerdote») (🔴 explosivos y drones contra población civil y persona defensora) · <b>1 persona lesionada</b>, por titular (Pulso Informativo Guerrero 2026/11/30: «Nuevo ataque armado en la Sierra de Tecpan deja una persona herida»); el subsecretario estatal confirmó la cifra, " + RES + " · " + NOD,
  panel="<b>Explosivos desde drones</b> contra la vivienda de un defensor; 1 lesionado", inst=SB, nac="La Silla Rota · Proceso", conf="★★★☆☆",
  campo="día del ataque solo por resumen; FGE citada por medios", I=0, N=2, R=4, A=0,
  fechadas=["La Silla Rota (2026/11/30)", "Proceso (2026/11/30)", "Pulso Informativo Guerrero (2026/11/30)"], estatus="Parcialmente corroborado", arm=None,
  desl="Tecpan no figura en ediciones previas. Ataque con explosivos en El Rinconcito, ejido El Balcón, Ajuchitlán del Progreso (El Universal; Interacción Noticias): municipio distinto, visto, sin día fijado; los hechos de El Balcón publicados (ARG-125-051, ARG-135-010) son otros. Atribución a La Nueva Familia Michoacana: denuncia, no autoridad. Pulso Informativo titula «ataque armado»: identidad con el ataque con drones por resumen."),
 # ======================= AMARILLOS
 dict(id="ARG-162-004", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-30", hora="~18:15 hora de Sinaloa, ~19:15 CDMX (solo por resumen)", mu=1, he=0, cu=0, hk=19,
  ent="Sinaloa", mun="Mazatlán (fracc. Hogar del Pescador)", dia="LUN 30-NOV, POR RUTA",
  fecha_txt="lunes 30-nov, por ruta; ~18:15 hora de Sinaloa, solo por resumen",
  title="SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN ADOLESCENTE DE 17 AÑOS EN HOGAR DEL PESCADOR",
  hecho="Mazatlán · <code>FRACC. HOGAR DEL PESCADOR</code>, por titular · lunes 30-NOV, por ruta (Luz Noticias 2026-11-30: «Asesinan a balazos a joven de 17 años en la colonia Hogar del Pescador, en Mazatlán»; Línea Directa 2026-11-30; Los Noticieristas 2026/11/30) · ~18:15 hora de Sinaloa (~19:15 CDMX, conversión propia), " + RES + "; «la noche» según Línea Directa, " + RES + " · <b>1 adolescente de 17 años muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 adolescente muerto</b> a balazos", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora y mecánica solo por resumen; ninguna fuente institucional", I=0, N=0, R=6, A=0,
  fechadas=["Luz Noticias (2026-11-30)", "Línea Directa (2026-11-30)", "Los Noticieristas (2026/11/30)"], estatus="Parcialmente corroborado", arm=None,
  desl="Hogar del Pescador no figura en ediciones previas. Mecánica contradicha: en motocicleta (Línea Directa) o afuera de un domicilio (Luz Noticias). Recuento municipal de noviembre (Meganoticias): no se integra. Identidad: no se reproduce."),
 dict(id="ARG-162-005", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-12-01", hora="no fijada; publicado el 1-dic", mu=1, he=0, cu=0, hk=1,
  ent="Sinaloa", mun="Culiacán (col. Francisco Villa)", dia="PUBL. MAR 1-DIC, POR RUTA",
  fecha_txt="publicado el martes 1-dic, por ruta; hora no fijada",
  title="SINALOA · CULIACÁN — EJECUTAN A UN CONDUCTOR DE PLATAFORMA EN LA COLONIA FRANCISCO VILLA",
  hecho="Culiacán · <code>COL. FRANCISCO VILLA</code>, bulevares Rolando Arjona y Manuel J. Clouthier, " + RES + " · publicado el martes 1-DIC, por ruta (Luz Noticias 2026-12-01: «Ejecutan a joven conductor de plataforma a espaldas de un supermercado de la colonia Francisco Villa, Culiacán»; Los Noticieristas 2026/12/1: «Asesinan en persecución a hombre en la Francisco Villa de Culiacán») · " + FR + " · <b>1 hombre muerto, 28 años</b> (edad " + RES + "), conductor de plataforma, por titular (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 conductor de plataforma muerto</b>", inst=SB, nac="—", conf="★★★☆☆",
  campo="día del hecho y hora no fijados; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Luz Noticias (2026-12-01)", "Los Noticieristas (2026/12/1)"], estatus="Parcialmente corroborado", arm=None,
  desl="El caso de un conductor de plataforma de 22 años frente a un supermercado de la misma colonia (Viva la Noticia, «lunes 13 de julio») es otro hecho. Coatzacoalcos col. Francisco Villa (ARG-145-REC-003): otra entidad. Identidad: no se reproduce."),
 dict(id="ARG-162-006", estado="MX-GRO", region="Sureste", color="amarillo", impacto="mediano", fecha="2026-11-30", hora="~15:00, ~15:30 o ~17:30 (solo por resumen, contradicho)", mu=1, he=0, cu=0, hk=16,
  ent="Guerrero", mun="Zihuatanejo (col. Vicente Guerrero)", dia="LUN 30-NOV, POR RESUMEN",
  fecha_txt="lunes 30-nov; tarde, solo por resumen",
  title="GUERRERO · ZIHUATANEJO — ASESINAN A BALAZOS A UN HOMBRE DENTRO DE UN TALLER DE MOTOCICLETAS",
  hecho="Zihuatanejo · <code>COL. VICENTE GUERRERO</code>, parte alta, carretera vieja a La Unión, " + RES + " · lunes 30-NOV, " + DSR + " · ~15:00, ~15:30 o ~17:30 (tres versiones), " + RES + ", todas posteriores a las 14:20 · <b>1 hombre muerto</b> dentro de un taller de motos, por titular (El Sur: «Asesinan a balazos a un hombre en un taller de motos en Zihuatanejo»; Quadratín Guerrero: «Matan a tiros a un hombre dentro de un taller mecánico en Zihuatanejo») (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto</b> en un taller de motocicletas", inst=SB, nac="—", conf="★★★☆☆",
  campo="día y hora solo por resumen; ninguna ruta con fecha", I=0, N=0, R=5, A=0,
  fechadas=[], estatus="Parcialmente corroborado", arm=None,
  desl="Zihuatanejo figura en ediciones previas con otros hechos (ARG-126-REC-008, sierra). Ninguna ruta con fecha: El Sur, Quadratín Guerrero, Bajo Palabra, Azteca Guerrero, Meganoticias. Identidad: no publicada."),
 dict(id="ARG-162-007", estado="MX-CMX", region="Centro", color="amarillo", impacto="pequeno", fecha="2026-11-30", hora="tarde (solo por resumen)", mu=0, he=1, cu=0, hk=15,
  ent="Ciudad de México", mun="Azcapotzalco (col. Coltongo)", dia="LUN 30-NOV, POR RUTA; TARDE, POR RESUMEN; APERTURA",
  fecha_txt="lunes 30-nov, por ruta; tarde, solo por resumen",
  title="CIUDAD DE MÉXICO · AZCAPOTZALCO — HIEREN DE BALA A UN HOMBRE EN UN INTENTO DE ASALTO; LA FISCALÍA ABRE CARPETA DE OFICIO",
  hecho="Azcapotzalco · <code>COL. COLTONGO</code>, " + RES + " · lunes 30-NOV, por ruta (La Razón 2026/11/30: «Fiscalía CDMX investiga intento de asalto y agresión contra hermano de Sandra Cuevas»; La Jornada 2026/11/30; Crónica 2026/11/30) · tarde, " + RES + " · " + AP + " · " + RET + " · <b>1 hombre herido</b>, 43 años según la SSC o 41 según su hermana (" + RES + ", contradicho), herida de bala en una pierna · FGJCDMX inició de oficio carpeta por robo calificado (comunicado del 30-nov en el listado de <code>fgjcdmx.gob.mx</code>, leído; cuerpo no leído) (🟡 agresión armada sin muertos) · " + NOD,
  panel="<b>1 herido</b> en un intento de asalto", inst="FGJCDMX (listado leído)", nac="La Razón · La Jornada · Crónica · Radio Fórmula", conf="★★★★☆",
  campo="hora solo por resumen", I=1, N=4, R=0, A=0,
  fechadas=["La Razón (2026/11/30)", "La Jornada (2026/11/30)"], estatus="Confirmado", arm=None,
  desl="Coltongo no figura en ediciones previas; los hechos de Azcapotzalco publicados (ARG-134-009, -014, ARG-153-003) son otros. Víctima: familiar de una exalcaldesa, no servidor público en funciones."),
 dict(id="ARG-162-008", estado="MX-GUA", region="Occidente", color="amarillo", impacto="mediano", fecha="2026-11-30", hora="poco después de las 14:00 (solo por resumen)", mu=0, he=1, cu=0, hk=14,
  ent="Guanajuato", mun="León (col. Vista Hermosa)", dia="LUN 30-NOV, POR RUTA",
  fecha_txt="lunes 30-nov, por ruta; poco después de las 14:00, solo por resumen",
  title="GUANAJUATO · LEÓN — AGREDEN A AGENTES MINISTERIALES DURANTE UNA DILIGENCIA EN VISTA HERMOSA; UN ADOLESCENTE HERIDO",
  hecho="León · <code>COL. VISTA HERMOSA</code>, calle Burgos casi esquina Bilbao, " + RES + " · lunes 30-NOV, por ruta (AM 2026/11/30: «Ataque a agentes ministeriales en Vista Hermosa deja un adolescente herido a balazos») · poco después de las 14:00, " + RES + ": <b>posible hecho anterior a la apertura</b> · " + AP + " · " + FR + " · " + RET + " · agentes de la Fiscalía de Guanajuato agredidos <b>durante una diligencia</b>, " + RES + "; repelieron la agresión · <b>1 adolescente herido</b>, por titular · " + QNI + " (🟡 confrontación derivada de una diligencia) · dos motocicletas aseguradas, " + RES + " · " + NOD,
  panel="<b>1 adolescente herido</b> en la agresión a ministeriales", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora, contexto y condición del adolescente solo por resumen", I=0, N=0, R=3, A=0,
  fechadas=["AM (2026/11/30)"], estatus="Parcialmente corroborado", arm=None,
  desl="Vista Hermosa de León no figura en ediciones previas (ARG-154-003 es Vista Hermosa de Culiacán). Edad del adolescente: no fijada («14 años» corresponde a otro caso de 2025 en Lomas de Vista Hermosa, Correo 20250209). Lugar: Vista Hermosa o Lomas de Vista Hermosa II; motocicletas, 2 o 4: contradichos. Si el adolescente fue ajeno al hecho, el color sube a 🔴."),
 # ======================= VERDES
 dict(id="ARG-162-009", estado="MX-CHP", region="Sureste", color="verde", impacto="grande", fecha="2026-11-30", hora="comunicado publicado a las 15:14", mu=0, he=0, cu=0, hk=15,
  ent="Chiapas", mun="Huixtla (Aduana de Ciudad Hidalgo)", dia="LUN 30-NOV, COMUNICADO 15:14",
  fecha_txt="lunes 30-nov, comunicado de las 15:14; día de la revisión no publicado",
  title="CHIAPAS · HUIXTLA — ASEGURAN 400 KILOS DE COCAÍNA OCULTOS EN UN CARGAMENTO DE PLÁTANOS; UN DETENIDO",
  hecho="Punto de revisión de Huixtla, Aduana de Ciudad Hidalgo · comunicado conjunto ANAM, GN, FGR y SSPC, <b>leído en gob.mx/sspc</b> (30-nov 15:14) · tractocamión con caja refrigerada revisado con rayos X · <b>400 paquetes de ~1 kg de cocaína</b> (prueba pericial de la FGR) · <b>1 conductor detenido</b> (🟢 aseguramiento y detención) · día de la revisión no publicado",
  panel="<b>400 kg de cocaína</b> y 1 detenido", inst="gob.mx/sspc (leído)", nac="Infobae · La Razón · El Imparcial", conf="★★★★☆",
  campo="día de la revisión no publicado", I=1, N=3, R=1, A=0,
  fechadas=["gob.mx/sspc (2026-11-30 15:14)", "Infobae (2026/11/30)"], estatus="Confirmado", arm=None,
  desl="Antecedente de 171.42 kg en el mismo punto en octubre (Infobae, " + RES + "): no se integra. Huixtla no figura en ediciones previas."),
 dict(id="ARG-162-010", estado="MX-GRO", region="Sureste", color="verde", impacto="mediano", fecha="2026-11-30", hora="comunicado publicado a las 14:54", mu=0, he=0, cu=0, hk=14,
  ent="Guerrero", mun="Iguala (col. Las Américas II)", dia="LUN 30-NOV, COMUNICADO 14:54",
  fecha_txt="lunes 30-nov, comunicado de las 14:54; día de la captura no publicado",
  title="GUERRERO · IGUALA — CUMPLEN ORDEN DE APREHENSIÓN CONTRA DOS HOMBRES POR EL HOMICIDIO DE UN CHOFER DEL TRANSPORTE PÚBLICO",
  hecho="Iguala · <code>COL. LAS AMÉRICAS II</code> · comunicado de la FGE Guerrero, <b>leído en fiscaliaguerrero.gob.mx</b> (30-nov 14:54, hora de la API del portal) · orden de aprehensión cumplida con Defensa, GN y SSP Guerrero · <b>2 detenidos</b> por homicidio calificado · víctima: chofer del transporte público atacado por tres hombres en dos motocicletas el 12-nov (comunicado) (🟢 orden de aprehensión cumplida) · día de la captura no publicado",
  panel="<b>2 detenidos</b> por el homicidio de un chofer", inst="fiscaliaguerrero.gob.mx (leído)", nac="—", conf="★★★★☆",
  campo="día de la captura no publicado; corroboración solo regional", I=1, N=0, R=1, A=0,
  fechadas=["fiscaliaguerrero.gob.mx (2026/11/30 14:54)"], estatus="Confirmado", arm=None,
  desl="El Sur («Detienen a dos presuntos implicados en crimen de un taxista en Iguala», sin fecha) sitúa el homicidio el 11-nov, " + RES + "; el comunicado dice 12-nov: se sigue el comunicado. Homicidio del 12-nov no publicado por ARGOS en su ventana: no se recupera (homicidio único, 🟡)."),
 dict(id="ARG-162-011", estado="MX-SIN", region="Noroeste", color="rojo", impacto="grande", fecha="2026-11-30", hora="mañana (solo por resumen)", mu=2, he=0, cu=0, hk=10,
  ent="Sinaloa", mun="Guasave (Corerepe)", dia="LUN 30-NOV, POR RUTA; MAÑANA, POR RESUMEN; APERTURA",
  fecha_txt="lunes 30-nov, por ruta; mañana, solo por resumen",
  title="SINALOA · GUASAVE — ATAQUE ARMADO Y PERSECUCIÓN CERCA DE COREREPE: TRES MUERTOS",
  hecho="Guasave · <code>COREREPE</code>, calle 300 y calle 11, " + RES + " · lunes 30-NOV, por ruta (Luz Noticias 2026-11-30: «Ataque armado y persecución dejan tres muertos cerca de Corerepe, Guasave») · mañana, " + RES + " · " + AP + " · " + RET + " · <b>3 hombres muertos</b>, por titular (Noroeste: «…dejan tres hombres muertos en Corerepe, Guasave») (🔴 homicidio múltiple) · el presunto agresor <b>está entre los tres muertos</b> (Sinaloa Hoy: «Ataque armado en Guasave deja tres hombres sin vida; presunto agresor fallece tras persecución»; inclusión " + RES + "): murió por disparo propio (Noroeste, " + RES + ") o tras una persecución · <b>2 víctimas</b> en el saldo de muertos por agresión (cálculo propio; agresor fuera) · " + NOD,
  panel="<b>3 muertos</b>, entre ellos el presunto agresor", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen; relación del agresor con el saldo no determinada", I=0, N=0, R=3, A=0,
  fechadas=["Luz Noticias (2026-11-30)"], estatus="Parcialmente corroborado", arm=None,
  desl="Corerepe no figura en ediciones previas; El Platanito, Guasave (seguimiento de 161), es otro lugar. Sinaloa Hoy publicó que la GN recorrió Corerepe (calles 300 y 7) sin hallar cuerpos: lugar contradicho. Luz Noticias 317263 es anterior a la nota del agente de la GN del mismo día (317344): <b>probable ventana de ARGOS 161</b>; sin hora por titular, se integra aquí con cláusula de retiro."),
 dict(id="ARG-162-012", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="pequeno", fecha="2026-11-30", hora="poco antes de las 22:00 hora de Sinaloa, ~23:00 CDMX (solo por resumen)", mu=0, he=2, cu=0, hk=23,
  ent="Sinaloa", mun="Culiacán (fracc. Hacienda del Valle)", dia="LUN 30-NOV, POR RESUMEN; RUTA DEL 1-DIC",
  fecha_txt="lunes 30-nov, ~22:00 hora de Sinaloa, solo por resumen; ruta del 1-dic",
  title="SINALOA · CULIACÁN — HIEREN A BALAZOS A DOS HOMBRES A BORDO DE UNA CAMIONETA EN HACIENDA DEL VALLE",
  hecho="Culiacán · <code>FRACC. HACIENDA DEL VALLE</code>, por titular · publicado el martes 1-DIC, por ruta (Luz Noticias 2026-12-01: «Hieren a balazos a dos hombres a bordo de una camioneta en Hacienda del Valle, Culiacán»; Los Noticieristas 2026/12/1) · poco antes de las 22:00 del lunes 30, hora de Sinaloa (~23:00 CDMX, conversión propia), " + RES + " · <b>2 hombres heridos</b>, 36 y 47 años (edades " + RES + "), por titular (🟡 agresión armada sin muertos) · " + NOD,
  panel="<b>2 heridos</b> a bordo de una camioneta", inst=SB, nac="—", conf="★★★☆☆",
  campo="día y hora solo por resumen; ninguna fuente institucional", I=0, N=0, R=2, A=0,
  fechadas=["Luz Noticias (2026-12-01)", "Los Noticieristas (2026/12/1)"], estatus="Parcialmente corroborado", arm=None,
  desl="Hacienda del Valle no figura en ediciones previas. Identidades: no se reproducen."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
F = {
 "001": dict(tipo="homicidio", lug="Taller en el cruce de Adolfo López Mateos y Prolongación Hidalgo, col. San Juan de la Presa, Salamanca (resumen)", cuando="Lun 30-nov · ~17:00 a ~17:15 (resumen)", vic="<b>1 hombre muerto</b> y <b>5 heridos</b>, entre ellos <b>una menor</b> (titular: AM)", agr="No identificados · <b>0 detenidos</b>", modus="Disparos contra personas reunidas en el taller; ≥15 casquillos (resumen)", armas="Arma de fuego; calibre no publicado", aut="Policía municipal y Fiscalía de Guanajuato (citadas por medios)", rsv="saldo contradicho: 5 o 2 heridos"),
 "002": dict(tipo="homicidio", lug="Calle Historiadores, entre bulevar Francisco Villa y calle Alegría, col. San José de Cementos, León (resumen)", cuando="Lun 30-nov · poco antes de las 21:00 (resumen)", vic="<b>1 hombre muerto</b> y <b>1 herido</b>, platicaban afuera de una vivienda (titular y resumen)", agr="<b>2 en una motocicleta</b>; huyeron (resumen) · <b>0 detenidos</b>", modus="Uno baja y <b>dispara por la espalda</b>; huye en la moto (resumen)", armas="Arma de fuego; calibre no publicado", aut="Protección Civil (deceso) · Fiscalía de Guanajuato", rsv="día y hora por resumen"),
 "003": dict(tipo="agresion", lug="Vivienda en la sierra de Tecpan de Galeana", cuando="Publicado lun 30-nov · día no fijado por titular; dom 29 por la tarde o noche, antes de las 19:00 según el subsecretario (resumen, contradicho)", vic="<b>1 persona lesionada</b> (titular: Pulso Informativo Guerrero); en la vivienda pernoctaba un <b>sacerdote y defensor</b> de derechos humanos (titular)", agr="Atribuidos por la denuncia a La Nueva Familia Michoacana; <b>no confirmado por autoridad</b> · <b>0 detenidos</b>", modus="<b>7 artefactos explosivos lanzados desde drones</b> sobre el caserío y viviendas durante más de una hora (denuncia del sacerdote, resumen); uno cayó sin detonar en la vivienda donde estaba (La Silla Rota, resumen)", armas="<b>Artefactos explosivos de fabricación artesanal</b> lanzados desde drones (resumen)", aut="FGE Guerrero investiga (citada por medios)", rsv="día del ataque por resumen"),
 "004": dict(tipo="homicidio", lug="Calle Isla de Venados y Mar Patrimonial, fracc. Hogar del Pescador, norte de Mazatlán (resumen)", cuando="Lun 30-nov · ~18:15 hora de Sinaloa, ~19:15 CDMX (resumen)", vic="<b>1 adolescente de 17 años muerto</b> (titular)", agr="Hombres armados (resumen) · <b>0 detenidos</b>", modus="Ataque a balazos; en motocicleta o afuera de un domicilio (contradicho, resumen)", armas="Arma de fuego; calibre no publicado", aut="Fiscalía de Sinaloa (resumen)", rsv="mecánica y hora contradichas"),
 "005": dict(tipo="homicidio", lug="Bulevares Rolando Arjona y Manuel J. Clouthier, a espaldas de un supermercado, col. Francisco Villa, Culiacán (resumen)", cuando="Cerca de la medianoche del lun 30, hora de Sinaloa (Extraoficial, resumen) · publicado mar 1-dic", vic="<b>1 hombre muerto</b>, 28 años (resumen), <b>conductor de plataforma</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Persecución</b> (titular: Extraoficial, «Persiguen y matan a balazos a Romario cuando circulaba en un Spark, en Culiacán») o emboscada (Café Negro, resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="día del hecho, 30 o 1, no fijado"),
 "006": dict(tipo="homicidio", lug="Taller de motocicletas, parte alta de la col. Vicente Guerrero, carretera vieja a La Unión, Zihuatanejo (resumen)", cuando="Lun 30-nov · ~15:00, ~15:30 o ~17:30 (resumen, contradicho)", vic="<b>1 hombre muerto</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="Disparos dentro del taller (titular)", armas="Arma de fuego; calibre no publicado", aut="Corporaciones estatales, federales y militares; peritos de la FGE (resumen)", rsv="día y hora por resumen"),
 "007": dict(tipo="agresion", lug="Calzada Coltongo o Calzada Vallejo (contradicho), col. Coltongo, Azcapotzalco (resumen)", cuando="Lun 30-nov · tarde (resumen)", vic="<b>1 hombre herido</b>, 43 (SSC) o 41 años (resumen, contradicho), bala en la pierna", agr="<b>2 en una motocicleta</b>; huyeron (resumen) · <b>0 detenidos</b>", modus="<b>Intento de asalto</b> mientras descargaba tarimas de un tráiler (resumen)", armas="Arma de fuego; calibre no publicado", aut="FGJCDMX (carpeta de oficio por robo calificado) · SSC", rsv="hora por resumen"),
 "008": dict(tipo="autoridad", lug="Calle Burgos casi esquina Bilbao, col. Vista Hermosa, León (resumen)", cuando="Lun 30-nov · poco después de las 14:00 (resumen): <b>hora frente a la apertura de las 14:20 no fijada</b>", vic="<b>1 adolescente herido</b> (titular); edad no fijada", agr="Repelidos por los agentes (AM, resumen) o escaparon (Headtopics, resumen); <b>dos o cuatro motocicletas</b> abandonadas (resumen, contradicho)", modus="Agresión a balazos contra <b>agentes ministeriales en una diligencia</b> (titular y resumen)", armas="Arma de fuego; calibre no publicado", aut="Fiscalía de Guanajuato (agentes ministeriales)", rsv="hora no fijada; condición del adolescente"),
 "009": dict(tipo="detencion", lug="Punto de revisión de Huixtla, Aduana de Ciudad Hidalgo, Chiapas", cuando="Comunicado lun 30-nov · 15:14 · día de la revisión no publicado", vic="—", agr="<b>1 detenido</b>, conductor del tractocamión (comunicado)", modus="<b>400 paquetes de cocaína</b> ocultos en un cargamento de plátanos en caja refrigerada; detectados con rayos X", armas="—", aut="ANAM · GN · FGR · SSPC", rsv="día de la revisión no publicado"),
 "011": dict(tipo="homicidio", lug="Calle 300 y calle 11, Corerepe, Guasave (resumen); lugar contradicho", cuando="Lun 30-nov · mañana (resumen): <b>probable ventana de ARGOS 161</b>", vic="<b>3 hombres muertos</b> (titular): <b>2 víctimas</b> y el presunto agresor (resumen)", agr="Un hombre; disparó contra los agentes y murió por disparo propio (Noroeste) o tras persecución (Sinaloa Hoy), resumen · <b>0 detenidos</b>", modus="<b>Ataque armado y persecución</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="Fiscalía de Sinaloa · GN (resumen)", rsv="hora y saldo del agresor"),
 "012": dict(tipo="agresion", lug="Fracc. Hacienda del Valle, Culiacán", cuando="Lun 30-nov · poco antes de las 22:00 hora de Sinaloa, ~23:00 CDMX (resumen)", vic="<b>2 hombres heridos</b>, 36 y 47 años (titular; edades por resumen)", agr="No identificados · <b>0 detenidos</b>", modus="Ataque a balazos contra los ocupantes de una camioneta (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="día y hora por resumen"),
 "010": dict(tipo="detencion", lug="Col. Las Américas II, Iguala", cuando="Comunicado lun 30-nov · 14:54 · día de la captura no publicado", vic="Chofer del transporte público asesinado el 12-nov al conducir su unidad (comunicado)", agr="<b>2 detenidos</b> por orden de aprehensión (homicidio calificado); un tercer agresor no detenido", modus="Tres hombres en dos motocicletas interceptan la unidad y disparan (comunicado)", armas="Arma de fuego", aut="FGE Guerrero · Defensa · GN · SSP Guerrero", rsv="día de la captura no publicado"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

SEN = [
 dict(id="ARG-162-SEN-001", fis="FGE Oaxaca · boletín «2,029» del 1-dic 08:01 (leído)", ent="Oaxaca · San Francisco Telixtlahuaca (Valles Centrales)", delito="Violación tumultuaria agravada contra una adolescente de 13 años (hechos del 12-jun-2023)", n=1, pena="26 años", multa="150,423 pesos", rep="ordenada; monto en ejecución de sentencia", tipo="Sentencia condenatoria · Vicefiscalía de Control Regional", firme="no informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (1, 1)

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []
for r in R:
    r["color"] = "rec"; r["impacto"] = "grande" if r["col_orig"] == "rojo" else "mediano"

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
ARM = []
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = []

TOT = [sum(a["c"][i] for a in ARM if a["integra"]) for i in range(10)]
ARMAS = TOT[0] + TOT[1] + TOT[2]
ND = [True] * 10 if not any(a["integra"] for a in ARM) else [all(i in a.get("nd", []) for a in ARM if a["integra"]) for i in range(10)]
def tv(i, f=str): return "n/d" if ND[i] else f(TOT[i])
cnt = {k: sum(1 for e in E if e["color"] == k) for k in ("rojo", "amarillo", "verde")}
cnt_rec = {k: sum(1 for r in R if r["col_orig"] == k) for k in ("rojo", "amarillo", "verde")}
ENT = sorted(set(e["estado"] for e in E))
MU = sum(e["mu"] for e in E); HE = sum(e["he"] for e in E); CU = sum(e["cu"] for e in E)
NFR = sum(1 for e in E if "FRONTERA DE VENTANA" in e["hecho"])
NAP = sum(1 for e in E if "DÍA DE APERTURA" in e["hecho"])
NRET = sum(1 for e in E if "SE RETIRA DE ESTE TOTAL" in e["hecho"])
HORAS = 46 + 17 / 60
DENS = f"{len(E) / HORAS:.2f}".replace(".", ",")
RPH = f"{cnt['rojo'] / HORAS:.2f}".replace(".", ",")
ENT_ROJO = sorted(set(e["estado"] for e in E if e["color"] == "rojo"))
RREG = {g: sum(1 for e in E if e["color"] == "rojo" and e["region"] == g) for g in ("Noroeste", "Noreste", "Occidente", "Centro", "Golfo", "Sureste")}
assert TOT == [0] * 10 and ARMAS == 0 and all(ND), (TOT, ND)
assert cnt == {"rojo": 3, "amarillo": 7, "verde": 2}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (7, 11, 0), (MU, HE, CU)
assert DENS == "0,67" and RPH == "0,17", (DENS, RPH)
assert (NAP, NFR, NRET) == (3, 2, 4), (NAP, NFR, NRET)
assert len(ENT) == 5 and len(ENT_ROJO) == 3, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 1, "Noreste": 0, "Occidente": 1, "Centro": 0, "Golfo": 0, "Sureste": 1}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-162-{i+1:03d}" for i in range(len(E))]
for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-11-30" <= x["fecha"] <= "2026-12-01", x["id"]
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
 "hechos": '<path d="M8 6h13M8 12h13M8 18h13M3 6h1M3 12h1M3 18h1"/>',
 "muertos": '<path d="M12 3v18M7 8h10"/>',
 "heridos": '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
 "cuerpos": '<path d="M6 21V10a6 6 0 0 1 12 0v11M4 21h16M12 9v5M10 11h4"/>',
 "recup": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5"/>',
 "entidades": '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2"/>',
 "detenidos": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "sentencia": '<path d="M5 21h14M12 3v14M6 8l6-5 6 5M4 13l2-5 2 5a2 2 0 0 1-4 0zM16 13l2-5 2 5a2 2 0 0 1-4 0z"/>',
}
def svg(k, w=14):
    return f'<svg class="ico" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-2px;flex:none;">{_P[k]}</svg>'
TIPO_TXT = {"homicidio": "Homicidio", "autoridad": "Agresión a autoridad", "hallazgo": "Hallazgo de cuerpos", "agresion": "Agresión armada", "detencion": "Detención", "rescate": "Localización de víctimas"}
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
    if "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 08:11 del 1, pasa a ARGOS 162")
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
head = head.replace("<title>ARGOS 162 — Reporte Nacional de Seguridad — 2026-12-01</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE GUANAJUATO EL INFORME BALÍSTICO Y EL SALDO OFICIAL DE LESIONADOS DE LOS CASOS</b> ARG-162-001 Y -002.
      <br><b>2. SOLICITE A LA FISCALÍA DE GUERRERO EL PERITAJE DE LOS ARTEFACTOS LANZADOS DESDE DRONES Y LA FECHA OFICIAL DEL ATAQUE</b> (ARG-162-003).
      <br><b>3. SOLICITE A LA FISCALÍA DE GUANAJUATO EL PARTE CON HORA OFICIAL DE LA AGRESIÓN A SUS AGENTES Y LA CONDICIÓN DEL ADOLESCENTE HERIDO</b> (ARG-162-008).
      <br><b>4. SOLICITE A LA ANAM Y A LA FGR EL ORIGEN, LA RUTA Y EL DESTINO DECLARADOS DEL CARGAMENTO</b> ARG-162-009.
      <br><b>5. SOLICITE A LA FISCALÍA DE SINALOA LAS LÍNEAS DE INVESTIGACIÓN DE LOS HOMICIDIOS</b> ARG-162-004 Y -005.
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-11-30", "2026-12-01")}
assert DIA == {"2026-11-30": 11, "2026-12-01": 1}, DIA
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "homicidio múltiple · víctimas múltiples · explosivos"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "homicidio único, agresión"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "aduana y orden de aprehensión"),
 ptile("muertos", "Muertos por agresión", MU, "cálculo propio"),
 ptile("heridos", "Heridos", HE, "cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "sin causa oficial"),
 ptile("armas", "Armas aseguradas", "n/d", "sin cifra de autoridad en la ventana"),
 ptile("detenidos", "Detenidos", 3, "Huixtla 1 · Iguala 2 (comunicados)"),
 ptile("sentencia", "Sentencias", NSEN, f"{NPERS} persona · Oaxaca"),
 ptile("recup", "Recuperaciones", len(R), "ventana de 161"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>30-nov 14:20 → 1-dic 08:11 CDMX</b> (<b>{DUR}</b>) · lun 30 (desde 14:20; 9 h 40) · mar 1 (hasta 08:11; 8 h 11) · <b>{len(E)} hechos propios</b> en <b>{len(ENT)} entidades</b> ·
    <b>densidad {DENS} hechos/hora</b> · por fecha asignada (verdes por publicación): lun 30 <b>{DIA["2026-11-30"]}</b> · mar 1 <b>{DIA["2026-12-01"]}</b>; duración, densidad y reparto, <b>cálculo propio</b> · <b>ninguna recuperación de la ventana de ARGOS 161</b>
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
    <b>Detenidos</b>: cifra de los dos comunicados leídos · <b>cuerpos</b>: sin causa de muerte informada por autoridad
    <br><code>BALANCES, NO SE INTEGRAN</code>: Mazatlán, 98 asesinatos en noviembre (Meganoticias) · Michoacán, «Cierra noviembre con casi 80 homicidios, gobierno reporta 53» (Respuesta, 30-nov).
    <br><b>Vistos, fuera de totales</b>: <b>Culiacán, col. Loma de Rodriguera</b>, 1 hombre muerto la noche del 30 (Los Noticieristas 2026/11/30, «cerca de Unidad Médica»; identidad con el caso de Loma de Rodriguera {RES}) · <b>Mazatlán, basurón municipal</b>, hombre sin vida en descomposición (Línea Directa 2026-11-30; causa no informada) · <b>Ajuchitlán del Progreso, Gro., El Rinconcito</b>, explosivos contra viviendas (El Universal; sin día fijado) · <b>Monterrey, col. Reforma Urbana</b>, detenido por un homicidio del domingo 29 (MVS 2026/12/1; sin hora) · <b>Coatzacoalcos</b>, exaspirante a la alcaldía detenido por orden por pederastia (Imagen del Golfo 2026/11/30; sin hora) · <b>Ventana de 161</b>: CDMX, bar de la calle Tacuba, 1 muerto la mañana del 30 ({RES}; 🟡) · Tijuana, col. Libertad, mujer asesinada el domingo 29 a las 23:40 hora de BC ({RES}).
    <br><code>FE DE ERRATAS — ARGOS 161</code>: <b>Gabriel Leyva (ARG-161-016)</b>: el herido murió en el hospital (Noroeste: «Muere en hospital hombre atacado a balazos en la colonia Gabriel Leyva, en Mazatlán»; ataque a las 21:00 y deceso a las 22:00 del 28, hora de Sinaloa, {RES}; Línea Directa 2026-11-29 reporta un pescador baleado muerto en la unidad médica, identidad con este caso no probada): saldo de 161, 8 → 9 muertos y 7 → 6 heridos (cálculo propio); la ficha pasa a homicidio 🟡 sin cambio de color · <b>Texhuacán (ARG-161-014)</b>: se resuelve el día publicado como contradicho («dom 29 ~20:15 o lun 30»): domingo 29 a las 20:15 en Córdoba (un medio, {RES}); sin efecto en totales.
    <br><b>Seguimiento, fuera del semáforo</b>: <b>Peribán (ARG-161-005)</b>: una víctima identificada como presunto mando del Cártel de Los Reyes por fuentes gubernamentales citadas por La Jornada 2026/11/30 (sin comunicado); municipio, Peribán o Los Reyes, contradicho · <b>Culiacán, Montebello (ARG-160-009 y -012)</b>: orden de aprehensión por tentativa de homicidio contra policías cumplida al detenido herido del 27-nov, al salir del hospital (Línea Directa 2026-11-30) · <b>Zapopan, feminicidio de una influencer</b>: audiencia de vinculación del detenido en Uruapan fijada para el 2-dic a las 15:30 ({RES}) · <b>San Marcos, Mazatlán (ARG-161-017 y -018)</b>: ningún titular fija la hora («alrededor de las 13:30», {RES}, huso no determinado); se mantienen en 161; los agentes realizaban diligencias de la Vicefiscalía Zona Sur ({RES}).
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-162-{i:03d}"]) for i in (1, 11, 3, 2, 8))
co2 = "\n".join(ficha(byid[f"ARG-162-{i:03d}"]) for i in (4, 12, 5, 6, 7, 9, 10))
assert sorted(re.findall(r'id="(ARG-162-0\d\d)"', co1 + co2)) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
tiles = "\n".join([
 tile(0, "Armas cortas", tv(0), "sin cifra de autoridad"),
 tile(1, "Armas largas", tv(1), "sin cifra de autoridad"),
 tile(2, "Sin categoría", tv(2), "—"),
 tile(3, "Cartuchos", tv(4, fmt), "—"),
 tile(4, "Cargadores", tv(5), "—"),
 tile(5, "Granadas", tv(6), "ninguna publicada"),
 tile(6, "AEI", tv(7), "explosivos lanzados en Tecpan: no asegurados"),
 tile(7, "Explosivos", tv(8), "ninguno asegurado"),
 tile(8, "Armamento especial", tv(3), "drones de Tecpan: no asegurados"),
 tile(9, "Detenidos", tv(9), "en eventos con aseguramiento de armas"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code> · ninguna autoridad publicó en la ventana un aseguramiento de armas con cifra · <b>Total nacional del corte</b>: en la página de panorama.
  </p>
  <div class="conteo">
{tiles}
  </div>

  <div class="panel" style="margin-top:8px;">
    <div class="panel-title"><span>MAPA DE ASEGURAMIENTOS — SEMÁFORO ARGOS</span><span>GIS POR ENTIDAD</span></div>
    <div class="map-box" id="argos-map-arm"></div>
    <div class="map-caption">Sin aseguramientos de armas con cifra de autoridad en la ventana.</div>
  </div>
'''
arm2 = f'''  <div class="section-head" style="margin-top:10px;">REPORTADO POR MEDIOS — NO SE SUMA AL TOTAL</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Ficha</th><th>Entidad · Municipio</th><th>Cifra publicada</th><th>Quién la publica</th></tr></thead>
    <tbody>
      <tr><td colspan="4"><code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ningún medio publicó en la ventana un aseguramiento de armas con cifra y día de la ventana.</td></tr>
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <br><b>BOLETÍN FEDERAL</b>: __FED17__.
    <br><code>NO INTEGRADOS</code>: <b>Peribán y Buenavista, Mich.</b>, SSP Michoacán: 20 y 10 armas en dos comunicados del 25 y 26-nov (por resumen; portal con error 500): anteriores a la ventana; posible cifra de ARG-158-013 · Ocozocoautla y Guadalupe Victoria: ya consignados por ARGOS 161, sin novedad.
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
sent = f'''  <div class="conteo">
    <div class="tile">{svg("sentencia", 22)}<span class="lbl">Sentencias condenatorias</span><span class="num">{NSEN}</span><span class="sub">comunicado leído</span></div>
    <div class="tile">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">violación tumultuaria agravada</span></div>
    <div class="tile">{svg("cuando", 22)}<span class="lbl">Pena acumulada</span><span class="num">26 años</span><span class="sub">una persona</span></div>
    <div class="tile cero">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">n/d</span><span class="sub">ordenada, monto en ejecución</span></div>
    <div class="tile">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">1</span><span class="sub">Oaxaca</span></div>
  </div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">ARG-162-SEN-001: publicada el martes 1-dic a las 08:01, dentro de la ventana (hora del portal) · numeración «2,029» como la publica la fiscalía (la serie va en 3,028) · fecha de la sentencia no publicada · nombre del sentenciado: no se reproduce.</p>
''' + f'''  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Tabasco</b><br>Villahermosa</td><td>Masacre del antro D'Bar (24-nov-2024): homicidio calificado en pandilla, 6 víctimas (El Universal: «Condenan a 121 años de prisión a implicado en masacre del antro DBAR en Tabasco»)</td><td>121 años, por titular; 6 meses más, 60 años efectivos y reparación de 2,180,626 pesos, {RES}</td><td>Poder Judicial de Tabasco (citado por medios)</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · Diario de Tabasco 2026/11/30 (publicación) · fallo del 28-nov {RES} · <code>PENA COMPUESTA — REQUIERE REVISIÓN JURÍDICA</code> · portal de la fiscalía sin respuesta</td><td>Bajo</td></tr>
      <tr><td colspan="6"><b>Ya consignadas por ARGOS 161, siguen sin comunicado leído</b>: Magdalena de Kino, 25 años a cada uno de 2 (El Imparcial 2026/11/30; firmeza por medios) · General Terán, NL, 8 años, FGR (MVS 2026/11/30) · Chicoloapan, 35 años a 4 (El Portal de Chicoloapan 2026/11/30) y Metepec, 40 años (El Monitor del Estado de México 2026/11/30), FGJEM: ahora con ruta del 30, sin hora · <b>Fuera de ventana</b>: SLP, FGR, 4 años a 2 (Potosinoticias 2026/11/29) · Cajeme, FGR, 7 sentenciados, 14 años 6 meses y 17 años (El Heraldo de SLP 2026/11/29) · Campeche, 39 años (PorEsto 2026/11/26).</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, por búsqueda dirigida; <code>fgr.org.mx</code> sin lectura directa (certificado TLS no verificable)</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>26 de 32</b>; lectura directa del portal: Oaxaca, Guerrero, Yucatán, CDMX y Coahuila</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Oaxaca, boletín del 1-dic, <b>leído en el portal</b></td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code></td><td><b>4</b>: Guerrero, Yucatán, CDMX (listados leídos; ninguna sentencia en la ventana) · Coahuila (último boletín de agosto)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>21</b> fiscalías estatales</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>6</b>: BC, BCS, Chih, Sin · Son (dominio sin páginas) · Camp (dominio hallado, <code>fgecam.campeche.gob.mx</code>, sin páginas ni respuesta)</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Semar, Defensa, GN), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>fgjcdmx.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code>, <code>pgjebcs.gob.mx</code>, <code>fiscalia.jalisco.gob.mx</code>, <code>fgjtlaxcala.gob.mx</code>, <code>fiscalia-aguascalientes.gob.mx</code>, <code>procuraduria.hidalgo.gob.mx</code>, <code>seguridad.slp.gob.mx</code>, <code>ssp.yucatan.gob.mx</code> · <b>sin respuesta</b> (000, 403, 404, 500 o filtro anti-bot): <code>fgr.org.mx</code>, <code>fgjtam.gob.mx</code>, <code>fiscaliasinaloa.mx</code>, <code>fiscalianl.gob.mx</code>, <code>fiscalia.sonora.gob.mx</code>, <code>fiscalia.chihuahua.gob.mx</code>, <code>fiscalia.durango.gob.mx</code>, <code>fgebc.gob.mx</code>, <code>fiscaliaveracruz.gob.mx</code>, <code>veracruz.gob.mx</code>, <code>fiscaliatabasco.gob.mx</code> (listado), <code>fgeqroo.gob.mx</code>, <code>fge.chiapas.gob.mx</code>, <code>fiscaliamichoacan.gob.mx</code>, <code>ssp.michoacan.gob.mx</code>, <code>fgjem.edomex.gob.mx</code>, <code>fiscalia.puebla.gob.mx</code>, <code>fiscaliamorelos.gob.mx</code>, <code>fiscaliaslp.gob.mx</code>, <code>fiscaliazacatecas.gob.mx</code>, <code>fgenay.gob.mx</code>, <code>fgeguanajuato.gob.mx</code>, <code>fiscaliageneralqro.gob.mx</code>, <code>fgecam.campeche.gob.mx</code>, <code>gabinetedeseguridad.gob.mx</code>: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: <b>consulta propia</b> en 21 entidades; solo consulta amplia en 11 —BCS, Son, Dgo · Mor, Tlax, Hgo, Qro · Ver, Tab, Camp · Jal (parcial)— · <b>armamento: 20 de 32 por dominio oficial</b> más el boletín federal · <code>NO REVISADA</code> por dominio (12): BCS, Son, Sin · Coah · Edomex, Pue, Mor, Tlax, Hgo, Qro · Oax, Gro</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 3 fichas y 1 sentencia, sin dos medios nacionales y un regional en ninguna</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Alto impacto</b> en Guanajuato, Sinaloa y Guerrero (ARG-162-001, -011 y -003).
      <br><b>2.</b> <b>El uso de explosivos lanzados desde drones contra población civil</b> (-003) es el factor de riesgo de mayor peso del corte: repite en la sierra de la Costa Grande el patrón de ARG-126-REC-008 (sierra de Zihuatanejo, octubre).
      <br><b>3.</b> <b>Violencia operativa</b> en Sinaloa, Guanajuato, Guerrero y Ciudad de México: homicidios únicos y agresiones con heridos (-002, -004 a -008, -012).
      <br><b>4.</b> <b>Respuesta institucional</b>: aseguramiento aduanero de cocaína y orden de aprehensión por homicidio, ambos con comunicado leído (-009, -010); sin aseguramiento de armas con cifra de autoridad.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES SIN MÁS CON LOS DE OTRAS EDICIONES: VENTANA DE 17 H 51 MIN FRENTE A 45 H 23 MIN DE ARGOS 161; TRES HECHOS DE APERTURA SIN HORA Y UNO CON EL DÍA SOLO POR RESUMEN, LOS CUATRO CON CLÁUSULA DE RETIRO (DOS ROJOS); UNO DEL DÍA DE CIERRE SIN HORA. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. DRONES CON EXPLOSIVOS CONTRA COMUNIDADES SERRANAS DE GUERRERO</b> (ARG-162-003): artefactos artesanales lanzados durante más de una hora contra una vivienda donde pernoctaba un defensor; en El Rinconcito, Ajuchitlán, se denunció un ataque similar sin día fijado; vínculo no acreditado. Línea: <b>solicitar a la FGE Guerrero el registro de ataques con drones en la Sierra y Tierra Caliente</b>.
      <br><b>2. TALLERES COMO ESCENARIO DE EJECUCIÓN</b> (ARG-162-001 y -006): un taller mecánico en Salamanca y un taller de motocicletas en Zihuatanejo, atacados la tarde del lunes 30 con un muerto en cada uno; vínculo no acreditado. Línea: <b>solicitar a las fiscalías de Guanajuato y Guerrero la relación de las víctimas con el negocio y su giro real</b>.
      <br><b>3. MENORES DE EDAD ENTRE LAS VÍCTIMAS</b> (ARG-162-001, -004 y -008): una menor herida en Salamanca, un adolescente muerto en Mazatlán y otro herido en León. Línea: <b>solicitar a las fiscalías la condición de cada menor: víctima ajena o participante</b>.
      <br><b>4. COCAÍNA EN CARGA PERECEDERA POR LA FRONTERA SUR</b> (ARG-162-009): 400 kg ocultos entre plátanos en caja refrigerada, detectados con rayos X en Huixtla. Línea: <b>vigilar el ingreso de carga refrigerada de origen centroamericano por los puntos de revisión de Chiapas</b>.
      <br><b>5. BRECHA ENTRE EL DELITO Y LA RESPUESTA JUDICIAL</b> (ARG-162-010 y ARG-162-SEN-001): orden de aprehensión cumplida 18 días después de un homicidio en Iguala; sentencia de 26 años en Oaxaca por hechos de junio de 2023. Línea: <b>vigilar el tiempo entre hecho, captura y condena en los casos de alto impacto de este corte</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>gabinetedeseguridad.gob.mx</b> — filtro anti-bot; cifras preliminares de homicidio no extraídas · <b>SESNSP e INEGI</b>: <code>NO REVISADOS</code> en esta edición.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "ningún boletín de «acciones relevantes» posterior al agregado del 27, 28 y 29-nov (publicado el 30 a las 10:59, ventana de 161), en el listado de <code>gob.mx/sspc</code> leído a las 08:16 del 1-dic · comunicado de la aduana de Ciudad Hidalgo, 30-nov 15:14 (ARG-162-009) · Semar: sin comunicado operativo (1-dic 05:59, AICM) · Defensa: último comunicado del 28-nov · Guardia Nacional: último comunicado del 25-nov")
arm2 = arm2.replace("__FED17__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO: SALAMANCA, COREREPE Y SIERRA DE TECPAN · GUANAJUATO: LEÓN (DOS HECHOS)", co1)
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA Y ACCIONES INSTITUCIONALES: MAZATLÁN, CULIACÁN (DOS), ZIHUATANEJO, AZCAPOTZALCO, HUIXTLA E IGUALA", co2)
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
# la ventana de 163 toca tres fechas de calendario (1, 2 y 3-dic); la plantilla de 162 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1, "plantilla de 162 con WINDOW_DAYS = 2"
script = script.replace("WINDOW_DAYS = 2;", "WINDOW_DAYS = 3;")
assert script.count("WINDOW_DAYS = 3;") == 1 and "WINDOW_DAYS = 2;" not in script
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
