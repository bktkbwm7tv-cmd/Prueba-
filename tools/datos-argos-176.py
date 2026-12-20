# -*- coding: utf-8 -*-
# Generador de datos de ARGOS 176.
# Uso: python3 tools/datos-argos-176.py reports/argos-2026-12-19.html reports/argos-2026-12-20.html
# Ventana: sáb 19-dic 08:16 → dom 20-dic 10:37 CDMX (26 h 21 min; sáb 19 · dom 20). Archivo: argos-2026-12-20.html.
# La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM).
import sys, re, json, os, html as H

NUM, FECHA, HORA = "176", "2026-12-20", "10:37"
CONSULTA = "2026-12-20, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "26 h 21 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 08:16 DEL 19, ES DE LA VENTANA DE ARGOS 175 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 08:16 DEL 19, ARGOS 175, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 08:16 DEL 19, SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
SEM19 = "gob.mx/semar, comunicado de Durango (Carricitos), 19-dic 14:41 (leído)"
SGB = "gob.mx/semar, comunicado de la Operación Gusano Blanco, 19-dic 09:54 (leído)"
FG90 = "portal.fgeo.gob.mx, boletín 3,090, 19-dic 16:41 (leído)"
APB = "<code>18-DIC, HORA NO PUBLICADA: APERTURA SIN HORA</code>"  # boletín federal del 18: no publicado en la ventana; sin renglones aparte
F19P = "publicado sáb 19-dic; día no publicado"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
def ev(i, color, estado, region, ent, mun, fecha, hora, dia, ftxt, title, hecho, panel, fech, I=0, N=0, R=0, mu=0, he=0, cu=0, hk=10, conf="★★★☆☆",
       campo="hora solo por resumen; ninguna fuente institucional", inst=None, nac="—", desl="", impacto="pequeno", estatus=None, arm=None, A=0):
    return dict(id=f"ARG-{NUM}-{i:03d}", estado=estado, region=region, color=color, impacto=impacto, fecha=fecha, hora=hora, mu=mu, he=he, cu=cu, hk=hk,
      ent=ent, mun=mun, dia=dia, fecha_txt=ftxt, title=title, hecho=hecho, panel=panel, inst=inst or SB, nac=nac, conf=conf, campo=campo,
      I=I, N=N, R=R, A=A, fechadas=fech, estatus=estatus or ("Confirmado" if conf == "★★★★☆" else "Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración"), arm=arm, desl=desl)

S19 = "SÁB 19-DIC, POR RUTA"
E = [
 # ======================= ROJOS
 ev(1, "rojo", "MX-GRO", "Sureste", "Guerrero", "Atoyac de Álvarez (zona centro, por resumen)", "2026-12-19",
    "noche del sábado 19 (solo por resumen); publicado el domingo 20, por ruta", "SÁB 19-DIC, POR RESUMEN", "noche del sábado 19 solo por resumen; publicado el 20-dic por ruta",
    "GUERRERO · ATOYAC DE ÁLVAREZ — ASESINAN A UN COMANDANTE DE LA POLICÍA ESTATAL EN UN ATAQUE A UNA PATRULLA",
    "Atoyac de Álvarez · <code>ZONA CENTRO</code> " + PR + " · publicado el domingo 20-DIC, por ruta (Tribuna 2026/12/20: «Asesinan a comandante de la Policía Estatal en Guerrero; despliegan operativo en Atoyac de Álvarez»; El Heraldo de San Luis Potosí 2026/12/20) · noche del sábado 19 " + PR + " · " + RETD + " · " + FR + " · <b>1 comandante de la Policía Estatal muerto</b>, por titular · ataque a una patrulla en patrullaje, por slug de N+ (sin fecha en la ruta) · La Plaza Diario, sin fecha en la ruta: «Emboscan a policías estatales en Atoyac; asesinan a un comandante» · la SSP de Guerrero condena la agresión, comunicado citado por medios · " + NOD,
    "<b>1 comandante de la Policía Estatal muerto</b> en un ataque a una patrulla", ["Tribuna (2026/12/20)", "El Heraldo de San Luis Potosí (2026/12/20)"], N=3, R=3, mu=1, hk=40,
    impacto="grande", nac="N+ · Reforma · Milenio", campo="día y hora solo por resumen; comunicado de la SSP citado por medios, no leído (portal: 403 del proxy)",
    desl="Sin ficha previa (grep: Atoyac → hechos de otros meses). Milenio titula «policía estatal», no «comandante». López-Dóriga, Zócalo y Grupo Animal, sin fecha en la ruta: mismo hecho."),
 ev(2, "rojo", "MX-SIN", "Noroeste", "Sinaloa", "Culiacán (col. 10 de Mayo, calle Geranio)", "2026-12-19",
    "sábado 19, por ruta; ~19:30 (solo por resumen)", S19, "sábado 19-dic, por ruta; hora solo por resumen",
    "SINALOA · CULIACÁN — ATAQUE ARMADO EN LA COLONIA 10 DE MAYO: UN MUERTO Y UN HERIDO",
    "Culiacán · <code>COL. 10 DE MAYO</code>, calle Geranio, entre 12 de Octubre y 21 de Marzo " + PR + " · sábado 19-DIC, por ruta (Los Noticieristas 2026/12/19: «Ataque armado deja un muerto y un herido en la 10 de Mayo de Culiacán»); Quadratín Sinaloa, sin fecha en la ruta: «Asesinan a hombre y hieren a otro en Culiacán» · ~19:30 o poco antes de las 20:00 " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto y 1 herido</b>, por titular · en la calle o dentro de una vivienda, dos versiones " + PR + " · " + NOD,
    "<b>1 muerto y 1 herido</b> en un ataque armado", ["Los Noticieristas (2026/12/19)", "Luz Noticias (2026-12-19)"], R=4, mu=1, he=1, hk=39, impacto="mediano",
    campo="hora solo por resumen; lugar exacto con dos versiones; ninguna fuente institucional",
    desl="Sin ficha previa (grep: 10 de Mayo, Geranio). Sinaloa Hoy, Extraoficial y Café Negro, sin fecha en la ruta: mismo hecho. Homónimos de julio de 2025 y de un autolavado en la misma colonia: otros hechos."),
 ev(3, "rojo", "MX-MIC", "Occidente", "Michoacán", "Apatzingán (punto no publicado)", "2026-12-19",
    "sábado 19 (solo por resumen); publicado el domingo 20, por ruta", "SÁB 19-DIC, POR RESUMEN", "sábado 19 solo por resumen; publicado el 20-dic por ruta",
    "MICHOACÁN · APATZINGÁN — EXPLOTA UNA MINA TERRESTRE Y HIERE A UN AGENTE DURANTE LA DESACTIVACIÓN DE OCHO ARTEFACTOS",
    "Apatzingán · punto exacto no publicado " + PR + " · publicado el domingo 20-DIC, por ruta (Proyecto Puente 2026/12/20: «Explota mina terrestre y lesiona a agente de Guardia Civil en Michoacán»; Imagen de Veracruz 20261220) · El Universal, sin fecha en la ruta: «Mina terrestre explota y hiere a agente de la Guardia Civil de Michoacán; es trasladado en ambulancia aérea» · sábado 19 " + PR + " · " + RETD + " · " + FR + " · <b>1 agente herido</b>, por titular; Guardia Civil según la SSP, militar según un medio " + PR + " · <b>8 minas terrestres</b> desactivadas, por titular de Videa Televisión, sin fecha en la ruta · Guardia Civil y Ejército · SSP Michoacán citada por medios · " + NOD,
    "<b>1 agente herido</b> por una mina terrestre; 8 minas desactivadas", ["Proyecto Puente (2026/12/20)", "Imagen de Veracruz (20261220)"], N=1, R=3, he=1, hk=38, impacto="grande",
    nac="El Universal", campo="día solo por resumen; identidad del herido contradicha; comunicado de la SSP citado por medios, no leído",
    desl="Sin ficha previa (grep: mina terrestre, sin coincidencia en 173 a 175). Un jornalero muerto al pisar una mina cerca de El Alcalde (resumen, sin fecha): otro hecho, no abierto."),
 ev(4, "rojo", "MX-GUA", "Occidente", "Guanajuato", "Pénjamo (Churipitzeo, calle Los Pinos, por resumen)", "2026-12-19",
    "sábado 19, por ruta; madrugada, ~02:30 (solo por resumen; anterior a la apertura)", S19, "sábado 19-dic, por ruta; hora solo por resumen, anterior a la apertura",
    "GUANAJUATO · PÉNJAMO — AGRESIÓN ARMADA CONTRA POLICÍAS MUNICIPALES EN CHURIPITZEO: UN AGRESOR ABATIDO Y UN LESIONADO",
    "Pénjamo · <code>CHURIPITZEO</code>, calle Los Pinos " + PR + " · sábado 19-DIC, por ruta (AM 2026/12/19: «Enfrentamiento entre policías y sicarios deja un abatido y otro grave en Pénjamo»; Primer Plano Irapuato 2026/12/19: «Balacera contra policías en Pénjamo deja un hombre abatido y un civil herido»); PenjamoTV, sin fecha en la ruta: «Agresión armada contra policías municipales de Pénjamo deja un muerto y un lesionado» · madrugada, ~02:30 " + PR + ": anterior a la apertura · " + AP + " · " + RET + " · policías en recorrido de patrullaje, según el gobierno municipal " + PR + " · <b>1 agresor abatido y 1 lesionado</b>, por titular; el lesionado, civil según un medio · ningún policía herido " + PR + " · " + NOD,
    "Agresión a policías municipales: <b>1 agresor abatido y 1 lesionado</b>", ["AM (2026/12/19)", "Primer Plano Irapuato (2026/12/19)"], N=1, R=4, hk=37, impacto="mediano",
    nac="N+", campo="hora y patrullaje solo por resumen; comunicado municipal citado por medios, no leído; lesionado civil o agresor, sin arbitrar",
    desl="No figura en ARGOS 175 (grep: Churipitzeo, sin coincidencia). Kuali y Noticieros en Línea 2026/12/19: mismo hecho. Abatido y lesionado fuera de muertos y heridos: no consta que el lesionado sea ajeno a la agresión."),
 # ======================= AMARILLOS
 ev(5, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (terminal de autobuses de Rincón de Urías)", "2026-12-19",
    "sábado 19, por ruta; poco después de las 22:00 (solo por resumen)", S19, "sábado 19-dic, por ruta; hora solo por resumen",
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN JOVEN AFUERA DE UNA TERMINAL DE AUTOBUSES",
    "Mazatlán · <code>TERMINAL DE AUTOBUSES</code>, Rincón de Urías; disparos desde la av. Luis Donaldo Colosio " + PR + " · sábado 19-DIC, por ruta (Luz Noticias 2026-12-19: «Hombre joven asesinado a balazos en terminal de autobuses en Mazatlán») · poco después de las 22:00 " + PR + " · " + AP + " · " + RET + " · <b>1 hombre joven muerto</b>, por titular · Los Noticieristas 2026/12/19 («Asesinan a balazos a hombre sobre la Luis Donaldo Colosio») y Línea Directa 2026-12-19 1753856 (motociclista asesinado en un novenario sobre la Colosio): mismo hecho o hechos distintos, sin arbitrar · " + NOD,
    "<b>1 muerto</b> afuera de una terminal de autobuses", ["Luz Noticias (2026-12-19)"], R=1, mu=1, hk=30, conf="★★☆☆☆",
    campo="una sola fuente fechada sostiene la terminal; identidad con Los Noticieristas 166888 y Línea Directa 1753856 sin arbitrar",
    desl="Distinto de ARG-175-008 (Rincón de Urías): sus notas (Los Noticieristas 166828, Línea Directa 1753659) son de la mañana del 19; Luz Noticias 320142 es posterior a 320131 (Culiacán, ~19:30), de la noche del 19. Se retira si un titular fija 175-008 en la noche del 19."),
 ev(6, "amarillo", "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Federico Velarde, vía pública)", "2026-12-19",
    "sábado 19, por ruta; por la tarde (solo por resumen)", S19, "sábado 19-dic, por ruta; hora solo por resumen",
    "SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UNA MUJER EN UNA CALLE DE LA COLONIA FEDERICO VELARDE",
    "Mazatlán · <code>COL. FEDERICO VELARDE</code>, vía pública · sábado 19-DIC, por ruta (Línea Directa 2026-12-19: «Asesinan a balazos a … en una calle de la colonia Federico Velarde en Mazatlán»; Luz Noticias 2026-12-19: «Mujer de 19 años es asesinada en la colonia Lico Velarde de Mazatlán»); Quadratín Sinaloa y Reporte18, sin fecha en la ruta: 5 disparos; 4 según El Universal " + PR + ": contradicho · por la tarde " + PR + " · " + AP + " · " + RET + " · <b>1 mujer muerta</b>, 19 años, por titular · " + NOD,
    "<b>1 mujer muerta</b> en la vía pública", ["Línea Directa (2026-12-19)", "Luz Noticias (2026-12-19)"], R=3, mu=1, hk=29,
    campo="hora solo por resumen; número de disparos contradicho", desl="Sin ficha previa (grep: Federico Velarde). «Lico Velarde» en otros titulares: misma colonia (equivalencia de ARGOS)."),
 ev(7, "amarillo", "MX-JAL", "Occidente", "Jalisco", "Guadalajara (col. Cuauhtémoc, Cairo y Puerto Melaque)", "2026-12-19",
    "sábado 19, por ruta; por la mañana, al abrir su tienda (solo por resumen)", S19, "sábado 19-dic, por ruta; mañana solo por resumen",
    "JALISCO · GUADALAJARA — MATAN A UN COMERCIANTE EN LA COLONIA CUAUHTÉMOC",
    "Guadalajara · <code>COL. CUAUHTÉMOC</code>, Cairo y Puerto Melaque " + PR + " · sábado 19-DIC, por ruta (Informador 20261219: «Seguridad en Jalisco: Matan a hombre en colonia Cuauhtémoc, en Guadalajara»); NNC, sin fecha en la ruta: «Asesinan a comerciante en colonia Cuauhtémoc de Guadalajara» · por la mañana, al abrir su tienda " + PR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b>, comerciante, por titular; ~40 años " + PR + " · causa de muerte contradicha: impactos de bala (NNC) o lesión por objeto contundente (Informador), ambos por resumen · FGE Jalisco e IJCF " + PR + " · " + NOD,
    "<b>1 muerto</b>, comerciante", ["Informador (20261219)"], N=1, R=2, mu=1, hk=28,
    nac="N+ (sin fecha; identidad por resumen)", campo="hora y causa de muerte solo por resumen; causa contradicha",
    desl="Sin ficha previa (grep: colonia Cuauhtémoc de Guadalajara)."),
 # ======================= VERDES
 ev(8, "verde", "MX-DUR", "Noroeste", "Durango", "Municipio no publicado (poblado Carricitos)", "2026-12-19",
    "comunicado del sábado 19, 14:41; día de la acción no publicado", "PUBL. SÁB 19-DIC", "publicado el 19-dic; día de la acción no publicado",
    "DURANGO · CARRICITOS — MARINA DESMANTELA UN LABORATORIO DE METANFETAMINA CON NUEVE REACTORES",
    "Durango · <code>POBLADO CARRICITOS</code>, municipio no publicado en este comunicado (un Carricitos de Tamazula figura en el agregado federal de 172, sin acreditar que sea el mismo sitio) · comunicado de Marina, SSPC y FGR, 19-DIC 14:41 (leído) · " + RETP + " · «aproximadamente 2 mil litros de metanfetamina en proceso de cocimiento», 4 mil 650 litros de precursor químico, 3 mil 700 litros de químicos esenciales, 770 kilos y 3,200 litros de sustancias de uso dual, 9 reactores y 50 tanques de gas · afectación de 244,445,660 pesos, según el comunicado · <b>0 detenidos</b> · sin armas",
    "<b>Laboratorio de metanfetamina</b> desmantelado; 9 reactores; 0 detenidos", [SEM19, "La Razón (2026/12/19)"], I=1, N=2, hk=12, conf="★★★★☆",
    inst="Marina · SSPC · FGR (comunicado leído)", nac="La Razón · El Heraldo de México", campo="día de la acción y municipio no publicados",
    desl="Distinto de ARG-174-016 (Cosalá) y del Carricitos de Tamazula del agregado federal leído en 172 (5 reactores, otras cifras). El Independiente lo sitúa dos días después de Cosalá: redacción del medio, no fija el día."),
 ev(9, "verde", "MX-AGU", "Occidente", "Aguascalientes", "Municipio no publicado", "2026-12-19",
    "comunicado del sábado 19, 09:54; día de la detención no publicado", "PUBL. SÁB 19-DIC", "publicado el 19-dic; día de la detención no publicado",
    "AGUASCALIENTES — OPERACIÓN GUSANO BLANCO: DETIENEN A UN BUSCADO POR LA FISCALÍA DE COLIMA POR SECUESTRO AGRAVADO",
    "Aguascalientes · municipio no publicado · comunicado de Marina, 19-DIC 09:54 (leído) · " + RETP + " · órdenes de aprehensión de la FGE Colima por secuestro agravado y delitos vinculados con la desaparición de personas · <b>1 detenido</b> por la SSPE Aguascalientes con Marina y SSPC Colima · la FGE Aguascalientes cumplimentó la segunda orden contra su hermano, ya recluido · sin armas",
    "<b>1 detenido</b> por secuestro agravado y desaparición de personas", [SGB, "Infobae (2026/12/19)"], I=1, N=2, hk=11, conf="★★★★☆",
    inst="Marina · SSPC Colima · SSPE y FGE Aguascalientes (comunicado leído)", nac="Infobae · La Razón", campo="día y municipio de la detención no publicados",
    desl="Sin ficha previa (grep: Gusano Blanco, sin ARG-ID). Operación vista en 174: Semar 17-dic 15:09, tres órdenes cumplidas en prisión (leído, sin ficha); fase del 15-dic solo por resumen. Esta detención es otro hecho."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
AF = "Arma de fuego; calibre no publicado"
F = {
 "001": dict(tipo="autoridad", lug="Zona centro de Atoyac de Álvarez, Costa Grande (resumen)", cuando="Noche del sáb 19, ~19:40 en una versión (resumen) · publicado el dom 20 (ruta)", vic="<b>1 comandante de la Policía Estatal muerto</b> (titulares); murió en el traslado o en el hospital (versiones distintas, resumen)", agr="Sujetos armados no identificados · <b>0 detenidos</b>; operativo desplegado (titular de Tribuna)", modus="<b>Ataque a una patrulla en patrullaje</b> (slug de N+); «emboscan», por titular de La Plaza Diario", armas=AF, aut="SSP Guerrero (comunicado citado por medios) · FGE Guerrero investiga (resumen)", rsv="día y hora por resumen; portal de la SSP: 403"),
 "002": dict(tipo="homicidio", lug="Calle Geranio, entre 12 de Octubre y 21 de Marzo, col. 10 de Mayo, sur de Culiacán (resumen)", cuando="Sáb 19-dic (ruta) · ~19:30 (resumen)", vic="<b>1 hombre muerto</b>, mecánico, y <b>1 hombre herido</b> (titular; oficio por resumen)", agr="Sujetos no identificados · <b>0 detenidos</b>", modus="<b>Ataque armado</b> (titular); en la calle o dentro de una vivienda (dos versiones, resumen)", armas=AF, rsv="hora por resumen; lugar con dos versiones"),
 "003": dict(tipo="explosivo", lug="Apatzingán; punto exacto no publicado; camino de terracería al sur de la localidad, en una versión (resumen)", cuando="Sáb 19-dic (resumen) · publicado el dom 20 (ruta)", vic="<b>1 agente herido</b>, evacuado en ambulancia aérea de la Guardia Civil (titulares de El Universal y Proyecto Puente)", agr="Grupo criminal que sembró los artefactos, no identificado (resumen) · <b>0 detenidos</b>", modus="<b>Campo minado</b>: explosión durante la desactivación (titulares)", armas="<b>8 minas terrestres</b> (titular de Videa Televisión); «explosivos improvisados» según la SSP (resumen); carga no publicada", aut="Guardia Civil · Ejército · SSP Michoacán (citada por medios)", rsv="día por resumen"),
 "005": dict(tipo="homicidio", lug="Afuera de la terminal de autobuses de Rincón de Urías; disparos desde la av. Luis Donaldo Colosio, Mazatlán (resumen)", cuando="Sáb 19-dic (ruta) · poco después de las 22:00 (resumen)", vic="<b>1 hombre joven muerto</b> (titular)", agr="Sujetos armados desde la avenida (resumen) · <b>0 detenidos</b>", modus="<b>Disparos desde la vía pública</b>, al menos tres (resumen)", armas=AF, rsv="una fuente; identidad con otras notas sin arbitrar"),
 "006": dict(tipo="homicidio", lug="Calle de la col. Federico Velarde (titular de Línea Directa; «Lico Velarde» en otros titulares), Mazatlán", cuando="Sáb 19-dic (ruta) · tarde (resumen)", vic="<b>1 mujer muerta</b>, 19 años (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos en la vía pública</b>; 5 disparos (titulares sin fecha); 4 según El Universal (resumen): contradicho", armas=AF, rsv="hora por resumen; disparos y colonia contradichos"),
 "007": dict(tipo="homicidio", lug="Cairo y Puerto Melaque, col. Cuauhtémoc, Guadalajara (resumen)", cuando="Sáb 19-dic (ruta) · mañana, al abrir su tienda (resumen)", vic="<b>1 hombre muerto</b>, comerciante (titular de NNC); ~40 años (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Agresión frente a su comercio</b>: al menos 2 impactos de bala (resumen de NNC); lesión por objeto contundente (resumen de Informador): causa contradicha", armas="Arma de fuego (titular de Guardia Nocturna, ruta solo con mes); contradicha (resumen)", aut="FGE Jalisco · IJCF (resumen)", rsv="hora no fijada; causa contradicha"),
 "008": dict(tipo="laboratorio", lug="Poblado Carricitos, Durango; municipio no publicado en este comunicado (comunicado)", cuando="Publicado sáb 19-dic 14:41 · día de la acción no publicado", agr="<b>0 detenidos</b> (comunicado)", modus="<b>Laboratorio de metanfetamina en operación</b>: «aproximadamente 2 mil litros» en cocimiento; 4,650 L de precursor; 3,700 L de químicos esenciales; 770 kg y 3,200 L de uso dual; 9 reactores; 50 tanques de gas (comunicado)", aut="Marina · SSPC · FGR (comunicado)", rsv="día y municipio no publicados"),
 "009": dict(tipo="detencion", lug="Aguascalientes; municipio no publicado (comunicado)", cuando="Publicado sáb 19-dic 09:54 · día no publicado", vic="Víctimas de secuestro y desaparición en Colima; número no publicado (comunicado)", agr="<b>1 detenido</b>; segunda orden cumplida contra su hermano, ya recluido, presunto operador logístico (comunicado)", modus="<b>Secuestro agravado y desaparición de personas</b> (órdenes de la FGE Colima)", aut="Marina · SSPC Colima · SSPE y FGE Aguascalientes (comunicado)", rsv="día y municipio no publicados"),
 "004": dict(tipo="autoridad", lug="Calle Los Pinos, Churipitzeo, Pénjamo (resumen)", cuando="Sáb 19-dic (ruta) · madrugada, ~02:30 (resumen; otras versiones ~02:00 y 01:29 del «viernes»): anterior a la apertura solo por resumen; cláusula de retiro", vic="Policías municipales en patrullaje · <b>ningún policía herido</b> (resumen, gobierno municipal)", agr="Hombres armados; «cinco» en una nota (resumen) · <b>1 agresor abatido</b> (titulares) · 1 lesionado de 25 años: «civil» (titular de Primer Plano) o «sicario» (titular de AM) · <b>0 detenidos</b>", modus="<b>Agresión armada contra policías municipales</b> (titular de PenjamoTV); tiroteo de más de 15 minutos (resumen)", armas="1 arma de fuego asegurada (comunicado municipal citado); «larga» según medios (resumen)", aut="Seguridad Pública de Pénjamo (comunicado citado por medios) · FGE Guanajuato", rsv="hora y patrullaje por resumen; inicio divergente"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

# Sentencias con comunicado leído en el portal de la fiscalía, publicado dentro de la ventana.
SEN = [
 dict(id="ARG-176-SEN-001", fis="FGE Yucatán · comunicado del 19-dic, posterior a la apertura, hora no publicada (leído)", ent="Yucatán · Motul (col. Felipe Carrillo Puerto)", delito="Robo con violencia; causa penal 87/2025", n=2, pena="1 año, 11 meses y 29 días (comunicado)", multa="40 días multa (comunicado)", rep="ordenada; monto no publicado (comunicado)", tipo="Juicio abreviado con sentencia condenatoria", firme="no informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (1, 2)
PENA_M = 2 * 23  # no publicado: el comunicado enuncia una pena para los 2 sentenciados sin decir si es por persona
# Reportadas por medios o sin comunicado leído: NO se integran.
SENMED = []  # Morelos 11756, Colima 5018, Nuevo León (25 años), Aguascalientes y CDMX CS2026-450: anteriores a la apertura; pasan a _pendientes.md

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []  # ninguna recuperación: Churipitzeo tiene la hora solo por resumen (cláusula y sensibilidad, ARG-176-004)
for r in R:
    r["F"] = F[r["id"].split("-", 2)[2]]
    r["color"] = "rec"; r["impacto"] = "grande"

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
def A(i, est, reg, ent, mun, c, corp, nota, fecha, ftxt, nd=None, ficha=None, fuentes=None, color="verde", conf="Medio", integra=True):
    d = dict(id=f"ARG-{NUM}-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf=conf, nota=nota, integra=integra, ficha=ficha or f"ARG-{NUM}-ARM-{i:03d}", fuentes=fuentes)
    if nd: d["nd"] = nd
    return d
def aparte(a): return "EVENTO ANTERIOR" in a["fecha_txt"] or "SIN SUMAR" in a["fecha_txt"]
ARM = []  # ningún aseguramiento de armamento con cifra de autoridad leída en su portal dentro de la ventana
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-176-003", "Michoacán", "Apatzingán", "8 minas terrestres (AEI) desactivadas", "Videa Televisión (titular, sin fecha en la ruta) · SSP Michoacán citada por medios; ningún comunicado leído"),
 ("ARG-176-004", "Guanajuato", "Pénjamo (Churipitzeo)", "1 arma de fuego (comunicado municipal citado); «larga» según medios; calibre no publicado", "medios, solo por resumen; ningún comunicado leído"),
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
HORAS = 26 + 21 / 60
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
assert TOTV == [0] * 10 and TOTP == [0] * 10 and ARMASV == 0, (TOTV, TOTP)
AREGV, AREGP = {}, {}
for a in [a for a in ARM if a["integra"]]:
    rg = "Pacífico Sur" if a["estado"] in ("MX-GRO", "MX-OAX", "MX-CHP") else a["region"]  # lectura regional de la Sección 1
    g = (AREGP if aparte(a) else AREGV).setdefault(rg, [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert TOT == [0] * 10 and ARMAS == 0 and all(ND), (TOT, ND)
assert EAPN == 0, EAPN
EAPC = [sum(a["c"][i] for a in ARM if a["integra"] and aparte(a)) for i in (4, 5, 9)]
assert EAPC == [0, 0, 0], EAPC
assert AREG == {}, AREG
assert cnt == {"rojo": 4, "amarillo": 3, "verde": 2}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (5, 2, 0), (MU, HE, CU)
assert DENS == "0,34" and RPH == "0,15", (DENS, RPH)
assert (NAP, NFR, NRET) == (5, 2, 9), (NAP, NFR, NRET)
assert len(ENT) == 7 and len(ENT_ROJO) == 4, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 1, "Noreste": 0, "Occidente": 2, "Centro": 0, "Golfo": 0, "Sureste": 1}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-{NUM}-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-19" <= x["fecha"] <= "2026-12-20", x["id"]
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
    if RET in e["hecho"] and "anterior a la apertura" in e["hecho"]: marcas.append("cláusula de retiro: hora o día por resumen anterior a las 08:16 del 19; si se confirma, pasa a ARGOS 175")
    elif RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 08:16 del 19, pasa a ARGOS 175")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si resulta anterior a las 08:16 del 19, pasa a ARGOS 175")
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
            "hecho": f'{a["mun"]}, {a["ent"]}: {c[0]} cortas, {c[1]} largas, {c[2]} sin categoría, {c[3]} especial, {c[4]} cartuchos, {c[5]} cargadores, {c[6]} granadas, {c[7]} AEI, {c[8]} explosivos, {c[9]} detenidos. {a["corp"]}. {a["nota"]}.{"" if a["ficha"] == a["id"] else " Ficha: " + a["ficha"] + "."} Confianza {a["conf"]}',
            "fuentes": a["fuentes"], "confianza": a["conf"], **(dict(fecha=a["fecha"], hora="publicación; día del hecho no publicado") if "día no publicado" in a["fecha_txt"] else dict(fecha=a["fecha"], hora=a["hora"]))}




# ================================================================= PÁGINAS
tpl = open(sys.argv[1], encoding="utf-8").read()
head = tpl[:tpl.index("<body>") + len("<body>")] + "\n"
head = head.replace("<title>ARGOS 175 — Reporte Nacional de Seguridad — 2026-12-19</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE GUERRERO EL PARTE DEL ATAQUE A LA PATRULLA DE ATOYAC: HORA, NÚMERO DE AGRESORES Y CASQUILLOS</b> (ARG-176-001).
      <br><b>2. SOLICITE A LA SSP DE MICHOACÁN Y A DEFENSA EL INFORME TÉCNICO DE LAS MINAS DE APATZINGÁN Y LA UBICACIÓN DEL PREDIO</b> (ARG-176-003).
      <br><b>3. SOLICITE A SEGURIDAD PÚBLICA DE PÉNJAMO Y A LA FISCALÍA DE GUANAJUATO EL COMUNICADO DE CHURIPITZEO Y EL REGISTRO DEL ARMA DE FUEGO ASEGURADA</b> (ARG-176-004).
      <br><b>4. SOLICITE A LAS FISCALÍAS DE COLIMA Y AGUASCALIENTES EL DÍA Y EL MUNICIPIO DE LA DETENCIÓN Y LAS CARPETAS DE DESAPARICIÓN VINCULADAS</b> (ARG-176-009).
      <br><b>5. SOLICITE A MARINA Y A LA FGR EL MUNICIPIO Y LA FECHA DEL LABORATORIO DE CARRICITOS</b> (ARG-176-008).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-19", "2026-12-20")}
assert DIA == {"2026-12-19": 9, "2026-12-20": 0}, DIA
DETF = {"009": 1}  # detenidos con comunicado o boletín leído en fichas sin renglón de armamento
NDETF = sum(DETF.values())
assert NDETF == 1
DETVENT = TOTV[9] + NDETF
assert DETVENT == 1, DETVENT
# sensibilidad: hechos con cláusula de retiro (cálculo propio)
SR_AP = ("002", "004", "005", "006", "007")  # publicados el 19 sin hora fijada por titular frente a las 08:16
SR_D = ("001", "003")  # día solo por resumen, publicados el 20
SR_P = ("008", "009")  # día de la acción no publicado, sin víctimas
def sm(ids, k): return sum(byid0[f"ARG-{NUM}-{i}"][k] for i in ids)
byid0 = {e["id"]: e for e in E}
assert (sm(SR_AP, "mu"), sm(SR_AP, "he"), sm(SR_D, "mu"), sm(SR_D, "he"), sm(SR_P, "mu") + sm(SR_P, "he")) == (4, 1, 1, 1, 0)
RAP = sum(1 for i in SR_AP if byid0[f"ARG-{NUM}-{i}"]["color"] == "rojo")
RD = sum(1 for i in SR_D if byid0[f"ARG-{NUM}-{i}"]["color"] == "rojo")
assert (RAP, RD) == (2, 2)
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora · cálculo propio"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Guerrero y Guanajuato (autoridad) · Sinaloa · Michoacán (explosivo)"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (2) · Jalisco"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "Durango · Aguascalientes"),
 ptile("muertos", "Muertos por agresión", MU, "5 hechos con 1 muerto cada uno: Atoyac, Culiacán, Mazatlán 2 y Guadalajara; agresor abatido en Pénjamo, fuera; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Culiacán 1 · Apatzingán 1 (agente) · lesionado de Pénjamo fuera: condición de agresor o civil sin acreditar; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "ninguno con fecha en la ventana"),
 ptile("armas", "Armas aseguradas", ARMASV, "ninguna con comunicado leído en la ventana · 8 minas de Apatzingán y 1 arma de Pénjamo: solo medios, aparte"),
 ptile("detenidos", "Detenidos", DETVENT, f"{NDETF} con comunicado leído: Aguascalientes 1 (Marina) · Tehuantepec (FGEO 3,090), posible duplicidad con ARG-174-018, fuera · cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, f"Yucatán 1, con comunicado leído · {NPERS} personas"),
 ptile("recup", "Recuperaciones", len(R), "ninguna de la ventana de 175"),
 ptile("entidades", "Entidades", len(ENT), f"con hechos propios · {len(ENT_ROJO)} con alto impacto"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>19-dic 08:16 → 20-dic 10:37 CDMX</b> (<b>{DUR}</b>) · sáb 19 (desde 08:16; 15 h 44) · dom 20 (hasta 10:37; 10 h 37) · por fecha asignada (del hecho o del titular; -008 y -009 por publicación): sáb 19 <b>{DIA["2026-12-19"]}</b> · dom 20 <b>{DIA["2026-12-20"]}</b>; reparto, <b>cálculo propio</b>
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
    <b>Sensibilidad de los totales</b> (cálculo propio): si se retiran los publicados el sáb 19 sin hora fijada por titular frente a las 08:16 (ARG-176-002, -004 a -007): muertos {MU} → {MU - sm(SR_AP, "mu")}, heridos {HE} → {HE - sm(SR_AP, "he")}, rojos {cnt["rojo"]} → {cnt["rojo"] - RAP} · si además Atoyac y Apatzingán (ARG-176-001, -003, día solo por resumen) resultan anteriores a la apertura: muertos → {MU - sm(SR_AP, "mu") - sm(SR_D, "mu")}, heridos → {HE - sm(SR_AP, "he") - sm(SR_D, "he")}, rojos → {cnt["rojo"] - RAP - RD} · los verdes con día no publicado (ARG-176-008, -009) no tienen víctimas; si resultan anteriores: detenidos {DETVENT} → 0. · muertos y heridos de Mazatlán pueden estar subestimados: un agregado de El Universal da cuatro muertos y cuatro heridos (titular; el día, por resumen), y dos vistos con ruta del 19 (Centro, LD 1753793, y Rincón de Urías, LD 1753856) no se fichan; el segundo puede ser ARG-176-005 y no sumaría; El Universal (resumen, sin fecha en la ruta) ubica en Rincón de Urías a un joven asesinado en la av. del Sol: identidad con -005 sin arbitrar.
    <br><b>Vistos, fuera de totales</b>: <b>Tonalá, Jal.</b>, col. Jalisco: adolescente de 16 años muerto y joven de 20 herido en motocicleta (Telediario y Milenio, sin fecha en la ruta; Guardia Nocturna, ruta solo con mes; día contradictorio, 18 o 19) · <b>Zamora</b>: 3 heridos en la col. Ramírez y 1 muerto en la col. Adolfo López Mateos (IMN México y Respuesta Michoacán, sin fecha en la ruta; sábado 19 solo por resumen) · <b>Mazatlán</b>, El Venadillo: hombre muerto dentro de una casa, madrugada del domingo 20 (Línea Directa 2026-12-20; fuente única, sin búsqueda por titular) · <b>Mazatlán</b>, playa de la Zona Dorada: joven asesinado (El Sol de Mazatlán, sin fecha en la ruta; día solo por resumen) · <b>Mazatlán</b>, Pradera Dorada: 4 heridos en un negocio de comida (N+, sin fecha en la ruta; día 19 solo por resumen de El Universal) · <b>Mazatlán</b>, Centro: motociclista atacado a balazos, murió en el hospital (Línea Directa 2026-12-19 1753793; fuente única; hora no fijada; identidad con el siguiente no verificada: lugares distintos en los titulares) · <b>Mazatlán</b>, Rincón de Urías: motociclista asesinado en un novenario sobre la Colosio (Línea Directa 2026-12-19 1753856; puede ser el hecho de ARG-176-005) · <b>Mazatlán</b>: tres jóvenes atacados a balazos en un vehículo (Luz Noticias 2026-12-19 320145; solo titular; fuente única; hora y resultado no fijados) · <b>Culiacán</b>, col. Esthela Ortiz: automovilista herido (Línea Directa 2026-12-19; fuente única; hora no fijada) · <b>Juárez, Chih.</b>, col. Aldama: hombre muerto en el patio de una vivienda, «anoche» (El Diario de Juárez 2026/dec/20; fuente única) · <b>Juárez, Chih.</b>, estacionamiento de una plaza: hombre ejecutado, día contradictorio, viernes 18 o domingo 20 (El Diario de Juárez 2026/dec/20) · <b>Juárez, N.L.</b>: hombre ejecutado frente a una tienda (MVS 2026/12/20; fuente única; hora no fijada) · <b>Hermosillo</b>: menor de 16 años detenido con droga y un arma (Proyecto Puente 2026/12/20, solo titular) · <b>Manzanillo</b>, Salagua; <b>San Felipe, Gto.</b>, Montebello; <b>Uruapan</b>, Ramón Farías y Caltzontzin: sin fecha en la ruta · <b>Tlajomulco</b>, San Agustín: cuerpo hallado, causa no informada (resumen) · <b>Guasave</b>: cuerpo calcinado en un vehículo, mañana del sábado solo por resumen; causa no informada · <b>Sinaloa</b>: un agregado de Línea Directa 2026-12-20 cuenta ocho muertos el sábado; ARGOS ficha tres (ARG-176-002, -005, -006); el resto, sin fuente propia · <b>Pénjamo</b>, carretera a Magallanes: tres heridos graves el 17-dic (AM 2026/12/17), ventana de 174, no publicado · <b>Puebla</b>: segundo feminicidio en la capital y un hombre encobijado en Tecamachalco, sin fecha en la ruta.
    <br><b>Seguimientos</b>: <b>Mazatlán, fosas</b> (ARG-173-005): un colectivo eleva el hallazgo a 16 cuerpos (Infobae y Síntesis 2026/12/19) o 17 (Los Noticieristas y Latinus 2026/12/19) en predios entre Escamillas y Lomas de Monterrey (misma zona que ARG-173-005), jornadas del 16 al 18; cifra del colectivo: 5 o 6 (173) → 8 (175) → 16 o 17; sin cifra de autoridad · <b>La Salada</b> (ARG-173-006): la Fiscalía de Chihuahua sostiene «diez puntos con restos humanos»; sin cifra de cuerpos de autoridad · <b>Cuautlancingo</b> (ARG-173-015): muerte del chofer el 18-dic por titulares (Ángulo 7, Diario ABC, López-Dóriga) · <b>Nuevo Imperio</b> (ARG-174-017): rutas del 17 y del 18; 3 o 4 detenidos según la fuente · <b>Gusano Blanco</b>: fase previa, Semar 17-dic 15:09 (leído en 174, sin ficha; 3 órdenes cumplidas en prisión) y 15-dic, solo por resumen · <b>Tehuantepec</b>, calle del Trabajo (ARG-174-018): boletín FGEO 3,090 (19-dic 16:41, leído) con el mismo lugar, delito y fecha del hecho (4-ene) y 1 detenido; <code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code> · <b>Hermosillo, La Matanza</b> y <b>Guasave, cuerpo semienterrado</b> (vistos de 175): día 18 fijado por ruta, ventana de 175, amarillos sin recuperación.
    <br><code>FE DE ERRATAS — ARGOS 175</code>: <b>ARG-175-009</b> deja de ser fuente única (Los Noticieristas 2026/12/18, mismo hecho) · <b>ARG-175-010</b>: la hora «~16:45» no se reproduce; queda «tarde del viernes 18», solo por resumen · ningún otro total de 175 cambia.
  </p>
'''

byid = {e["id"]: e for e in E}
GRUPOS = [(1, 2, 3, 4), (5, 6, 7), (8, 9)]
COS = ["\n".join(ficha(byid[f"ARG-{NUM}-{i:03d}"]) for i in g) for g in GRUPOS]
COS[0] = "\n".join(ficha(r, True) for r in R) + "\n" + COS[0]
assert re.findall(r'id="(ARG-176-REC-\d\d\d)"', COS[0]) == [r["id"] for r in R]
assert sorted(re.findall(r'id="(ARG-176-0\d\d)"', "".join(COS))) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tvp(i, f=str): return f"{f(TOTV[i])}"
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
tiles = "\n".join([
 tile(0, "Armas cortas", tvp(0), "ninguna con comunicado leído"),
 tile(1, "Armas largas", tvp(1), "ninguna con comunicado leído · Pénjamo: «larga» solo según medios, aparte"),
 tile(2, "Sin categoría", tvp(2), "ninguna"),
 tile(3, "Cartuchos", fmt(TOTV[4]), "ninguno con comunicado leído"),
 tile(4, "Cargadores", tvp(5), "ninguno"),
 tile(5, "Granadas", tvp(6), "ninguna"),
 tile(6, "AEI", tvp(7), "8 minas de Apatzingán: solo medios, aparte"),
 tile(7, "Explosivos", tvp(8), "ninguno"),
 tile(8, "Armamento especial", tvp(3), "ninguno"),
 tile(9, "Detenidos", tvp(9), "en evento con aseguramiento: ninguno"),
])

assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · <code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ningún aseguramiento de armamento con cifra de autoridad leída en su portal dentro de la ventana · comunicados leídos sin armas: Marina (Carricitos, Gusano Blanco) y SSPC (aduana de Lázaro Cárdenas) · boletín federal del 18: no publicado (nota al pie) · AEI de Apatzingán: cifra de medios, en la tabla aparte · <b>estados con aseguramientos</b>: 0 · <b>eventos contabilizados</b>: 0 · <b>cualitativos sin cantidad</b>: 0 · drones armados: 0 · cálculo propio.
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
def regtxt(D): return " · ".join(f"{g} {pl(v[0], 'arma', 'armas')}, {pl(v[3], 'detenido', 'detenidos')}" for g, v in D.items())
REG = "sin aseguramientos integrados en ninguna región"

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
    <b>Fuente</b>: Marina (Carricitos, 19-dic 14:41; Gusano Blanco, 09:54), SSPC (aduana de Lázaro Cárdenas, 16:37: mercancía apócrifa, sin armas) y FGEO 3,089: sin armamento asegurado · FGE Guerrero y FGE Coahuila: ninguna entrada en la ventana · FGE Yucatán y SSP Zacatecas: sin aseguramientos con cifra · Defensa y Guardia Nacional: sin comunicado en la ventana · <b>lectura regional</b> (cálculo propio): {REG}.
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
sent = f'''  <p class="muted-note" style="margin:0 0 6px 0;"><b>Total nacional del corte</b>: en la página de panorama · <b>pena</b>: 1 año, 11 meses y 29 días, enunciada en el comunicado para los {NPERS} sentenciados · <b>pena acumulada</b>: no determinada (el comunicado no dice si es por sentenciado) · multa: 40 días multa (comunicado), sin monto en pesos · reparación del daño: ordenada, sin monto publicado.</p>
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
{senmed or '      <tr><td colspan="5"><code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ninguna con fecha en la ventana · Morelos, Colima, Nuevo León, Aguascalientes y Ciudad de México, anteriores a la apertura: al archivo de pendientes</td></tr>'}
    </tbody>
  </table></div>
    <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>No</b>: el listado de <code>gob.mx/fgr</code> sirve comunicados de 2023</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>27 de 32</b>: <b>4 por lectura directa</b> del portal (Oaxaca, Guerrero, Yucatán, Coahuila) y <b>23 por buscador</b> (BC, BCS, Son, Chih, Dgo, Zac, SLP, Tamps, Col, Ags, Gto, CDMX, Edomex, Mor, Pue, Tlax, Hgo, Qro, Ver, Tab, Chis, QRoo, Camp)</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Yucatán</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>3</b>: Oaxaca · Guerrero · Coahuila</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>23</b>, las revisadas por buscador · Mor, Col, CDMX y Ags: solo resultados anteriores a la apertura</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>5</b>: Sin · NL · Jal · Nay · Mich</td></tr>
      <tr><td><code>PORTAL NO DISPONIBLE</code> — lectura directa</td><td>Morelos, Colima, Tamaulipas, Aguascalientes, CDMX y Chiapas (403 del proxy), Nuevo León y API de SSP Michoacán (403 del sitio), Chihuahua (sin respuesta): no se reintentan sin ampliación de la red · nuevos en 176: <code>gabinetedeseguridad.gob.mx</code> y <code>ssp.guerrero.gob.mx</code>, 403 del proxy, no se rodean</td></tr>
      <tr><td><b>Páginas no disponibles</b></td><td><b>11</b> (las de la fila anterior)</td></tr>
      <tr><td><b>Portales leídos por <code>curl</code> (200)</b></td><td> <code>gob.mx</code> (SSPC, Defensa, Semar, Guardia Nacional, FGR), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: barrido por día (sáb 19 desde las 08:16 y dom 20 hasta las 10:37) de los seis equipos y verificación por el coordinador · <b>armamento</b>: <b>22 de 32</b>: <b>5 por lectura directa</b>: de la fiscalía (Oax, Gro, Yuc, Coah) o de la SSP (Zac); <code>ssp.guerrero.gob.mx</code>: 403 y <b>17 por buscador</b> (Son, Chih, SLP, Mich, Ags, CDMX, Edomex, Mor, Pue, Tlax, Hgo, Qro, Ver, Tab, Chis, Camp, QRoo) · <code>NO REVISADA</code> (10): BC, BCS, Sin, Dgo, Tamps, NL, Jal, Col, Nay, Gto; los comunicados federales leídos cubren Dgo y Ags</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 2 fichas (9 en total) y en 1 sentencia</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Nivel alto</b>: el alto impacto del corte lo fijan agresiones directas o con explosivo contra personal de seguridad, más un homicidio con herido (ARG-176-001 a -004).
      <br><b>2.</b> <b>Criterios aplicados</b>: víctima autoridad (ARG-176-001), explosivos contra personal (ARG-176-003), ataque a patrulla (ARG-176-004), muerto y herido en un mismo ataque (ARG-176-002); los amarillos son homicidio único sin agravante (ARG-176-005 a -007).
      <br><b>3.</b> <b>Ningún rojo ni amarillo tiene detenido ni comunicado leído</b> (ARG-176-001 a -007).
      <br><b>4.</b> <b>La respuesta institucional leída va contra un laboratorio y una red de secuestro, no contra los autores de los rojos</b> (ARG-176-008, -009).
      <br><b>5.</b> <code>TOTALES NO COMPARABLES CON 175: VENTANA DE 26 H 21 MIN FRENTE A 25 H 57 MIN, CON CINCO HECHOS SIN HORA FIJADA FRENTE A LA APERTURA Y DOS CON DÍA SOLO POR RESUMEN Y DOS VERDES CON DÍA NO PUBLICADO. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. TRES MODUS CONTRA LA FUERZA PÚBLICA EN UN SOLO DÍA: PATRULLA ATACADA EN RECORRIDO (ATOYAC), CAMPO DE MINAS (APATZINGÁN) Y AGRESIÓN A PATRULLAJE RURAL (PÉNJAMO) (RESUMEN)</b> (ARG-176-001, -003, -004). Línea: <b>vigilar los recorridos de patrullaje y los caminos rurales con posible campo minado en Costa Grande, Tierra Caliente y el Bajío (hipótesis)</b>.
      <br><b>2. YUCATÁN: JUICIO ABREVIADO POR ROBO CON VIOLENCIA; DOS SENTENCIADOS, PENA DE 1 AÑO, 11 MESES Y 29 DÍAS ENUNCIADA PARA AMBOS (COMUNICADO)</b> (ARG-176-SEN-001). Línea: <b>vigilar la firmeza de la sentencia, no informada</b>.
      <br><b>3. PÉNJAMO: CUARTO HECHO ARMADO EN DOS DÍAS, AHORA CONTRA POLICÍAS MUNICIPALES EN UNA LOCALIDAD RURAL (RESUMEN)</b> (ARG-176-004; ARG-175-003, -004, -020). Línea: <b>vigilar si la agresión a policías municipales se extiende de la cabecera de Pénjamo a sus localidades rurales</b>.
      <br><b>4. SINALOA: HOMICIDIOS DEL SÁBADO DE TARDE Y DE NOCHE: DOS EN LA VÍA PÚBLICA, UNO DE ELLOS AFUERA DE LA TERMINAL DE RINCÓN DE URÍAS (UNA FUENTE), Y UNO EN CALLE O VIVIENDA</b> (ARG-176-002, -005, -006). Línea: <b>vigilar la terminal de Rincón de Urías, la av. Colosio y el sector sur de Culiacán</b>.
      <br><b>5. DURANGO: LABORATORIO DE ESCALA INDUSTRIAL SIN DETENIDOS (COMUNICADO)</b> (ARG-176-008). Línea: <b>vigilar el abasto de gas y precursores hacia el poblado de Carricitos (municipio no publicado)</b>.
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
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA", COS[1])
 + page("CRIMEN ORGANIZADO (III) — ACCIONES INSTITUCIONALES", COS[2])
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
# la ventana de 176 toca dos fechas de calendario (19 y 20-dic); la plantilla de 175 trae 2
assert script.count("WINDOW_DAYS = 2;") == 1  # sin cambio: dos fechas, como en 175
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
