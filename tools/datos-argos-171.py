# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 171.
Uso: python3 tools/datos-argos-171.py reports/argos-2026-12-12.html reports/argos-2026-12-13.html
Ventana: sáb 12-dic 08:36 → dom 13-dic 09:17 CDMX (24 h 41 min; sáb 12 · dom 13). Archivo: argos-2026-12-13.html.
La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM) desde la primera vuelta."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "171", "2026-12-13", "09:17"
CONSULTA = "2026-12-13, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "24 h 41 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 08:36 DEL 12, ES DE LA VENTANA DE ARGOS 170 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 08:36 DEL 12, ARGOS 170, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 08:36 DEL 12, SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
DEFT = "gob.mx/defensa, comunicado sobre la detención de un jefe regional del CJNG en Tecámac, 12-dic 15:12 (leído)"
DEFA = "gob.mx/defensa, comunicado sobre la detención de cuatro integrantes de «Gente del Miguelito» en Arteaga, 12-dic 19:44 (leído)"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None):
    return dict(id=f"ARG-171-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=0, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

E = [
 # ======================= ROJOS
 ev(1, "rojo", "MX-VER", "Golfo", "Veracruz", "Oteapan (bar «El Bienestar»)", "2026-12-12",
    "noche del sábado 12 (solo por resumen); publicado el domingo 13, por ruta", "SÁB 12-DIC, NOCHE", "sábado 12-dic, noche, solo por resumen; publicado el 13 por ruta",
    "VERACRUZ · OTEAPAN — ATAQUE ARMADO EN EL BAR «EL BIENESTAR»: DOS MUERTOS Y DOS LESIONADOS",
    "Oteapan · <code>BAR «EL BIENESTAR»</code>, barrio Zapotal (Diario del Istmo) o barrio Hueyapan (Milenio) " + PR + " · noche del sábado 12-DIC " + PR + " · Diario del Istmo 20261213: «Asesinan a dos hombres y lesionan a dos clientes en ataque armado en bar de Oteapan»; Milenio: «Ataque armado en bar de Oteapan, Veracruz, deja dos muertos» · <b>2 hombres muertos y 2 lesionados</b>, por titular (🔴 homicidio múltiple) · al menos tres hombres armados " + PR + " · " + NOD,
    "<b>2 muertos y 2 lesionados</b> en un bar", ["Diario del Istmo (20261213)"], N=1, R=4, mu=2, he=2, hk=30, impacto="grande",
    nac="Milenio", campo="hora no publicada; barrio contradicho; ninguna fuente institucional",
    desl="Sin ficha previa en Oteapan. La Nigua («…deja un muerto y dos heridos», sin fecha en la ruta): cifra discrepante; tres titulares dan dos muertos. El Piñero y Alcalá Noticias, sin fecha en la ruta: mismo hecho."),
 ev(2, "rojo", "MX-GRO", "Sureste", "Guerrero", "Acapulco (bulevar Lázaro Cárdenas)", "2026-12-12",
    "sábado 12, por titular (festejos guadalupanos); ~19:35–20:00 (solo por resumen)", "SÁB 12-DIC, POR TITULAR", "sábado 12-dic por titular (festejos guadalupanos); ninguna ruta con fecha",
    "GUERRERO · ACAPULCO — ATACAN A BALAZOS UNA CAMIONETA: TRES MUJERES MUERTAS Y UN HOMBRE HERIDO (TITULARES SIN FECHA EN LA RUTA)",
    "Acapulco · <code>BULEVAR LÁZARO CÁRDENAS</code>, col. La Máquina (Uno TV) o col. El Rastro (Quadratín) " + PR + " · sábado 12-DIC por titular: «En plenos festejos guadalupanos reportan un ataque a una camioneta en Acapulco» (Interacción Noticias); «…acribillan tres mujeres durante festejos guadalupanos en Acapulco» (Diario de México) · ~19:35–20:00 " + PR + " · " + AP + " · " + RET + " · <code>NINGUNA RUTA CON FECHA</code> · <b>3 mujeres muertas y 1 hombre herido</b>, por titular (Milenio, Uno TV, Quadratín, El Sur) (🔴 homicidio múltiple) · " + NOD,
    "<b>3 mujeres muertas y 1 herido</b> en una camioneta", [], N=3, R=5, mu=3, he=1, hk=31, impacto="grande",
    nac="Milenio · Uno TV · Diario de México", campo="ninguna ruta con fecha: día por titular; año y hora solo por resumen; FGE Guerrero sin comunicado",
    desl="Sin ficha previa (grep: La Máquina, El Rastro, La Sabana). Vehículo: Nissan Frontier o Toyota (resumen). Quinta Fuerza («…tres mujeres y un hombre en bar de Acapulco», sin fecha): otra versión u otro hecho, no se usa. API de la FGE Guerrero: sin comunicado del hecho."),
 ev(3, "rojo", "MX-QUE", "Centro", "Querétaro", "Corregidora (Camino a Villalba, El Romeral)", "2026-12-12",
    "noche del sábado 12 (solo por resumen); publicado el domingo 13, por ruta", "SÁB 12-DIC, NOCHE", "sábado 12-dic, noche, solo por resumen; publicado el 13 por ruta",
    "QUERÉTARO · CORREGIDORA — ATACAN A BALAZOS A UNA PAREJA EN CAMINO A VILLALBA: MUERE EL HOMBRE, LA MUJER QUEDA HERIDA",
    "Corregidora · <code>CAMINO A VILLALBA, EL ROMERAL</code> (col. San Ángel según la SSP municipal) " + PR + " · noche del sábado 12-DIC " + PR + " · Expreso Querétaro 2026/12/13: «Agreden con arma de fuego a una pareja en Corregidora»; El Universal Querétaro: «Agresión con arma de fuego en Corregidora deja a un hombre sin vida y a una mujer herida» · <b>1 hombre muerto y 1 mujer herida</b>, por titular (🔴 víctimas múltiples) · un agresor que llegó en un vehículo " + PR + " · " + NOD,
    "<b>1 muerto y 1 herida</b>: pareja atacada en un camino", ["Expreso Querétaro (2026/12/13)"], R=2, mu=1, he=1, hk=26, impacto="mediano",
    campo="hora no publicada; ninguna fuente institucional", desl="Sin ficha previa (grep: Romeral, Villalba). El Universal Querétaro, sin fecha en la ruta: mismo hecho."),
 ev(4, "rojo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (col. Josefa Ortiz de Domínguez)", "2026-12-13",
    "domingo 13, por ruta; poco antes de la 01:00 hora de Sinaloa, ~02:00 CDMX (solo por resumen)", "DOM 13-DIC, POR RUTA", "domingo 13-dic, por ruta; hora solo por resumen",
    "SINALOA · CULIACÁN — ATAQUE ARMADO EN UN CONVIVIO DE CHOFERES EN LA COLONIA JOSEFA ORTIZ: UN MUERTO Y UN HERIDO GRAVE",
    "Culiacán · <code>COL. JOSEFA ORTIZ DE DOMÍNGUEZ</code>, av. Alberto Terrones " + PR + " · domingo 13-DIC, por ruta (Línea Directa 2026-12-13: «Ataque armado en convivio deja un muerto y un herido en la Josefa Ortiz, Culiacán»; Luz Noticias 2026-12-13: «Un transportista muerto y otro grave tras ataque armado…»; Los Noticieristas 2026/12/13) · poco antes de la 01:00 hora local " + PR + " · <b>1 hombre muerto y 1 herido grave</b>, por titular (🔴 víctimas múltiples) · " + NOD,
    "<b>1 muerto y 1 herido grave</b> en un convivio", ["Línea Directa (2026-12-13)", "Luz Noticias (2026-12-13)"], R=3, mu=1, he=1, hk=25, impacto="mediano",
    campo="hora solo por resumen; ninguna fuente institucional", desl="Sin ficha previa (grep: Josefa Ortiz)."),
 ev(5, "rojo", "MX-CHH", "Noroeste", "Chihuahua", "Cuauhtémoc (bulevar Fernando Baeza y calle 52)", "2026-12-12",
    "sábado 12, por ruta; noche (solo por resumen)", "SÁB 12-DIC, POR RUTA", "sábado 12-dic, por ruta; hora solo por resumen",
    "CHIHUAHUA · CUAUHTÉMOC — ATAQUE ARMADO EN UNA PLAZA COMERCIAL: UN MUERTO Y UNA LESIONADA",
    "Cuauhtémoc · <code>PLAZA COMERCIAL, BULEVAR FERNANDO BAEZA Y CALLE 52</code> " + PR + " · sábado 12-DIC, por ruta (El Diario de Chihuahua 2026/dec/12 y El Diario del Noroeste 2026/dec/12: «Video: Un muerto y lesionada en ataque armado en Cuauhtémoc») · noche " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto y 1 lesionada</b>, por titular (🔴 víctimas múltiples) · " + NOD,
    "<b>1 muerto y 1 lesionada</b> en una plaza comercial", ["El Diario de Chihuahua (2026/dec/12)", "El Diario del Noroeste (2026/dec/12)"], R=2, mu=1, he=1, hk=24, impacto="mediano", conf="★★☆☆☆",
    campo="un solo grupo editorial; datos preliminares", desl="FUENTE ÚNICA: las dos rutas son del mismo grupo editorial. Tiempo («Ataque armado en Cuauhtémoc; dos muertos y una lesionada», sin fecha en la ruta): cifra distinta, posible otro hecho; no se usa. Sin ficha previa (grep: Fernando Baeza)."),
 # ======================= AMARILLOS
 ev(6, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Sánchez Celis)", "2026-12-12",
    "sábado 12, por ruta; ~18:00 (solo por resumen)", "SÁB 12-DIC, POR RUTA", "sábado 12-dic, por ruta; hora solo por resumen",
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN ADULTO MAYOR DENTRO DE UNA VIVIENDA EN LA COLONIA SÁNCHEZ CELIS",
    "Mazatlán · <code>COL. SÁNCHEZ CELIS</code>, calle Pachuca " + PR + " · sábado 12-DIC, por ruta (Línea Directa 2026-12-12: «Hombre de la tercera edad es asesinado en un domicilio de la colonia Sánchez Celis en Mazatlán»; Los Noticieristas 2026/12/12: «Matan a adulto mayor en la colonia Sánchez Celis de Mazatlán») · ~18:00 " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, adulto mayor, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b>, adulto mayor, en una vivienda", ["Línea Directa (2026-12-12)", "Los Noticieristas (2026/12/12)"], R=4, mu=1, hk=14,
    desl="Sin ficha previa (grep: Sánchez Celis). Noroeste y Sinaloa Hoy, sin fecha en la ruta: mismo hecho."),
 ev(7, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Pradera Dorada 5)", "2026-12-12",
    "sábado 12, por ruta; hora no fijada", "SÁB 12-DIC, POR RUTA", "sábado 12-dic, por ruta; hora no fijada",
    "SINALOA · MAZATLÁN — ASESINAN A UNA MUJER AFUERA DE SU CASA EN LA COLONIA PRADERA DORADA",
    "Mazatlán · <code>COL. PRADERA DORADA 5</code> · sábado 12-DIC, por ruta (Línea Directa 2026-12-12: «Asesinan a mujer que se encontraba afuera de su casa en la colonia Pradera Dorada 5 en Mazatlán»); Sinaloa en Línea: «Ataques armados en Mazatlán el sábado: matan a un adulto mayor y a una mujer» (titular sin fecha en la ruta) · " + AP + " · " + RET + " · <b>1 mujer muerta</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerta</b>, mujer, frente a su casa", ["Línea Directa (2026-12-12)"], R=2, mu=1, hk=13,
    campo="una sola fuente fechada; hora no fijada", desl="Sin ficha previa (grep: Pradera Dorada)."),
 ev(8, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Francisco I. Madero)", "2026-12-12",
    "sábado 12, por ruta; hora no fijada", "SÁB 12-DIC, POR RUTA", "sábado 12-dic, por ruta; hora no fijada",
    "SINALOA · MAZATLÁN — BALEAN A UN HOMBRE MIENTRAS CARGABA GASOLINA A UNA MOTOCICLETA",
    "Mazatlán · <code>COL. FRANCISCO I. MADERO</code>, carretera México 15 " + PR + " · sábado 12-DIC, por ruta (Los Noticieristas 2026/12/12: «Balean a un hombre mientras cargaba gasolina a una moto en Mazatlán»); Quadratín Sinaloa: «Deja ataque hombre herido en Mazatlán» (sin fecha en la ruta) · " + AP + " · " + RET + " · <b>1 hombre herido</b>, por titular (🟡 agresión armada focalizada) · agresores en otra motocicleta " + PR + " · " + NOD,
    "<b>1 herido</b> en una gasolinera", ["Los Noticieristas (2026/12/12)"], R=2, he=1, hk=9,
    campo="una sola fuente fechada; estado del herido no publicado", desl="ARG-167-ARM-001 (misma colonia, 6-dic): otro hecho."),
 ev(9, "amarillo", "MX-BCN", "Noroeste", "Baja California", "Tijuana (calle Miguel Torruco)", "2026-12-12",
    "sábado 12, por ruta; ~mediodía hora de BC, ~14:00 CDMX (solo por resumen)", "SÁB 12-DIC, POR RUTA", "sábado 12-dic, por ruta; hora solo por resumen",
    "BAJA CALIFORNIA · TIJUANA — ASESINAN A BALAZOS A UN CONTRATISTA MIENTRAS TRABAJABA EN UNA OBRA",
    "Tijuana · <code>CALLE MIGUEL TORRUCO</code> " + PR + " · sábado 12-DIC, por ruta (El Imparcial 2026/12/12 y Periodismo Negro 2026/12/12: «Asesinan a balazos a contratista mientras trabajaba en una obra») · ~mediodía hora local " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, contratista, por titular (🟡 homicidio doloso único) · el agresor huyó en un automóvil " + PR + " · " + NOD,
    "<b>1 muerto</b>, contratista, en una obra", ["El Imparcial (2026/12/12)", "Periodismo Negro (2026/12/12)"], R=3, mu=1, hk=12,
    desl="Sin ficha previa (grep: Torruco). Diario Tijuana (ruta solo con mes): mismo titular."),
 ev(10, "amarillo", "MX-SON", "Noroeste", "Sonora", "Hermosillo (col. El Ranchito)", "2026-12-12",
    "sábado 12, por ruta; ~19:15 hora de Sonora, ~20:15 CDMX (solo por resumen)", "SÁB 12-DIC, POR RUTA", "sábado 12-dic, por ruta; hora solo por resumen",
    "SONORA · HERMOSILLO — ASESINAN A BALAZOS A UN HOMBRE EN UN CAMINO DE LA COLONIA EL RANCHITO",
    "Hermosillo · <code>COL. EL RANCHITO</code>, oriente de la ciudad · sábado 12-DIC, por ruta (Proyecto Puente 2026/12/12: «Hombre pierde la vida por agresión con arma de fuego en El Ranchito, al oriente de Hermosillo»); Entorno Informativo: «Asesinan a balazos a transeúnte en El Ranchito» (sin fecha en la ruta) · ~19:15 hora local " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b>, transeúnte", ["Proyecto Puente (2026/12/12)"], R=2, mu=1, hk=11,
    campo="una sola fuente fechada; hora solo por resumen", desl="ARG-135-007 (El Ranchito, Culiacán): otro hecho."),
 ev(11, "amarillo", "MX-TLA", "Centro", "Tlaxcala", "Tlaxcala (av. Zaragoza, puente del Periférico)", "2026-12-12",
    "sábado 12, por ruta; mañana (solo por resumen)", "SÁB 12-DIC, POR RUTA", "sábado 12-dic, por ruta; hora solo por resumen",
    "TLAXCALA · TLAXCALA — HALLAN EL CUERPO DE UNA MUJER CON HUELLAS DE VIOLENCIA JUNTO AL PERIFÉRICO",
    "Tlaxcala · <code>AV. ZARAGOZA, PUENTE DEL PERIFÉRICO, CAMINO A ATLAHAPA</code> " + PR + " · sábado 12-DIC, por ruta (Gentetlx 2026/12/12: «Localizan a mujer sin vida en inmediaciones del periférico de Tlaxcala»); Quadratín Tlaxcala: «Ubican cadáver de mujer con huellas de violencia, en Tlaxcala» (sin fecha en la ruta) · mañana " + PR + " · " + AP + " · " + RET + " · <b>1 mujer hallada sin vida</b>, con huellas de violencia, por titular (🟡 hallazgo de un cuerpo) · hallada por agentes de búsqueda de personas " + PR,
    "<b>1 mujer</b> hallada sin vida con huellas de violencia", ["Gentetlx (2026/12/12)"], R=5, cu=1, hk=10,
    campo="hora y causa de muerte solo por resumen; FGJE citada por medios",
    desl="Sin ficha previa (grep: Atlahapa, periférico de Tlaxcala). La Prensa de Tlaxcala (ruta solo con mes), 385 Grados y Estilotlax: mismo hecho. Identidad de una posible persona desaparecida: no se reproduce."),
 ev(12, "amarillo", "MX-GUA", "Occidente", "Guanajuato", "León (col. León I)", "2026-12-12",
    "sábado 12, por ruta; primeras horas (solo por resumen)", "SÁB 12-DIC, POR RUTA", "sábado 12-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · LEÓN — ENFRENTAMIENTO CON LA GUARDIA NACIONAL EN LA COLONIA LEÓN I: UN MUERTO Y DOS DETENIDOS (FUENTE ÚNICA)",
    "León · <code>COL. LEÓN I</code> · sábado 12-DIC, por ruta (Correo 2026/dec/12: «Balacera en León hoy: enfrentamiento con Guardia Nacional deja un muerto y dos detenidos») · primeras horas " + PR + " · " + AP + " · " + RET + " · " + FU + " · <b>1 muerto y 2 detenidos</b>, por titular; el muerto, sin precisar si agresor (🟡 enfrentamiento) · " + QNI + ": según el resumen, los ocupantes de un sedán dispararon contra la GN",
    "<b>1 muerto</b> (sin precisar) y <b>2 detenidos</b> en un enfrentamiento", ["Correo (2026/dec/12)"], R=1, hk=8, conf="★★☆☆☆",
    campo="fuente única; quién inició no determinado; sin comunicado de la GN",
    desl="FUENTE ÚNICA. Sin ficha previa (grep: León I). La sala de prensa de la GN no publica desde el 10-dic. El muerto no entra en el total de muertos por agresión mientras no se precise si era agresor."),
 ev(13, "amarillo", "MX-JAL", "Occidente", "Jalisco", "Zapopan (av. López Mateos, zona Las Fuentes)", "2026-12-12",
    "sábado 12, ~22:02 (solo por resumen)", "SÁB 12-DIC, POR RESUMEN", "sábado 12-dic, DÍA SOLO POR RESUMEN",
    "JALISCO · ZAPOPAN — ASESINAN A UN HOMBRE DE 74 AÑOS MIENTRAS CONDUCÍA SOBRE LA AVENIDA LÓPEZ MATEOS (FUENTE ÚNICA, SIN FECHA EN LA RUTA)",
    "Zapopan · <code>AV. LÓPEZ MATEOS, ZONA LAS FUENTES</code> " + PR + " · Excélsior: «Asesinan a hombre de 74 años mientras conducía sobre avenida López Mateos, en Zapopan» (titular sin fecha en la ruta) · " + DSR + " · " + RETD + " · " + FU + " · <b>1 hombre muerto</b>, 74 años, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b>, conductor de 74 años", [], N=1, mu=1, hk=7, conf="★★☆☆☆", nac="Excélsior",
    campo="fuente única sin fecha en la ruta; día solo por resumen", desl="FUENTE ÚNICA, sin fecha en la ruta. ARG-155-005 (col. Adolfo López Mateos, Morelia): otro hecho."),
 ev(14, "amarillo", "MX-BCN", "Noroeste", "Baja California", "Tijuana (col. Camino Verde)", "2026-12-12",
    "sábado 12, por ruta; madrugada, reporte ~medianoche hora de BC (solo por resumen)", "SÁB 12-DIC, POR RUTA", "sábado 12-dic, por ruta; hora solo por resumen",
    "BAJA CALIFORNIA · TIJUANA — LOCALIZAN SIN VIDA A UN HOMBRE CON IMPACTOS DE BALA EN LA COLONIA CAMINO VERDE",
    "Tijuana · <code>COL. CAMINO VERDE</code> · sábado 12-DIC, por ruta (El Imparcial 2026/12/12: «Localizan sin vida a un hombre con impactos de bala en Camino Verde de Tijuana»; Periodismo Negro 2026/12/12: «Asesinan a balazos a hombre en la colonia Camino Verde») · madrugada " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b> con impactos de bala", ["El Imparcial (2026/12/12)", "Periodismo Negro (2026/12/12)"], R=3, mu=1, hk=6,
    desl="Hora por resumen anterior a la apertura: cláusula. Sin ficha previa (grep: Camino Verde). PSN (2026/12/12): mismo hecho."),
 ev(15, "amarillo", "MX-VER", "Golfo", "Veracruz", "Acayucan", "2026-12-12",
    "sábado 12, por ruta; hallado ~07:00 (solo por resumen)", "SÁB 12-DIC, POR RUTA", "sábado 12-dic, por ruta; hora solo por resumen",
    "VERACRUZ · ACAYUCAN — MUERE UN DJ TRAS SER ATACADO A BALAZOS",
    "Acayucan · sábado 12-DIC, por ruta (Imagen de Veracruz 20261212: «Muere el DJ … tras ser atacado a balazos en Acayucan»; La Silla Rota 2026/12/12) · hallado ~07:00 " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, DJ, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b>, DJ", ["Imagen de Veracruz (20261212)", "La Silla Rota (2026/12/12)"], N=1, R=1, mu=1, hk=5, nac="La Silla Rota",
    desl="Hora por resumen anterior a la apertura: cláusula. Sin ficha previa en Acayucan en la ventana de 170."),
 # ======================= VERDES
 ev(16, "verde", "MX-MEX", "Centro", "Estado de México", "Tecámac (carretera México–Pachuca)", "2026-12-12",
    "sábado 12 («esta fecha», comunicado); hora no publicada", "SÁB 12-DIC, COMUNICADO", "sábado 12-dic por comunicado; hora no publicada",
    "ESTADO DE MÉXICO · TECÁMAC — FUERZAS ESPECIALES DETIENEN A UN JEFE REGIONAL DEL CJNG Y A DOS ACOMPAÑANTES EN LA CARRETERA MÉXICO–PACHUCA",
    "Tecámac · <code>CARRETERA MÉXICO–PACHUCA</code> · sábado 12-DIC («esta fecha», comunicado de la Defensa, 15:12, leído) · " + AP + " · " + RET + " · Fuerzas Especiales de la GN y Fuerza Especial de Seguridad del Edomex · <b>3 detenidos</b>, uno señalado jefe regional del CJNG · cargadores, cartuchos, droga y un vehículo sin cantidad (" + CND + ")",
    "<b>3 detenidos</b>; un jefe regional del CJNG", ["gob.mx/defensa (12-dic 15:12)", "Infobae (2026/12/12)"], I=1, N=2, R=2, hk=12, impacto="mediano",
    conf="★★★★☆", inst="Defensa (comunicado leído)", nac="Infobae · Milenio", campo="hora de la captura no publicada",
    desl="Sin ficha previa (grep: Tecámac). ARG-168-ARM-002 (Tecamachalco, Pue.): otro hecho. La Silla Rota Hidalgo y Tribuna (rutas del 12): mismo hecho. Alias: no se reproduce."),
 ev(17, "verde", "MX-GRO", "Sureste", "Guerrero", "Chilpancingo (col. Temixco II)", "2026-12-12",
    "sábado 12 («cumplimentada este 12 de diciembre», comunicado); hora no publicada", "SÁB 12-DIC, COMUNICADO", "sábado 12-dic por comunicado; hora no publicada",
    "GUERRERO · CHILPANCINGO — LA FISCALÍA APREHENDE A DOS PRESUNTOS INTEGRANTES DE «LOS TLACOS» POR UN FEMINICIDIO",
    "Chilpancingo · <code>COL. TEMIXCO II</code> · sábado 12-DIC («cumplimentada este 12 de diciembre», comunicado 7748 de la FGE, 15:50, leído) · " + AP + " · " + RET + " · FGE Guerrero · <b>2 aprehendidos</b>, una mujer y un hombre, señalados integrantes de «Los Tlacos», por el feminicidio de una mujer del 9-dic",
    "<b>2 aprehendidos</b> por un feminicidio", ["fiscaliaguerrero.gob.mx, 7748 (12-dic 15:50)"], I=1, hk=11,
    inst="FGE Guerrero (comunicado leído)", campo="comunicado institucional único; hora no publicada",
    desl="El feminicidio (9-dic, col. Zapata → col. Las Estrellas) es de la ventana de 169: homicidio único, no abre -REC-; sin ficha previa (grep: Las Estrellas)."),
 ev(18, "verde", "MX-GRO", "Sureste", "Guerrero", "Tlapa de Comonfort", "2026-12-12",
    "sábado 12 («este 12 de diciembre», comunicado); hora no publicada", "SÁB 12-DIC, COMUNICADO", "sábado 12-dic por comunicado; hora no publicada",
    "GUERRERO · TLAPA — LA FISCALÍA APREHENDE A UN HOMBRE POR UN SECUESTRO AGRAVADO DE 2024",
    "Tlapa de Comonfort · sábado 12-DIC («este 12 de diciembre», comunicado 7751 de la FGE, 21:21, leído) · " + AP + " · " + RET + " · FGE, Defensa y SSP Guerrero · <b>1 aprehendido</b> por secuestro agravado (hecho de octubre de 2024)",
    "<b>1 aprehendido</b> por secuestro", ["fiscaliaguerrero.gob.mx, 7751 (12-dic 21:21)"], I=1, hk=10,
    inst="FGE Guerrero (comunicado leído)", campo="comunicado institucional único; hora no publicada", desl="Sin ficha previa del caso."),
 ev(19, "verde", "MX-GRO", "Sureste", "Guerrero", "Iguala (col. Centro)", "2026-12-12",
    "publicado el sábado 12, 14:59; día de la detención no publicado", "PUBL. SÁB 12-DIC", "publicado el sábado 12-dic; día de la detención no publicado",
    "GUERRERO · IGUALA — DETIENEN EN FLAGRANCIA A UNA MUJER Y UN HOMBRE POR EXTORSIÓN",
    "Iguala · <code>COL. CENTRO</code> · publicado el sábado 12-DIC 14:59 (comunicado 7742 de la FGE, leído) · " + RETP + " · FGE Guerrero · <b>2 detenidos en flagrancia</b>, una mujer y un hombre, por extorsión",
    "<b>2 detenidos</b> por extorsión", ["fiscaliaguerrero.gob.mx, 7742 (12-dic 14:59)"], I=1, hk=9,
    inst="FGE Guerrero (comunicado leído)", campo="comunicado institucional único; día de la detención no publicado", desl="Sin ficha previa del caso."),
 ev(20, "verde", "MX-SIN", "Noroeste", "Sinaloa", "Elota (inmediaciones del ejido Culiacán)", "2026-12-12",
    "publicado el sábado 12, 11:54; día de la acción no publicado", "PUBL. SÁB 12-DIC", "publicado el sábado 12-dic; día de la acción no publicado",
    "SINALOA · ELOTA — MARINA, SSPC Y FGR ASEGURAN UN TRACTOCAMIÓN CON CERCA DE 480 KILOS DE METANFETAMINA",
    "Elota · <code>INMEDIACIONES DEL EJIDO CULIACÁN</code> · publicado el sábado 12-DIC 11:54 (comunicado de la SSPC; Semar 11:55; leídos) · " + RETP + " · Marina, SSPC y FGR · <b>~480 kg de presunta metanfetamina</b> en 478 paquetes y un tractocamión · sin armas · los dos ocupantes huyeron (comunicado)",
    "<b>~480 kg</b> de metanfetamina; sin detenidos", ["gob.mx/sspc (12-dic 11:54)", "La Razón (2026/12/12)"], I=1, N=2, R=1, hk=11, impacto="mediano",
    conf="★★★★☆", inst="SSPC · Semar (comunicados leídos)", nac="La Razón · Infobae", campo="día de la acción no publicado",
    desl="Sin ficha previa (grep: Elota). Línea Directa (2026-12-13) titula «…detienen a dos personas, este sábado»: el comunicado dice que los ocupantes huyeron; detenidos no integrados."),
 ev(21, "verde", "MX-CHH", "Noroeste", "Chihuahua", "Ciudad Juárez", "2026-12-12",
    "publicado el sábado 12, por ruta; hora no fijada", "PUBL. SÁB 12-DIC, POR RUTA", "publicado el sábado 12-dic, por ruta; hora no fijada",
    "CHIHUAHUA · CIUDAD JUÁREZ — DETIENEN A UNA POLICÍA MUNICIPAL, MADRE DEL PRINCIPAL IMPLICADO EN EL CASO DE LAS HERMANAS",
    "Ciudad Juárez · publicado el sábado 12-DIC, por ruta (El Financiero 2026/12/12: «Caso …: Detienen a madre de implicado en desaparición de las hermanas; es policía municipal»); La Jornada 2026/12/13: «Detienen a una policía por doble feminicidio de hermanas en Chihuahua» · " + AP + " · " + RET + " · <b>1 detenida</b>, agente de la Policía Municipal · <code>MOTIVO CONTRADICHO</code> · el hallazgo es ARG-170-006",
    "<b>1 detenida</b>, policía municipal", ["El Financiero (2026/12/12)", "La Jornada (2026/12/13)"], N=2, hk=10,
    nac="El Financiero · La Jornada", campo="motivo de la detención contradicho; FGE Chihuahua citada, portal no disponible",
    desl="Hallazgo (11-dic, ARG-170-006) y detención en ventanas distintas: dos fichas. La Verdad Juárez (2026/12/12) la involucró antes de la detención."),
 ev(22, "verde", "MX-VER", "Golfo", "Veracruz", "Tierra Blanca", "2026-12-12",
    "sábado 12, por ruta; hora no fijada", "SÁB 12-DIC, POR RUTA", "sábado 12-dic, por ruta; hora no fijada",
    "VERACRUZ · TIERRA BLANCA — RESCATAN A UNA PERSONA PRIVADA DE LA LIBERTAD (FUENTE ÚNICA)",
    "Tierra Blanca · sábado 12-DIC, por ruta (Imagen de Veracruz 20261212: «Rescatan a persona privada de la libertad en Tierra Blanca, Veracruz; esto se sabe») · " + AP + " · " + RET + " · " + FU + " · <b>1 persona rescatada</b>, por titular",
    "<b>1 persona rescatada</b>", ["Imagen de Veracruz (20261212)"], R=1, hk=5, conf="★★☆☆☆",
    campo="fuente única; solo titular y ruta", desl="FUENTE ÚNICA. Sin ficha previa (grep: Tierra Blanca; ARG-142-008 es Tierra Blanca de San Luis Potosí, otro hecho)."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
AF = "Arma de fuego; calibre no publicado"
F = {
 "001": dict(tipo="homicidio", lug="Bar «El Bienestar», calle 18 de Octubre, barrio Zapotal (Diario del Istmo) o barrio Hueyapan, junto al panteón (Milenio), Oteapan, sur de Veracruz (resumen)", cuando="Sáb 12-dic, noche (resumen) · publicado el dom 13 (ruta)", vic="<b>2 hombres muertos</b>, a quienes iba dirigido el ataque (resumen) · <b>2 clientes lesionados</b> (titular de Diario del Istmo)", agr="Al menos tres hombres armados que llegaron de improviso (resumen) · <b>0 detenidos</b>", modus="<b>Irrupción armada en un bar y disparos directos contra dos hombres</b>; los clientes, alcanzados (resumen)", armas=AF, aut="Policía Estatal · Policía Municipal · Ejército acordonaron la zona (resumen)", rsv="barrio contradicho; 1 o 2 muertos"),
 "002": dict(tipo="homicidio", lug="Bulevar Lázaro Cárdenas, col. La Máquina, a la altura de La Sabana (Uno TV) o col. El Rastro (Quadratín); «zona rural de Acapulco» (titular de El Sur)", cuando="Sáb 12-dic, durante los festejos guadalupanos (titulares) · ~19:35–20:00 (resumen)", vic="<b>3 mujeres muertas</b>, dos de ellas madre e hija (resumen) · <b>1 hombre herido</b> (titulares) · llevados por familiares a un domicilio, donde se confirmaron las muertes (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra los ocupantes de una camioneta</b> (titulares de Uno TV y Zócalo)", armas=AF, aut="FGE Guerrero, diligencias (resumen); sin comunicado", rsv="ninguna ruta con fecha"),
 "003": dict(tipo="homicidio", lug="Camino a Villalba, comunidad El Romeral; col. San Ángel según la SSP municipal, Corregidora (resumen)", cuando="Sáb 12-dic, noche (resumen) · publicado el dom 13 (ruta)", vic="<b>1 hombre muerto</b>, ~28 años (resumen) · <b>1 mujer herida</b> en un brazo (resumen); caminaban por un camino de terracería (resumen)", agr="Un hombre que llegó en un vehículo, según vecinos (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra una pareja que caminaba</b> (titular de Expreso: «agreden… a una pareja»)", armas=AF, aut="SSP municipal de Corregidora · FGE Querétaro, peritos y policía de investigación (resumen)", rsv="hora no publicada"),
 "004": dict(tipo="homicidio", lug="Av. Alberto Terrones, col. Josefa Ortiz de Domínguez, Culiacán (resumen)", cuando="Dom 13-dic (ruta) · poco antes de la 01:00 hora de Sinaloa, ~02:00 CDMX (resumen)", vic="<b>1 hombre muerto</b>, chofer de transporte (titular de Luz Noticias: «un transportista muerto»), 31 años (resumen) · <b>1 herido grave</b> (titular), 36 años (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Disparos contra choferes reunidos en un convivio</b> (titulares de Línea Directa y Los Noticieristas)", armas=AF, aut="—", rsv="hora por resumen"),
 "005": dict(tipo="homicidio", lug="Callejón de una plaza comercial, bulevar Fernando Baeza y calle 52, Cuauhtémoc (resumen)", cuando="Sáb 12-dic (ruta) · noche (resumen)", vic="<b>1 hombre muerto</b> · <b>1 lesionada</b> (titular); al parecer mujer (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos en una plaza comercial</b> (resumen)", armas=AF, aut="Policía Municipal · Policía Estatal · Ejército (resumen)", rsv="un solo grupo editorial; datos preliminares"),
 "006": dict(tipo="homicidio", lug="Vivienda de la calle Pachuca, entre Sinaloa y Campeche, col. Sánchez Celis, Mazatlán (resumen)", cuando="Sáb 12-dic (ruta) · ~18:00 (resumen)", vic="<b>1 hombre muerto</b>, adulto mayor (titulares), de 75 a 80 años; cuidaba la vivienda (resumen)", agr="Hombres armados que entraron y huyeron en un vehículo (resumen) · <b>0 detenidos</b>", modus="<b>Irrupción armada en un domicilio</b> y disparos repetidos (resumen)", armas="Arma de fuego; casquillos de grueso calibre (resumen)", aut="FGE Sinaloa, peritos (resumen)", rsv="hora por resumen"),
 "007": dict(tipo="homicidio", lug="Afuera de su casa, col. Pradera Dorada 5, Mazatlán (titular)", cuando="Sáb 12-dic (ruta; «el sábado», titular de Sinaloa en Línea) · hora no fijada", vic="<b>1 mujer muerta</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos frente a su domicilio</b> (titular)", armas=AF, aut="—", rsv="hora no fijada"),
 "008": dict(tipo="agresion", lug="Gasolinera de la carretera México 15, col. Francisco I. Madero, Mazatlán (resumen)", cuando="Sáb 12-dic (ruta) · hora no fijada", vic="<b>1 hombre herido</b> (titular); dos impactos en la cabeza (resumen)", agr="Dos hombres en otra motocicleta (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos mientras cargaba gasolina a una motocicleta</b> (titular)", armas=AF, aut="—", rsv="estado del herido no publicado"),
 "009": dict(tipo="homicidio", lug="Obra en la calle Miguel Torruco, Tijuana (resumen)", cuando="Sáb 12-dic (ruta) · ~mediodía hora de BC, ~14:00 CDMX (resumen)", vic="<b>1 hombre muerto</b>, contratista (titular), 58 años (resumen)", agr="Un hombre que huyó en un automóvil compacto (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos mientras trabajaba en una obra</b> (titular)", armas=AF, aut="—", rsv="hora por resumen"),
 "010": dict(tipo="homicidio", lug="Camino de un cerro, col. El Ranchito, oriente de Hermosillo (titular y resumen)", cuando="Sáb 12-dic (ruta) · ~19:15 hora de Sonora, ~20:15 CDMX (resumen)", vic="<b>1 hombre muerto</b>, transeúnte (titular de Entorno Informativo)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra un transeúnte</b> (titular)", armas=AF, aut="—", rsv="hora por resumen"),
 "011": dict(tipo="hallazgo", lug="Entre basura junto a la av. Zaragoza, a la altura del puente del Periférico, camino a Atlahapa, Tlaxcala capital (resumen)", cuando="Sáb 12-dic, mañana (ruta; hora por resumen)", vic="<b>1 mujer sin vida</b>, con huellas de violencia (titular de Quadratín Tlaxcala); posible agresión sexual y asfixia, versión extraoficial (titular de Estilotlax); se coteja con una mujer de 25 años desaparecida el 9-dic (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Cuerpo abandonado entre basura junto a una vialidad</b> (resumen)", armas="—", aut="FGJE Tlaxcala, Fiscalía Especializada en Personas Desaparecidas, durante diligencias de búsqueda (resumen)", rsv="causa de muerte no informada"),
 "012": dict(tipo="agresion", lug="Col. León I, León (titular)", cuando="Sáb 12-dic (ruta) · primeras horas (resumen)", agr="Ocupantes de un sedán que, según el resumen, dispararon contra los federales · <b>1 muerto</b>, sin precisar si agresor (titular) · <b>2 detenidos</b> (titular)", modus="<b>Enfrentamiento con la Guardia Nacional</b> (titular); quién inició, no determinado", armas="Arma de fuego; aseguramiento no publicado", aut="Guardia Nacional (titular)", rsv="fuente única; quién inició"),
 "013": dict(tipo="homicidio", lug="Av. López Mateos, zona Las Fuentes, Zapopan (resumen)", cuando="Sáb 12-dic, ~22:02 (resumen)", vic="<b>1 hombre muerto</b>, 74 años (titular); condujo cerca de 1.5 km herido (resumen)", agr="Un agresor que escapó entre el tráfico (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra un conductor</b> (titular)", armas=AF, aut="—", rsv="día solo por resumen"),
 "014": dict(tipo="homicidio", lug="Col. Camino Verde, Tijuana (titulares)", cuando="Sáb 12-dic (ruta) · madrugada; reporte ~medianoche hora de BC (resumen)", vic="<b>1 hombre muerto</b> con impactos de bala (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b>; hallado en la vía (resumen)", armas=AF, aut="—", rsv="hora por resumen, anterior a la apertura"),
 "015": dict(tipo="homicidio", lug="Acayucan, sur de Veracruz (titular)", cuando="Sáb 12-dic (ruta) · hallado ~07:00 (resumen)", vic="<b>1 hombre muerto</b>, DJ (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> (titular)", armas=AF, aut="—", rsv="hora por resumen, anterior a la apertura"),
 "016": dict(tipo="detencion", lug="Carretera México–Pachuca, a la altura de Tecámac (comunicado)", cuando="Sáb 12-dic («esta fecha», comunicado) · hora no publicada", agr="<b>3 detenidos</b>: un señalado jefe regional del CJNG con presencia en cinco municipios del Edomex (titular de Infobae) y dos integrantes más (comunicado)", modus="<b>Aprehensión en carretera</b> (comunicado)", armas="Desglose en <a href=\"#ARG-171-ARM-001\"><code>ARG-171-ARM-001</code></a>", aut="Fuerzas Especiales de la GN · Fuerza Especial de Seguridad del Edomex · FGJEM (comunicado)", rsv="hora no publicada"),
 "017": dict(tipo="detencion", lug="Col. Temixco II, Chilpancingo (comunicado)", cuando="Sáb 12-dic (comunicado) · hora no publicada", vic="<b>1 mujer</b> asesinada el 9-dic: agredida en la col. Zapata por el cobro del dinero de la venta de droga que la obligaban a comercializar, privada de la libertad y llevada a la col. Las Estrellas, donde murió por las lesiones (comunicado)", agr="<b>2 aprehendidos</b>: una mujer y un hombre, señalados integrantes de «Los Tlacos» (comunicado)", modus="<b>Orden de aprehensión por feminicidio</b> (comunicado)", aut="FGE Guerrero (comunicado)", rsv="hora no publicada"),
 "018": dict(tipo="detencion", lug="Tlapa de Comonfort, Montaña (comunicado)", cuando="Sáb 12-dic (comunicado) · hora no publicada", vic="Víctima de un secuestro agravado de octubre de 2024 (comunicado)", agr="<b>1 aprehendido</b> (comunicado)", modus="<b>Orden de aprehensión por secuestro agravado</b> (comunicado)", aut="FGE · Defensa · SSP Guerrero (comunicado)", rsv="hora no publicada"),
 "019": dict(tipo="detencion", lug="Col. Centro, Iguala (comunicado)", cuando="Publicado sáb 12-dic 14:59 · día de la detención no publicado", vic="Deudor de un préstamo con intereses: se le exigían 3,500 pesos (comunicado)", agr="<b>2 detenidos en flagrancia</b>, una mujer y un hombre (comunicado)", modus="<b>Extorsión por cobro de préstamos con intereses</b> (comunicado)", aut="FGE Guerrero (comunicado)", rsv="día de la detención no publicado"),
 "020": dict(tipo="aseguramiento", lug="Inmediaciones del ejido Culiacán, Elota (comunicado)", cuando="Publicado sáb 12-dic 11:54 · día de la acción no publicado", agr="Dos ocupantes del tractocamión que huyeron (comunicado) · <b>0 detenidos</b> (comunicado); 2 según un titular de Línea Directa del 13, no integrados", modus="<b>Aseguramiento en un recorrido de vigilancia</b>: tractocamión con 478 paquetes (comunicado)", aut="Marina, Cuarta Región Naval · SSPC · FGR (comunicado)", rsv="detenidos: 0 o 2"),
 "021": dict(tipo="detencion", lug="Ciudad Juárez (titulares)", cuando="Publicado sáb 12-dic (ruta) · hora no fijada", vic="Dos hermanas halladas sin vida el 11-dic (<code>ARG-170-006</code>); causa: traumatismo craneoencefálico por proyectil de arma de fuego, según la FGE (resumen)", agr="<b>1 detenida</b>, agente de la Policía Municipal, 46 años, madre del principal implicado, ya en proceso (resumen) · motivo: desobediencia y resistencia de particulares (resumen de El Financiero) o feminicidio (titular de La Jornada)", modus="<b>Detención de una policía municipal</b> vinculada al caso (titulares)", aut="FGE Chihuahua (citada; portal no disponible)", rsv="motivo de la detención contradicho"),
 "022": dict(tipo="rescate", lug="Tierra Blanca (titular)", cuando="Sáb 12-dic (ruta) · hora no fijada", vic="<b>1 persona privada de la libertad, rescatada</b> (titular)", modus="<b>Rescate</b> (titular)", aut="—", rsv="fuente única; solo titular"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana.
SEN = [
 dict(id="ARG-171-SEN-001", fis="FGE Oaxaca · boletín 3,068 del 12-dic 13:00 (leído)", ent="Oaxaca · San Pedro Mixtepec (Puerto Escondido, col. Aeropuerto)", delito="Violación (hecho de la madrugada del 1-dic-2025)", n=1, pena="9 años 4 meses (boletín)", multa="45,256 pesos", rep="32,400 pesos (boletín)", tipo="Sentencia condenatoria", firme="no informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (1, 1)
PENA_M = 9 * 12 + 4
assert PENA_M == 112

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
def A(i, est, reg, ent, mun, c, corp, nota, fecha, ftxt, nd=None, ficha=None, fuentes=None, color="verde", conf="Medio"):
    d = dict(id=f"ARG-171-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf=conf, nota=nota, integra=True, ficha=ficha or f"ARG-171-ARM-{i:03d}", fuentes=fuentes)
    if nd: d["nd"] = nd
    return d
ARM = [
 A(1, "MX-MEX", "Centro", "Estado de México", "Tecámac (carretera México–Pachuca)", [0, 0, 0, 0, 0, 0, 0, 0, 0, 3], "GN (Fuerzas Especiales) y FES del Edomex",
   "comunicado leído; cargadores, cartuchos, droga y un vehículo sin cantidad: evento cualitativo", "2026-12-12",
   "sáb 12-dic («esta fecha»); hora no publicada · <code>APERTURA</code>", nd=[4, 5], ficha="ARG-171-016", fuentes=[DEFT], conf="Alto"),
 A(2, "MX-MIC", "Occidente", "Michoacán", "Arteaga", [0, 0, 0, 0, 0, 0, 0, 0, 0, 4], "GN y Ejército",
   "comunicado leído; armamento, cargadores, cartuchos, AEI y equipo táctico sin cantidad: evento cualitativo; detenidos en flagrancia durante patrullaje, uno de nacionalidad guatemalteca; FGR en Lázaro Cárdenas", "2026-12-11",
   "vie 11-dic (comunicado) · " + EAP, nd=[0, 1, 2, 4, 5, 7], fuentes=[DEFA], conf="Alto"),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-171-ARM-002", "Michoacán", "Arteaga", "5 armas de fuego, 34 cargadores, 3,250 cartuchos y 5 AEI (solo por resumen; los titulares dicen «armas y explosivos»)", "SinEmbargo, Info7, A Tiempo, Contramuro y Línea Directa (2026-12-12), citando a la Defensa; el comunicado leído no trae cantidades"),
]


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
HORAS = 24 + 41 / 60
DENS = f"{len(E) / HORAS:.2f}".replace(".", ",")
RPH = f"{cnt['rojo'] / HORAS:.2f}".replace(".", ",")
ENT_ROJO = sorted(set(e["estado"] for e in E if e["color"] == "rojo"))
RREG = {g: sum(1 for e in E if e["color"] == "rojo" and e["region"] == g) for g in ("Noroeste", "Noreste", "Occidente", "Centro", "Golfo", "Sureste")}
AREG = {}
for a in [a for a in ARM if a["integra"]]:
    g = AREG.setdefault(a["region"], [0, 0, 0, 0])  # regiones del radar (validador)
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
EAPN = sum(sum(a["c"][:3]) for a in ARM if a["integra"] and "EVENTO ANTERIOR" in a["fecha_txt"])
# ventana (V) y eventos anteriores publicados durante el corte (P) nunca se suman entre sí
TOTP = [sum(a["c"][i] for a in ARM if a["integra"] and "EVENTO ANTERIOR" in a["fecha_txt"]) for i in range(10)]
TOTV = [TOT[i] - TOTP[i] for i in range(10)]
ARMASV = sum(TOTV[:3])
assert TOTV == [0, 0, 0, 0, 0, 0, 0, 0, 0, 3] and TOTP == [0, 0, 0, 0, 0, 0, 0, 0, 0, 4] and ARMASV == 0, (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if "EVENTO ANTERIOR" in a["fecha_txt"] else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert TOT == [0, 0, 0, 0, 0, 0, 0, 0, 0, 7] and ARMAS == 0, (TOT, ND)
assert EAPN == 0, EAPN
EAPC = [sum(a["c"][i] for a in ARM if a["integra"] and "EVENTO ANTERIOR" in a["fecha_txt"]) for i in (4, 5, 9)]
assert EAPC == [0, 0, 4], EAPC
assert AREG == {"Centro": [0, 0, 0, 3], "Occidente": [0, 0, 0, 4]}, AREG
assert cnt == {"rojo": 5, "amarillo": 10, "verde": 7}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (15, 7, 1), (MU, HE, CU)
assert DENS == "0,89" and RPH == "0,20", (DENS, RPH)
assert (NAP, NFR, NRET) == (16, 0, 19), (NAP, NFR, NRET)
assert len(ENT) == 11 and len(ENT_ROJO) == 5, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 2, "Noreste": 0, "Occidente": 0, "Centro": 1, "Golfo": 1, "Sureste": 1}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-171-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-12" <= x["fecha"] <= "2026-12-13", x["id"]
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
    if RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 08:36 del 12, pasa a ARGOS 170")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: día solo por resumen")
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
            "fuentes": a["fuentes"], "confianza": a["conf"], "fecha": a["fecha"], "hora": a["hora"]}




# ================================================================= PÁGINAS
tpl = open(sys.argv[1], encoding="utf-8").read()
head = tpl[:tpl.index("<body>") + len("<body>")] + "\n"
head = head.replace("<title>ARGOS 170 — Reporte Nacional de Seguridad — 2026-12-12</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE VERACRUZ EL PARTE DEL ATAQUE: LUGAR EXACTO, NÚMERO DE AGRESORES Y ESTADO DE LOS LESIONADOS</b> (ARG-171-001).
      <br><b>2. SOLICITE A LA FISCALÍA DE GUERRERO EL PARTE DEL ATAQUE EN ACAPULCO: LUGAR, HORA, IDENTIDAD DE LAS VÍCTIMAS Y MÓVIL</b> (ARG-171-002).
      <br><b>3. SOLICITE A LAS FISCALÍAS DE QUERÉTARO, SINALOA Y CHIHUAHUA LA HORA DE CADA ATAQUE Y EL ESTADO DE LOS HERIDOS</b> (ARG-171-003, -004, -005).
      <br><b>4. SOLICITE A LA FISCALÍA DE CHIHUAHUA EL DELITO IMPUTADO A LA POLICÍA DETENIDA; VIGILE LA AUDIENCIA DEL PRINCIPAL IMPLICADO ANUNCIADA PARA EL 14-DIC</b> (ARG-171-021; ARG-170-006).
      <br><b>5. SOLICITE A LA DEFENSA EL DESGLOSE DE LO ASEGURADO EN TECÁMAC Y ARTEAGA, Y A LA MARINA SI HUBO DETENIDOS EN ELOTA</b> (ARG-171-ARM-001, -002; ARG-171-020).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-12", "2026-12-13")}
assert DIA == {"2026-12-12": 21, "2026-12-13": 1}, DIA
DETF = {"012": 2, "017": 2, "018": 1, "019": 2, "021": 1}
NDETF = sum(DETF.values())
assert NDETF == 8
DETVENT = TOTV[9] + NDETF  # los 3 de Tecámac están en el renglón ARM-001: la ficha -016 no se suma aparte
assert DETVENT == 11, DETVENT
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Veracruz · Guerrero · Querétaro · Sinaloa · Chihuahua"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (3) · Baja California (2) · Veracruz · Sonora · Tlaxcala · Guanajuato · Jalisco"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "Guerrero (3) · Edomex · Sinaloa · Chihuahua · Veracruz"),
 ptile("muertos", "Muertos por agresión", MU, "Acapulco 3 · Oteapan 2 · 10 hechos con 1 · sin el muerto del enfrentamiento de León, sin precisar si agresor; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Oteapan 2 · Acapulco, Corregidora, Culiacán, Cuauhtémoc y Mazatlán 1 cada uno"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Tlaxcala; sin causa informada"),
 ptile("armas", "Armas aseguradas", ARMASV, "con cifra de autoridad en la ventana · Tecámac: cargadores y cartuchos sin cantidad · aparte: Arteaga, hecho anterior, sin cantidad"),
 ptile("detenidos", "Detenidos", DETVENT, f"{TOTV[9]} de Tecámac y 5 de la FGE Guerrero, de autoridad · 3 por titular: León 2, Ciudad Juárez 1 · aparte, sin sumar: {TOTP[9]} de Arteaga, hecho anterior; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, "Oaxaca; comunicado leído"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>12-dic 08:36 → 13-dic 09:17 CDMX</b> (<b>{DUR}</b>) · sáb 12 (desde 08:36; 15 h 24) · dom 13 (hasta 09:17; 9 h 17) · por fecha asignada: sáb 12 <b>{DIA["2026-12-12"]}</b> · dom 13 <b>{DIA["2026-12-13"]}</b>; reparto, <b>cálculo propio</b> · sin recuperaciones de la ventana de 170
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
    <b>Detenidos</b>: {DETVENT} en la ventana = {TOTV[9]} de Tecámac, en el renglón de armamento + 5 de la FGE Guerrero (Chilpancingo 2, Iguala 2, Tlapa 1), con comunicado leído + 3 solo por titular de medio (León 2, Ciudad Juárez 1); cálculo propio · {TOTP[9]} de Arteaga, hecho anterior publicado en la ventana, no se suman · Elota: 0 según el comunicado · <b>muertos</b>: víctimas que los titulares dan por asesinadas; <b>cuerpos</b>: hallados sin causa de muerte informada
    <br><b>Vistos, fuera de totales</b>: <b>Chihuahua capital</b>, Rancho Enmedio, hombre asesinado de 11 balazos, hallado el viernes 11 (El Diario 2026/dec/11): ventana de 170 · <b>Pueblo Nuevo, Gto.</b>, conductor asesinado el viernes 11, ~17:20 (AM 2026/12/12; hora por resumen): ventana de 170 · <b>Salamanca–Irapuato</b>, conductor asesinado bajo un puente el viernes 11, ~23:00 (AM 2026/12/12; resumen): ventana de 170 · <b>Coatzintla</b>, col. Antonio M. Quirasco: dos versiones incompatibles, sin ruta con fecha · <b>Culiacán</b>, col. Antorchista, hombre hallado en un baldío (sin fecha en la ruta) · <b>Mérida</b>, San Antonio Xluch, 2 heridos (sin fecha en la ruta) · <b>Tlacoachistlahuaca</b>, ataque a una Urvan, 1 muerto y 1 herido (viernes 11 solo por resumen; sin ruta) · <b>Cuautla</b>, hombre asesinado «la madrugada del sábado» (sin fecha en la ruta) · <b>San Buenaventura, Coah.</b>, ejido San Blas: búsqueda de restos iniciada el 9-dic, anterior a la ventana · <b>San Juan Chamula</b>: explosión de cohetes en un festejo, accidente, fuera del semáforo.
    <br><code>FE DE ERRATAS — ARGOS 170</code>: <b>ARG-170-015</b> (El Toreo): el agresor murió el viernes 11 (Luz Noticias 2026-12-11: «Fallece hombre que tomó como rehén a una mujer en cenaduría de El Toreo en Mazatlán»); la Fiscalía lo calificó de violencia familiar, era expareja de la víctima (titular); no cambia los totales: los agresores no se cuentan · <b>ARG-170-004</b> (Valle de Santiago): el menor herido tiene <b>6 años, por titular</b> (Correo 2026/dec/12: «Niño de 6 años herido en ataque en Valle de Santiago lucha por su vida en León»), no solo por resumen · <b>ARG-170-009</b> (Poza Rica): el lugar es el <b>campo deportivo Lorenzo Ichante</b> según cuatro titulares del 12 (Heraldo, Hora Cero, La Clave, Imagen de Veracruz); hora, noche del 11 o madrugada del 12: se queda en 170 · <b>ARG-170-008</b> (Valle de la Trinidad): el km 93+500 es el lugar del mismo ataque, no otra muerte · <b>Vistos de 170</b>: la captura de Ixtapan de la Sal es por la emboscada a policías de Coatepec Harinas de marzo de 2021 (resumen), no por una agresión reciente.
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-171-{i:03d}"]) for i in (1, 2, 3, 4, 5))
co2 = "\n".join(ficha(byid[f"ARG-171-{i:03d}"]) for i in (6, 7, 8, 9, 10))
co3 = "\n".join(ficha(byid[f"ARG-171-{i:03d}"]) for i in (11, 12, 13, 14, 15))
co4 = "\n".join(ficha(byid[f"ARG-171-{i:03d}"]) for i in (16, 17, 18, 19, 20, 21, 22))
assert sorted(re.findall(r'id="(ARG-171-0\d\d)"', co1 + co2 + co3 + co4)) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), "ninguna con cifra de autoridad · Arteaga: «armamento» sin cantidad, hecho anterior"),
 tile(1, "Armas largas", tvp(1), "ninguna con cifra de autoridad"),
 tile(2, "Sin categoría", tvp(2), "ninguna con cifra de autoridad"),
 tile(3, "Cartuchos", tvp(4, fmt), "Tecámac: sin cantidad · Arteaga: sin cantidad, hecho anterior"),
 tile(4, "Cargadores", tvp(5), "Tecámac: sin cantidad · Arteaga: sin cantidad, hecho anterior"),
 tile(5, "Granadas", tv(6), "ninguna con cifra de autoridad"),
 tile(6, "AEI", tv(7), "Arteaga: AEI sin cantidad, hecho anterior"),
 tile(7, "Explosivos", tv(8), "ninguno con cifra de autoridad"),
 tile(8, "Armamento especial", tv(3), "ninguno con cifra de autoridad"),
 tile(9, "Detenidos", tvp(9), f"Tecámac, en evento con aseguramiento · aparte, sin sumar: {TOTP[9]} de Arteaga, hecho anterior"),
])

assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · dos renglones con comunicado de autoridad leído, los dos <b>sin cantidades de armamento</b>: uno de la ventana (Tecámac) y un hecho anterior publicado en la ventana (Arteaga), que aporta {EAPC[2]} detenidos y no se suma (cálculo propio).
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
medrows = "\n".join(f'      <tr><td>{mlink(m[0])}</td><td><b>{m[1]}</b><br>{m[2]}</td><td>{m[3]}</td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in MED)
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
    <b>Fuente</b>: comunicados de la Defensa del 12-dic (15:12, Tecámac; 19:44, Arteaga), <b>leídos en el portal</b> · <b>Lectura regional</b> (cálculo propio): {REG}.
  </p>
  <div class="section-head" style="margin-top:10px;">REPORTADO POR MEDIOS — NO SE SUMA AL TOTAL</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Ficha</th><th>Entidad · Municipio</th><th>Cifra publicada</th><th>Quién la publica</th></tr></thead>
    <tbody>
{medrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <br><b>BOLETÍN FEDERAL</b>: __FED17__.
    <br><b>Ya contados en ediciones anteriores, no se suman</b>: San Juan Lachigalla (ARG-169-ARM-001; discrepancia de detenidos abierta en ARGOS 170) · Amatlán de Cañas (ARG-170-ARM-007; la relación de 160 cargadores y 70 cartuchos es la cifra publicada, sin corrección) · Concordia, La Escondida (ARG-166-ARM-001): cartuchos y cargadores siguen sin cifra de autoridad.
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b> (sentencias condenatorias, firmeza no informada): en la página de panorama · aquí, el desglose por sentencia.</p>
  <div class="conteo">
    <div class="tile">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">violación</span></div>
    <div class="tile">{svg("cuando", 22)}<span class="lbl">Pena</span><span class="num">{PENA_M // 12} años {PENA_M % 12} meses</span><span class="sub">una persona; boletín</span></div>
    <div class="tile">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">32,400</span><span class="sub">pesos; boletín</span></div>
    <div class="tile">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">1</span><span class="sub">Oaxaca</span></div>
  </div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">ARG-171-SEN-001: boletín del sábado 12-dic a las 13:00, dentro de la ventana · nombre: no se reproduce.</p>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Morelos</b><br>Atlatlahucan</td><td>Feminicidio y robo de vehículo, 1 persona · titular oficial indexado: «CONDENAN A 55 AÑOS DE PRISIÓN A UN HOMBRE POR FEMINICIDIO Y ROBO DE VEHÍCULO EN ATLATLAHUCAN» (fiscaliamorelos.gob.mx, noticia 11716)</td><td>55 años por titular; 40 + 15 {RES}</td><td>FGE Morelos</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code> · ruta sin fecha, publicación del 3-dic solo por resumen; portal no disponible · <code>PENA COMPUESTA — REQUIERE REVISIÓN JURÍDICA</code></td><td>No confirmado</td></tr>
      <tr><td><b>Colima</b><br>Colima</td><td>Tentativa de homicidio, procedimiento abreviado (boletín 4983, sin fecha en la ruta; AFmedios, titular)</td><td>más de 7 años, por titular</td><td>FGE Colima</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · fecha no fijada; portal no disponible</td><td>No confirmado</td></tr>
      <tr><td colspan="6"><b>Fuera de ventana o sin comunicado leído</b>: Tamaulipas, FGJE-508-2026, extorsión agravada (publicado el 9-dic) · Quintana Roo, Cancún SM 247 (sin comunicado) · Sinaloa, Navolato (FGR; publicada el 6-dic) · Tabasco, D'Bar (1-dic; sin boletín) · Campeche, Mayatecún II (6-nov) · Morelos, 70 años, caso de Aylin (Crónica 2026/12/01).</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, solo por buscador: ningún comunicado de sentencia de la ventana; su listado en <code>gob.mx/fgr</code> sigue sin actualizarse</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>22 de 32</b>; lectura directa del portal: Oaxaca, Guerrero, Yucatán y Coahuila</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b> con comunicado leído: Oaxaca</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>3</b>: Guerrero · Yucatán · Coahuila</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>18</b>: BC, BCS, Son · NL, Tamps, SLP, Zac · Jal, Col, Nay, Mich · Qro, Pue, Mor · Ver, Tab · Chis, QRoo</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>10</b>: Chih, Sin, Dgo · Ags, Gto · CDMX, Edomex, Hgo, Tlax · Camp</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Defensa, Semar, GN), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code>, <code>ssp.michoacan.gob.mx</code> · <b>denegado por el proxy</b>: <code>fgjcdmx.gob.mx</code> · <b>fallo TLS</b>: <code>fiscalia.chihuahua.gob.mx</code> · los portales denegados o con fallo TLS en ARGOS 169 no se reintentaron: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: barrido por día (sáb 12 desde las 08:36 y dom 13 hasta las 09:17) de los seis equipos y verificación de cada rojo por el coordinador · <b>armamento</b>: lectura directa de SSPC, Defensa, Semar, GN, FGEO, FGE Guerrero, FGE Yucatán, FGE Coahuila, SSP Zacatecas y SSP Michoacán; <b>24 de 32 por dominio oficial o búsqueda dirigida</b> · <code>NO REVISADA</code> por dominio (8): BC, BCS · Ags, Gto · Qro, Pue, Mor · Chis</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 5 fichas (22 en total), en los 2 renglones de armamento y en la sentencia; ningún rojo con comunicado de fiscalía</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>El nivel lo fijan homicidios con víctimas múltiples en cinco entidades</b>; ninguno es un ataque contra autoridades ni un uso de explosivos.
      <br><b>2.</b> <b>Los rojos se concentran en la noche del sábado 12 y la madrugada del domingo 13</b>, en plena fiesta guadalupana.
      <br><b>3.</b> <b>Ningún rojo registra detenidos ni comunicado de fiscalía</b>: todos se sostienen solo en medios.
      <br><b>4.</b> <b>La respuesta institucional leída en portal</b>: capturas federales y estatales en Edomex y Guerrero, un aseguramiento de droga en Sinaloa y una sentencia en Oaxaca, sin armas cuantificadas.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES: VENTANA DE 24 H 41 MIN, DOS FECHAS DE CALENDARIO, FRENTE A 50 H 14 MIN DE 170; LA MAYORÍA DE LOS HECHOS, CON HORA SOLO POR RESUMEN Y CLÁUSULA DE APERTURA. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. LUGARES DE REUNIÓN COMO ESCENARIO DEL ATAQUE: UN BAR, UN CONVIVIO Y UNA PLAZA COMERCIAL</b> (ARG-171-001, -004, -005). Línea: <b>solicitar a las fiscalías de Veracruz, Sinaloa y Chihuahua si había un objetivo identificado entre los asistentes y si el establecimiento pagaba cuota</b>.
      <br><b>2. VIOLENCIA LETAL CONTRA MUJERES EN TRES ENTIDADES, CON UNA POSIBLE PERSONA DESAPARECIDA</b> (ARG-171-002, -007, -011). Línea: <b>solicitar a las fiscalías de Guerrero, Sinaloa y Tlaxcala si los casos se investigan como feminicidio, y a la de Tlaxcala el cotejo con las fichas de búsqueda activas</b>.
      <br><b>3. MAZATLÁN: TRES AGRESIONES EN TRES COLONIAS EN UN SOLO DÍA; CUARTA EDICIÓN CONSECUTIVA CON HECHOS EN EL MUNICIPIO</b> (ARG-171-006, -007, -008; ARG-170-007, ARG-169-009, ARG-168-021). Línea: <b>solicitar a la Fiscalía de Sinaloa el cotejo balístico de los casquillos de las tres colonias</b>.
      <br><b>4. PERSONAL DE SEGURIDAD DETENIDO EN UN CASO DE DESAPARICIÓN Y MUERTE DE DOS MUJERES</b> (ARG-171-021; ARG-170-006). Línea: <b>solicitar a la Policía Municipal de Ciudad Juárez el resultado de su investigación interna</b>.
      <br><b>5. COERCIÓN PARA VENDER DROGA Y COBROS ILEGALES COMO DETONANTE DE VIOLENCIA EN GUERRERO</b> (ARG-171-017, -019). Línea: <b>solicitar a la FGE Guerrero si la víctima de Chilpancingo figura en otras carpetas de reclutamiento forzado para el narcomenudeo</b>.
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
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA", co2)
 + page("CRIMEN ORGANIZADO (III) — VIOLENCIA OPERATIVA", co3)
 + page("CRIMEN ORGANIZADO (IV) — ACCIONES INSTITUCIONALES", co4)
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
# la ventana de 171 toca dos fechas de calendario (12 y 13-dic); la plantilla de 170 trae 3
assert script.count("WINDOW_DAYS = 3;") == 1, "plantilla de 170 con WINDOW_DAYS = 3"
script = script.replace("WINDOW_DAYS = 3;", "WINDOW_DAYS = 2;")
assert script.count("WINDOW_DAYS = 2;") == 1 and "WINDOW_DAYS = 3;" not in script
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
