# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 170.
Uso: python3 tools/datos-argos-170.py reports/argos-2026-12-10.html reports/argos-2026-12-12.html
Ventana: jue 10-dic 06:22 → sáb 12-dic 08:36 CDMX (50 h 14 min; jue 10 · vie 11 · sáb 12). Archivo: argos-2026-12-12.html.
La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM) desde la primera vuelta."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "170", "2026-12-12", "08:36"
CONSULTA = "2026-12-12, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "50 h 14 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 06:22 DEL 10, ES DE LA VENTANA DE ARGOS 169 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 06:22 DEL 10, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 06:22 DEL 10, SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
BF9 = "gob.mx/sspc, «El Gabinete de Seguridad… informa acciones relevantes del 9 de diciembre de 2026», publicado el 10-dic 10:50 (leído)"
BF10 = "gob.mx/sspc, «El Gabinete de Seguridad… informa acciones relevantes del 10 de diciembre de 2026», publicado el 11-dic 09:37 (leído)"
DEFN = "gob.mx/defensa, comunicado sobre la detención de un presunto operador logístico y financiero en Culiacán, 10-dic 07:35 (leído)"
FGG = "fiscaliaguerrero.gob.mx, «FGE Guerrero detiene a dos presuntos integrantes del grupo delictivo “GNG”…», 10-dic 10:11 (leído)"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None):
    return dict(id=f"ARG-170-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=0, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

E = [
 # ======================= ROJOS
 ev(1, "rojo", "MX-OAX", "Sureste", "Oaxaca", "Matías Romero (calle Iturbide, centro)", "2026-12-10",
    "jueves 10, por ruta; mañana, ~09:40 (solo por resumen)", "JUE 10-DIC, POR RUTA", "jueves 10-dic, por ruta; hora solo por resumen",
    "OAXACA · MATÍAS ROMERO — ASESINAN A BALAZOS AL COORDINADOR MUNICIPAL DEL PAN Y A UNA MUJER",
    "Matías Romero · <code>CALLE ITURBIDE, CENTRO</code> " + PR + " · jueves 10-DIC, por ruta (La Silla Rota 2026/12/10: «Asesinan a …, líder del PAN en Matías Romero, Oaxaca»; ADN40 2026-12-10: «…una mujer murió en ataque armado»); Latinus 2026/12/11 · ~09:40 " + PR + " · " + AP + " · " + RET + " · <b>2 muertos</b>: el coordinador municipal del PAN, aspirante a la presidencia municipal, y una mujer sin identificar, por titular (🔴 homicidio múltiple) · dos agresores en motocicleta " + PR + " · la FGE Oaxaca confirmó las muertes (citada por medios; sin boletín en su portal) · " + NOD,
    "<b>2 muertos</b>: dirigente municipal del PAN y una mujer", ["La Silla Rota (2026/12/10)", "Latinus (2026/12/11)"], N=6, R=1, mu=2, hk=30, impacto="grande",
    nac="La Silla Rota · La Jornada · ADN40 · Latinus", campo="hora y lugar exacto solo por resumen; FGE citada, sin boletín en el portal",
    desl="Sin ficha previa del hecho. El Imparcial titula que «su hija también fue víctima»: la hija fue asesinada en septiembre (La Jornada 2026/12/10, titular); la mujer de este hecho no está identificada. Vehículo de los agresores hallado calcinado (Milenio, sin fecha en la ruta). Paso Guayabo, citado en notas, es el lugar del asesinato de la hija (septiembre): no se usa para este hecho. Nombre de la mujer no confirmado."),
 ev(2, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Salamanca (carretera federal 45, acceso a Villa Salamanca 400)", "2026-12-10",
    "jueves 10, por ruta; reporte ~08:30 o ~10:00 (solo por resumen)", "JUE 10-DIC, POR RUTA", "jueves 10-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · SALAMANCA — HALLAN A UN HOMBRE Y UNA MUJER ASESINADOS JUNTO A LA CARRETERA FEDERAL 45",
    "Salamanca · <code>CARRETERA FEDERAL 45, TRAMO SALAMANCA–CELAYA</code>, acceso a Villa Salamanca 400 · jueves 10-DIC, por ruta (Correo 2026/dec/10: «Hallan a hombre y mujer asesinados en acceso a Villa Salamanca 400»; Proyecto Puente 2026/12/10: «Hallan cuerpos de un hombre y una mujer con huellas de violencia en carretera Salamanca-Celaya») · reporte ~08:30 o ~10:00 " + PR + " · " + AP + " · " + RET + " · <b>2 personas asesinadas</b>, un hombre y una mujer, con huellas de violencia, por titular (🔴 homicidio múltiple) · sin casquillos en el sitio " + PR + " · " + NOD,
    "<b>2 asesinados</b>, hombre y mujer, junto a la carretera", ["Correo (2026/dec/10)", "Proyecto Puente (2026/12/10)"], N=1, R=4, mu=2, hk=26, impacto="mediano",
    nac="Milenio", desl="Sin ficha previa en Villa Salamanca 400. Una nota del viernes 11 sobre «dos cuerpos» en el mismo punto (resumen) se trata como el mismo hecho."),
 ev(3, "rojo", "MX-MIC", "Occidente", "Michoacán", "Buenavista (brecha a la col. La Parejita)", "2026-12-11",
    "publicado el viernes 11, por ruta; hora no fijada", "PUBL. VIE 11-DIC, POR RUTA", "publicado el viernes 11-dic, por ruta; día del hecho no fijado",
    "MICHOACÁN · BUENAVISTA — ASESINAN A BALAZOS A UNA PAREJA Y A SU HIJO DE CUATRO AÑOS DENTRO DE UNA CAMIONETA",
    "Buenavista · <code>BRECHA A LA COL. LA PAREJITA</code> " + PR + " · publicado el viernes 11-DIC, por ruta (Proyecto Puente 2026/12/11: «Asesinan a balazos a joven pareja y a su hijo de cuatro años en Buenavista, Michoacán») · «Hallan asesinados a una pareja y su hijo de 4 años dentro de una camioneta en Buenavista» (Contramuro, titular) · <b>3 muertos</b>: un hombre, una mujer y un niño de 4 años, por titular (🔴 homicidio múltiple con un menor) · camioneta de redilas; aviso de campesinos " + PR + " · " + NOD,
    "<b>3 muertos</b>: una pareja y su hijo de 4 años", ["Proyecto Puente (2026/12/11)"], N=1, R=6, mu=3, hk=29, impacto="grande",
    nac="Quadratín México", campo="día del hecho no fijado; ninguna fuente institucional",
    desl="Sin ficha previa en La Parejita. El Sur (Acapulco) da a las víctimas como jornaleros de Cochoapa el Grande, Gro., y tres niños sobrevivientes en la caja de la camioneta: fuente única, no se integra. Blog del Narco: NO OFICIAL, no se usa."),
 ev(4, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Valle de Santiago (Zona Centro, calle Chapultepec)", "2026-12-11",
    "viernes 11, por ruta; ~20:00 (solo por resumen)", "VIE 11-DIC, POR RUTA", "viernes 11-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · VALLE DE SANTIAGO — ATAQUE A BALAZOS EN LA ZONA CENTRO: UN MUERTO Y DOS HERIDOS",
    "Valle de Santiago · <code>ZONA CENTRO, CALLE CHAPULTEPEC</code> " + PR + " · viernes 11-DIC, por ruta (Correo 2026/dec/11: «Ataque armado deja un muerto y dos heridos en plena Zona Centro de Valle de Santiago»; AM 2026/12/12: «Ataque en Valle de Santiago deja un muerto y dos heridos») · ~20:00 " + PR + " · <b>1 muerto y 2 heridos</b>, por titular; los heridos, un hombre de 42 o 46 años y un niño de 6, transeúntes " + PR + " (🔴 víctimas múltiples, un menor herido) · agresores en motocicleta " + PR + " · " + NOD,
    "<b>1 muerto y 2 heridos</b>; un menor entre ellos (resumen)", ["Correo (2026/dec/11)", "AM (2026/12/12)"], R=3, mu=1, he=2, hk=28, impacto="mediano",
    desl="El homicidio de abril de 2026 en la misma calle (Correo 2026/apr/14) es otro hecho. El aseguramiento federal de Cahuageo (ARG-170-ARM-006) es de otra comunidad del municipio y de otro día. Menor y su edad, solo por resumen: ningún titular los menciona."),
 ev(5, "rojo", "MX-GRO", "Sureste", "Guerrero", "Cuajinicuilapa (carretera federal Acapulco–Pinotepa, altura de Barajillas)", "2026-12-11",
    "viernes 11, por ruta; hora no fijada", "VIE 11-DIC, POR RUTA", "viernes 11-dic, por ruta; hora no fijada",
    "GUERRERO · CUAJINICUILAPA — ASESINAN A UN EXDIRIGENTE GANADERO EN LA CARRETERA ACAPULCO–PINOTEPA; SU ESPOSA Y UN TAXISTA, GRAVES (TITULAR SIN FECHA)",
    "Cuajinicuilapa · <code>CARRETERA FEDERAL ACAPULCO–PINOTEPA NACIONAL, ALTURA DE BARAJILLAS</code> " + PR + " · viernes 11-DIC, por ruta (El Diario de Chihuahua 2026/dec/11, nota de Reforma: «Asesinan a balazos a ex líder ganadero en Guerrero»; Resumen Latinoamericano 2026/12/12) · «Asesinan a exlíder ganadero en Cuajinicuilapa; su esposa y un taxista están graves» (Bajo Palabra, titular) · <b>1 muerto y 2 heridos graves</b>, por titular sin fecha en la ruta; Reforma habla de un acompañante herido " + PR + " (🔴 víctimas múltiples) · persecución; fusiles tipo AK-47 " + PR + " · " + NOD,
    "<b>1 muerto y 2 heridos</b> (titular sin fecha): exdirigente ganadero, su esposa y un taxista", ["El Diario de Chihuahua (2026/dec/11)", "Resumen Latinoamericano (2026/12/12)"], N=1, R=3, mu=1, he=2, hk=27, impacto="mediano",
    nac="Reforma", campo="hora no fijada; ninguna fuente institucional",
    desl="No es ARG-169-002 (El Terrero, 9-dic, exdirector de Seguridad Pública): otro día y otras víctimas. ARG-138-REC-001 (Cuajinicuilapa, octubre): otro hecho. Señuelo: el asesinato de un dirigente ganadero y su esposa en la misma carretera es de junio de 2026 (La Jornada 2026/06/08)."),
 ev(6, "rojo", "MX-CHH", "Noroeste", "Chihuahua", "Ciudad Juárez (terreno al suroriente)", "2026-12-11",
    "viernes 11, por ruta; madrugada (solo por resumen)", "VIE 11-DIC, POR RUTA", "viernes 11-dic, por ruta; hora solo por resumen",
    "CHIHUAHUA · CIUDAD JUÁREZ — HALLAN SIN VIDA A DOS HERMANAS DESAPARECIDAS DESDE INICIOS DE DICIEMBRE",
    "Ciudad Juárez · <code>TERRENO AL SURORIENTE, CERCA DE CIUDAD UNIVERSITARIA</code> " + PR + " · viernes 11-DIC, por ruta (Diario de Yucatán 2026/12/11: «Localizan sin vida a las hermanas … desaparecidas en Ciudad Juárez: Fiscalía confirma un detenido»; El Financiero 2026/12/11: «Hallan sin vida a …») · <b>2 mujeres halladas sin vida</b>, hermanas, por titular; 26 y 19 años " + PR + " (🔴 hallazgo múltiple de personas desaparecidas) · causa de muerte pendiente de necropsia " + PR + " · <b>1 detenido</b> por titular, antes del hallazgo; 8 o 9-dic según medios, pareja de una de ellas " + PR,
    "<b>2 mujeres</b> halladas sin vida tras su desaparición", ["Diario de Yucatán (2026/12/11)", "El Financiero (2026/12/11)"], N=2, R=4, cu=2, hk=25, impacto="grande",
    nac="El Financiero · Debate", campo="causa de muerte y lugar exacto solo por resumen; FGE Chihuahua citada, portal no disponible",
    desl="Sin ficha previa: ningún archivo de la serie registra a las hermanas. La detención (8 o 9-dic, resumen) es de la ventana de 169 y no abre ficha verde. La Verdad Juárez (2026/12/12, titular) involucra a una mujer policía en el homicidio: pendiente de confirmación institucional. Calibre 800 (2026/12/11) las cuenta como homicidios 12 y 13 de diciembre en Juárez: recuento de medio, no se usa."),
 ev(7, "rojo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. 20 de Noviembre)", "2026-12-11",
    "viernes 11, por ruta; hora no fijada", "VIE 11-DIC, POR RUTA", "viernes 11-dic, por ruta; hora no fijada",
    "SINALOA · MAZATLÁN — ASESINAN A UN HOMBRE Y UNA MUJER",
    "Mazatlán · <code>COL. 20 DE NOVIEMBRE</code> " + PR + " · viernes 11-DIC, por ruta (Línea Directa 2026-12-11: «Dos parejas son atacadas a balazos en Mazatlán; hay dos personas sin vida y dos heridos»; Los Noticieristas 2026/12/11: «Doble homicidio y pareja herida de bala tras ataques en Mazatlán») · <b>2 muertos</b>, por titular; una mujer y un hombre " + PR + " (🔴 homicidio múltiple) · un hombre armado que huyó a pie " + PR + " · " + NOD,
    "<b>2 muertos</b>; en una vivienda (resumen)", ["Línea Directa (2026-12-11)", "Los Noticieristas (2026/12/11)"], R=2, mu=2, hk=24, impacto="mediano",
    desl="Quadratín Sinaloa («Asesinan a balazos a mujer y hombre en Mazatlán», sin fecha en la ruta) puede ser el doble homicidio del 8-dic (Los Noticieristas 2026/12/8): no se usa. El ataque de la col. Francisco Villa de las mismas notas es ARG-170-014."),
 ev(8, "rojo", "MX-BCN", "Noroeste", "Baja California", "Ensenada (Valle de la Trinidad)", "2026-12-11",
    "viernes 11, por ruta; ~06:25 hora de BC, ~08:25 CDMX (solo por resumen)", "VIE 11-DIC, POR RUTA", "viernes 11-dic, por ruta; hora solo por resumen",
    "BAJA CALIFORNIA · ENSENADA — ATAQUE ARMADO E INCENDIO DE VEHÍCULOS EN VALLE DE LA TRINIDAD: UN MUERTO Y DOS LESIONADOS (TITULAR SIN FECHA)",
    "Ensenada · <code>VALLE DE LA TRINIDAD</code>, taller en Arroyo de León y Kiliwas " + PR + " · viernes 11-DIC, por ruta (El Imparcial 2026/12/11: «Incendian tres vehículos en taller mecánico y reportan detonaciones en Valle de la Trinidad»; El Vigía 2026/12/12: «Acecha violencia a Valle de la Trinidad») · ~06:25 hora local, ~08:25 CDMX " + PR + " · <b>1 hombre muerto y 2 lesionados</b> (Blanco y Negro, titular sin fecha); 1 lesionada embarazada según Jornada BC (titular sin fecha) (🔴 víctimas múltiples e incendio de vehículos) · <b>3 vehículos incendiados</b> (alcaldesa, " + RES + "; 4 según El Vigía) · " + NOD,
    "<b>1 muerto y 2 lesionados</b> (titular sin fecha); vehículos incendiados", ["El Imparcial (2026/12/11)", "El Vigía (2026/12/12)"], R=5, mu=1, he=2, hk=23, impacto="mediano",
    desl="Valle de la Trinidad solo figura en ARG-124-ARM-002 (septiembre, armamento): otro hecho. El multihomicidio de marzo y el enfrentamiento del 4-nov son hechos anteriores. «20 detenidos» (El Vigía, resumen): contexto no claro, no se usa. Otra muerte en Héroes de la Independencia, km 93+500 (El Vigía, resumen): no verificada, no abre ficha. Vehículos 3 o 4."),
 ev(9, "rojo", "MX-VER", "Golfo", "Veracruz", "Poza Rica (col. Manuel Ávila Camacho)", "2026-12-12",
    "publicado el sábado 12, por ruta; noche del viernes o madrugada del sábado (solo por resumen)", "PUBL. SÁB 12-DIC, POR RUTA", "publicado el sábado 12-dic, por ruta; hora no fijada",
    "VERACRUZ · POZA RICA — ATAQUE ARMADO EN LA COLONIA MANUEL ÁVILA CAMACHO DEJA DOS MUERTOS Y UN HERIDO",
    "Poza Rica · <code>COL. MANUEL ÁVILA CAMACHO</code>: campo municipal Lorenzo Ichante (La Nigua, El Piñero) o un bar (Imagen del Golfo) · publicado el sábado 12-DIC, por ruta (Imagen del Golfo 20261212: «Ataque armado en bar de Poza Rica deja dos muertos y un herido en plena celebración guadalupana») · noche del viernes 11 (El Piñero) o madrugada del sábado 12 (La Nigua) " + PR + " · " + FR + " · <code>UNA SOLA FUENTE FECHADA</code> · <b>2 hombres muertos y 1 herido</b>, por titular; grave " + PR + " (🔴 homicidio múltiple) · agresores que bajaron de un vehículo " + PR + " · " + NOD,
    "<b>2 muertos y 1 herido</b>", ["Imagen del Golfo (20261212)"], R=3, mu=2, he=1, hk=22, impacto="mediano",
    campo="una sola fuente fechada; lugar exacto y hora contradichos; ninguna fuente institucional",
    desl="El ataque al depósito frente a Plaza Garibaldi, en la misma colonia, es de mayo de 2026 (El Independiente 2026/05/22): otro hecho; a él corresponde «dos muertos y tres heridos» (La Nigua, sin fecha). La Nigua y El Piñero, sin fecha en la ruta: mismo hecho."),
 # ======================= AMARILLOS
 ev(10, "amarillo", "MX-VER", "Golfo", "Veracruz", "Coatzacoalcos (col. Popular Morelos)", "2026-12-11",
    "publicado el viernes 11, por ruta; hora no fijada", "PUBL. VIE 11-DIC, POR RUTA", "publicado el viernes 11-dic, por ruta; hora no fijada",
    "VERACRUZ · COATZACOALCOS — MATAN A UN MECÁNICO EN LA COLONIA POPULAR MORELOS",
    "Coatzacoalcos · <code>COL. POPULAR MORELOS</code> · publicado el viernes 11-DIC, por ruta (Diario del Istmo 20261211: «…matan a un hombre frente a un taller mecánico»; Imagen de Veracruz 20261211: «Asesinan a mecánico dentro de su vivienda…»; Golpe Político 2026/12/11) · <code>LUGAR CONTRADICHO: TALLER O VIVIENDA</code> · <b>1 hombre muerto</b>, por titular; presunto mecánico " + PR + " (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b>, mecánico", ["Diario del Istmo (20261211)", "Imagen de Veracruz (20261211)"], R=5, mu=1, hk=14,
    campo="hora no fijada; ninguna fuente institucional",
    desl="Sin ficha previa en la col. Popular Morelos. Municipio Sur y El Diario de Minatitlán (rutas del 11), que lo sitúan en el domicilio: mismo hecho."),
 ev(11, "amarillo", "MX-GUA", "Occidente", "Guanajuato", "Irapuato (col. Los Álamos)", "2026-12-10",
    "jueves 10, por ruta; ~21:30 (solo por resumen)", "JUE 10-DIC, POR RUTA", "jueves 10-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · IRAPUATO — ASESINAN A UN HOMBRE EN LA COLONIA LOS ÁLAMOS",
    "Irapuato · <code>COL. LOS ÁLAMOS</code> · jueves 10-DIC, por ruta (AM 2026/12/10; La Silla Rota 2026/12/11) · ~21:30 " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b> (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b>", ["AM (2026/12/10)", "La Silla Rota (2026/12/11)"], N=1, R=1, mu=1, hk=13, nac="La Silla Rota",
    desl="Un posible hecho distinto en el bulevar Migrante (Correo 2026/dec/11, resumen) no abre ficha sin titular que lo fije."),
 ev(12, "amarillo", "MX-NLE", "Noreste", "Nuevo León", "Monterrey (col. Topo Chico)", "2026-12-10",
    "jueves 10, por ruta; ~20:30 (solo por resumen)", "JUE 10-DIC, POR RUTA", "jueves 10-dic, por ruta; hora solo por resumen",
    "NUEVO LEÓN · MONTERREY — MATAN A BALAZOS A UN HOMBRE AFUERA DE SU CASA EN LA COLONIA TOPO CHICO",
    "Monterrey · <code>COL. TOPO CHICO</code> · jueves 10-DIC, por ruta (MVS 2026/12/10: «Matan a balazos a un hombre afuera de su casa en la colonia Topo Chico») · ~20:30 " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, por titular; ~50 o 54 años " + PR + " (🟡 homicidio doloso único) · <code>UNA SOLA FUENTE FECHADA</code> · " + NOD,
    "<b>1 muerto</b> afuera de su casa", ["MVS (2026/12/10)"], N=1, mu=1, hk=12, conf="★★☆☆☆", nac="MVS",
    campo="una sola fuente fechada", desl="FUENTE ÚNICA con fecha; Info7 y N+, sin fecha en la ruta: mismo hecho (54 años, Info7). Sin ficha previa en Topo Chico."),
 ev(13, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (centro de la sindicatura de Villa Unión)", "2026-12-11",
    "viernes 11, por ruta; hora no fijada", "VIE 11-DIC, POR RUTA", "viernes 11-dic, por ruta; hora no fijada",
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UNA MUJER EN EL CENTRO DE VILLA UNIÓN",
    "Mazatlán · <code>CENTRO DE LA SINDICATURA DE VILLA UNIÓN</code> · viernes 11-DIC, por ruta (Línea Directa 2026-12-11: «Asesinan a balazos a … en el Centro de la sindicatura de Villa Unión, Mazatlán») · <b>1 mujer muerta</b>, por titular (🟡 homicidio doloso único) · " + FU + " · " + NOD,
    "<b>1 muerta</b>, mujer", ["Línea Directa (2026-12-11)"], R=1, mu=1, hk=11, conf="★★☆☆☆",
    campo="fuente única", desl="FUENTE ÚNICA con fecha. Villa Unión figura en ARG-132-REC-002 y ARG-139-001: otros hechos."),
 ev(14, "rojo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Francisco Villa)", "2026-12-11",
    "viernes 11, por ruta; hora no fijada; muerte publicada el sábado 12, hora no fijada", "VIE 11-DIC, POR RUTA", "viernes 11-dic, por ruta; muerte publicada el 12-dic, hora no fijada",
    "SINALOA · MAZATLÁN — ATACAN A BALAZOS A UNA PAREJA EN LA COLONIA FRANCISCO VILLA: MUERE EL HOMBRE, LA MUJER QUEDA HERIDA",
    "Mazatlán · <code>COL. FRANCISCO VILLA</code> " + PR + " · viernes 11-DIC, por ruta (Línea Directa 2026-12-11: «…hay dos personas sin vida y dos heridos»; Los Noticieristas 2026/12/11: «Doble homicidio y pareja herida de bala…») · pareja herida, por titular · Línea Directa 2026-12-12: «Pierde la vida … tras agresión armada en la Francisco Villa, en Mazatlán»: <b>1 hombre muerto y 1 mujer herida</b> (🔴 víctimas múltiples) · " + FR + " (publicación de la muerte) · pistoleros entraron a la fuerza; la mujer, herida en una pierna " + PR + " · " + NOD,
    "<b>1 muerto y 1 herida</b>: pareja atacada; en su domicilio (resumen)", ["Línea Directa (2026-12-11)", "Línea Directa (2026-12-12)"], R=2, mu=1, he=1, hk=21, impacto="mediano",
    campo="colonia y mecánica solo por resumen; ninguna fuente institucional",
    desl="Misma nota que ARG-170-007; otra colonia (resumen): se separan. No es ARG-169-008 (bodega de la misma colonia, 9-dic). La muerte del hombre se publicó el 12-dic: la ficha pasa de herida doble a homicidio con víctimas múltiples."),
 ev(15, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (El Toreo)", "2026-12-10",
    "jueves 10, por ruta; hora no fijada", "JUE 10-DIC, POR RUTA", "jueves 10-dic, por ruta; hora no fijada",
    "SINALOA · MAZATLÁN — UN HOMBRE DISPARA CONTRA LA MUJER QUE MANTENÍA COMO REHÉN Y RESULTA HERIDO POR LA POLICÍA",
    "Mazatlán · <code>EL TOREO</code>, un restaurante " + PR + " · jueves 10-DIC, por ruta (Los Noticieristas 2026/12/10: «Hombre resulta herido tras enfrentamiento con policías en Mazatlán») · «Hombre dispara contra mujer que mantenía como rehén en Mazatlán» (Meganoticias, titular sin fecha) · " + AP + " · " + RET + " · <b>1 mujer herida</b>, por titular; el agresor, herido por los policías (🟡 confrontación con la autoridad durante su intervención) · ambos graves " + PR,
    "<b>1 herida</b>, rehén; agresor herido por la policía", ["Los Noticieristas (2026/12/10)"], R=2, he=1, hk=9,
    campo="lugar y estado de los heridos solo por resumen; ninguna fuente institucional",
    desl="«Jardines del Toreo» (colonia alterna de ARG-169-008) es otro hecho."),
 # ======================= VERDES
 ev(16, "verde", "MX-SON", "Noroeste", "Sonora", "Cajeme (Ciudad Obregón)", "2026-12-11",
    "publicado el viernes 11, por ruta; día de la detención no publicado", "PUBL. VIE 11-DIC, POR RUTA", "publicado el viernes 11-dic, por ruta; día de la detención no publicado",
    "SONORA · CAJEME — LA FISCALÍA DETIENE A DOS PERSONAS POR EL HOMICIDIO DE UN MILITAR EN CIUDAD OBREGÓN",
    "Cajeme · <code>CIUDAD OBREGÓN</code> · publicado el viernes 11-DIC, por ruta (Tribuna 2026/12/11: «Militar de 22 años fue perseguido y ejecutado en Ciudad Obregón; FGJES ya detuvo a dos implicados»; Telemax 2026/12/11) · " + RETP + " · <b>2 detenidos</b>, por titular · FGJES; análisis de videograbaciones del C5i " + PR + " · el homicidio es ARG-170-REC-001",
    "<b>2 detenidos</b> por el homicidio de un militar", ["Tribuna (2026/12/11)", "Telemax (2026/12/11)"], N=1, R=4, hk=10,
    nac="Milenio", campo="día de la detención no publicado; FGJES citada por medios",
    desl="Delito (9-dic, ventana de 169) y detención publicados en ventanas distintas: dos fichas (ARG-170-REC-001 y esta). Expreso y Diario del Yaqui, sin fecha en la ruta: mismo hecho."),
 ev(17, "verde", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (fracc. Jardines de la Rivera)", "2026-12-10",
    "jueves 10, por agregado federal; hora no publicada", "JUE 10-DIC, AGREGADO", "jueves 10-dic, por agregado federal; hora no publicada",
    "SINALOA · MAZATLÁN — DETIENEN A UN HOMBRE, ASEGURAN CINCO ARMAS Y LIBERAN A UNA PERSONA PRIVADA DE LA LIBERTAD",
    "Mazatlán · <code>FRACC. JARDINES DE LA RIVERA</code> · jueves 10-DIC, agregado federal de las acciones del 10 (publicado el 11-dic 09:37, leído) · hora no publicada · " + AP + " · " + RET + " · Ejército, GN, Fiscalía y Policía Estatal · <b>1 detenido</b> · <b>1 persona liberada</b> (agregado; 2 según Azteca Sinaloa y Sinaloa Hoy, titulares sin fecha) · <b>5 armas de fuego</b> sin categoría, 15 cargadores y 294 cartuchos (agregado) · sin enfrentamiento publicado",
    "<b>1 liberada</b>; 1 detenido; 5 armas", ["gob.mx/sspc, agregado del 10 (11-dic 09:37)", "Los Noticieristas (2026/12/11)"], I=1, R=4, hk=11, impacto="mediano",
    conf="★★★★☆", inst="Gabinete de Seguridad (agregado leído)", campo="hora no publicada; liberados 1 o 2",
    desl="Sin ficha previa en Jardines de la Rivera. Meganoticias y Café Negro, sin fecha en la ruta: mismo hecho. El resumidor atribuyó al Gabinete una cifra de liberados que el agregado no desglosa más allá de «una persona»."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
F = {
 "001": dict(tipo="homicidio", lug="Comercio de la calle Iturbide, centro de Matías Romero, Istmo (resumen)", cuando="Jue 10-dic (ruta) · ~09:40 (resumen)", vic="<b>2 muertos</b>: el coordinador municipal del PAN, aspirante a la presidencia municipal (titulares), y <b>una mujer</b> sin identificar (titular de ADN40) · su hija, aspirante a la alcaldía, fue asesinada en septiembre (titular de La Jornada 2026/12/10)", agr="Dos sujetos en motocicleta (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos dentro de un comercio</b> (resumen); vehículo hallado calcinado (titular de Milenio, sin fecha)", armas="Arma de fuego; calibre no publicado", aut="FGE Oaxaca, Vicefiscalía del Istmo (citada)", rsv="lugar exacto por resumen"),
 "002": dict(tipo="hallazgo", lug="Costado de la carretera federal 45, tramo Salamanca–Celaya, acceso a la col. Villa Salamanca 400 (titulares)", cuando="Jue 10-dic (ruta) · reporte ~08:30 o ~10:00 (resumen, contradicho)", vic="<b>Un hombre y una mujer asesinados</b>, con huellas de violencia (titulares); ~35 y ~25 años, sin identificar (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Cuerpos abandonados junto a la carretera</b>; sin casquillos en el sitio, posible traslado (resumen)", armas="Arma de fuego (resumen); calibre no publicado", aut="FGE Guanajuato (resumen)", rsv="hora por resumen"),
 "003": dict(tipo="homicidio", lug="Brecha de terracería hacia la col. La Parejita, Buenavista, Tierra Caliente (resumen)", cuando="Publicado vie 11-dic (ruta) · hora no fijada", vic="<b>3 muertos</b>: una pareja y su hijo de 4 años (titulares); 26 y 23 años los adultos (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra una familia dentro de una camioneta de redilas</b> (titulares)", armas="Arma de fuego; calibre no publicado", aut="Policía Municipal · Ejército · FGE Michoacán (resumen)", rsv="día del hecho no fijado"),
 "004": dict(tipo="homicidio", lug="Calle Chapultepec, entre Zaragoza y Obregón, Zona Centro, cerca de una primaria (resumen)", cuando="Vie 11-dic (ruta) · ~20:00 (resumen)", vic="<b>1 hombre muerto</b> · <b>2 heridos</b> (titulares): un hombre de 42 o 46 años y un niño de 6, padre e hijo, ajenos al ataque (resumen)", agr="Ocupantes de una motocicleta que perseguían a la víctima (testigos, resumen) · <b>0 detenidos</b>", modus="<b>Persecución y disparos en la vía pública</b> con transeúntes (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="menor y edad solo por resumen"),
 "005": dict(tipo="homicidio", lug="Carretera federal Acapulco–Pinotepa Nacional, altura de Barajillas, Costa Chica (resumen)", cuando="Vie 11-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b>, expresidente de la Unión Ganadera local (titular); exmilitante del PRI y del PVEM (resumen) · <b>2 heridos graves</b>: su esposa, exregidora, y un taxista (titular de Bajo Palabra; cargo por resumen)", agr="Hombres armados (resumen) · <b>0 detenidos</b>", modus="<b>Persecución y disparos contra una camioneta</b>, que chocó con un taxi en la huida (resumen)", armas="Fusiles tipo AK-47 (resumen)", aut="—", rsv="heridos: 2 (titular sin fecha) o 1"),
 "006": dict(tipo="hallazgo", lug="Terreno al suroriente de Ciudad Juárez, cerca de Ciudad Universitaria (resumen; versiones difieren)", cuando="Vie 11-dic (ruta) · madrugada (resumen) · desaparecidas desde el 4 o el 5-dic (resumen) · audiencia del detenido anunciada para el 14-dic (resumen)", vic="<b>2 mujeres</b>, hermanas (titulares), de 26 y 19 años (resumen)", agr="<b>1 detenido</b> por su desaparición (titular de Diario de Yucatán); el 8 o el 9-dic, pareja de una de ellas (resumen)", modus="<b>Desaparición y hallazgo en un terreno</b> (titulares); causa de muerte pendiente de necropsia (resumen)", armas="—", aut="FGE Chihuahua (citada; portal no disponible)", rsv="causa de muerte por resumen"),
 "007": dict(tipo="homicidio", lug="Vivienda de la col. 20 de Noviembre, Mazatlán (resumen)", cuando="Vie 11-dic (ruta) · hora no fijada", vic="<b>2 muertos</b> (titulares): una mujer y un hombre (resumen)", agr="Un hombre armado que huyó corriendo (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a balazos dentro de un domicilio</b> (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="colonia por resumen"),
 "008": dict(tipo="homicidio", lug="Taller mecánico en Arroyo de León y Kiliwas, Valle de la Trinidad, Ensenada (resumen)", cuando="Vie 11-dic (ruta) · ~06:25 hora de BC = ~08:25 CDMX (resumen)", vic="<b>1 hombre muerto</b> (titulares) · <b>2 lesionados</b> (titular de Blanco y Negro, sin fecha); 1 según Jornada BC, una mujer embarazada (titular sin fecha)", agr="No identificados · <b>0 detenidos</b> (resumen)", modus="<b>Disparos e incendio de 3 vehículos en un taller</b> (titular de El Imparcial); 4 según El Vigía (resumen)", armas="Arma de fuego; calibre no publicado", aut="Defensa · Marina · FESC · Policía Municipal de Ensenada (resumen); clases suspendidas", rsv="muerto y lesionados solo en titulares sin fecha"),
 "009": dict(tipo="homicidio", lug="Col. Manuel Ávila Camacho, Poza Rica: campo Lorenzo Ichante (La Nigua, El Piñero) o un bar (Imagen del Golfo)", cuando="Publicado sáb 12-dic (ruta) · noche del vie 11 o madrugada del sáb 12 (resumen)", vic="<b>2 hombres muertos y 1 herido</b> (titulares); grave (resumen)", agr="Hombres que bajaron de un vehículo (resumen) · <b>0 detenidos</b>", modus="<b>Disparos contra un grupo</b> durante la celebración guadalupana (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="lugar y hora contradichos"),
 "010": dict(tipo="homicidio", lug="Col. Popular Morelos, Coatzacoalcos: frente a un taller (Diario del Istmo) o dentro de su vivienda (Imagen de Veracruz)", cuando="Publicado vie 11-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b>, mecánico (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b>; dos sicarios llegaron a su domicilio (Municipio Sur, resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="lugar contradicho"),
 "011": dict(tipo="homicidio", lug="Col. Los Álamos, Irapuato (rutas)", cuando="Jue 10-dic (ruta) · ~21:30 (resumen)", vic="<b>1 hombre muerto</b>", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "012": dict(tipo="homicidio", lug="Afuera de su casa, col. Topo Chico, Monterrey (titular)", cuando="Jue 10-dic (ruta) · ~20:30 (resumen)", vic="<b>1 hombre muerto</b> (titular); ~50 o 54 años (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos afuera de un domicilio</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="una sola fuente fechada"),
 "013": dict(tipo="homicidio", lug="Centro de la sindicatura de Villa Unión, Mazatlán (titular)", cuando="Vie 11-dic (ruta) · hora no fijada", vic="<b>1 mujer muerta</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="fuente única"),
 "014": dict(tipo="homicidio", lug="Domicilio de la col. Francisco Villa, Mazatlán (resumen)", cuando="Vie 11-dic (ruta) · hora no fijada · muerte publicada el sáb 12-dic, hora no fijada", vic="<b>1 hombre muerto</b> en el hospital (titular del 12-dic) y <b>1 mujer herida</b>, su esposa, en una pierna (resumen)", agr="Pistoleros que entraron a la fuerza; dos según una nota (resumen) · <b>0 detenidos</b>", modus="<b>Irrupción armada en un domicilio</b> (resumen)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="colonia por resumen"),
 "015": dict(tipo="agresion", lug="Restaurante en El Toreo, Mazatlán (resumen)", cuando="Jue 10-dic (ruta) · hora no fijada", vic="<b>1 mujer herida</b>, retenida como rehén (titular de Meganoticias); grave (resumen)", agr="<b>1 hombre</b>, herido por los policías (titular); grave (resumen)", modus="<b>Toma de rehén y disparos</b>; enfrentamiento con policías (titulares)", armas="Arma de fuego; calibre no publicado", aut="Policías (titular); estatales según la SSP Sinaloa (resumen)", rsv="detención no publicada"),
 "016": dict(tipo="detencion", lug="Ciudad Obregón, Cajeme (titulares)", cuando="Publicado vie 11-dic (ruta) · día de la detención no publicado", vic="—", agr="<b>2 detenidos</b>, probables participantes en el homicidio del militar (titulares; cita de la FGJES por resumen)", modus="<b>Detención con apoyo de videograbaciones del C5i</b> (resumen)", armas="—", aut="FGJES (citada por medios)", rsv="día de la detención no publicado"),
 "017": dict(tipo="rescate", lug="Fracc. Jardines de la Rivera, Mazatlán (agregado)", cuando="Jue 10-dic (agregado de las acciones del 10) · hora no publicada", vic="<b>1 persona privada de la libertad, liberada</b> (agregado); 2 según Azteca Sinaloa y Sinaloa Hoy (titulares)", agr="<b>1 hombre detenido</b> (agregado), en flagrancia (resumen)", modus="<b>Liberación de una víctima y aseguramiento</b> (agregado)", armas="<b>5 armas de fuego</b> sin categoría (agregado); desglose de munición y equipo en <a href=\"#ARG-170-ARM-004\"><code>ARG-170-ARM-004</code></a>", aut="Ejército · GN · Fiscalía de Sinaloa · Policía Estatal (agregado)", rsv="liberados: 1 o 2"),
 "REC-001": dict(tipo="autoridad", lug="Calle Yocupicio y Pascual Orozco, col. Cajeme, Ciudad Obregón (cruce solo por resumen)", cuando="Mié 9-dic · ~21:00–21:20 hora de Sonora, ~22:00 CDMX (resumen) · ventana de ARGOS 169", vic="<b>1 militar muerto</b>, 22 años (titulares de Tribuna y Omnia; 23 o 25 en otras notas); del 60 Batallón de Infantería, atacado afuera de su domicilio (resumen)", agr="Perseguido y atacado; 13 casquillos (resumen) · <b>2 detenidos</b> en ARG-170-016", modus="<b>Persecución y ejecución en la vía pública</b> (titular de Tribuna: «fue perseguido y ejecutado»)", armas="Arma de fuego; 13 casquillos (resumen); calibre no publicado", aut="Defensa · FGJES", rsv="día y hora por resumen"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana.
SEN = [
 dict(id="ARG-170-SEN-001", fis="FGE Oaxaca · boletín 3,063 del 11-dic 08:28 (leído)", ent="Oaxaca · San Pedro Pochutla (barrio Chapingo)", delito="Homicidio calificado (hecho del 13-dic-2024)", n=2, pena="30 años a cada una; 60 en conjunto (boletín)", multa="no publicada", rep="542,850 pesos (boletín)", tipo="Sentencia condenatoria · Tribunal de Enjuiciamiento", firme="no informada"),
 dict(id="ARG-170-SEN-002", fis="FGE Oaxaca · boletín 3,060 del 10-dic 08:30 (leído)", ent="Oaxaca · San Pedro Pochutla (caja de ahorro)", delito="Fraude genérico en agravio de 53 personas (boletín)", n=1, pena="210 años como pena definitiva; 318 impuestos, limitados por la ley (boletín)", multa="68,715 pesos", rep="13,079,387.25 pesos (boletín)", tipo="Sentencia condenatoria", firme="no informada"),
 dict(id="ARG-170-SEN-003", fis="FGE Yucatán · comunicado del 11-dic (leído)", ent="Yucatán · Kanasín", delito="Robo de vehículo automotor (causa penal 04/2025, juicio 95/2026)", n=1, pena="10 años (comunicado)", multa="21,714 pesos", rep="se cuantificará ante el Juez de Ejecución", tipo="Sentencia condenatoria", firme="no informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (3, 4)
PENA_M = (30 + 30 + 210 + 10) * 12
assert PENA_M == 3360

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = [
 dict(id="ARG-170-REC-001", estado="MX-SON", region="Noroeste", fecha="2026-12-09", hora="~21:00 hora de Sonora (solo por resumen)", orig="ARGOS 169", col_orig="rojo", mu=0, he=0, cu=0,
  ent="Sonora", mun="Cajeme (col. Cajeme, Ciudad Obregón)", dia="MIÉ 9-DIC, POR RESUMEN",
  fecha_txt="miércoles 9-dic, ~21:00 hora de Sonora, solo por resumen: ventana de ARGOS 169",
  title="SONORA · CAJEME — PERSIGUEN Y ASESINAN A BALAZOS A UN MILITAR DE 22 AÑOS EN CIUDAD OBREGÓN",
  hecho="<code>VENTANA DE ORIGEN: ARGOS 169</code> (miércoles 9, ~21:00 hora de Sonora, ~22:00 CDMX " + PR + "; ARGOS 169 cerró a las 06:22 del 10 sin este hecho) · " + DSR + " · Cajeme · <code>COL. CAJEME</code> · Proyecto Puente 2026/12/10: «Asesinan a balazos a elemento del Ejército Mexicano en Ciudad Obregón, Sonora»; Tribuna 2026/12/11: «Militar de 22 años fue perseguido y ejecutado en Ciudad Obregón…» · <b>1 militar muerto</b>, por titular (🔴 muerte de personal de las fuerzas armadas) · 13 casquillos " + PR + " · 2 detenidos en ARG-170-016 · no entra en los totales de este corte",
  panel="<b>1 militar muerto</b> en la vía pública", inst=SB, nac="Milenio",
  conf="★★★☆☆", campo="día y hora solo por resumen; ninguna fuente institucional", I=0, N=1, R=5, A=0,
  fechadas=["Proyecto Puente (2026/12/10)", "Tribuna (2026/12/11)"], estatus="Parcialmente corroborado",
  desl="No figura en ARGOS 169 ni en ediciones anteriores (Cajeme solo en ARG-126-001, ARG-133-REC-005 y ARG-142-011: otros hechos). Meganoticias, Expreso, Diario del Yaqui, Infonogales y Entorno Informativo, sin fecha en la ruta: mismo hecho."),
]
for r in R:
    r["F"] = F["REC-001"]
    r["color"] = "rec"; r["impacto"] = "grande"

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
D10 = "jue 10-dic (agregado del 10); hora no publicada · <code>APERTURA</code>"
D9 = "mié 9-dic (agregado o comunicado) · " + EAP
def A(i, est, reg, ent, mun, c, corp, nota, fecha="2026-12-09", ftxt=D9, nd=None, ficha=None, fuentes=None, color="verde", conf="Medio"):
    d = dict(id=f"ARG-170-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf=conf, nota=nota, integra=True, ficha=ficha or f"ARG-170-ARM-{i:03d}", fuentes=fuentes or [BF9])
    if nd: d["nd"] = nd
    return d
ARM = [
 # --- del corte: agregado de las acciones del 10-dic, publicado el 11-dic 09:37
 A(1, "MX-DUR", "Noroeste", "Durango", "Cuencamé", [0, 2, 0, 0, 156, 6, 0, 0, 0, 2], "FGR y SSPC",
   "agregado leído; 2 vehículos; sin comunicado estatal", fecha="2026-12-10", ftxt=D10, fuentes=[BF10]),
 A(2, "MX-JAL", "Occidente", "Jalisco", "Tonalá (col. Hipódromo)", [0, 2, 0, 0, 90, 3, 0, 0, 0, 2], "GN y Ejército",
   "agregado leído; uno de los detenidos, señalado operador logístico y financiero; las notas ubican la captura en La Jauja o Hacienda Real", fecha="2026-12-10", ftxt=D10, fuentes=[BF10]),
 A(3, "MX-PUE", "Centro", "Puebla", "Hueyapan (col. Centro)", [0, 5, 0, 0, 328, 13, 0, 0, 0, 1], "Marina y Policía Estatal",
   "agregado leído; 7 chalecos, 2 vehículos y 101 ponchallantas", fecha="2026-12-10", ftxt=D10, fuentes=[BF10]),
 A(4, "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (fracc. Jardines de la Rivera)", [0, 0, 5, 0, 294, 15, 0, 0, 0, 1], "Ejército, GN, Fiscalía y Policía Estatal",
   "agregado leído; «cinco armas de fuego» sin categoría; 4 chalecos, 1 vehículo y 1 motocicleta", fecha="2026-12-10", ftxt=D10, ficha="ARG-170-017", fuentes=[BF10]),
 A(5, "MX-VER", "Golfo", "Veracruz", "Naranjos (localidad Morelos)", [1, 0, 0, 0, 6, 0, 0, 0, 0, 1], "Marina y Policía Estatal",
   "agregado leído", fecha="2026-12-10", ftxt=D10, fuentes=[BF10]),
 # --- agregado de las acciones del 9-dic (publicado el 10-dic 10:50) y comunicados del 10-dic: EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE
 A(6, "MX-GUA", "Occidente", "Guanajuato", "Valle de Santiago (comunidad Cahuageo)", [4, 8, 0, 0, 190, 21, 0, 0, 0, 9], "GN, Ejército y Policía Estatal",
   "agregado leído; entre los detenidos, un menor de edad y una persona extranjera; 4 chalecos; sin enfrentamiento publicado"),
 A(7, "MX-NAY", "Occidente", "Nayarit", "Amatlán de Cañas", [1, 0, 0, 0, 70, 160, 0, 0, 0, 0], "Ejército",
   "agregado leído; 59,600 dosis de metanfetamina, 5 kg de cocaína y 50 kg de marihuana · 160 cargadores frente a 70 cartuchos: cifra literal del agregado, relación atípica, pendiente de cotejo con la Defensa"),
 A(8, "MX-SIN", "Noroeste", "Sinaloa", "Concordia (poblado Mesillas)", [0, 1, 0, 0, 1369, 6, 0, 0, 0, 0], "Ejército",
   "agregado leído; 2 chalecos"),
 A(9, "MX-SIN", "Noroeste", "Sinaloa", "Culiacán", [1, 1, 0, 0, 180, 7, 0, 0, 0, 1], "Ejército y Policía Estatal",
   "agregado y comunicado de la Defensa leídos: se cuenta una vez; detenido en flagrancia el 9-dic, señalado operador logístico y financiero", fuentes=[BF9, DEFN]),
 A(10, "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (Ejido Campo El Diez)", [0, 2, 0, 0, 111, 5, 0, 0, 0, 0], "Ejército",
   "agregado leído; 1 vehículo; es el aseguramiento de la agresión a militares que ARGOS 169 publicó sin cantidad; sin detenidos en el renglón", ficha="ARG-169-001", color="rojo"),
 A(11, "MX-SIN", "Noroeste", "Sinaloa", "Salvador Alvarado (col. Militar)", [0, 4, 0, 0, 1288, 58, 0, 0, 0, 4], "Ejército",
   "agregado leído; 2 vehículos"),
 A(12, "MX-GRO", "Sureste", "Guerrero", "Acapulco (Vía Rápida, col. Centro)", [0, 0, 0, 0, 9, 0, 0, 0, 0, 2], "FGE Guerrero",
   "comunicado leído; detenidos el 9-dic, presuntos integrantes del grupo «GNG»; sin armas", fuentes=[FGG]),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-169-001", "Sinaloa", "Culiacán (Campo El Diez)", "detenidos: 2 (titular de Línea Directa) o 4 (titular de Meganoticias)", "SSPE Sinaloa citada por medios; el agregado federal no publica detenidos"),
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
HORAS = 50 + 14 / 60
DENS = f"{len(E) / HORAS:.2f}".replace(".", ",")
RPH = f"{cnt['rojo'] / HORAS:.2f}".replace(".", ",")
ENT_ROJO = sorted(set(e["estado"] for e in E if e["color"] == "rojo"))
RREG = {g: sum(1 for e in E if e["color"] == "rojo" and e["region"] == g) for g in ("Noroeste", "Noreste", "Occidente", "Centro", "Golfo", "Sureste")}
AREG = {}
for a in [a for a in ARM if a["integra"]]:
    g = AREG.setdefault(a["region"], [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
EAPN = sum(sum(a["c"][:3]) for a in ARM if a["integra"] and "EVENTO ANTERIOR" in a["fecha_txt"])
# ventana (V) y eventos anteriores publicados durante el corte (P) nunca se suman entre sí
TOTP = [sum(a["c"][i] for a in ARM if a["integra"] and "EVENTO ANTERIOR" in a["fecha_txt"]) for i in range(10)]
TOTV = [TOT[i] - TOTP[i] for i in range(10)]
ARMASV = sum(TOTV[:3])
assert TOTV == [1, 9, 5, 0, 874, 37, 0, 0, 0, 7] and TOTP == [6, 16, 0, 0, 3217, 257, 0, 0, 0, 16] and ARMASV == 15, (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    g = (AREGP if "EVENTO ANTERIOR" in a["fecha_txt"] else AREGV).setdefault(a["region"], [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert TOT == [7, 25, 5, 0, 4091, 294, 0, 0, 0, 23] and ARMAS == 37, (TOT, ND)
assert EAPN == 22, EAPN
EAPC = [sum(a["c"][i] for a in ARM if a["integra"] and "EVENTO ANTERIOR" in a["fecha_txt"]) for i in (4, 5, 9)]
assert EAPC == [3217, 257, 16], EAPC
assert AREG == {"Noroeste": [16, 3398, 97, 8], "Occidente": [15, 350, 184, 11], "Centro": [5, 328, 13, 1], "Golfo": [1, 6, 0, 1], "Sureste": [0, 9, 0, 2]}, AREG
assert cnt == {"rojo": 10, "amarillo": 5, "verde": 2}, cnt
assert cnt_rec == {"rojo": 1, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (19, 9, 2), (MU, HE, CU)
assert DENS == "0,34" and RPH == "0,20", (DENS, RPH)
assert (NAP, NFR, NRET) == (6, 2, 7), (NAP, NFR, NRET)
assert len(ENT) == 10 and len(ENT_ROJO) == 8, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 4, "Noreste": 0, "Occidente": 3, "Centro": 0, "Golfo": 1, "Sureste": 2}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-170-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-10" <= x["fecha"] <= "2026-12-12", x["id"]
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
 "explosivo": '<path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M5 19l3-3M16 8l3-3"/><circle cx="12" cy="12" r="3"/>',
 "hechos": '<path d="M8 6h13M8 12h13M8 18h13M3 6h1M3 12h1M3 18h1"/>',
 "muertos": '<path d="M12 3v18M7 8h10"/>',
 "heridos": '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
 "cuerpos": '<path d="M6 21V10a6 6 0 0 1 12 0v11M4 21h16M12 9v5M10 11h4"/>',
 "recup": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5"/>',
 "entidades": '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2"/>',
 "detenidos": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "laboratorio": '<path d="M9 3h6M10 3v6L4 19a1.5 1.5 0 0 0 1.3 2h13.4a1.5 1.5 0 0 0 1.3-2L14 9V3"/><path d="M7 15h10"/>',
 "sentencia": '<path d="M5 21h14M12 3v14M6 8l6-5 6 5M4 13l2-5 2 5a2 2 0 0 1-4 0zM16 13l2-5 2 5a2 2 0 0 1-4 0z"/>',
}
def svg(k, w=14):
    return f'<svg class="ico" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-2px;flex:none;">{_P[k]}</svg>'
TIPO_TXT = {"homicidio": "Homicidio", "autoridad": "Agresión a autoridad", "hallazgo": "Hallazgo de cuerpos", "agresion": "Agresión armada", "detencion": "Detención", "rescate": "Localización de víctimas", "explosivo": "Ataque con explosivos", "laboratorio": "Laboratorio clandestino"}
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
    if RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 06:22 del 10, pasa a ARGOS 169")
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
head = head.replace("<title>ARGOS 169 — Reporte Nacional de Seguridad — 2026-12-10</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE OAXACA EL PARTE DEL ATAQUE: IDENTIDAD DE LA SEGUNDA VÍCTIMA Y LUGAR EXACTO</b> (ARG-170-001).
      <br><b>2. SOLICITE A LA FISCALÍA DE GUANAJUATO LA IDENTIFICACIÓN DE LAS VÍCTIMAS Y EL ESTADO DE LOS HERIDOS</b> (ARG-170-002, -004).
      <br><b>3. SOLICITE A LAS FISCALÍAS DE MICHOACÁN Y GUERRERO LA IDENTIDAD Y EL ORIGEN DE LAS VÍCTIMAS</b> (ARG-170-003).
      <br><b>4. SOLICITE A LA FISCALÍA DE CHIHUAHUA LA CAUSA DE MUERTE Y LA SITUACIÓN JURÍDICA DEL DETENIDO; VIGILE LA AUDIENCIA ANUNCIADA PARA EL 14-DIC</b> (ARG-170-006).
      <br><b>5. SOLICITE A LA DEFENSA Y A LA FISCALÍA DE SONORA HORA, ARMA Y MÓVIL DEL HOMICIDIO, Y A LA FISCALÍA DE SINALOA EL NÚMERO DE DETENIDOS</b> (ARG-170-REC-001, -016; ARG-169-001).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-10", "2026-12-11", "2026-12-12")}
assert DIA == {"2026-12-10": 6, "2026-12-11": 10, "2026-12-12": 1}, DIA
DETF = {"016": 2, "017": 1}
NDETF = sum(DETF.values())
assert NDETF == 3 and all({e["id"]: e for e in E}[f"ARG-170-{k}"]["color"] == "verde" for k in DETF)
DETVENT = TOTV[9] + DETF["016"]  # el detenido de -017 ya está en el renglón ARM-004: no se suma dos veces
assert DETVENT == 9, DETVENT
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Guanajuato (2) · Sinaloa (2) · Oaxaca · Michoacán · Guerrero · Chihuahua · BC · Veracruz"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (2) · Veracruz · Guanajuato · Nuevo León"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "captura en Cajeme · liberación en Mazatlán"),
 ptile("muertos", "Muertos por agresión", MU, "Buenavista 3 · Matías Romero, Salamanca, Mazatlán y Poza Rica 2 cada uno · 8 hechos con 1; cálculo propio"),
 ptile("heridos", "Heridos", HE, "sin agresores · Mazatlán 2 · Valle de Santiago 2 · Cuajinicuilapa 2 (1 según Reforma, resumen) · Valle de la Trinidad 2 (1 según una fuente) · Poza Rica 1"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Ciudad Juárez 2; sin causa informada"),
 ptile("armas", "Armas aseguradas", ARMASV, f"de la ventana, cifra de autoridad · aparte, sin sumar: {EAPN} de hechos anteriores publicados en la ventana"),
 ptile("detenidos", "Detenidos", DETVENT, f"{TOTV[9]} de armamento, de autoridad (1 de ARG-170-017) + 2 de ARG-170-016, por titular · aparte, sin sumar: {TOTP[9]} de hechos anteriores; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, "Oaxaca 2 · Yucatán 1; comunicados leídos"),
 ptile("recup", "Recuperaciones", len(R), "Cajeme, ventana de 169; fuera de totales"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>10-dic 06:22 → 12-dic 08:36 CDMX</b> (<b>{DUR}</b>) · jue 10 (desde 06:22; 17 h 38) · vie 11 (24 h) · sáb 12 (hasta 08:36; 8 h 36) · por fecha asignada: jue 10 <b>{DIA["2026-12-10"]}</b> · vie 11 <b>{DIA["2026-12-11"]}</b> · sáb 12 <b>{DIA["2026-12-12"]}</b>; reparto, <b>cálculo propio</b> · <b>1 recuperación</b> de la ventana de 169, fuera de los totales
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
    <b>Detenidos</b>: {DETVENT} en la ventana = {TOTV[9]} de armamento, con cifra de autoridad (uno de ellos es el de ARG-170-017) + 2 de ARG-170-016, solo por titular de medio (cálculo propio) · {TOTP[9]} más en hechos anteriores publicados en la ventana, que no se suman · se excluye el detenido de Ciudad Juárez (ARG-170-006), capturado el 8 o el 9-dic (resumen), ventana de 168 o 169 · <b>muertos</b>: víctimas que los titulares dan por asesinadas; <b>cuerpos</b>: hallados sin causa de muerte informada · <b>armas</b>: {ARMASV} de la ventana y {EAPN} de hechos anteriores, en renglones separados en la página de armamento
    <br><b>Vistos, fuera de totales</b>: <b>Chilpancingo</b>, col. Progreso, hombre asesinado en un departamento (Milenio, sin fecha en la ruta; «noche del viernes 11» solo por resumen) · <b>Villahermosa</b>, Las Abejas, automovilista asesinado (día solo por resumen, sin ruta) · <b>Ciudad Juárez</b>, col. Burócratas, hombre asesinado (jueves 10 solo por resumen) · <b>Cajeme</b>, «tres ataques armados… durante la noche del jueves» (Meganoticias, titular; ruta sin fecha): una mujer y un joven heridos y un hombre asesinado en una llantera (resumen) · <b>Malinaltepec, Gro.</b>, padre e hijo me'phaa hallados sin vida el 10 (Bajo Palabra, titular; causa no informada por autoridad) · <b>Ixtapan de la Sal</b>, captura de un presunto responsable de la agresión a policías de Coatepec Harinas (Diario Puntual 2026/12/11; día solo por resumen) · <b>sierra de Guerrero</b>, ataque con drones contra un sacerdote: 29-nov, anterior a la ventana (Debate 20261205); declaración de embajadas del 11-dic.
    <br><code>FE DE ERRATAS — ARGOS 169</code>: <b>ARG-169-001</b> (Culiacán, Campo El Diez): la menor herida es <b>una niña de 6 años</b> (titulares de El Universal, Línea Directa 2026-12-10 y Meganoticias), no «niña o niño, contradicho»; las armas, publicadas sin cantidad, se integran como <a href="#ARG-170-ARM-010"><code>ARG-170-ARM-010</code></a>, evento anterior publicado durante el corte · <b>ARG-169-012</b> (Los Santos): el agregado federal del 9 da <b>8 detenidos, 275 cartuchos y 8 cargadores</b>, frente a 6 detenidos de la FGEO; el renglón de 169 se mantiene con la cifra de la FGEO y la discrepancia queda abierta · <b>Vistos de 169</b>: «Acapulco, 3 muertos en un taller» es un hecho del 16-jul-2026 (Heraldo de México 2026/7/16): se retira.
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-170-{i:03d}"]) for i in (1, 2, 3, 4, 5))
co2 = "\n".join(ficha(byid[f"ARG-170-{i:03d}"]) for i in (6, 7, 14, 8, 9)) + "\n" + "\n".join(ficha(r, True) for r in R)
co3 = "\n".join(ficha(byid[f"ARG-170-{i:03d}"]) for i in (10, 11, 12, 13, 15, 16, 17))
assert sorted(re.findall(r'id="(ARG-170-0\d\d)"', co1 + co2 + co3)) == sorted(byid)
assert re.findall(r'id="(ARG-170-REC-\d\d\d)"', co2) == [r["id"] for r in R]

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def sp(i, f=str): return f"aparte, sin sumar: {f(TOTP[i])} de hechos anteriores"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), "Naranjos 1 · " + sp(0)),
 tile(1, "Armas largas", tvp(1), "Hueyapan 5 · Cuencamé 2 · Tonalá 2 · " + sp(1)),
 tile(2, "Sin categoría", tvp(2), "Jardines de la Rivera: «cinco armas de fuego» · " + sp(2)),
 tile(3, "Cartuchos", tvp(4, fmt), "Hueyapan 328 · Jardines de la Rivera 294 · " + sp(4, fmt)),
 tile(4, "Cargadores", tvp(5), "Jardines de la Rivera 15 · Hueyapan 13 · " + sp(5)),
 tile(5, "Granadas", tv(6), "ninguna con cifra de autoridad"),
 tile(6, "AEI", tv(7), "ninguno con cifra de autoridad"),
 tile(7, "Explosivos", tv(8), "ninguno con cifra de autoridad"),
 tile(8, "Armamento especial", tv(3), "ninguno con cifra de autoridad"),
 tile(9, "Detenidos", tvp(9), "en eventos con aseguramiento · " + sp(9)),
])

assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · doce renglones con cifra de autoridad: cinco de la ventana, que dan las cifras de las tarjetas, y siete hechos anteriores publicados en la ventana, que aportan {EAPN} armas, {EAPC[0]:,} cartuchos, {EAPC[1]} cargadores y {EAPC[2]} detenidos y no se suman a ellas (cálculo propio).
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

def mlink(x): return x if not x.startswith("ARG-") else (f'<a href="#{x}"><code>{x}</code></a>' if x.startswith(f"ARG-{NUM}-") else f'<code>{x}</code> <span class="muted-note">(ARGOS 169)</span>')
medrows = "\n".join(f'      <tr><td>{mlink(m[0])}</td><td><b>{m[1]}</b><br>{m[2]}</td><td>{m[3]}</td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in MED)
armrows = "\n".join(armrow(a) for a in ARM)
def pl(n, s, p): return f"{fmt(n)} {s if n == 1 else p}"
def regtxt(D): return " · ".join(f"{g} {pl(v[0], 'arma', 'armas')}, {pl(v[1], 'cartucho', 'cartuchos')}, {pl(v[2], 'cargador', 'cargadores')}, {pl(v[3], 'detenido', 'detenidos')}" for g, v in D.items())
REG = "<b>ventana</b>: " + regtxt(AREGV) + " · <b>hechos anteriores, aparte</b>: " + regtxt(AREGP)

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
    <b>Fuente</b>: agregados del Gabinete de Seguridad de las acciones del 9 (publicado el 10-dic 10:50) y del 10 (publicado el 11-dic 09:37), comunicado de la Defensa (10-dic 07:35) y comunicado de la FGE Guerrero (10-dic 10:11), <b>leídos en el portal</b> · <b>Lectura regional</b> (cálculo propio): {REG}.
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
    <br><b>Ya contados en ediciones anteriores, no se suman</b>: San Juan Lachigalla (ARG-169-ARM-001; discrepancia en la fe de erratas de la página de panorama) · <b>Sin armas</b>: Tijuana, 475 kg de metanfetamina y 1 detenido (SSPC, 10-dic 09:27, y agregado del 9) · Mexicali, Monterrey Altavista (4 detenidos) y químicos en Culiacán (agregado del 9) · Campeche, Samula (3 detenidos), El Salto, Puebla, Cancún SM 219 (13 detenidos), El Rosario, Guasave (14 vehículos, 4 con blindaje; Defensa, 10-dic 15:31) y Culiacán–Cosalá (agregado del 10).
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · aquí, el desglose por sentencia.</p>
  <div class="conteo">
    <div class="tile">{svg("sentencia", 22)}<span class="lbl">Sentencias condenatorias</span><span class="num">{NSEN}</span><span class="sub">comunicados leídos · firmeza no informada</span></div>
    <div class="tile">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">homicidio calificado · fraude genérico · robo de vehículo</span></div>
    <div class="tile">{svg("cuando", 22)}<span class="lbl">Pena acumulada</span><span class="num">{PENA_M // 12} años</span><span class="sub">30 + 30 + 210 + 10; personas distintas; cálculo propio</span></div>
    <div class="tile">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">13,622,237.25</span><span class="sub">pesos: 542,850 + 13,079,387.25; Yucatán, por cuantificar; cálculo propio</span></div>
    <div class="tile">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">2</span><span class="sub">Oaxaca · Yucatán</span></div>
  </div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">ARG-170-SEN-001: boletín del viernes 11-dic a las 08:28 · ARG-170-SEN-002: jueves 10-dic a las 08:30, dentro de la ventana · ARG-170-SEN-003: comunicado del 11-dic, sin hora en el listado; es el caso de Kanasín que ediciones anteriores consignaron como fallo sin pena (misma causa penal 04/2025) · nombres: no se reproducen.</p>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Quintana Roo</b><br>Cancún (SM 247)</td><td>Portación de armas de uso exclusivo, 2 personas; 2 armas, 2 cargadores y 33 cartuchos ({RES}) · Noticaribe 2026/12/10, titular</td><td>no obtenida</td><td>no precisada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code> · sin comunicado leído</td><td>No confirmado</td></tr>
      <tr><td><b>Durango</b><br>Cuencamé</td><td>Hombre detenido con armas y más de 500 cartuchos (El Siglo de Durango, ruta sin día)</td><td>más de 6 años, por titular</td><td>no precisada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · fecha no fijada; solo medio</td><td>No confirmado</td></tr>
      <tr><td colspan="6"><b>Ya consignadas, fuera de ventana o sin comunicado leído</b>: Tamaulipas, FGJE-508-2026, extorsión (publicado el 9-dic, antes de la ventana; portal denegado por el proxy) · Colima 4983 (<code>POSIBLE CASO HOMÓNIMO — NO INTEGRAR HASTA VALIDACIÓN</code>) · Zacatecas, Tabasco (FGR; ruta solo con mes) · Sinaloa, Navolato (FGR; publicada el 6-dic) · Tabasco, D'Bar (<code>PENA COMPUESTA — REQUIERE REVISIÓN JURÍDICA</code>; sin boletín) · Morelos 11716 y 11712 (2-3 dic, {RES}; portal no disponible) · Campeche, Mayatecún II, 66 años (PorEsto 2026/11/6) · Acapulco, 9 años, FGR (2-dic, {RES}).</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, solo por buscador (Noroeste y Sureste): ningún comunicado de sentencia de la ventana; portal no leído en esta edición</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>21 de 32</b>; lectura directa del portal: Oaxaca, Yucatán, Guerrero y Coahuila</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>2</b> con comunicado leído: Oaxaca (2) y Yucatán (1) · 1 caso citado sin comunicado: Quintana Roo (no revisada por dominio)</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>2</b>: Guerrero · Coahuila</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>17</b>: Sin, Chih, Dgo · Tamps, SLP, Zac · Gto, Ags, Jal, Col · CDMX, Edomex, Pue, Tlax, Hgo · Ver, Tab — Chihuahua (conexión cortada) y CDMX (403 del propio sitio): <code>PORTAL NO DISPONIBLE</code>, revisadas por buscador</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>10</b>: BC, BCS, Son · NL · Mich, Nay · Qro · Chis, Camp, QRoo</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — sentencias</td><td><b>1</b>: Morelos (sin cuerpo leído desde ARGOS 164)</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Defensa, Semar, GN), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code>, <code>ssp.michoacan.gob.mx</code> · <b>403 del propio sitio</b>: <code>fgjcdmx.gob.mx/comunicacion</code> · <b>conexión cortada</b>: <code>fiscalia.chihuahua.gob.mx</code> · los portales denegados por el proxy o con fallo TLS en ARGOS 169 no se reintentaron: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: barrido por día (jue 10, vie 11 y madrugada del 12) de los seis equipos y verificación de cada rojo por el coordinador · <b>armamento</b>: lectura directa de los agregados federales del 9 y del 10, Defensa, Semar, GN, FGEO, FGE Guerrero, FGE Yucatán, FGE Coahuila, SSP Zacatecas y SSP Michoacán; <b>18 de 32 por dominio oficial o búsqueda dirigida</b> · <code>NO REVISADA</code> por dominio (14): Son, Sin, Dgo, Chih · Col, Jal, Nay · CDMX, Edomex, Hgo, Qro, Tlax · Camp, QRoo — Sin, Dgo, Jal y Nay: dominio estatal no consultado; sus renglones vienen del agregado federal</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 1 ficha (17 en total), en los 12 renglones de armamento y en las 3 sentencias; ningún rojo con comunicado de fiscalía</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>El nivel lo fija el predominio de homicidios con víctimas múltiples</b>, entre muertos y heridos, más el hallazgo de personas desaparecidas.
      <br><b>2.</b> <b>Ningún rojo de la ventana es un ataque contra autoridades ni un uso de explosivos</b>; la agresión mortal a un militar (Cajeme) es de la ventana anterior.
      <br><b>3.</b> <b>Un solo rojo (Ciudad Juárez) registra detención</b>, anterior a la ventana y por titular; los otros nueve, ninguna.
      <br><b>4.</b> <b>La respuesta institucional leída en portal</b> son aseguramientos federales sin enfrentamiento publicado y sentencias de dos fiscalías del sureste.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES: VENTANA DE 50 H 14 MIN, TRES FECHAS DE CALENDARIO, FRENTE A 23 H 53 MIN DE 169. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. DIRIGENTES POLÍTICOS Y GREMIALES COMO BLANCO: EL COORDINADOR MUNICIPAL DEL PAN EN MATÍAS ROMERO, CUYA HIJA, ASPIRANTE A LA ALCALDÍA, FUE ASESINADA EN SEPTIEMBRE, Y UN EXDIRIGENTE GANADERO DE CUAJINICUILAPA, CUYA ESPOSA FUE REGIDORA (RESUMEN)</b> (ARG-170-001, -005). Línea: <b>solicitar a las fiscalías de Oaxaca y Guerrero si las carpetas se cruzan con los homicidios previos de cada familia y municipio, y vigilar a los aspirantes de ambos municipios</b>.
      <br><b>2. FAMILIAS COMPLETAS COMO VÍCTIMAS: UN NIÑO DE 4 AÑOS ASESINADO CON SUS PADRES EN BUENAVISTA, UN MENOR HERIDO CON SU PADRE EN VALLE DE SANTIAGO (RESUMEN) Y DOS PAREJAS ATACADAS EN MAZATLÁN, CON TRES MUERTOS</b> (ARG-170-003, -004, -007, -014). Línea: <b>solicitar a las fiscalías de Michoacán, Guanajuato y Sinaloa si alguna de las víctimas adultas era el objetivo y las demás, víctimas colaterales</b>.
      <br><b>3. CORREDOR SALAMANCA–IRAPUATO–VALLE DE SANTIAGO: TRES HECHOS VIOLENTOS EN LA VENTANA, Y EN CAHUAGEO, VALLE DE SANTIAGO, EL MAYOR ASEGURAMIENTO DE ARMAS DE LA PÁGINA, CON UN MENOR Y UN EXTRANJERO ENTRE LOS NUEVE DETENIDOS</b> (ARG-170-002, -004, -011; ARG-170-ARM-006). Línea: <b>solicitar a la Fiscalía de Guanajuato el cotejo balístico de las armas de Cahuageo con los casquillos de Valle de Santiago e Irapuato</b>.
      <br><b>4. MUNICIÓN EN ACOPIO EN SINALOA, EN HECHOS ANTERIORES PUBLICADOS EN LA VENTANA: MESILLAS (CONCORDIA) Y LA COL. MILITAR (SALVADOR ALVARADO) SUMAN 2,657 CARTUCHOS Y 64 CARGADORES PARA CINCO ARMAS LARGAS, MÁS DE 500 CARTUCHOS POR ARMA</b> (ARG-170-ARM-008, -011; cálculo propio); es consistente con depósitos de abastecimiento, requiere validación. Línea: <b>solicitar a la Defensa el calibre y el lote de la munición</b>.
      <br><b>5. TALLERES MECÁNICOS EN LA MIRA: DISPAROS E INCENDIO DE VEHÍCULOS EN UN TALLER DE VALLE DE LA TRINIDAD Y UN MECÁNICO ASESINADO EN COATZACOALCOS, FRENTE AL TALLER O EN SU CASA SEGÚN EL MEDIO</b> (ARG-170-008, -010); sin vínculo publicado entre ambos. Línea: <b>solicitar a las fiscalías de Baja California y Veracruz la propiedad de los talleres y de los vehículos, y si había denuncias de cobro de piso</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>SESNSP, SSPC e INEGI</b>: <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code> en lo leído: el listado de <code>gob.mx/sspc</code> no trae informe de indicadores en la ventana; el comunicado del 9-dic (promedios de noviembre) se publicó en la ventana de 169.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "__FED17__")
arm2 = arm2.replace("__FED17__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO", co1)
 + page("CRIMEN ORGANIZADO (II) — ALTO IMPACTO · RECUPERACIÓN DE LA VENTANA DE 169", co2)
 + page("CRIMEN ORGANIZADO (III) — VIOLENCIA OPERATIVA Y ACCIONES INSTITUCIONALES", co3)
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
# la ventana de 170 toca tres fechas de calendario (10, 11 y 12-dic); la plantilla de 169 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1, "plantilla de 169 con WINDOW_DAYS = 2"
script = script.replace("WINDOW_DAYS = 2;", "WINDOW_DAYS = 3;")
assert script.count("WINDOW_DAYS = 3;") == 1 and "WINDOW_DAYS = 2;" not in script
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
