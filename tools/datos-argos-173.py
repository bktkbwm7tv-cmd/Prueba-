# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 173.
Uso: python3 tools/datos-argos-173.py reports/argos-2026-12-14.html reports/argos-2026-12-17.html
Ventana: lun 14-dic 12:32 → jue 17-dic 11:25 CDMX (70 h 53 min; lun 14 · mar 15 · mié 16 · jue 17). Archivo: argos-2026-12-17.html.
La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM) desde la primera vuelta."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "173", "2026-12-17", "11:25"
CONSULTA = "2026-12-17, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "70 h 53 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 12:32 DEL 14, ES DE LA VENTANA DE ARGOS 172 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 12:32 DEL 14, ARGOS 172, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 12:32 DEL 14, SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
G14 = "gob.mx/sspc, «Acciones relevantes del 14 de diciembre», 15-dic 08:47 (leído)"
G15 = "gob.mx/sspc, «Acciones relevantes del 15 de diciembre», 16-dic 10:15 (leído)"
G16 = "gob.mx/sspc, «Acciones relevantes del 16 de diciembre», 17-dic 10:14 (leído)"
DEF15 = "gob.mx/defensa, comunicado sobre El Rosario, 15-dic 17:26 (leído)"
DEF16 = "gob.mx/defensa, comunicado sobre Zapopan, 16-dic 17:55 (leído)"
FG79 = "portal.fgeo.gob.mx, boletín 3,079, 16-dic 08:29 (leído)"
SPC16 = "gob.mx/sspc, comunicado Plan Cuautla, 16-dic 17:19 (leído)"
APB = "<code>14-DIC, HORA NO PUBLICADA: APERTURA SIN HORA</code>"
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
 ev(1, "rojo", "MX-VER", "Golfo", "Veracruz", "Oteapan (col. El Porvenir)", "2026-12-15",
    "martes 15, por ruta; poco después de las 20:00 (solo por resumen); los dos linchados murieron en la madrugada del 16 (resumen)", "MAR 15-DIC, POR RUTA", "martes 15-dic, por ruta; hora solo por resumen",
    "VERACRUZ · OTEAPAN — ATACAN A BALAZOS A UNA FAMILIA Y POBLADORES LINCHAN Y QUEMAN A DOS PRESUNTOS AGRESORES: TRES MUERTOS",
    "Oteapan · <code>COL. EL PORVENIR</code> " + PR + " · martes 15-DIC, por ruta (La Silla Rota 2026/12/15: «En Oteapan linchan y queman a 2 presuntos delincuentes tras ataque contra hermanos»; Proceso 2026/12/16: «Pobladores linchan y queman a dos presuntos delincuentes en el sur de Veracruz»; Primera Línea 2026/12/16: «…saldo de tres muertos y dos lesionados») · ~20:00 " + PR + " · <b>3 muertos</b>, por titular: 1 hombre de la familia atacada y los 2 linchados · <b>2 heridos</b> de la familia, por titular de Primera Línea (El Diario de Minatitlán 2026/12/17: «…3 muertos y 3 heridos»), sin arbitrar (🔴 homicidio múltiple) · autoría de los linchados atribuida por pobladores, sin confirmación ministerial · " + NOD,
    "<b>3 muertos y 2 heridos</b>: ataque a una familia y linchamiento", ["La Silla Rota (2026/12/15)", "Proceso (2026/12/16)", "Primera Línea (2026/12/16)"], N=4, R=5, mu=3, he=2, hk=40, impacto="grande",
    nac="La Silla Rota · Proceso · Infobae · Excélsior", campo="hora solo por resumen; saldo de la SSP citado por medios, sin comunicado leído",
    desl="Sin ficha previa (grep: Oteapan → solo ARG-171-001, bar del 12-dic, otro hecho). «Col. El Porvenir, 1 muerto y 2 heridos» (Formato 7, 16-dic, visto por el equipo Noreste): es este hecho."),
 ev(2, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Irapuato (Trinidad de Temascatío, calle Benito Juárez, velorio)", "2026-12-15",
    "martes 15, ~22:30 (solo por resumen); publicado el 16, por ruta", "MAR 15-DIC, POR RESUMEN", "martes 15-dic, hora solo por resumen; publicado el 16 por ruta",
    "GUANAJUATO · IRAPUATO — COMANDO ARMADO DISPARA CONTRA LOS ASISTENTES A UN VELORIO EN TRINIDAD DE TEMASCATÍO",
    "Irapuato · <code>TRINIDAD DE TEMASCATÍO</code>, calle Benito Juárez " + PR + " · Informador 20261216: «Guanajuato: Comando abre fuego en un velorio y mata a dos personas; hay 4 heridos»; Latinus 2026/12/16; AM 2026/12/16: «Ataque armado en velorio de Irapuato deja dos muertos y cuatro heridos…» · ~22:30 " + PR + " · <b>2 muertos y 4 heridos</b>, por titular (🔴 homicidio múltiple) · <code>SALDO EN DOS TIEMPOS</code>: Correo 2026/dec/16, «…deja un muerto y dos heridos»; uno de los heridos murió en el hospital (resumen) · grupo armado en vehículo " + PR + " · " + NOD,
    "<b>2 muertos y 4 heridos</b> en un velorio", ["Informador (20261216)", "Latinus (2026/12/16)", "AM (2026/12/16)"], N=4, R=3, mu=2, he=4, hk=39, impacto="grande",
    nac="Informador · Latinus · El Universal · Debate", campo="saldo contradicho entre titulares (1 y 2 o 2 y 4); FGE Guanajuato citada, sin comunicado",
    desl="Sin ficha previa (grep: Temascat → ARG-150-013, -021, -ARM-004: noviembre, otro hecho). El velorio era de un joven asesinado el 12-dic (resumen de Debate)."),
 ev(3, "rojo", "MX-MIC", "Occidente", "Michoacán", "Apatzingán (Pinzándaro, carretera Apatzingán–Aguililla) y Buenavista", "2026-12-16",
    "miércoles 16, por ruta; primera nota a las 07:23 (solo por resumen)", "MIÉ 16-DIC, POR RUTA", "miércoles 16-dic, por ruta; hora no fijada",
    "MICHOACÁN · APATZINGÁN — EMBOSCAN DOS VECES A POLICÍAS TRAS UN OPERATIVO: DOS AGRESORES ABATIDOS, TRES DETENIDOS Y BLOQUEOS CON VEHÍCULOS QUEMADOS",
    "Apatzingán y Buenavista · <code>PINZÁNDARO</code>, carretera Apatzingán–Aguililla, y terracerías a Buenavista " + PR + " · miércoles 16-DIC, por ruta (Infobae 2026/12/16: «Repelen policías dos emboscadas en Apatzingán: abaten a dos agresores y detienen a tres»; La Silla Rota 2026/12/16: «Dos ataques en Tierra Caliente dejan tres detenidos y dos abatidos»; Heraldo de México 2026/12/16: «Reportan ataques y bloqueos tras operativo de seguridad en Michoacán») · <b>2 agresores abatidos · 3 detenidos</b>, por titular · bloqueos con vehículos atravesados e incendiados, por titular (UnoTV) · (🔴 emboscada a policías y narcobloqueo con quema) · 1 policía municipal herido, solo fuente abierta (Blog del Narco, <code>NO OFICIAL</code>) · Heraldo, otro titular: «…hay 3 muertos», sin arbitrar",
    "<b>2 emboscadas a policías</b>, bloqueos con quema; 2 agresores abatidos y 3 detenidos", ["Infobae (2026/12/16)", "La Silla Rota (2026/12/16)", "Heraldo de México (2026/12/16)"], N=4, R=3, A=1, hk=38, impacto="grande",
    nac="Infobae · La Silla Rota · Heraldo de México · Excélsior", campo="hora no fijada; SSP Michoacán citada por medios, sin comunicado leído (su listado responde 403)",
    desl="Sin ficha previa (grep: Pinzándaro, Apatzing → ARG-99-002 y ARG-104-REC-002, agosto; La Polvareda, 12-dic, laboratorio): hecho nuevo."),
 ev(4, "rojo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (col. Miguel Hidalgo)", "2026-12-16",
    "miércoles 16, por ruta; poco después de las 21:00 hora de Sinaloa, ~22:00 CDMX (solo por resumen)", "MIÉ 16-DIC, POR RUTA", "miércoles 16-dic, por ruta; hora solo por resumen",
    "SINALOA · CULIACÁN — ASESINAN A UN POLICÍA MUNICIPAL DENTRO DE UN DOMICILIO EN LA COLONIA MIGUEL HIDALGO",
    "Culiacán · <code>COL. MIGUEL HIDALGO</code> (vivienda o inmueble de la avenida Revolución, según el medio) " + PR + " · miércoles 16-DIC, por ruta (Línea Directa 2026-12-16: «Asesinan a policía municipal dentro de un domicilio en la colonia Miguel Hidalgo, Culiacán»; Luz Noticias 2026-12-16; Los Noticieristas 2026/12/16: «“Artero ataque”: SSPE lamenta homicidio de policía en Culiacán…»; Infobae 2026/12/17: «…en su día de descanso») · ~21:00 hora local " + PR + " · <b>1 policía municipal muerto</b>, por titular (🔴 víctima autoridad) · " + NOD,
    "<b>1 policía municipal muerto</b> en un domicilio", ["Línea Directa (2026-12-16)", "Luz Noticias (2026-12-16)", "Infobae (2026/12/17)"], N=3, R=4, mu=1, hk=37, impacto="mediano",
    nac="Infobae · El Universal", campo="hora solo por resumen; la SSPE, citada por medios, sin comunicado leído",
    desl="Sin ficha previa (grep: Miguel Hidalgo → ARG-146-013 y ARG-155-002, otros hechos de noviembre)."),
 ev(5, "rojo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (zona rural entre Escamillas y Lomas de Monterrey, Villa Unión)", "2026-12-16",
    "miércoles 16, por ruta; la búsqueda siguió el jueves 17 (resumen)", "MIÉ 16-DIC, POR RUTA", "miércoles 16-dic, por ruta",
    "SINALOA · MAZATLÁN — UN COLECTIVO LOCALIZA FOSAS CLANDESTINAS CON CUERPOS AL SUR DEL MUNICIPIO",
    "Mazatlán · <code>ESCAMILLAS – LOMAS DE MONTERREY</code>, Villa Unión " + PR + " · miércoles 16-DIC, por ruta (Línea Directa 2026-12-16: «Localizan cinco cuerpos en fosas clandestinas en el municipio de Mazatlán»); Los Noticieristas 2026/12/16: «Localizan fosas clandestinas con seis cuerpos en zona rural al sur de Mazatlán» · <b>5 cuerpos</b>, por titular; 6 en otro titular, sin arbitrar (🔴 fosa clandestina) · hallazgo del colectivo Por las Voces Sin Justicia; peritos de la Fiscalía en el lugar " + PR,
    "<b>Fosas con 5 o 6 cuerpos</b>", ["Línea Directa (2026-12-16)", "Los Noticieristas (2026/12/16)"], N=2, R=3, cu=5, hk=36, impacto="grande",
    nac="UnoTV · El Universal", campo="número de cuerpos contradicho; ninguna fuente institucional",
    desl="Sin ficha previa (grep: Lomas de Monterrey, Escamillas). Hallazgos anteriores en Lomas de Monterrey (2025): otra búsqueda. Proyecto Puente 2026/11/09 (mismo colectivo, 6 cuerpos cerca del libramiento Mazatlán–Villa Unión): noviembre, otro hecho. Se integra la cifra menor (5)."),
 ev(6, "rojo", "MX-CHH", "Noroeste", "Chihuahua", "Ascensión (predio La Salada)", "2026-12-16",
    "hallazgos del martes 15 y el miércoles 16 (resumen); publicado el 16, por ruta", "MIÉ 16-DIC, POR RUTA", "publicado el 16-dic por ruta; hallazgos del 15 y 16 por resumen",
    "CHIHUAHUA · ASCENSIÓN — COLECTIVOS LOCALIZAN FOSAS CLANDESTINAS EN EL PREDIO LA SALADA; LA FISCALÍA CONFIRMA DIEZ PUNTOS CON RESTOS",
    "Ascensión · <code>PREDIO LA SALADA</code> · publicado el miércoles 16-DIC, por ruta (Heraldo de México 2026/12/16: «Localizan 10 puntos con restos humanos en Ascensión, Chihuahua; indagan omisión de la Fiscalía»; La Razón 2026/12/16: «Localizan fosas clandestinas en Chihuahua; Fiscalía abre una investigación»; Infobae 2026/12/17: «Posibles restos de niños, grilletes de alambre y al menos 12 cuerpos…») · <b>10 puntos con restos humanos</b>, por titular; número de cuerpos: " + CND + " (colectivos: 11 o 12, por resumen; la Fiscalía no lo precisa) (🔴 fosa clandestina) · colectivos de Jalisco, Sonora y Nayarit con GN y Ejército " + PR,
    "<b>10 puntos con restos</b>; cuerpos sin cifra de autoridad", ["Heraldo de México (2026/12/16)", "La Razón (2026/12/16)", "Infobae (2026/12/17)"], N=3, R=3, hk=35, impacto="grande",
    nac="Heraldo de México · La Razón · Infobae", campo="número de cuerpos sin cifra de autoridad; declaración de la Fiscalía citada por medios",
    desl="Sin ficha previa (grep: La Salada, Ascensi). La Verdad Juárez y Circuito Frontera 2026/12/17: mismo hallazgo; en 2024 la Fiscalía ya exhumó restos en la zona (resumen)."),
 ev(7, "rojo", "MX-CHH", "Noroeste", "Chihuahua", "Ciudad Juárez (km 29 de la carretera a Casas Grandes)", "2026-12-16",
    "hallazgo en la mañana del miércoles 16 (resumen); publicado el 16, por ruta; día del homicidio no fijado", "MIÉ 16-DIC, POR RUTA", "publicado el 16-dic por ruta; día del homicidio no fijado",
    "CHIHUAHUA · CIUDAD JUÁREZ — MATAN A UN HOMBRE Y UNA MUJER Y DEJAN LOS CUERPOS EN EL DESIERTO, KM 29",
    "Ciudad Juárez · <code>KM 29, CARRETERA A CASAS GRANDES</code> · miércoles 16-DIC, por ruta (diario.mx 2026/dec/16: «Matan a hombre y mujer; dejan cuerpos en el km 29»; Somos Juárez 2026/12/16: «Tiran desconocidos cadáveres de pareja en el desierto de los Kilómetros»; Puente Libre 16-dic) · <b>1 hombre y 1 mujer muertos</b>, impactos en la cabeza, por titular (🔴 homicidio múltiple) · aviso anónimo al 911 " + PR + " · " + NOD,
    "<b>2 muertos</b>, hombre y mujer, en el desierto", ["diario.mx (2026/dec/16)", "Somos Juárez (2026/12/16)"], R=3, mu=2, hk=34, impacto="mediano",
    campo="día del homicidio no fijado; ninguna fuente institucional",
    desl="Sin ficha previa (grep: Casas Grandes, km 29). El Diario de Chihuahua (2026/dec/16) es la misma casa editorial que diario.mx: una sola fuente."),
 ev(8, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Salamanca (bulevar Faja de Oro y Ezequiel Ordóñez)", "2026-12-14",
    "lunes 14, por ruta; cerca del mediodía (solo por resumen)", "LUN 14-DIC, POR RUTA", "lunes 14-dic, por ruta; hora solo por resumen",
    "GUANAJUATO · SALAMANCA — ATAQUE ARMADO EN EL BULEVAR FAJA DE ORO: DOS HOMBRES MUERTOS",
    "Salamanca · <code>BULEVAR FAJA DE ORO</code> y Ezequiel Ordóñez, afuera de una tienda " + PR + " · lunes 14-DIC, cerca del mediodía, hora solo por resumen y anterior a la apertura · por ruta (Correo 2026/dec/14: «Balacera en bulevar Faja de Oro de Salamanca deja dos muertos»; AM 2026/12/14: «Salamanca: Mueren dos hombres tras ataque armado; cierran vialidades en Faja de Oro…») · " + AP + " · " + RET + " · <b>2 hombres muertos</b>, por titular; uno murió en el hospital " + PR + " (🔴 homicidio múltiple) · " + NOD,
    "<b>2 muertos</b> en el bulevar Faja de Oro", ["Correo (2026/dec/14)", "AM (2026/12/14)"], R=2, mu=2, hk=33, impacto="mediano",
    campo="hora solo por resumen, anterior a la apertura; FGE Guanajuato citada, sin comunicado",
    desl="Sin ficha previa (grep: Faja de Oro). AM 2026/04/29 (Faja de Oro, un muerto) y el explosivo de 2021: otros hechos."),
 ev(9, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Pénjamo (col. Cruz Verde, calle Tanhuato)", "2026-12-14",
    "lunes 14, ~19:00 (solo por resumen); publicado el 15, por ruta", "LUN 14-DIC, POR RESUMEN", "lunes 14-dic, DÍA SOLO POR RESUMEN; publicado el 15 por ruta",
    "GUANAJUATO · PÉNJAMO — ATACAN A UN POLICÍA MUNICIPAL EN SU DÍA DE DESCANSO EN SU DOMICILIO; QUEDA GRAVE",
    "Pénjamo · <code>COL. CRUZ VERDE</code>, calle Tanhuato " + PR + " · Correo 2026/dec/15: «Atacan a policía de Pénjamo dentro de su casa; queda grave»; AM 2026/12/15: «Atacan a policía de Pénjamo en día de descanso; cayó malherido en la puerta de su casa» · lunes 14-DIC, ~19:00 " + PR + " · " + DSR + " · " + RETD + " · <b>1 policía municipal herido grave</b>, por titular (🔴 ataque contra autoridad) · la Dirección de Seguridad desmintió su muerte " + PR + " · " + NOD,
    "<b>1 policía municipal herido grave</b> en su domicilio", ["Correo (2026/dec/15)", "AM (2026/12/15)"], R=2, he=1, hk=32, impacto="mediano",
    campo="día y hora solo por resumen; Dirección de Seguridad citada por medios",
    desl="Sin ficha previa (grep: Cruz Verde, Pénjamo → ARG-172-006 es col. Lázaro Cárdenas, otro hecho). La Silla Rota 2026/2/28 (policía de Pénjamo en su domicilio): febrero, otro hecho."),
 ev(10, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Irapuato (Santa Elena)", "2026-12-15",
    "publicado el martes 15, por ruta; día y hora del hecho no fijados", "PUBL. MAR 15-DIC", "publicado el martes 15-dic, por ruta; día del hecho no fijado",
    "GUANAJUATO · IRAPUATO — UN AGENTE MINISTERIAL, HERIDO EN UN ATAQUE DURANTE UNA DILIGENCIA EN SANTA ELENA",
    "Irapuato · <code>SANTA ELENA</code> · publicado el martes 15-DIC, por ruta (Correo 2026/dec/15: «Agente ministerial sale herido tras ataque en Santa Elena, Irapuato»; AM 2026/12/15: «Diligencia ministerial provoca ataque armado en Irapuato; hay un agente herido») · " + RET + " · <b>1 agente ministerial herido</b>, por titular (🔴 ataque contra autoridad) · cuerpo de la nota no leído",
    "<b>1 agente ministerial herido</b>", ["Correo (2026/dec/15)", "AM (2026/12/15)"], R=2, he=1, hk=31,
    campo="solo titulares; día no fijado", desl="Sin ficha previa (grep: Santa Elena)."),
 ev(11, "rojo", "MX-MOR", "Centro", "Morelos", "Puente de Ixtla (Tilzapotla)", "2026-12-15",
    "noche del martes 15, ~22:00 (solo por resumen); publicado el 16, por ruta", "MAR 15-DIC, POR RESUMEN", "martes 15-dic, hora solo por resumen; publicado el 16 por ruta",
    "MORELOS · PUENTE DE IXTLA — ASESINAN A BALAZOS A UN ASPIRANTE A LA ALCALDÍA AL SALIR DE UN EVENTO DEPORTIVO",
    "Puente de Ixtla · <code>TILZAPOTLA</code>, campo deportivo " + PR + " · La Silla Rota 2026/12/16 e Informador 20261216 (titulares con el nombre de la víctima: no se reproduce); La Razón 2026/12/16; La Jornada 2026/12/17: «Asesinan a aspirante de Somos a la alcaldía de Puente de Ixtla, Morelos» · noche del martes 15, ~22:00 " + PR + " · <b>1 hombre muerto</b>, coordinador de un partido y aspirante a la alcaldía, por titular (🔴 víctima actor político) · hombres en motocicleta " + PR + " · " + NOD,
    "<b>1 muerto</b>: aspirante a la alcaldía", ["La Silla Rota (2026/12/16)", "Informador (20261216)", "La Jornada (2026/12/17)"], N=5, R=2, mu=1, hk=30, impacto="mediano",
    nac="La Silla Rota · Informador · La Razón · La Jornada · Infobae", campo="hora solo por resumen; FGE Morelos citada, sin comunicado",
    desl="Sin ficha previa (grep: Puente de Ixtla, Tilzapotla). Color por el criterio de actor político aplicado a aspirantes (ARG-138-REC-001, ARG-154-002)."),
 ev(12, "rojo", "MX-NLE", "Noreste", "Nuevo León", "Área metropolitana de Monterrey (municipio no fijado)", "2026-12-16",
    "noche del martes 15 o madrugada del miércoles 16 (solo por resumen); publicado el 16, por ruta", "PUBL. MIÉ 16-DIC", "publicado el 16-dic por ruta; noche del 15 o madrugada del 16 por resumen",
    "NUEVO LEÓN · MONTERREY — DISPARAN CONTRA EL AUTO DE UNA DIPUTADA LOCAL; ELLA Y SU FAMILIA, ILESAS",
    "Área metropolitana de Monterrey · <code>MUNICIPIO NO FIJADO</code> · publicado el miércoles 16-DIC, por ruta (Reporte Índigo 20261216: «Denuncian agresión contra … balean automóvil de la diputada panista en Nuevo León»; Radio Fórmula 20261217: «(VIDEO) Así fue el ataque contra diputada del PAN en NL; ya había denunciado amenazas»; Luces del Siglo 2026/12/17) · <b>disparos contra el vehículo de una diputada local</b>, sin heridos, por titular (🔴 atentado contra servidora pública) · dos hombres en motocicleta " + PR + " · había pedido protección desde octubre " + PR + " · " + NOD,
    "<b>Disparos contra el auto de una diputada local</b>; sin heridos", ["Reporte Índigo (20261216)", "Radio Fórmula (20261217)"], N=3, R=1, A=1, hk=29, impacto="mediano",
    nac="Reporte Índigo · Radio Fórmula · Excélsior", campo="municipio y hora no fijados; FGJ Nuevo León citada, sin comunicado",
    desl="Sin ficha previa del hecho (grep: el apellido de la diputada solo aparece en ediciones de agosto y septiembre, sin relación). Color por el criterio aplicado a la diputada de Río Bravo (ARG-139-REC-001)."),
 ev(13, "rojo", "MX-ROO", "Sureste", "Quintana Roo", "Solidaridad (carretera federal 307, tramo Playa del Carmen–Cancún)", "2026-12-16",
    "miércoles 16, ~06:00 hora de Quintana Roo, ~05:00 CDMX (solo por resumen); publicado el 16, por ruta", "MIÉ 16-DIC, POR RUTA", "miércoles 16-dic, por ruta; hora solo por resumen",
    "QUINTANA ROO · PLAYA DEL CARMEN — EJECUTAN A UN HOMBRE A LA ORILLA DE LA CARRETERA 307; SU ACOMPAÑANTE, HERIDO",
    "Solidaridad · <code>CARRETERA FEDERAL 307</code>, a la altura de un hotel del tramo a Cancún " + PR + " · miércoles 16-DIC, por ruta (Noticaribe 2026/12/16: «Ejecutan a hombre en carretera Cancún-Playa del Carmen»; PorEsto 2026/12/16: «Hallan a hombre ejecutado a balazos a un costado de la carretera Cancún-Playa del Carmen»; Periodistas Quintana Roo: «Un ejecutado y un lesionado en el tramo Playa del Carmen-Cancún», sin fecha en la ruta) · ~06:00 hora local " + PR + " · <b>1 hombre muerto</b>, por titular con ruta · <b>1 herido</b>, por titular sin fecha en la ruta (🔴 víctimas múltiples) · se detuvieron a cambiar un neumático; los agresores huyeron en un vehículo blanco " + PR + " · " + NOD,
    "<b>1 muerto y 1 herido</b> en la carretera 307", ["Noticaribe (2026/12/16)", "PorEsto (2026/12/16)", "El Quintanarroense (2026/12/16)"], R=5, A=1, mu=1, he=1, hk=28, impacto="mediano",
    campo="hora solo por resumen; herido solo por titular sin fecha en la ruta; ninguna fuente institucional",
    desl="Sin ficha previa (grep: Playa del Carmen, 307). Estado del herido contradicho (grave o fuera de peligro, por resumen)."),
 # ======================= AMARILLOS
 ev(14, "amarillo", "MX-MIC", "Occidente", "Michoacán", "Uruapan (Nuevo Zirosto)", "2026-12-15",
    "retención iniciada el 14 o el 15 (no fijado); liberación en la noche del 15 o el 16 (resumen); publicado el 16, por ruta", "MAR 15-DIC, POR RESUMEN", "inicio no fijado; DÍA SOLO POR RESUMEN; liberación publicada el 16",
    "MICHOACÁN · URUAPAN — PRODUCTORES DE AGUACATE RETIENEN A 39 POLICÍAS EN NUEVO ZIROSTO POR UNA ORDEN DE APREHENSIÓN",
    "Uruapan · <code>NUEVO ZIROSTO</code> · En Blanco y Negro 2026/12/16: «Tras más de 24 horas, aguacateros liberan a 39 policías retenidos en Michoacán»; A Tiempo: «Retienen y desarman a 39 policías en Nuevo Zirosto» (sin fecha en la ruta); Meganoticias: «Liberan a 39 agentes de la Guardia Civil retenidos por aguacateros» · " + DSR + " · " + RETD + " · <b>39 agentes retenidos</b> más de 24 horas, por titular (🟡 retención de personal sin víctimas) · intentaban cumplir una orden de aprehensión por homicidio calificado " + PR + " · liberados por diálogo; armamento y patrullas recuperados " + PR,
    "<b>39 policías retenidos</b> más de 24 h y liberados", ["En Blanco y Negro (2026/12/16)"], R=3, hk=15,
    campo="día de inicio no fijado; SSP citada por medios", desl="Sin ficha previa (grep: Zirosto). Color por precedente de retención de personal sin víctimas (ARG-134-006, ARG-164-004)."),
 ev(15, "amarillo", "MX-PUE", "Centro", "Puebla", "Cuautlancingo (Periférico Ecológico, a la altura de Prolongación San Lorenzo)", "2026-12-15",
    "madrugada del martes 15 (resumen); publicado el 15, por ruta", "MAR 15-DIC, POR RUTA", "martes 15-dic, por ruta; hora no fijada",
    "PUEBLA · CUAUTLANCINGO — DISPARAN CONTRA EL AUTOBÚS DE UN GRUPO MUSICAL EN EL PERIFÉRICO: DOS HERIDOS",
    "Cuautlancingo · <code>PERIFÉRICO ECOLÓGICO</code> " + PR + " · martes 15-DIC, por ruta (El Financiero 2026/12/15: «Balean autobús de … en Puebla: Hay dos heridos…»; La Silla Rota 2026/12/15: «Balean autobús de … en intento de asalto en Periférico Puebla»; Reto Diario 2026/12/15: «Fiscalía de Puebla investiga ataque a autobús … uno de los heridos está grave») · madrugada " + PR + " · <b>2 heridos</b>, uno grave, por titular (🟡 agresión armada sin muertos) · " + QNI + ": intento de asalto, según un medio " + PR + " · " + NOD,
    "<b>2 heridos</b>: disparos contra un autobús", ["El Financiero (2026/12/15)", "La Silla Rota (2026/12/15)", "Reto Diario (2026/12/15)"], N=3, R=4, he=2, hk=14,
    nac="El Financiero · La Silla Rota · Debate", campo="hora no fijada; móvil por resumen de un medio; FGE Puebla citada, sin comunicado",
    desl="Sin ficha previa (grep: Cuautlancingo). El nombre artístico del titular del grupo: no se reproduce."),
 ev(16, "amarillo", "MX-GUA", "Occidente", "Guanajuato", "Valle de Santiago (col. Emiliano Zapata)", "2026-12-14",
    "lunes 14, por ruta; hora no fijada", "LUN 14-DIC, POR RUTA", "lunes 14-dic, por ruta; hora no fijada",
    "GUANAJUATO · VALLE DE SANTIAGO — ATAQUE ARMADO DEJA UN MOTOCICLISTA MUERTO (FUENTE ÚNICA)",
    "Valle de Santiago · <code>COL. EMILIANO ZAPATA</code>, cerca de La Lindavista " + PR + " · lunes 14-DIC, por ruta (AM 2026/12/14: «Ataque armado en Valle de Santiago deja un motociclista muerto») · " + AP + " · " + RET + " · " + FU + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · un herido grave solo por resumen: si se confirma, pasa a 🔴 · " + NOD,
    "<b>1 muerto</b>, motociclista", ["AM (2026/12/14)"], R=1, mu=1, hk=13, conf="★★☆☆☆",
    campo="fuente única; hora no fijada; herido solo por resumen", desl="FUENTE ÚNICA. Sin ficha previa (grep: Valle de Santiago → ARG-170-004, otro hecho)."),
 ev(17, "amarillo", "MX-GUA", "Occidente", "Guanajuato", "Salamanca (Zona Centro, negocio de tostadas)", "2026-12-14",
    "lunes 14, por ruta; hora no fijada", "LUN 14-DIC, POR RUTA", "lunes 14-dic, por ruta; hora no fijada",
    "GUANAJUATO · SALAMANCA — ASESINAN A UN HOMBRE EN UN NEGOCIO DE TOSTADAS DE LA ZONA CENTRO (FUENTE ÚNICA)",
    "Salamanca · <code>ZONA CENTRO</code>, negocio de tostadas · lunes 14-DIC, por ruta (AM 2026/12/14: «Salamanca: Ataque armado deja un hombre muerto en negocio de tostadas de Zona Centro») · " + AP + " · " + RET + " · " + FU + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b> en un comercio", ["AM (2026/12/14)"], R=1, mu=1, hk=12, conf="★★☆☆☆",
    campo="fuente única; hora no fijada", desl="FUENTE ÚNICA. Distinto del ataque de Faja de Oro (ARG-173-008): otro lugar, otra nota de AM. ARGOS 172 vio sin fecha «Salamanca, hombre asesinado en el centro»: puede ser este hecho; si fue anterior a las 12:32 del 14, se retira."),
 ev(18, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (fracc. Paseos del Río)", "2026-12-16",
    "miércoles 16, por ruta; hora no fijada", "MIÉ 16-DIC, POR RUTA", "miércoles 16-dic, por ruta; hora no fijada",
    "SINALOA · CULIACÁN — ASESINAN A BALAZOS AL CONDUCTOR DE UN VEHÍCULO JUNTO A UN PARQUE EN PASEOS DEL RÍO",
    "Culiacán · <code>FRACC. PASEOS DEL RÍO</code> · miércoles 16-DIC, por ruta (Luz Noticias 2026-12-16: «Asesinan a balazos a un hombre junto a un parque en el fraccionamiento Paseo del Río en Culiacán»; Línea Directa 2026-12-16: «Asesinan a balazos al conductor de un vehículo en Paseos del Río, Culiacán») · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b>, conductor", ["Luz Noticias (2026-12-16)", "Línea Directa (2026-12-16)"], R=2, mu=1, hk=11,
    campo="hora no fijada; ninguna fuente institucional", desl="Sin ficha previa (grep: Paseos del R)."),
 ev(19, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Estero)", "2026-12-15",
    "martes 15, por ruta; hora no fijada", "MAR 15-DIC, POR RUTA", "martes 15-dic, por ruta; hora no fijada",
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN HOMBRE EN LA COLONIA ESTERO (FUENTE ÚNICA)",
    "Mazatlán · <code>COL. ESTERO</code> · martes 15-DIC, por ruta (Luz Noticias 2026-12-15: «Asesinan a balazos a un hombre en la colonia Estero en Mazatlán») · " + FU + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · " + NOD,
    "<b>1 muerto</b>", ["Luz Noticias (2026-12-15)"], R=1, mu=1, hk=10, conf="★★☆☆☆",
    campo="fuente única; hora no fijada", desl="FUENTE ÚNICA. Sin ficha previa (grep: Colonia Estero)."),
 ev(20, "amarillo", "MX-SON", "Noroeste", "Sonora", "Nogales", "2026-12-15",
    "martes 15, ~07:52 aviso a la policía (solo por resumen); publicado el 16, por ruta", "MAR 15-DIC, POR RESUMEN", "martes 15-dic, DÍA SOLO POR RESUMEN; publicado el 16 por ruta",
    "SONORA · NOGALES — LOCALIZAN SIN VIDA A UN JOVEN CON IMPACTOS DE BALA (FUENTE ÚNICA)",
    "Nogales · El Imparcial 2026/12/16: «Localizan sin vida a un joven con impactos de bala en Nogales» · martes 15-DIC " + PR + " · " + DSR + " · " + FU + " · <b>1 joven hallado sin vida</b> con impactos de bala, por titular (🟡 hallazgo de un cuerpo) · causa no informada por autoridad",
    "<b>1 joven</b> hallado sin vida con impactos de bala", ["El Imparcial (2026/12/16)"], R=1, cu=1, hk=9, conf="★★☆☆☆",
    campo="fuente única; día solo por resumen", desl="FUENTE ÚNICA. Sin ficha previa (grep: Nogales, diciembre)."),
 ev(21, "amarillo", "MX-CHP", "Sureste", "Chiapas", "Mazatán", "2026-12-15",
    "martes 15 (solo por resumen); publicado el 16, por ruta", "MAR 15-DIC, POR RESUMEN", "martes 15-dic, DÍA SOLO POR RESUMEN; publicado el 16 por ruta",
    "CHIAPAS · MAZATÁN — DOS HOMBRES EN MOTOCICLETA ASESINAN A UN MOTOTAXISTA (FUENTE ÚNICA)",
    "Mazatán · El Orbe 2026/12/16: «Ataque Armado Deja a una Persona sin Vida» · martes 15-DIC " + PR + " · " + DSR + " · " + FU + " · <b>1 hombre muerto</b>, mototaxista, por titular y resumen (🟡 homicidio doloso único) · dos hombres en motocicleta " + PR + " · " + NOD,
    "<b>1 muerto</b>, mototaxista", ["El Orbe (2026/12/16)"], R=1, mu=1, hk=8, conf="★★☆☆☆",
    campo="fuente única; día solo por resumen", desl="FUENTE ÚNICA. Sin ficha previa (grep: Mazatán)."),
 ev(22, "amarillo", "MX-GRO", "Sureste", "Guerrero", "Acapulco (domicilio de la víctima; colonia no publicada)", "2026-12-16",
    "comunicado del miércoles 16, 08:53; día del homicidio no publicado", "PUBL. MIÉ 16-DIC", "publicado el 16-dic; día del hecho no publicado",
    "GUERRERO · ACAPULCO — UNA MUJER, ASESINADA CON ARMA BLANCA EN SU DOMICILIO; EL AGRESOR, DETENIDO EN FLAGRANCIA",
    "Acapulco · <code>DOMICILIO DE LA VÍCTIMA</code> · comunicado 7776 de la FGE Guerrero, 16-DIC 08:53 (leído) · " + RETP + " · <b>1 mujer muerta</b>, arma blanca, por comunicado (🟡 homicidio doloso único) · detención en flagrancia: ficha propia (ARG-173-023)",
    "<b>1 mujer muerta</b> en su domicilio", ["fiscaliaguerrero.gob.mx, 7776 (16-dic 08:53)"], I=1, mu=1, hk=7,
    inst="FGE Guerrero (comunicado leído)", campo="comunicado institucional único; día y colonia no publicados",
    desl="El caso del Mercado Central de Acapulco (col. Progreso, martes 15, mujer herida en el cuello en la vía pública, un detenido; titulares sin fecha en la ruta) puede ser el mismo: domicilio frente a vía pública, sin arbitrar; no se suma aparte."),
 # ======================= VERDES
 ev(23, "verde", "MX-GRO", "Sureste", "Guerrero", "Acapulco", "2026-12-16",
    "comunicado del miércoles 16, 08:53; día de la detención no publicado", "PUBL. MIÉ 16-DIC", "publicado el 16-dic; día de la detención no publicado",
    "GUERRERO · ACAPULCO — DETIENEN EN FLAGRANCIA AL PRESUNTO RESPONSABLE DEL HOMICIDIO DE UNA MUJER",
    "Acapulco · comunicado 7776 de la FGE Guerrero, 16-DIC 08:53 (leído) · " + RETP + " · Policía Municipal, Defensa, GN y Semar · <b>1 detenido en flagrancia</b> por homicidio calificado; arma blanca asegurada (comunicado)",
    "<b>1 detenido</b> en flagrancia por el homicidio de una mujer", ["fiscaliaguerrero.gob.mx, 7776 (16-dic 08:53)"], I=1, hk=12,
    inst="FGE Guerrero (comunicado leído)", campo="comunicado institucional único; día de la detención no publicado", desl="Delito en ficha propia (ARG-173-022)."),
 ev(24, "verde", "MX-VER", "Golfo", "Veracruz", "Naranjos Amatlán (carretera Tuxpan–Tampico)", "2026-12-16",
    "comunicado del miércoles 16, 06:04; día de la detención no publicado", "PUBL. MIÉ 16-DIC", "publicado el 16-dic; día de la detención no publicado",
    "VERACRUZ · NARANJOS — MARINA Y SSP DETIENEN A UN PRESUNTO COORDINADOR OPERATIVO DE «LOS ROJOS», FACCIÓN DEL CÁRTEL DEL GOLFO",
    "Naranjos · <code>CARRETERA TUXPAN–TAMPICO</code> · comunicado de la Semar, 16-DIC 06:04 (leído) · " + RETP + " · Marina y SSP Veracruz, en recorrido de vigilancia · <b>1 detenido</b>, presunto coordinador operativo de segundo nivel (comunicado) · trasladado a Xalapa " + PR + " · ningún enfrentamiento en lo publicado",
    "<b>1 detenido</b>, presunto mando de «Los Rojos»", ["gob.mx/semar (16-dic 06:04)", "El Financiero (2026/12/16)", "La Razón (2026/12/16)"], I=1, N=4, R=2, hk=11, conf="★★★★☆",
    inst="Semar (comunicado leído)", nac="El Financiero · La Razón · Debate · La Silla Rota", campo="día de la detención no publicado",
    desl="ARG-170-ARM-005 (Naranjos, loc. Morelos, 10-dic): otro hecho. Una nota lo sitúa el «martes», incoherente con un comunicado del miércoles 16 a las 06:04 (resumen): no se infiere día."),
 ev(25, "verde", "MX-SIN", "Noroeste", "Sinaloa", "El Rosario (col. La Cruz)", "2026-12-14",
    "lunes 14 (comunicado de la Defensa y boletín federal); hora no publicada", "LUN 14-DIC, POR COMUNICADO", "lunes 14-dic, por comunicado; hora no publicada",
    "SINALOA · EL ROSARIO — DETIENEN A TRES PRESUNTOS INTEGRANTES DE «LOS CHAPITOS» CON UN LANZAGRANADAS",
    "El Rosario · <code>COL. LA CRUZ</code> · «el 14 de diciembre» (comunicado de la Defensa, 15-dic 17:26, leído) · " + AP + " · " + RET + " · GN, Ejército y Fuerzas Especiales · <b>3 detenidos en flagrancia</b>, uno señalado como operador financiero y logístico (comunicado) · armamento con lanzagranadas: <a href=\"#ARG-173-ARM-004\"><code>ARG-173-ARM-004</code></a> · ningún enfrentamiento en lo publicado",
    "<b>3 detenidos</b> con lanzagranadas y granada", [DEF15, "Luz Noticias (2026-12-15)"], I=2, N=2, R=2, hk=10, conf="★★★★☆",
    inst="Defensa · Gabinete de Seguridad (leídos)", nac="Milenio · Debate", campo="hora no publicada", desl="Defensa y boletín federal: un solo hecho, contado una vez (renglón ARM-004)."),
 ev(26, "verde", "MX-OAX", "Sureste", "Oaxaca", "Juchitán de Zaragoza (col. Mártires 31 de Julio)", "2026-12-15",
    "madrugada del martes 15 (boletín)", "MAR 15-DIC, POR BOLETÍN", "martes 15-dic, madrugada, por boletín",
    "OAXACA · JUCHITÁN — DETIENEN A DOS PRESUNTOS INTEGRANTES DE «LOS CROMOS» CON UN FUSIL 7.62×39 Y UNA PISTOLA 9 MM",
    "Juchitán · <code>COL. MÁRTIRES 31 DE JULIO</code> · «madrugada de este 15 de diciembre» (boletín 3,079 de la FGEO, 16-dic 08:29, leído) · FGEO, Defensa, GN y Policía Estatal · <b>2 detenidos</b>; 62 bolsitas de cristal y una motocicleta · se investiga su relación con homicidios recientes (boletín) · armamento: <a href=\"#ARG-173-ARM-011\"><code>ARG-173-ARM-011</code></a>",
    "<b>2 detenidos</b> con un fusil y una pistola", [FG79, "Infobae (2026/12/16)"], I=1, N=2, R=3, A=1, hk=9, conf="★★★★☆",
    inst="FGEO (boletín leído)", nac="Infobae · Excélsior", campo="homicidios investigados no identificados en el boletín",
    desl="Distinto de ARG-172-019 (El Espinal e Ixtaltepec, 13-dic, 3 detenidos): otra colonia, otro día, otro número."),
 ev(27, "verde", "MX-JAL", "Occidente", "Jalisco", "Zapopan (col. Jardines de la Patria)", "2026-12-16",
    "miércoles 16 («esta fecha», comunicado de la Defensa)", "MIÉ 16-DIC, POR COMUNICADO", "miércoles 16-dic, por comunicado",
    "JALISCO · ZAPOPAN — FUERZAS ESPECIALES DETIENEN EN FLAGRANCIA A UN PRESUNTO OPERADOR LOGÍSTICO Y FINANCIERO DEL CJNG",
    "Zapopan · <code>COL. JARDINES DE LA PATRIA</code> · «esta fecha» (comunicado de la Defensa, 16-dic 17:55, leído; boletín federal del 16) · Fuerzas Especiales de la GN y el Ejército · <b>1 detenido</b>, persona de confianza del jefe regional en la zona metropolitana (comunicado) · armamento: <a href=\"#ARG-173-ARM-012\"><code>ARG-173-ARM-012</code></a>",
    "<b>1 detenido</b>, presunto operador del CJNG", [DEF16, "La Razón (2026/12/16)"], I=2, N=1, hk=8, conf="★★★★☆",
    inst="Defensa · Gabinete de Seguridad (leídos)", nac="La Razón", campo="ubicación contradicha por un medio (Av. Patria y Acueducto)",
    desl="Defensa y boletín federal: un solo hecho, contado una vez (renglón ARM-012)."),
 ev(28, "verde", "MX-OAX", "Sureste", "Oaxaca", "Oaxaca de Juárez (inmediaciones de la Central de Abasto)", "2026-12-17",
    "boletín del jueves 17, 09:00; día de la detención no publicado", "PUBL. JUE 17-DIC", "publicado el 17-dic; día de la detención no publicado",
    "OAXACA · OAXACA DE JUÁREZ — DETIENEN A TRES PRESUNTOS INTEGRANTES DE UNA CÉLULA DE ASALTOS A MANO ARMADA",
    "Oaxaca de Juárez · <code>CENTRAL DE ABASTO</code> · boletín 3,082 de la FGEO, 17-DIC 09:00 (leído) · " + RETP + " · <b>3 detenidos</b>; dosis de cristal, heroína y marihuana y una motocicleta · ningún arma asegurada (boletín)",
    "<b>3 detenidos</b> por asaltos a mano armada", ["portal.fgeo.gob.mx, 3,082 (17-dic 09:00)"], I=1, hk=7,
    inst="FGEO (boletín leído)", campo="comunicado institucional único; día de la detención no publicado", desl="Sin ficha previa del caso."),
 ev(29, "verde", "MX-MEX", "Centro", "Estado de México", "Aduana de Toluca", "2026-12-16",
    "comunicado del miércoles 16, 14:53; día de la inspección no publicado", "PUBL. MIÉ 16-DIC", "publicado el 16-dic; día de la inspección no publicado",
    "ESTADO DE MÉXICO · ADUANA DE TOLUCA — ASEGURAN METANFETAMINA OCULTA EN CUATRO BOMBAS SUMERGIBLES CON DESTINO A GRECIA",
    "Toluca · <code>ADUANA</code> · comunicado de la SSPC, 16-DIC 14:53 (leído) · " + RETP + " · ANAM, GN y SSPC · <b>~5.6 kg de metanfetamina</b> en cuatro bombas sumergibles con destino a Grecia (comunicado) · sin armas · " + NOD,
    "<b>~5.6 kg</b> de metanfetamina en bombas sumergibles", ["gob.mx/sspc (16-dic 14:53)"], I=1, hk=6,
    inst="SSPC (comunicado leído)", campo="comunicado institucional único; día de la inspección no publicado", desl="Sin ficha previa (grep: bombas sumergibles)."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
AF = "Arma de fuego; calibre no publicado"
F = {
 "001": dict(tipo="homicidio", lug="Vivienda de la col. El Porvenir, Oteapan; los presuntos agresores, alcanzados camino a Jáltipan (resumen)", cuando="Mar 15-dic (ruta) · poco después de las 20:00 (resumen) · los linchados murieron en la madrugada del 16 (resumen)", vic="<b>1 hombre muerto</b> y <b>2 heridos</b>, de una misma familia (titular de Primera Línea) · <b>2 presuntos agresores muertos</b> tras ser golpeados y quemados por pobladores (titulares)", agr="Dos hombres armados, retenidos por pobladores con policías presentes (titulares y resumen) · autoría no confirmada por la Fiscalía", modus="<b>Disparos contra una familia en su vivienda</b>, seguidos de <b>linchamiento</b> de los señalados (titulares)", armas=AF, aut="SSP Veracruz: murieron en el Hospital de Jáltipan (resumen) · FGE Veracruz", rsv="heridos 2 o 3; autoría no ministerial"),
 "002": dict(tipo="homicidio", lug="Velorio en la calle Benito Juárez, Trinidad de Temascatío, Irapuato (resumen)", cuando="Mar 15-dic, ~22:30 (resumen) · publicado el mié 16 (ruta)", vic="<b>2 hombres muertos</b>, uno de ellos padre del joven al que se velaba (titular de AM) · <b>4 heridos</b> (titulares)", agr="Grupo armado que llegó en un vehículo y huyó (resumen) · <b>0 detenidos</b>", modus="<b>Disparos contra los asistentes a un velorio</b> (titulares)", armas=AF, aut="FGE Guanajuato (resumen)", rsv="versión temprana 1 y 2 (Correo, Milenio)"),
 "003": dict(tipo="autoridad", lug="Entrada a Pinzándaro, carretera Apatzingán–Aguililla, y terracerías Apatzingán–Buenavista (resumen)", cuando="Mié 16-dic (ruta) · primera nota a las 07:23 (resumen)", vic="Policías de la Guardia Civil y municipales; 1 policía herido, solo fuente abierta · patrulla con impactos (resumen)", agr="Ocupantes de una camioneta señalados como del CJNG (resumen) · <b>2 abatidos · 3 detenidos</b> (titulares)", modus="<b>Dos emboscadas contra policías</b> tras una persecución; <b>bloqueos con vehículos atravesados e incendiados</b> (titulares)", armas=AF + "; armas de los detenidos sin cifra publicada", aut="SSP Michoacán · Guardia Civil · Policía Municipal · Defensa en el operativo posterior (resumen)", rsv="saldo contradicho; hora no fijada"),
 "004": dict(tipo="autoridad", lug="Vivienda o inmueble de la col. Miguel Hidalgo, avenida Revolución y Colón, Culiacán (resumen)", cuando="Mié 16-dic (ruta) · ~21:00 hora de Sinaloa (resumen)", vic="<b>1 policía municipal muerto</b>, 38 años, en su día de descanso (titular de Infobae; edad por resumen)", agr="Hombres armados que entraron al inmueble y huyeron (resumen) · <b>0 detenidos</b>", modus="<b>Irrupción armada en un domicilio</b>: varios disparos (resumen)", armas=AF, aut="SSPE Sinaloa condenó el ataque (titular de Los Noticieristas)", rsv="hora por resumen; lugar con dos versiones"),
 "005": dict(tipo="hallazgo", lug="Zona rural entre Escamillas y Lomas de Monterrey, Villa Unión, sur de Mazatlán (resumen)", cuando="Mié 16-dic (ruta) · búsqueda continuada el jue 17 (resumen)", vic="<b>5 cuerpos</b> (titular de Línea Directa) o 6 (titular de Los Noticieristas)", agr="—", modus="<b>Inhumación clandestina</b>; hallazgo del colectivo Por las Voces Sin Justicia (titulares)", aut="Peritos de la FGE Sinaloa (resumen)", rsv="5 o 6 cuerpos; se suma 5"),
 "006": dict(tipo="hallazgo", lug="Predio La Salada, municipio de Ascensión, noroeste de Chihuahua (titulares)", cuando="Hallazgos del mar 15 y el mié 16 (resumen) · publicado el 16 (ruta)", vic="<b>10 puntos con restos humanos</b> (titular); colectivos: 11 o 12 cuerpos, posibles restos de niños y grilletes de alambre (titular de Infobae; cifra por resumen)", agr="Zona atribuida por la Fiscalía a un grupo criminal (resumen)", modus="<b>Fosas clandestinas en una zona ya intervenida</b>: la Fiscalía exhumó restos ahí en 2024 (resumen)", aut="FGE Chihuahua: investigación interna por posibles omisiones; coordinación con la FGR (titular de La Razón; resumen)", rsv="cuerpos sin cifra de autoridad"),
 "007": dict(tipo="homicidio", lug="Terreno desértico del km 29 de la carretera a Casas Grandes, entre Del Futuro y Valle del Paraíso, Ciudad Juárez (resumen)", cuando="Hallazgo el mié 16-dic por la mañana (resumen) · día del homicidio no fijado", vic="<b>1 hombre y 1 mujer muertos</b>, impactos en la cabeza (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ejecución y abandono de los cuerpos en el desierto</b> (titulares)", armas=AF, aut="Policía Municipal, Distrito Sur · Policía Ministerial · peritos de la Fiscalía Zona Norte (resumen)", rsv="día del homicidio no fijado"),
 "008": dict(tipo="homicidio", lug="Afuera de una tienda en bulevar Faja de Oro y Ezequiel Ordóñez, Salamanca (resumen)", cuando="Lun 14-dic (ruta) · cerca del mediodía (resumen)", vic="<b>2 hombres muertos</b>: uno en el lugar y otro en el hospital (titulares; resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos en la vía pública</b> (titulares)", armas=AF, aut="FGE Guanajuato (resumen)", rsv="hora no fijada"),
 "009": dict(tipo="autoridad", lug="Su domicilio («dentro», Correo; «en la puerta», AM), calle Tanhuato, col. Cruz Verde, Pénjamo (resumen)", cuando="Lun 14-dic, ~19:00 (resumen) · publicado el mar 15 (ruta)", vic="<b>1 policía municipal herido grave</b>, en su día de descanso (titulares)", agr="Hombres armados en un vehículo (resumen) · <b>0 detenidos</b>", modus="<b>Disparos contra un policía a la puerta de su domicilio</b> (titulares)", armas="Arma larga: casquillo en el lugar (resumen)", aut="Dirección de Seguridad Pública de Pénjamo · FGE Guanajuato (resumen)", rsv="día y hora por resumen"),
 "010": dict(tipo="autoridad", lug="Santa Elena, Irapuato (titular)", cuando="Publicado el mar 15-dic (ruta) · día y hora no fijados", vic="<b>1 agente ministerial herido</b> (titular)", agr="—", modus="<b>Ataque</b> (titular)", aut="—", rsv="solo titulares; día no fijado"),
 "011": dict(tipo="homicidio", lug="Campo deportivo de Tilzapotla, Puente de Ixtla (resumen)", cuando="Mar 15-dic, ~22:00 (resumen) · publicado el mié 16 (ruta)", vic="<b>1 hombre muerto</b>, coordinador de un partido y aspirante a la alcaldía (titulares)", agr="Hombres armados en motocicleta que lo interceptaron y huyeron (resumen) · <b>0 detenidos</b>", modus="<b>Interceptación y disparos al salir de un evento deportivo</b> (resumen)", armas=AF, aut="FGE Morelos, Fiscalía Regional Sur Poniente (resumen)", rsv="móvil no establecido"),
 "012": dict(tipo="autoridad", lug="Área metropolitana de Monterrey; municipio no fijado (resumen)", cuando="Mar 15-dic noche o mié 16 madrugada (resumen) · publicado el 16 (ruta)", vic="<b>Una diputada local y su familia, ilesas</b> (resumen); vehículo con impactos (titulares)", agr="Dos hombres en motocicleta; uno se detuvo frente al vehículo y disparó (resumen) · <b>0 detenidos</b>", modus="<b>Disparos contra el vehículo de una legisladora</b> que había denunciado amenazas (titular de Radio Fórmula)", armas=AF, aut="FGJ Nuevo León investiga (resumen)", rsv="municipio y hora no fijados"),
 "013": dict(tipo="homicidio", lug="Carretera federal 307, a la altura de un hotel del tramo Playa del Carmen–Cancún (titulares)", cuando="Mié 16-dic (ruta) · ~06:00 hora local (resumen)", vic="<b>1 hombre muerto</b>, extranjero, 41 años (titular de Noticaribe; edad por resumen) · <b>1 acompañante herido</b>, 32 años (titular; edad por resumen)", agr="Ocupantes de un vehículo blanco que huyeron (resumen) · <b>0 detenidos</b>", modus="<b>Disparos contra dos hombres que cambiaban un neumático</b> a la orilla de la carretera (resumen)", armas=AF + "; casquillos en el lugar (resumen)", aut="Policía Estatal · FGE Quintana Roo, levantamiento (resumen)", rsv="herido por titular sin fecha"),
 "014": dict(tipo="autoridad", lug="Nuevo Zirosto, Uruapan (titulares)", cuando="Inicio el 14 o el 15 (no fijado) · liberación tras más de 24 h (titular con ruta del 16)", vic="<b>39 policías retenidos</b>, sin lesionados publicados (titulares)", agr="Productores de aguacate (titulares)", modus="<b>Retención de personal</b> que intentaba cumplir una orden de aprehensión por homicidio calificado; desarme según un medio (titular de A Tiempo)", aut="Guardia Civil · FGE Michoacán; liberación por diálogo y mediación (resumen)", rsv="día de inicio; corporación discrepante"),
 "015": dict(tipo="agresion", lug="Periférico Ecológico a la altura de Prolongación San Lorenzo, Cuautlancingo (resumen)", cuando="Mar 15-dic, madrugada (resumen; ruta del 15)", vic="<b>2 hombres heridos</b>, de 38 y 34 años: uno en la cabeza, grave; otro en el abdomen (titulares; heridas y edades por resumen) · el resto de los ocupantes, ilesos", agr="Dos hombres en motocicleta (resumen) · <b>0 detenidos</b>", modus="<b>Disparos contra un autobús en circulación</b>; posible intento de asalto (titular de La Silla Rota)", armas=AF, aut="FGE Puebla, peritaje balístico · SSP Puebla · Policía de Cuautlancingo (resumen)", rsv="móvil por un medio"),
 "016": dict(tipo="homicidio", lug="Col. Emiliano Zapata, cerca de La Lindavista, Valle de Santiago (resumen)", cuando="Lun 14-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b>, motociclista (titular) · 1 herido grave, solo por resumen", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado contra un motociclista</b> (titular)", armas=AF, aut="—", rsv="fuente única; herido por resumen"),
 "017": dict(tipo="homicidio", lug="Negocio de tostadas, Zona Centro de Salamanca (titular)", cuando="Lun 14-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado en un comercio</b> (titular)", armas=AF, aut="—", rsv="fuente única"),
 "018": dict(tipo="homicidio", lug="Junto a un parque del fracc. Paseos del Río, Culiacán (titulares)", cuando="Mié 16-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b>, conductor de un vehículo (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra un conductor</b> (titulares)", armas=AF, aut="—", rsv="hora no fijada"),
 "019": dict(tipo="homicidio", lug="Col. Estero, Mazatlán (titular)", cuando="Mar 15-dic (ruta) · hora no fijada", vic="<b>1 hombre muerto</b>, 43 años (titular; edad por resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> (titular)", armas=AF, aut="—", rsv="fuente única"),
 "020": dict(tipo="hallazgo", lug="Nogales (titular)", cuando="Mar 15-dic (resumen) · publicado el mié 16 (ruta)", vic="<b>1 joven sin vida</b> con impactos de bala (titular)", agr="—", modus="<b>Hallazgo de un cuerpo</b> (titular)", armas="Arma de fuego (titular)", aut="Policía Municipal (resumen)", rsv="fuente única; causa no informada"),
 "021": dict(tipo="homicidio", lug="Mazatán (titular y resumen)", cuando="Mar 15-dic (resumen) · publicado el mié 16 (ruta)", vic="<b>1 hombre muerto</b>, mototaxista; disparo en el rostro (resumen)", agr="Dos hombres en motocicleta que lo alcanzaron (resumen) · <b>0 detenidos</b>", modus="<b>Persecución y disparos contra un mototaxista</b> (resumen)", armas=AF, aut="—", rsv="fuente única; día por resumen"),
 "022": dict(tipo="homicidio", lug="Domicilio de la víctima, Acapulco; colonia no publicada (comunicado)", cuando="Publicado el mié 16-dic 08:53 · día no publicado", vic="<b>1 mujer muerta</b> (comunicado)", agr="<b>1 detenido en flagrancia</b>: ficha ARG-173-023", modus="<b>Agresión con arma blanca dentro de la vivienda</b> (comunicado)", armas="Arma blanca, asegurada (comunicado)", aut="FGE Guerrero (comunicado)", rsv="día no publicado"),
 "023": dict(tipo="detencion", lug="Acapulco (comunicado)", cuando="Publicado mié 16-dic 08:53 · día no publicado", agr="<b>1 detenido en flagrancia</b> por homicidio calificado (comunicado)", modus="<b>Detención en el lugar del hecho</b> tras el homicidio de una mujer en su domicilio (comunicado)", armas="Arma blanca asegurada (comunicado)", aut="Policía Municipal · Defensa · GN · Semar · FGE Guerrero (comunicado)", rsv="día no publicado"),
 "024": dict(tipo="detencion", lug="Carretera Tuxpan–Tampico, Naranjos (comunicado)", cuando="Publicado mié 16-dic 06:04 · día no publicado", agr="<b>1 detenido</b>, presunto coordinador operativo de segundo nivel de «Los Rojos», facción del Cártel del Golfo (comunicado)", modus="<b>Detención en recorrido de vigilancia</b>; equipo para hacerse pasar por GN y cartuchos sin cantidad (resumen)", aut="Marina · SSP Veracruz (comunicado)", rsv="día no publicado"),
 "025": dict(tipo="detencion", lug="Col. La Cruz, El Rosario (comunicado)", cuando="Lun 14-dic (comunicado) · hora no publicada", agr="<b>3 detenidos en flagrancia</b>; uno, operador financiero y logístico de «Los Chapitos» (comunicado)", modus="<b>Detención con arsenal</b>: 15,500 envoltorios de metanfetamina, 2 kg de marihuana y 27 pasaportes (boletín federal)", armas="Desglose en <a href=\"#ARG-173-ARM-004\"><code>ARG-173-ARM-004</code></a>: lanzagranadas y granada de 40 mm", aut="GN · Ejército · Fuerzas Especiales (comunicado)", rsv="hora no publicada"),
 "026": dict(tipo="detencion", lug="Col. Mártires 31 de Julio, Juchitán de Zaragoza (boletín)", cuando="Mar 15-dic, madrugada (boletín)", agr="<b>2 detenidos</b> de una célula remanente de «Los Cromos»; se investiga su relación con homicidios (boletín)", modus="<b>Detención con armas y droga</b>: 62 bolsitas de cristal y una motocicleta (boletín)", armas="Fusil 7.62×39 y pistola 9 mm: <a href=\"#ARG-173-ARM-011\"><code>ARG-173-ARM-011</code></a>", aut="FGEO · Defensa · GN · Policía Estatal (boletín)", rsv="homicidios no identificados"),
 "027": dict(tipo="detencion", lug="Col. Jardines de la Patria, Zapopan (boletín federal)", cuando="Mié 16-dic (comunicado)", agr="<b>1 detenido en flagrancia</b>, presunto operador logístico y financiero del CJNG en la zona metropolitana (comunicado)", modus="<b>Detención con arma y droga</b>: 1 kg y 500 dosis de metanfetamina (boletín federal)", armas="<a href=\"#ARG-173-ARM-012\"><code>ARG-173-ARM-012</code></a>", aut="Fuerzas Especiales de la GN y el Ejército (comunicado)", rsv="ubicación contradicha por un medio"),
 "028": dict(tipo="detencion", lug="Inmediaciones de la Central de Abasto, Oaxaca de Juárez (boletín)", cuando="Publicado jue 17-dic 09:00 · día no publicado", agr="<b>3 detenidos</b> de una célula de asaltos a mano armada (boletín)", modus="<b>Detención con droga</b>: cristal, heroína y marihuana; una motocicleta; ningún arma (boletín)", aut="FGEO (boletín)", rsv="día no publicado"),
 "029": dict(tipo="aseguramiento", lug="Aduana de Toluca (comunicado)", cuando="Publicado mié 16-dic 14:53 · día no publicado", modus="<b>Metanfetamina oculta en cuatro bombas sumergibles</b> con destino a Grecia: ~5.6 kg (comunicado)", agr="<b>0 detenidos</b> (comunicado)", aut="ANAM · GN · SSPC (comunicado)", rsv="día no publicado"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana.
SEN = [
 dict(id="ARG-173-SEN-001", fis="FGE Oaxaca · boletín 3,075 del 15-dic 08:33 (leído)", ent="Oaxaca · Oaxaca de Juárez (col. Reforma)", delito="Extorsión telefónica y asociación delictuosa (hechos desde el 6-nov-2020)", n=1, pena="7 años 4 meses (boletín)", multa="impuesta (boletín)", rep="previamente cubierta (boletín)", tipo="Procedimiento abreviado con sentencia condenatoria", firme="no informada"),
 dict(id="ARG-173-SEN-002", fis="FGE Oaxaca · boletín 3,075 del 15-dic 08:33 (leído)", ent="Oaxaca · San Francisco Lachigoló", delito="Extorsión: cobro de piso con arma de fuego (hecho del 23-dic-2024)", n=1, pena="2 años (boletín)", multa="impuesta (boletín)", rep="ordenada (boletín)", tipo="Procedimiento abreviado con sentencia condenatoria", firme="no informada"),
 dict(id="ARG-173-SEN-003", fis="FGE Oaxaca · boletín 3,077 del 15-dic 14:30 (leído)", ent="Oaxaca · Putla Villa de Guerrero", delito="Homicidio simple (hecho del 14-feb-2013)", n=1, pena="12 años (boletín)", multa="no informada", rep="145,470 pesos (boletín)", tipo="Sentencia condenatoria", firme="no informada"),
 dict(id="ARG-173-SEN-004", fis="FGE Yucatán · comunicado del 14-dic, sin hora (leído) · <code>14-DIC, HORA NO PUBLICADA: APERTURA SIN HORA</code>; el listado leído por 172 llegaba al 12-dic", ent="Yucatán · Mérida (col. Nueva San José Tecoh III)", delito="Homicidio en grado de tentativa (hecho del 7-nov-2024); causa 455/2024", n=1, pena="11 años 8 meses (comunicado)", multa="no informada", rep="ordenada, sin monto (comunicado)", tipo="Sentencia en juicio oral", firme="no informada"),
 dict(id="ARG-173-SEN-005", fis="FGE Yucatán · comunicado del 15-dic (leído)", ent="Yucatán · Akil", delito="Violencia familiar; causa 91/2025", n=1, pena="6 años 8 meses (comunicado)", multa="no informada", rep="no informada", tipo="Juicio abreviado con sentencia condenatoria", firme="no informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (5, 5)
PENA_M = (7 * 12 + 4) + 2 * 12 + 12 * 12 + (11 * 12 + 8) + (6 * 12 + 8)  # personas distintas, sin penas concurrentes: cálculo propio
assert PENA_M == 476 and divmod(PENA_M, 12) == (39, 8)
# Reportadas por medios o sin comunicado leído: NO se integran.
SENMED = [
 ("Nuevo León · Fiscalía (por medio)", "Homicidio calificado, Monterrey (col. La Alianza; hecho del 6-abr-2025)", "1", "25 años (titular)", "MVS 2026/12/17: «Condenan a 25 años a joven por homicidio en Monterrey» · hora del 17 no fijada frente a las 11:25 · fiscalianl.gob.mx sin comunicado indexado"),
 ("Morelos · FGE", "Extorsión, Cuautla (hecho del 3-oct-2025, por resumen)", "1", "16 años 8 meses (título del boletín)", "fiscaliamorelos.gob.mx, noticia 11756, sin fecha en la ruta: fecha 14 o 15-dic solo por resumen · portal no leído · <code>POSIBLE CASO HOMÓNIMO — NO INTEGRAR HASTA VALIDACIÓN</code>"),
 ("Colima · FGE", "Homicidio culposo y daño culposo en propiedad ajena, Tecomán", "1", "3 años 9 meses (resumen)", "fgecolima.mx/boletines, rutas sin fecha: 16-dic solo por resumen · portal no leído"),
 ("Sinaloa · FGR", "Armas y narcóticos, Culiacán", "2", "23 años 1 mes 10 días (resumen)", "Comunicado FGR 911/26 del 13-dic, por resumen; Línea Directa 2026-12-13 · <b>anterior a la apertura</b>: no es de este corte"),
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
F14 = "lun 14-dic (boletín); hora no publicada · " + APB
ARM = [
 A(1, "MX-MIC", "Occidente", "Michoacán", "Los Reyes (col. La Loma)", [0, 7, 0, 0, 8313, 52, 0, 0, 0, 0], "Ejército, Fiscalía y Policía Estatal",
   "boletín federal leído; cateo; 2 chalecos, 10 placas balísticas, 5 vehículos (1 blindado); sin detenidos", "2026-12-14", F14, fuentes=[G14]),
 A(2, "MX-MOR", "Centro", "Morelos", "Temixco", [1, 0, 0, 0, 0, 1, 0, 0, 0, 0], "FGR, SSPC y GN",
   "boletín federal leído; vehículo abandonado con 6 kg de metanfetamina; sin detenidos", "2026-12-14", F14, fuentes=[G14]),
 A(3, "MX-OAX", "Sureste", "Oaxaca", "Matías Romero (col. Centro)", [0, 4, 0, 0, 87, 6, 0, 0, 0, 1], "Marina y Policía Estatal",
   "boletín federal leído; sin relación acreditada con el ataque del 10-dic en la zona centro (ARG-170-001)", "2026-12-14", F14, fuentes=[G14]),
 A(4, "MX-SIN", "Noroeste", "Sinaloa", "El Rosario (col. La Cruz)", [1, 2, 0, 1, 380, 14, 1, 0, 0, 3], "GN, Ejército y Fuerzas Especiales",
   "boletín federal y comunicado de la Defensa leídos, un solo hecho; 1 lanzagranadas (aditamento) y 1 granada de 40 mm", "2026-12-14", F14, ficha="ARG-173-025", fuentes=[G14, DEF15], conf="Alto"),
 A(5, "MX-SIN", "Noroeste", "Sinaloa", "Escuinapa (Tecualilla)", [0, 2, 0, 0, 0, 0, 0, 0, 0, 0], "Marina",
   "boletín federal leído; patrullaje; sin detenidos", "2026-12-14", F14, fuentes=[G14]),
 A(6, "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (Mesillas)", [0, 0, 0, 0, 1507, 0, 0, 0, 0, 0], "Ejército",
   "boletín federal leído; cartuchos en una mochila; sin detenidos", "2026-12-14", F14, fuentes=[G14]),
 A(7, "MX-ZAC", "Noreste", "Zacatecas", "Noria de Ángeles", [0, 5, 0, 1, 1297, 35, 3, 0, 0, 0], "GN, Ejército y Policía Estatal",
   "boletín federal leído; las 5 largas incluyen un fusil Barrett; 1 lanzagranadas; 3 chalecos y 2 vehículos; sin detenidos", "2026-12-14", F14, fuentes=[G14]),
 A(8, "MX-GUA", "Occidente", "Guanajuato", "León (col. Valle de las Haciendas)", [2, 7, 0, 0, 813, 31, 0, 0, 0, 1], "GN, Ejército y Policía Municipal",
   "boletín federal leído; 16 placas, 8 chalecos y 12 radios", "2026-12-15", "mar 15-dic (boletín)", fuentes=[G15]),
 A(9, "MX-PUE", "Centro", "Puebla", "Santa María Coatepec (laboratorio)", [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], "Gabinete de Seguridad",
   "boletín federal leído; cargadores y cartuchos sin cantidad: cualitativo; 11 reactores y 15 condensadores", "2026-12-15", "mar 15-dic (boletín)", nd=[4, 5], fuentes=[G15]),
 A(10, "MX-SLP", "Noreste", "San Luis Potosí", "San Luis Potosí y Soledad de Graciano Sánchez (4 cateos)", [5, 3, 0, 0, 855, 18, 0, 0, 0, 4], "Gabinete de Seguridad",
   "boletín federal leído; 1 caja de cartuchos sin cantidad; 1 kg de metanfetamina y 1 kg de cocaína", "2026-12-15", "mar 15-dic (boletín)", fuentes=[G15]),
 A(11, "MX-OAX", "Sureste", "Oaxaca", "Juchitán de Zaragoza (col. Mártires 31 de Julio)", [1, 1, 0, 0, 0, 3, 0, 0, 0, 2], "FGEO, Defensa, GN y Policía Estatal",
   "boletín leído; fusil 7.62×39 con su cargador y pistola 9 mm con dos cargadores: 3 cargadores, cálculo propio (1 + 2); cartuchos sin cantidad", "2026-12-15", "mar 15-dic, madrugada (boletín)", nd=[4], ficha="ARG-173-026", fuentes=[FG79], conf="Alto"),
 A(12, "MX-JAL", "Occidente", "Jalisco", "Zapopan (col. Jardines de la Patria)", [0, 1, 0, 0, 108, 0, 0, 0, 0, 1], "GN y Ejército",
   "boletín federal y comunicado de la Defensa leídos, un solo hecho; el comunicado no da cantidades", "2026-12-16", "mié 16-dic (boletín y comunicado)", ficha="ARG-173-027", fuentes=[G16, DEF16], conf="Alto"),
 A(13, "MX-PUE", "Centro", "Puebla", "Atlixco, Pue., y Ayala, Mor. (3 cateos)", [1, 0, 0, 0, 0, 0, 0, 0, 0, 3], "SSPC, FGR, Fiscalía y Policía Estatal",
   "boletín federal y comunicado del Plan Cuautla leídos, un solo hecho; cartuchos sin cantidad; 3 presuntos líderes de una organización de extorsión y homicidio", "2026-12-16", "mié 16-dic (boletín)", nd=[4], fuentes=[G16, SPC16], conf="Alto"),
 A(14, "MX-PUE", "Centro", "Puebla", "Quecholac", [1, 0, 0, 0, 0, 0, 0, 0, 0, 1], "Gabinete de Seguridad",
   "boletín federal leído; detenido por robo a transporte", "2026-12-16", "mié 16-dic (boletín)", fuentes=[G16]),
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
HORAS = 70 + 53 / 60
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
assert TOTV == [12, 32, 0, 2, 13360, 160, 4, 0, 0, 16] and TOTP == [0] * 10 and ARMASV == 44, (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if aparte(a) else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert TOT == [12, 32, 0, 2, 13360, 160, 4, 0, 0, 16] and ARMAS == 44, (TOT, ND)
assert EAPN == 0, EAPN
EAPC = [sum(a["c"][i] for a in ARM if a["integra"] and aparte(a)) for i in (4, 5, 9)]
assert EAPC == [0, 0, 0], EAPC
assert AREG == {"Occidente": [17, 9234, 83, 2], "Centro": [3, 0, 1, 4], "Sureste": [6, 87, 9, 3], "Noroeste": [5, 1887, 14, 3], "Noreste": [13, 2152, 53, 4]}, AREG
assert cnt == {"rojo": 13, "amarillo": 9, "verde": 7}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (18, 11, 6), (MU, HE, CU)
assert DENS == "0,41" and RPH == "0,18", (DENS, RPH)
assert (NAP, NFR, NRET) == (4, 0, 12), (NAP, NFR, NRET)
assert len(ENT) == 15 and len(ENT_ROJO) == 8, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 4, "Noreste": 1, "Occidente": 5, "Centro": 1, "Golfo": 1, "Sureste": 1}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-14" <= x["fecha"] <= "2026-12-17", x["id"]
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 12:32 del 14; si se confirma, pasa a ARGOS 172")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 12:32 del 14, pasa a ARGOS 172")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 12:32 del 14, pasa a ARGOS 172")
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
            "fuentes": a["fuentes"], "confianza": a["conf"], **(dict(fecha=a["fecha"], hora="publicación; día del hecho no publicado") if "día no publicado" in a["fecha_txt"] else dict(fecha=a["fecha"], hora=a["hora"]))}




# ================================================================= PÁGINAS
tpl = open(sys.argv[1], encoding="utf-8").read()
head = tpl[:tpl.index("<body>") + len("<body>")] + "\n"
head = head.replace("<title>ARGOS 172 — Reporte Nacional de Seguridad — 2026-12-14</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE GUANAJUATO LOS PARTES, LAS ARMAS Y EL ESTADO DE LOS HERIDOS</b> (ARG-173-002, -009, -010).
      <br><b>2. SOLICITE A LA SSP Y A LA FISCALÍA DE MICHOACÁN EL SALDO OFICIAL Y EL PARTE DE CADA HECHO</b> (ARG-173-003, -014).
      <br><b>3. SOLICITE A LAS FISCALÍAS DE CHIHUAHUA Y SINALOA LA CIFRA OFICIAL DE CUERPOS Y EL AVANCE DE IDENTIFICACIÓN</b> (ARG-173-005, -006).
      <br><b>4. SOLICITE A LA FISCALÍA DE VERACRUZ LA AUTORÍA DEL ATAQUE INICIAL Y EL PARTE DE LA ACTUACIÓN POLICIAL</b> (ARG-173-001).
      <br><b>5. SOLICITE A LAS FISCALÍAS DE NUEVO LEÓN Y MORELOS LA LÍNEA DE INVESTIGACIÓN Y SI HUBO AMENAZAS PREVIAS</b> (ARG-173-011, -012).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17")}
assert DIA == {"2026-12-14": 5, "2026-12-15": 10, "2026-12-16": 13, "2026-12-17": 1}, DIA
DETF = {"023": 1, "024": 1, "028": 3}  # Apatzingán (-003): 3 detenidos solo por medios, aparte  # detenidos de fichas sin renglón de armamento
NDETF = sum(DETF.values())
assert NDETF == 5
DETVENT = TOTV[9] + NDETF  # El Rosario, Juchitán y Zapopan están en sus renglones de armamento: no se suman aparte
assert DETVENT == 21, DETVENT
# sensibilidad: hechos con cláusula de retiro (cálculo propio)
SR_AP = ("008", "016", "017", "025")  # publicados el 14 sin hora
SR_D = ("009", "014")  # día solo por resumen
SR_P = ("022",)  # día de la acción no publicado, con víctima
def sm(ids, k): return sum(byid0[f"ARG-{NUM}-{i}"][k] for i in ids)
byid0 = {e["id"]: e for e in E}
assert (sm(SR_AP, "mu"), sm(SR_AP, "he"), sm(SR_D, "mu"), sm(SR_D, "he"), sm(SR_P, "mu")) == (4, 0, 0, 1, 1)
RAP = sum(1 for i in SR_AP if byid0[f"ARG-{NUM}-{i}"]["color"] == "rojo")
RD = sum(1 for i in SR_D if byid0[f"ARG-{NUM}-{i}"]["color"] == "rojo")
assert (RAP, RD) == (1, 1)
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Guanajuato (4) · Chihuahua (2) · Sinaloa (2) · Michoacán · Morelos · Nuevo León · Quintana Roo · Veracruz"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Guanajuato (2) · Sinaloa (2) · Chiapas · Guerrero · Michoacán · Puebla · Sonora"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "Oaxaca (2) · Estado de México · Guerrero · Jalisco · Sinaloa · Veracruz"),
 ptile("muertos", "Muertos por agresión", MU, "Oteapan 3 (2 de ellos linchados) · Temascatío, km 29 y Faja de Oro 2 cada uno · 9 hechos con 1 · no incluye 2 agresores abatidos en Apatzingán; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Temascatío 4 · Oteapan y Cuautlancingo 2 cada uno · Pénjamo, Santa Elena y carretera 307, 1 cada uno (el de la 307, por titular sin fecha); cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "Villa Unión 5 (cifra menor; otro titular da 6) · Nogales 1 · La Salada: cantidad no determinada, no se suma"),
 ptile("armas", "Armas aseguradas", ARMASV, f"{TOTV[0]} cortas · {TOTV[1]} largas, con cifra de autoridad · más {TOTV[3]} lanzagranadas, aparte"),
 ptile("detenidos", "Detenidos", DETVENT, f"{TOTV[9]} en aseguramientos con cifra de autoridad · {NDETF} en fichas sin armamento (Oaxaca 3, Acapulco 1, Naranjos 1) · aparte, sin sumar: Apatzingán 3, solo por medios · cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, "Oaxaca 3 · Yucatán 2, con comunicado leído"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>14-dic 12:32 → 17-dic 11:25 CDMX</b> (<b>{DUR}</b>) · lun 14 (desde 12:32; 11 h 28) · mar 15 (24 h) · mié 16 (24 h) · jue 17 (hasta 11:25; 11 h 25) · por fecha asignada: lun 14 <b>{DIA["2026-12-14"]}</b> · mar 15 <b>{DIA["2026-12-15"]}</b> · mié 16 <b>{DIA["2026-12-16"]}</b> · jue 17 <b>{DIA["2026-12-17"]}</b>; reparto, <b>cálculo propio</b> · sin recuperaciones de la ventana de 172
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
    <b>Sensibilidad de los totales</b> (cálculo propio): si se retiran los publicados el lun 14 sin hora (ARG-173-008, -016, -017, -025): rojos {cnt["rojo"]} → {cnt["rojo"] - RAP}, muertos {MU} → {MU - sm(SR_AP, "mu")} · si además los de día solo por resumen (ARG-173-009, -014): rojos → {cnt["rojo"] - RAP - RD}, heridos {HE} → {HE - sm(SR_D, "he")} · si el homicidio de Acapulco resulta anterior a la apertura (ARG-173-022): muertos → {MU - sm(SR_AP, "mu") - sm(SR_P, "mu")} · si el herido de la carretera 307 no se confirma (ARG-173-013, por sí solo): heridos {HE} → {HE - 1}, y el hecho pasa a 🟡.
    <br><b>Vistos, fuera de totales</b>: <b>Tulum</b>, 1 muerto y 1 herida (sin fecha en la ruta) · <b>Tabasco</b>, ataque en una vulcanizadora en Anacleto Canabal y hecho en Teapa (sin fecha en la ruta) · <b>CDMX</b>, Benito Juárez y Venustiano Carranza, 1 muerto y 2 policías heridos (sin fecha) · <b>Morelos</b>, Tehuixtla y Emiliano Zapata (sin fecha en la ruta) · <b>Izúcar</b> (sin fecha en la ruta) · <b>Valle de Santiago</b>, Ranchos Unidos (día 15 o 17, no fijado) · <b>Tijuana</b>, 3 homicidios del 15 (agregado sin día en la ruta) · <b>Tala</b>, empresario hallado sin vida (Infobae 2026/12/17; hora no fijada frente a las 11:25) · <b>Culiacán y Mazatlán</b>, viviendas atacadas, posible explosivo no verificado · <b>Guadalajara</b>, Villa Guerrero, 2 muertos (sin fecha) · <b>Acapulco</b>, Mercado Central (posible mismo hecho que ARG-173-022) · <b>Coatzacoalcos</b>, madrugada del 14, ventana de 172 · <b>Candelaria</b>, 13-dic, ventana de 172 · <b>Tenango del Valle</b>, 5 detenidos por agresión a policías el 13-dic (sin hora) · <b>Sabinas Hidalgo, Matamoros, Hermosillo y Jalapa del Marqués</b> (sin ruta fechada en la ventana) · <b>Lumbreras</b>: hecho de agosto, ya publicado (ARG-110-REC-001).
    <br><b>Seguimientos</b>: <b>Juárez</b>, caso de las hermanas (ARG-170-006, ARG-171-021): vinculación a proceso el 15-dic · <b>Villa Juárez</b> (ARG-172-001): 3 aprehendidos, solo por resumen · <b>Totolapan</b>: 3 vinculados (FGE Guerrero, boletín 7794) · <b>Tecámac</b> y <b>Los Cromos</b> (ARG-172-019): sin vinculación localizada · <b>Tlaxcala</b> (ARG-171-011): detención probablemente anterior a la apertura.
    <br><code>FE DE ERRATAS — ARGOS 172</code>: <b>ARG-172-009</b> (Tuxpan): la muerte no tiene ruta fechada; pasa a 🟡 con <b>2 heridos</b> · efecto en los totales de 172 (cálculo propio): rojos 9 → 8 (Veracruz 2 → 1), amarillos 8 → 9, muertos 20 → 19, heridos 9 → 10.
  </p>
'''

byid = {e["id"]: e for e in E}
GRUPOS = [(1, 2, 3, 4, 5), (6, 7, 8, 9), (10, 11, 12, 13), (14, 15, 16, 17, 18), (19, 20, 21, 22), (23, 24, 25, 26), (27, 28, 29)]
COS = ["\n".join(ficha(byid[f"ARG-{NUM}-{i:03d}"]) for i in g) for g in GRUPOS]
assert sorted(re.findall(r'id="(ARG-173-0\d\d)"', "".join(COS))) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
assert TOTP == [0] * 10  # ningún renglón aparte en este corte
SA = [sum(x["c"][i] for x in ARM if x["integra"] and "APERTURA SIN HORA" not in x["fecha_txt"]) for i in range(10)]
assert SA == [10, 12, 0, 0, 1776, 52, 0, 0, 0, 12], SA
tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), "León 2 · San Luis Potosí 5 · 5 renglones con 1"),
 tile(1, "Armas largas", tvp(1), "Los Reyes y León 7 cada uno · Noria de Ángeles 5 (una Barrett) · Matías Romero 4"),
 tile(2, "Sin categoría", tvp(2), "ninguna"),
 tile(3, "Cartuchos", fmt(TOTV[4]), "Los Reyes 8,313 · Mesillas 1,507 · Noria de Ángeles 1,297 · 3 renglones sin cantidad"),
 tile(4, "Cargadores", tvp(5), "Los Reyes 52 · Noria de Ángeles 35 · León 31"),
 tile(5, "Granadas", tvp(6), "Noria de Ángeles 3 · El Rosario 1 (40 mm)"),
 tile(6, "AEI", tvp(7), "ninguno"),
 tile(7, "Explosivos", tvp(8), "ninguno con cifra de autoridad"),
 tile(8, "Armamento especial", tvp(3), "2 lanzagranadas: El Rosario y Noria de Ángeles"),
 tile(9, "Detenidos", tvp(9), "en evento con aseguramiento"),
])

assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · <b>14 renglones de la ventana</b>, todos con cifra de autoridad leída en su portal · ningún renglón aparte · los 7 del boletín del lun 14 llevan la marca de apertura sin hora · <b>sensibilidad</b> (cálculo propio): sin esos 7 renglones, {SA[0]} cortas, {SA[1]} largas, {fmt(SA[4])} cartuchos, {SA[5]} cargadores, {SA[6]} granadas, {SA[3]} armamento especial y {SA[9]} detenidos.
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
    <b>Fuente</b>: boletines federales «Acciones relevantes» del 14, 15 y 16-dic (15-dic 08:47, 16-dic 10:15, 17-dic 10:14), comunicados de la Defensa (15-dic 17:26 y 16-dic 17:55), comunicado del Plan Cuautla (SSPC, 16-dic 17:19) y boletín 3,079 de la FGEO (16-dic 08:29), <b>leídos en el portal</b> · <code>14-DIC, HORA NO PUBLICADA: APERTURA SIN HORA</code>: el boletín del 14 no da hora por renglón; se integra con la marca porque 172 cerró sin él.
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

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
senmed = "\n".join(f'      <tr><td>{m[0]}</td><td>{m[1]}</td><td>{m[2]}</td><td><b>{m[3]}</b></td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in SENMED)
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · <b>pena acumulada</b>: {PENA_M // 12} años {PENA_M % 12} meses, 5 personas distintas, sin penas concurrentes (cálculo propio) · reparación con monto: 145,470 pesos (ARG-173-SEN-003).</p>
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
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, solo por buscador: su listado en <code>gob.mx/fgr</code> sigue sin actualizarse · comunicado 911/26 del 13-dic, anterior a la apertura</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>22 de 32</b>: <b>4 por lectura directa</b> del portal (Oaxaca, Guerrero, Yucatán, Coahuila) y <b>18 por buscador</b> (Sin, NL, Zac, Tamps, Mich, Col, Jal, CDMX, Edomex, Mor, Pue, Tlax, Hgo, Qro, Ver, Tab, Chis, Camp)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>2</b> con comunicado leído: Oaxaca (3) · Yucatán (2)</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>2</b>: Guerrero · Coahuila</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>15</b> de las 18 por buscador · NL, Mor y Col dieron resultado no integrable (tabla de arriba)</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>9</b>: BC, BCS, Son, Dgo · SLP · Ags, Gto, Nay · QRoo</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — sentencias</td><td><b>1</b>: Chih (conexión reiniciada)</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Defensa, Semar), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code> · <code>ssp.michoacan.gob.mx</code>: portada 200, listado 403 del sitio · <b>sin conexión</b>: <code>fgjcdmx.gob.mx</code>, <code>fiscalia.chihuahua.gob.mx</code> · lectura directa no realizada en Morelos, Colima, Tamaulipas y Nuevo León (revisadas por buscador; cuentan entre las 22) · CDMX, sin conexión, revisada por buscador</td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: barrido por día (lun 14 desde las 12:32, mar 15, mié 16 y jue 17 hasta las 11:25) de los seis equipos y verificación de cada rojo por el coordinador · <b>armamento</b>: <b>22 de 32</b>: <b>5 por lectura directa</b> (Oax, Gro, Yuc, Coah, Zac) y <b>17 por buscador</b> (NL, SLP, Tamps, Son, Dgo, Jal, Col, Nay, Gto, Edomex, Hgo, Tlax, Ver, Tab, Chis, QRoo, Camp) · <code>NO REVISADA</code> (9): BC, BCS, Sin, Mich, Ags, CDMX, Mor, Pue, Qro; el boletín federal cubre renglones de Sin, Mich, Mor y Pue · <code>PORTAL NO DISPONIBLE</code> (1): Chih</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 8 fichas (29 en total), en los 14 renglones de armamento y en las 5 sentencias</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel elevado: alto impacto en ocho entidades</b>; Guanajuato concentra el mayor número de rojos (ARG-173-002, -008, -009, -010).
      <br><b>2.</b> <b>Occidente y Noroeste reúnen nueve de los trece rojos</b> (ARG-173-002, -003, -008, -009, -010; -004, -005, -006, -007).
      <br><b>3.</b> <b>Solo un rojo tiene detenidos publicados</b> (ARG-173-003); la respuesta institucional del corte son aseguramientos y capturas sin relación con los rojos.
      <br><b>4.</b> <b>Tres rojos llevan cláusula de retiro</b> (ARG-173-008, -009, -010); sin ellos el nivel sigue elevado.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES CON 172: VENTANA DE 70 H 53 MIN FRENTE A 27 H 15 MIN. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. ATAQUES ARMADOS CONTRA CARGOS DE ELECCIÓN Y ASPIRANTES EN NUEVO LEÓN Y MORELOS</b> (ARG-173-011, -012). Línea: <b>valorar medidas de protección para cargos de elección y aspirantes de esas zonas</b>.
      <br><b>2. TIERRA CALIENTE Y MESETA: EMBOSCADA CON BLOQUEOS E INCENDIO DE VEHÍCULOS, Y RETENCIÓN DE POLICÍAS</b> (ARG-173-003, -014). Línea: <b>vigilar el corredor Apatzingán–Aguililla–Buenavista y los bloqueos como reacción a operativos</b>.
      <br><b>3. FOSAS EN ZONAS YA INTERVENIDAS: LA SALADA SE EXHUMÓ EN 2024</b> (ARG-173-006). Línea: <b>solicitar a la FGE Chihuahua el resultado de su investigación interna por posibles omisiones</b>.
      <br><b>4. ARSENALES DE ALTO PODER EN EL SUR DE SINALOA Y ZACATECAS: LANZAGRANADAS Y FUSIL BARRETT</b> (ARG-173-ARM-004, -007). Línea: <b>solicitar a la Defensa el rastreo de los números de serie</b>.
      <br><b>5. JUSTICIA POR PROPIA MANO CON POLICÍAS PRESENTES EN OTEAPAN</b> (ARG-173-001). Línea: <b>vigilar nuevas retenciones por pobladores en el sur de Veracruz</b>.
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
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO", COS[0])
 + page("CRIMEN ORGANIZADO (II) — ALTO IMPACTO", COS[1])
 + page("CRIMEN ORGANIZADO (III) — ALTO IMPACTO", COS[2])
 + page("CRIMEN ORGANIZADO (IV) — VIOLENCIA OPERATIVA", COS[3])
 + page("CRIMEN ORGANIZADO (V) — VIOLENCIA OPERATIVA", COS[4])
 + page("CRIMEN ORGANIZADO (VI) — ACCIONES INSTITUCIONALES", COS[5])
 + page("CRIMEN ORGANIZADO (VII) — ACCIONES INSTITUCIONALES", COS[6])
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
# la ventana de 173 toca cuatro fechas de calendario (14 a 17-dic); la plantilla de 172 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1
script = script.replace("WINDOW_DAYS = 2;", "WINDOW_DAYS = 4;")
assert script.count("WINDOW_DAYS = 4;") == 1 and "WINDOW_DAYS = 2;" not in script
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
