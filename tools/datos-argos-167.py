# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 167.
Uso: python3 tools/datos-argos-167.py reports/argos-2026-12-06.html reports/argos-2026-12-07.html
Ventana: 6-dic 09:32 → 7-dic 03:10 CDMX (17 h 38 min; dom 6 · lun 7). Archivo: argos-2026-12-07.html.
La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM) desde la primera vuelta."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "167", "2026-12-07", "03:10"
CONSULTA = "2026-12-07, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "17 h 38 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 09:32 DEL 6, ES DE LA VENTANA DE ARGOS 166 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 09:32 DEL 6, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
RETD = "<code>DÍA SOLO POR RESUMEN: SI RESULTA ANTERIOR A LAS 09:32 DEL 6, SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
SEMM = "gob.mx/semar, «Marina y SSPC detienen en Mazatlán, Sinaloa, a un hombre identificado como generador de violencia», 6-dic 12:13 (leído)"
SEMV = "gob.mx/semar, «En Valle de Bravo, Estado de México, Marina y SSPC detienen a un hombre en posesión de un arma de fuego y droga», 6-dic 16:20 (leído)"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
def _am(i, mun, colonia, tit, fech, mu=1, he=0, conf="★★★☆☆", R=2, N=0, desl="", hk=10, hora="tarde del domingo (solo por resumen)", panel=None, vic="1 hombre muerto", campo="hora solo por resumen; ninguna fuente institucional", estado="MX-SIN", region="Noroeste", ent="Sinaloa", title=None, extra="", fecha="2026-12-06", dia="DOM 6-DIC, POR RUTA", marca=None, ftxt=None, nac=None):
    return dict(id=f"ARG-167-{i:03d}", estado=estado, region=region, color="amarillo", impacto="pequeno", fecha=fecha, hora=hora, mu=mu, he=he, cu=0, hk=hk,
      ent=ent, mun=f"{mun} ({colonia})", dia=dia, fecha_txt=ftxt or f"domingo 6-dic, por ruta; {hora}",
      title=title, hecho=f"{mun} · <code>{colonia.upper()}</code> · {tit} · " + (marca or (AP + " · " + RET)) + f" · <b>{vic}</b>, por titular{extra} · " + NOD,
      panel=panel or f"<b>{vic}</b>", inst=SB, nac=nac or "—", conf=conf, campo=campo, I=0, N=N, R=R, A=0,
      fechadas=fech, estatus="Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración", arm=None, desl=desl)

E = [
 # ======================= ROJOS
 dict(id="ARG-167-001", estado="MX-ZAC", region="Noreste", color="rojo", impacto="mediano", fecha="2026-12-06", hora="publicado el domingo 6, por ruta; día y hora del hallazgo no fijados", mu=0, he=0, cu=3, hk=20,
  ent="Zacatecas", mun="Villanueva (comunidad Tuxtuac)", dia="PUBL. DOM 6-DIC, POR RUTA",
  fecha_txt="publicado el domingo 6-dic, por ruta; día del hecho no fijado",
  title="ZACATECAS · VILLANUEVA — BALEAN Y CALCINAN DOS CAMIONETAS EN TUXTUAC: RESTOS DE TRES PERSONAS EN UNA DE ELLAS",
  hecho="Villanueva · <code>COMUNIDAD TUXTUAC</code> · publicado el domingo 6-DIC, por ruta (Proceso 2026/12/6: «Localizan restos humanos calcinados en una camioneta en Villanueva, Zacatecas») · «Balean y calcinan dos camionetas en Villanueva, Zacatecas; en una, localizan restos de tres personas», por titular (UnoTV, sin fecha en la ruta) · «sábado por la tarde», según la Mesa Estatal de Construcción de Paz citada por medios " + PR + "; ninguna fuente lo fecha en domingo · " + AP + " · " + RET + " · <b>restos de tres personas</b>, por titular (🔴 hallazgo de restos humanos); cifra atribuida a fuentes de seguridad, cinco cuerpos según El Porvenir " + PR + " · dos o tres vehículos quemados (titulares contradictorios) · fuerzas agredidas a balazos al llegar, sin lesionados; aseguradas 1 arma larga y equipo táctico (Mesa, " + RES + ") · GN y Ejército " + PR + " · " + NOD,
  panel="<b>Restos de 3 personas</b> en camionetas baleadas y quemadas", inst="<span class=\"muted-note\">SIN BOLETÍN · Mesa Estatal citada por medios, no leída</span>", nac="Proceso · UnoTV", conf="★★★☆☆",
  campo="día del hecho solo por resumen (probable sábado 5); número de víctimas contradicho; ninguna fuente institucional leída", I=0, N=2, R=1, A=0,
  fechadas=["Proceso (2026/12/6)"], estatus="Parcialmente corroborado", arm=None,
  desl="Sin ficha previa en Tuxtuac. NTR Zacatecas, ruta de mes sin día. Auto bomba de Villanueva del 1-dic (ARG-163-REC-001): otro hecho. El Imparcial 2026/12/05 («Civiles armados atacan a policías en Zacatecas; queman vehículos…»): no se comprobó si es el mismo hecho."),
 dict(id="ARG-167-002", estado="MX-TAM", region="Noreste", color="rojo", impacto="mediano", fecha="2026-12-06", hora="domingo ~17:00 (solo por resumen)", mu=2, he=0, cu=0, hk=19,
  ent="Tamaulipas", mun="Reynosa (col. Esfuerzo Nacional)", dia="DOM 6-DIC, SOLO POR RESUMEN",
  fecha_txt="domingo 6-dic, " + DSR + "; tarde, solo por resumen",
  title="TAMAULIPAS · REYNOSA — ASESINAN A UNA PAREJA EN EL PATIO DE SU CASA EN LA COLONIA ESFUERZO NACIONAL",
  hecho="Reynosa · <code>COL. ESFUERZO NACIONAL</code>, calles Yucatán y Revolución " + PR + " · «Acribillan a pareja dentro de su domicilio en Reynosa», por titular (Hoy Tamaulipas, sin fecha en la ruta); «Familiares localizan sin vida a una pareja en el patio de su casa en Reynosa, Tamaulipas» (voxpopulinoticias, ruta 2026/12, de mes) · domingo ~17:00 " + PR + " · " + DSR + " · " + RETD + " · <b>2 muertos: un hombre y una mujer</b>, por titular (🔴 homicidio múltiple); ~30 años cada uno " + PR + " · FGJ Tamaulipas, Ejército, Guardia Estatal y GN en el lugar " + PR + " · " + NOD,
  panel="<b>2 muertos</b>: pareja en su domicilio", inst=SB, nac="Excélsior · N+", conf="★★★☆☆",
  campo="día solo por resumen; ninguna ruta con día; ninguna fuente institucional", I=0, N=2, R=3, A=0,
  fechadas=[], estatus="Parcialmente corroborado", arm=None,
  desl="Sin ficha previa en la col. Esfuerzo Nacional. voxpopulinoticias, ruta de mes sin día. Excélsior («Asesinan a matrimonio en Reynosa, Tamaulipas»), N+ y Hora Cero, sin fecha en la ruta: mismo hecho."),
 # ======================= AMARILLOS
 dict(id="ARG-167-003", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="pequeno", fecha="2026-12-06", hora="~20:30–21:00 local, ~21:30–22:00 CDMX (solo por resumen)", mu=0, he=2, cu=0, hk=15,
  ent="Sinaloa", mun="Culiacán (col. Revolución)", dia="DOM 6-DIC, POR RUTA",
  fecha_txt="domingo 6-dic, por ruta; ~20:30–21:00 local, solo por resumen",
  title="SINALOA · CULIACÁN — PERSECUCIÓN Y ENFRENTAMIENTO EN LA COLONIA REVOLUCIÓN: UN MILITAR Y UN CIVIL HERIDOS",
  hecho="Culiacán · <code>COL. REVOLUCIÓN</code> · domingo 6-DIC, por ruta (Luz Noticias 2026-12-06: «Persecución y enfrentamiento deja a un civil y un militar heridos en la colonia Revolución en Culiacán»; Los Noticieristas 2026/12/6: «Hay un militar y un civil heridos tras enfrentamiento en Culiacán») · ~20:30–21:00 local " + PR + " · " + AP + " · " + RET + " · <b>1 militar y 1 civil heridos</b>, por titular · " + QNI + " (🟡 enfrentamiento) · " + NOD,
  panel="<b>1 militar y 1 civil heridos</b> en persecución", inst=SB, nac="—", conf="★★★☆☆",
  campo="quién inició no determinado; hora solo por resumen; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Luz Noticias (2026-12-06)", "Los Noticieristas (2026/12/6)"], estatus="Parcialmente corroborado", arm=None,
  desl="Sin ficha previa en la col. Revolución. Sinaloahoy (sin fecha) lo describe como ataque contra varias personas en un domicilio " + RES + ". Dos notas de Los Noticieristas cuentan como una fuente; Noroeste, sin fecha en la ruta: mismo hecho."),
 _am(4, "Mazatlán", "col. Azteca, vías del ferrocarril", "domingo 6-DIC, por ruta (Línea Directa 2026-12-06: «Javier intentó cruzar la vía del ferrocarril cuando fue asesinado en la colonia Azteca en Mazatlán»; Luz Noticias 2026-12-06: «Matan a balazos a un hombre sobre las vías del tren en la colonia Azteca de Mazatlán»; Los Noticieristas 2026/12/6) · ~17:30 local, ~18:30 CDMX " + PR,
     ["Línea Directa (2026-12-06)", "Luz Noticias (2026-12-06)", "Los Noticieristas (2026/12/6)"], R=4, hk=14, hora="~17:30 local, ~18:30 CDMX (solo por resumen)",
     vic="1 hombre muerto", extra=" (🟡 homicidio doloso único) · atacado al cruzar las vías del tren (titulares) · hora contradicha: ~17:30 o «noche» " + PR,
     title="SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN HOMBRE AL CRUZAR LAS VÍAS DEL TREN EN LA COLONIA AZTECA", panel="<b>1 muerto</b> sobre las vías del tren",
     desl="Sin ficha previa en la col. Azteca. Distinto de ARG-167-005 y -006 (otras colonias de Mazatlán, el mismo domingo). Noroeste, sin fecha en la ruta: mismo hecho."),
 _am(5, "Mazatlán", "col. Salvador Allende", "domingo 6-DIC, por ruta (Luz Noticias 2026-12-06: «Hombres armados irrumpen en una vivienda y asesinan a un hombre en Salvador Allende de Mazatlán»; Los Noticieristas 2026/12/6: «Un muerto y un herido de bala dejan hechos violentos en las colonias Salvador Allende y Lázaro Cárdenas en Mazatlán») · ~20:15 local, ~21:15 CDMX " + PR,
     ["Luz Noticias (2026-12-06)", "Los Noticieristas (2026/12/6)"], R=2, hk=13, hora="~20:15 local, ~21:15 CDMX (solo por resumen)",
     vic="1 hombre muerto", extra=", en una vivienda donde irrumpieron hombres armados (titular) (🟡 homicidio doloso único)",
     title="SINALOA · MAZATLÁN — ASESINAN A UN HOMBRE EN UNA VIVIENDA DE LA COLONIA SALVADOR ALLENDE", panel="<b>1 muerto</b> en una vivienda",
     desl="Los Noticieristas publica en la misma nota ARG-167-006: otro punto, otro hecho. Sinaloahoy, «…Salvador Allende… deja dos hombres muertos» (sin fecha): no se ata."),
 _am(6, "Mazatlán", "col. Lázaro Cárdenas", "domingo 6-DIC, por ruta (Los Noticieristas 2026/12/6, misma nota que ARG-167-005) · ~19:30 local, ~20:30 CDMX " + PR,
     ["Los Noticieristas (2026/12/6)"], mu=0, he=1, conf="★★☆☆☆", R=1, hk=12, hora="~19:30 local, ~20:30 CDMX (solo por resumen)",
     vic="1 herido", extra="; grave " + PR + " (🟡 agresión armada focalizada) · " + FU,
     title="SINALOA · MAZATLÁN — HIEREN DE BALA A UN HOMBRE EN LA COLONIA LÁZARO CÁRDENAS", panel="<b>1 herido</b> de bala",
     campo="fuente única; hora y gravedad solo por resumen", desl="FUENTE ÚNICA con fecha; Beloud, sin fecha en la ruta. Distinto de ARG-167-005, publicado en la misma nota."),
 _am(7, "Celaya", "col. Las Flores, av. Lázaro Cárdenas", "domingo 6-DIC, por ruta (AM 2026/12/06: «Lo matan a corta distancia: Caminaba cerca de hotel en Celaya cuando sicarios lo asesinaron») · ~17:30, reporte al 911 " + PR,
     ["AM (2026/12/06)"], N=1, R=1, hk=11, hora="~17:30 (solo por resumen)", estado="MX-GUA", region="Occidente", ent="Guanajuato",
     vic="1 hombre muerto", extra=" (🟡 homicidio doloso único) · disparos a corta distancia mientras caminaba cerca de un hotel (titular)",
     title="GUANAJUATO · CELAYA — ASESINAN A CORTA DISTANCIA A UN HOMBRE QUE CAMINABA CERCA DE UN HOTEL", panel="<b>1 muerto</b> en la vía pública", nac="N+",
     desl="Sin ficha previa en la col. Las Flores. N+, sin fecha en la ruta: mismo hecho."),
 # ======================= VERDES
 dict(id="ARG-167-008", estado="MX-SIN", region="Noroeste", color="verde", impacto="pequeno", fecha="2026-12-06", hora="comunicado del 6-dic a las 12:13; día de la detención no publicado", mu=0, he=0, cu=0, hk=12,
  ent="Sinaloa", mun="Mazatlán (col. Francisco I. Madero)", dia="PUBL. DOM 6-DIC 12:13",
  fecha_txt="publicado el domingo 6-dic a las 12:13; día de la detención no publicado",
  title="SINALOA · MAZATLÁN — MARINA Y SSPC DETIENEN A «EL GENERAL», SEÑALADO COMO OPERADOR LOGÍSTICO DE UNA ESTRUCTURA DELICTIVA",
  hecho="Col. Francisco I. Madero, Mazatlán · comunicado Marina–SSPC del domingo 6-DIC 12:13 (leído); día de la detención no publicado · " + RETP + " · Marina (Cuarta Región Naval) y SSPC · <b>1 detenido</b>, José Alberto «N», alias «El General», señalado como integrante de tercer nivel de una estructura delictiva con funciones de intermediación logística y como generador de violencia en el puerto (comunicado) · <b>1 arma de fuego</b>, 18 dosis de aparente cocaína, 11 de aparente metanfetamina y 1 motocicleta (comunicado) · ARG-167-ARM-001",
  panel="<b>1 detenido</b>, «El General», con un arma de fuego", inst="Marina · SSPC (comunicado leído)", nac="El Financiero", conf="★★★★☆",
  campo="día de la detención no publicado", I=1, N=1, R=2, A=0,
  fechadas=["gob.mx/semar (6-dic 12:13)", "Línea Directa (2026-12-06)"], estatus="Confirmado", arm="ARG-167-ARM-001",
  desl="SSPC republicó el comunicado a las 12:30. «4-dic» como día de la captura, solo por resumen. Los Noticieristas, El Financiero, ABC, PorEsto y Diario de Yucatán, rutas del 6: mismo hecho (regionales de Sinaloa contados: Línea Directa y Los Noticieristas). Día: «4-dic» o «domingo 6», solo por resumen y contradicho. Misma colonia que ARG-165-002: otro hecho. El detenido es el de ARG-167-ARM-001: se cuenta una sola vez."),
 dict(id="ARG-167-009", estado="MX-MEX", region="Centro", color="verde", impacto="pequeno", fecha="2026-12-06", hora="comunicado del 6-dic a las 16:20; día de la detención no publicado", mu=0, he=0, cu=0, hk=11,
  ent="Estado de México", mun="Valle de Bravo (col. Barrio de Guadalupe, carretera Valle de Bravo–Toluca)", dia="PUBL. DOM 6-DIC 16:20",
  fecha_txt="publicado el domingo 6-dic a las 16:20; día de la detención no publicado",
  title="ESTADO DE MÉXICO · VALLE DE BRAVO — MARINA, SSPC Y FGR DETIENEN A UN HOMBRE ARMADO EN LA CARRETERA A TOLUCA",
  hecho="Carretera Valle de Bravo–Toluca, col. Barrio de Guadalupe · comunicado Marina–SSPC del domingo 6-DIC 16:20 (leído); día de la detención no publicado · " + RETP + " · Marina, SSPC (SPF y UNO) y FGR, en acciones para reforzar la seguridad del municipio (comunicado) · <b>1 detenido</b>, hombre de 39 años, en un vehículo deportivo sin placas (comunicado) · <b>1 arma de fuego, 1 cargador abastecido con 7 cartuchos</b>, ~42 g de aparente metanfetamina, 3 equipos de comunicación y el vehículo (comunicado) · ARG-167-ARM-002",
  panel="<b>1 detenido</b> con un arma de fuego y 7 cartuchos", inst="Marina · SSPC (comunicado leído)", nac="La Razón · Infobae", conf="★★★★☆",
  campo="día de la detención no publicado", I=1, N=2, R=1, A=0,
  fechadas=["gob.mx/semar (6-dic 16:20)", "La Razón (2026/12/06)"], estatus="Confirmado", arm="ARG-167-ARM-002",
  desl="SSPC republicó el comunicado a las 16:24. «Domingo 6» como día de la detención, solo por resumen. El Diario de Chihuahua (2026/dec/06): nacional, no se cuenta como regional; regional: Quadratín Edomex, sin fecha en la ruta. Operativo Enjambre en Valle de Bravo (ARG-164-007): antecedente, sin vínculo publicado. El detenido es el de ARG-167-ARM-002: se cuenta una sola vez."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
F = {
 "001": dict(tipo="hallazgo", lug="Comunidad Tuxtuac, Villanueva (titular); tercera camioneta en la carretera Villanueva–El Plateado (resumen)", cuando="Publicado dom 6-dic (ruta) · sábado 5 (resumen)", vic="<b>Restos de tres personas</b> calcinados en una camioneta (titular); sin identificar", agr="No identificados · <b>0 detenidos</b>", modus="<b>Camionetas baleadas e incendiadas</b> con personas dentro (titular)", armas="Arma de fuego (titular: «balean»); calibre no publicado", aut="GN · Ejército (resumen)", rsv="día por resumen"),
 "002": dict(tipo="homicidio", lug="Patio de su domicilio, col. Esfuerzo Nacional, Reynosa (titulares); calles Yucatán y Revolución (resumen)", cuando="Dom 6-dic · tarde (resumen)", vic="<b>2 muertos: un hombre y una mujer</b>, pareja (titulares); ~30 años (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos dentro del domicilio</b> (titular: «acribillan»)", armas="Arma de fuego; calibre no publicado", aut="FGJ Tamaulipas (resumen)", rsv="día por resumen"),
 "003": dict(tipo="agresion", lug="Col. Revolución, Culiacán (titulares)", cuando="Dom 6-dic · ~20:30–21:00 local (resumen)", vic="<b>1 militar y 1 civil heridos</b> (titulares)", agr="No identificados · <b>0 detenidos</b> publicados", modus="<b>Persecución con enfrentamiento</b> (titular); quién inició, no publicado", armas="Arma de fuego; calibre no publicado", aut="Ejército (titular)", rsv="quién inició no determinado"),
 "004": dict(tipo="homicidio", lug="Vías del ferrocarril, col. Azteca, Mazatlán (titulares)", cuando="Dom 6-dic · ~17:30 local o «noche» (resumen)", vic="<b>1 hombre muerto</b>, «Javier» (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos al cruzar las vías</b> (titulares)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "005": dict(tipo="homicidio", lug="Vivienda en la col. Salvador Allende, Mazatlán (titular)", cuando="Dom 6-dic · ~20:15 local (resumen)", vic="<b>1 hombre muerto</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Hombres armados irrumpen en una vivienda</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "006": dict(tipo="agresion", lug="Col. Lázaro Cárdenas, Mazatlán (titular)", cuando="Dom 6-dic · ~19:30 local (resumen)", vic="<b>1 herido de bala</b> (titular); grave (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="fuente única"),
 "007": dict(tipo="homicidio", lug="Av. Lázaro Cárdenas, col. Las Flores, Celaya, cerca de un hotel (titular y resumen)", cuando="Dom 6-dic · ~17:30 (resumen)", vic="<b>1 hombre muerto</b>, peatón (titular)", agr="«Sicarios», por titular · <b>0 detenidos</b>", modus="<b>Disparos a corta distancia contra un peatón</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "008": dict(tipo="detencion", lug="Col. Francisco I. Madero, Mazatlán (comunicado)", cuando="Comunicado dom 6-dic · 12:13 · día de la detención no publicado", vic="—", agr="<b>1 detenido</b>, José Alberto «N», «El General»; tercer nivel, intermediación logística (comunicado)", modus="Detención por trabajos de inteligencia contra generadores de violencia (comunicado)", armas="<b>1 arma de fuego</b>; tipo no publicado · además 18 dosis de aparente cocaína, 11 de aparente metanfetamina y 1 motocicleta (comunicado)", aut="Marina · SSPC", rsv="día no publicado"),
 "009": dict(tipo="detencion", lug="Carretera Valle de Bravo–Toluca, col. Barrio de Guadalupe (comunicado)", cuando="Comunicado dom 6-dic · 16:20 · día de la detención no publicado", vic="—", agr="<b>1 detenido</b>, hombre de 39 años, en un vehículo deportivo sin placas (comunicado)", modus="Alto en recorrido de vigilancia; portaba un objeto con características de arma de fuego (comunicado)", armas="<b>1 arma de fuego, 1 cargador abastecido con 7 cartuchos</b>; tipo no publicado · además ~42 g de aparente metanfetamina, 3 equipos de comunicación y el vehículo (comunicado)", aut="Marina · SSPC (SPF, UNO) · FGR", rsv="día no publicado"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

SEN = []
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (0, 0)

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
def A(i, est, reg, ent, mun, c, corp, nota, fecha, ftxt, nd=None, ficha=None, fuentes=None, color="verde"):
    d = dict(id=f"ARG-167-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf="Medio", nota=nota, integra=True, ficha=ficha or f"ARG-167-ARM-{i:03d}", fuentes=fuentes)
    if nd: d["nd"] = nd
    return d
ARM = [
 A(1, "MX-SIN", "Noroeste", "Sinaloa", "Mazatlán (col. Francisco I. Madero)", [0, 0, 1, 0, 0, 0, 0, 0, 0, 1], "Marina y SSPC",
   "comunicado del 6-dic 12:13 (leído); «un arma de fuego», sin tipo: sin categoría; además 18 dosis de aparente cocaína, 11 de aparente metanfetamina y 1 motocicleta",
   "2026-12-06", "publicado dom 6-dic 12:13; día de la detención no publicado · si es anterior a las 09:32 del 6: <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>, se integra", ficha="ARG-167-008", fuentes=[SEMM]),
 A(2, "MX-MEX", "Centro", "Estado de México", "Valle de Bravo (col. Barrio de Guadalupe)", [0, 0, 1, 0, 7, 1, 0, 0, 0, 1], "Marina, SSPC (SPF, UNO) y FGR",
   "comunicado del 6-dic 16:20 (leído); «un arma de fuego», sin tipo: sin categoría; «un cargador abastecido con siete cartuchos» (los 7 cartuchos son los del cargador); además ~42 g de aparente metanfetamina, 3 equipos de comunicación y 1 vehículo",
   "2026-12-06", "publicado dom 6-dic 16:20; día de la detención no publicado · si es anterior a las 09:32 del 6: <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>, se integra", ficha="ARG-167-009", fuentes=[SEMV]),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-167-001", "Zacatecas", "Villanueva (Tuxtuac)", "1 arma larga y equipo táctico, sin cifra del equipo (" + RES + ")", "Mesa Estatal de Construcción de Paz, citada por Express Zacatecas y La Jornada del Estado de México; comunicado no leído"),
 ("—", "Sinaloa", "Culiacán (Quilá y El Salado)", "detenciones y aseguramientos sin cifra (" + CND + ")", "Línea Directa 2026-12-06, titular sobre un operativo federal; sin comunicado leído: visto, sin ficha"),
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
HORAS = 17 + 38 / 60
DENS = f"{len(E) / HORAS:.2f}".replace(".", ",")
RPH = f"{cnt['rojo'] / HORAS:.2f}".replace(".", ",")
ENT_ROJO = sorted(set(e["estado"] for e in E if e["color"] == "rojo"))
RREG = {g: sum(1 for e in E if e["color"] == "rojo" and e["region"] == g) for g in ("Noroeste", "Noreste", "Occidente", "Centro", "Golfo", "Sureste")}
AREG = {}
for a in [a for a in ARM if a["integra"]]:
    g = AREG.setdefault(a["region"], [0, 0, 0, 0])
    g[0] += sum(a["c"][:3]); g[1] += a["c"][4]; g[2] += a["c"][5]; g[3] += a["c"][9]
EAPN = sum(sum(a["c"][:3]) for a in ARM if a["integra"] and "EVENTO ANTERIOR" in a["fecha_txt"])
DETV = sum(1 for e in E if e["color"] == "verde" and e["F"]["tipo"] in ("detencion", "rescate"))
assert TOT == [0, 0, 2, 0, 7, 1, 0, 0, 0, 2] and ARMAS == 2, (TOT, ND)
assert EAPN == 2, EAPN  # marca condicional: día de la detención no publicado en ambos
assert AREG == {"Noroeste": [1, 0, 0, 1], "Centro": [1, 7, 1, 1]}, AREG
assert cnt == {"rojo": 2, "amarillo": 5, "verde": 2}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (5, 3, 3), (MU, HE, CU)
assert DENS == "0,51" and RPH == "0,11", (DENS, RPH)
assert (NAP, NFR, NRET) == (6, 0, 9), (NAP, NFR, NRET)
assert len(ENT) == 5 and len(ENT_ROJO) == 2, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 0, "Noreste": 2, "Occidente": 0, "Centro": 0, "Golfo": 0, "Sureste": 0}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-167-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-06" <= x["fecha"] <= "2026-12-07", x["id"]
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
    if RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 09:32 del 6, pasa a ARGOS 166")
    elif RETP in e["hecho"]: marcas.append("cláusula de retiro: día de la acción no publicado")
    elif "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: día solo por resumen")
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
head = head.replace("<title>ARGOS 166 — Reporte Nacional de Seguridad — 2026-12-06</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA FISCALÍA DE ZACATECAS EL DÍA, LA HORA Y EL NÚMERO DE VÍCTIMAS DEL HALLAZGO</b> (ARG-167-001).
      <br><b>2. SOLICITE A LA FISCALÍA DE TAMAULIPAS EL DÍA Y LA HORA DEL HECHO</b> (ARG-167-002).
      <br><b>3. SOLICITE A LA DEFENSA LA HORA Y EL PARTE DEL ENFRENTAMIENTO</b> (ARG-167-003).
      <br><b>4. SOLICITE A LA MARINA Y A LA SSPC EL DÍA DE LAS DETENCIONES</b> (ARG-167-008 y -009).
      <br><b>5. SOLICITE A LA FGR EL COMUNICADO DE LA SENTENCIA REPORTADA POR MEDIOS Y AL GABINETE DE SEGURIDAD LOS AGREGADOS DE ACCIONES RELEVANTES PENDIENTES</b>.
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-06", "2026-12-07")}
assert DIA == {"2026-12-06": 9, "2026-12-07": 0}, DIA
DETF = {"008": 1, "009": 1}
NDETF = sum(DETF.values())
assert NDETF == 2 and all({e["id"]: e for e in E}[f"ARG-167-{k}"]["color"] == "verde" for k in DETF)
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Zacatecas · Tamaulipas"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "Sinaloa (4) · Guanajuato"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "capturas federales en Mazatlán y Valle de Bravo"),
 ptile("muertos", "Muertos por agresión", MU, "Reynosa 2 · Mazatlán 2 · Celaya 1; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Culiacán 2, uno militar · Mazatlán 1; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "restos de 3 personas en Villanueva, por titular"),
 ptile("armas", "Armas aseguradas", ARMAS, "1 en Mazatlán · 1 en Valle de Bravo; sin tipo publicado"),
 ptile("detenidos", "Detenidos", NDETF, "Sinaloa · Estado de México; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, "ninguna con comunicado leído"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>6-dic 09:32 → 7-dic 03:10 CDMX</b> (<b>{DUR}</b>) · dom 6 (desde 09:32; 14 h 28) · lun 7 (hasta 03:10; 3 h 10) · por fecha asignada (verdes sin día publicado, por publicación): dom 6 <b>{DIA["2026-12-06"]}</b> · lun 7 <b>{DIA["2026-12-07"]}</b>; reparto, <b>cálculo propio</b> · <b>ninguna recuperación</b>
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
    <b>Detenidos</b>: suma de las fichas verdes; los 2 de armamento son los mismos (ARG-167-008 y -009) · <b>cuerpos</b>: restos de Villanueva, número por titular · <b>armas</b>: total de la página de armamento
    <br><b>Vistos, fuera de totales</b>: <b>Huauchinango, Pue.</b>, vendedora de tamales asesinada a balazos (N+, sin fecha en la ruta; domingo 6 {RES}) · <b>Tehuacán, Pue.</b>, herido junto al Palacio Municipal (sin fecha en la ruta) · <b>Irapuato, El Carrizalito</b> (~01:30 del 6, {RES}) y <b>Ecatepec, La Vieja Habana</b> (~01:30 del 6, {RES}): ventana de 166 · <b>Tehuantepec, Oax.</b>, hombre y mujer sin vida en el río (sin fecha en la ruta; «6 de diciembre» {RES}) · <b>Cancún, Región 96</b>, disparos contra vivienda (sin fecha en la ruta) · <b>Viesca, Coah.</b>: hallazgo continuo desde octubre, sin día en la ventana.
    <br><code>FE DE ERRATAS — ARGOS 166</code>: <b>Cosoleacaque (ARG-166-014)</b>: deja de ser fuente única: N+, «Hombre es Asesinado a Disparos Cerca de Autopista del Sur de Veracruz» (sin fecha en la ruta); total sin cambio · <b>Coatzacoalcos (-002)</b>: otra versión de la víctima: «uno era su secretario general» de una asociación de transportistas (Animal Político, titular); el cargo sigue contradicho; total sin cambio.
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-167-{i:03d}"]) for i in (1, 2, 3, 4))
co2 = "\n".join(ficha(byid[f"ARG-167-{i:03d}"]) for i in (5, 6, 7, 8, 9))
assert sorted(re.findall(r'id="(ARG-167-0\d\d)"', co1 + co2)) == sorted(byid)
assert not R

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
tiles = "\n".join([
 tile(0, "Armas cortas", tv(0), "ninguna con tipo publicado"),
 tile(1, "Armas largas", tv(1), "ninguna con tipo publicado"),
 tile(2, "Sin categoría", tv(2), "«un arma de fuego»: Mazatlán 1 · Valle de Bravo 1"),
 tile(3, "Cartuchos", tv(4, fmt), "Valle de Bravo"),
 tile(4, "Cargadores", tv(5), "Valle de Bravo"),
 tile(5, "Granadas", tv(6), "ninguna con cifra de autoridad"),
 tile(6, "AEI", tv(7), "ninguno con cifra de autoridad"),
 tile(7, "Explosivos", tv(8), "ninguno con cifra de autoridad"),
 tile(8, "Armamento especial", tv(3), "ninguno con cifra de autoridad"),
 tile(9, "Detenidos", tv(9), "en eventos con aseguramiento de armas"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · dos aseguramientos con cifra de autoridad en la ventana, ambos sin enfrentamiento.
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
    fl = f'<br><a href="#{a["ficha"]}"><code>{a["ficha"]}</code></a>' if a["ficha"] != a["id"] else ""
    return f'      <tr id="{a["id"]}"{st}><td><code>{a["id"]}</code>{fl}</td><td>{a["ent"]}</td><td>{a["mun"]}</td><td>{a["fecha_txt"]}</td>{cells}<td>{det}</td><td>{a["corp"]}</td><td><b>{a["conf"]}</b><br><span class="muted-note">{a["nota"]}</span></td></tr>'

def mlink(x): return x if not x.startswith("ARG-") else f'<a href="#{x}"><code>{x}</code></a>'
medrows = "\n".join(f'      <tr><td>{mlink(m[0])}</td><td><b>{m[1]}</b><br>{m[2]}</td><td>{m[3]}</td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in MED)
armrows = "\n".join(armrow(a) for a in ARM)
def pl(n, s, p): return f"{fmt(n)} {s if n == 1 else p}"
REG = " · ".join(f"{g} {pl(v[0], 'arma', 'armas')}, {pl(v[1], 'cartucho', 'cartuchos')}, {pl(v[2], 'cargador', 'cargadores')}, {pl(v[3], 'detenido', 'detenidos')}" for g, v in AREG.items())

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
    <b>Fuente</b>: comunicados Marina–SSPC del 6-dic 12:13 y 16:20, <b>leídos en el portal</b> · <b>Lectura regional</b> (cálculo propio): {REG}.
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
    <br><b>Leídas en la ventana, sin armas</b>: FGE Oaxaca 3047 (detención por equiparado a la violación, sin armas); FGE Guerrero, 6-dic 12:29 (detención por violencia familiar); SSP Zacatecas, siete entradas del 6-dic sin contenido operativo.
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
sent = f'''  <div class="conteo">
    <div class="tile cero">{svg("sentencia", 22)}<span class="lbl">Sentencias condenatorias</span><span class="num">{NSEN}</span><span class="sub">ninguna con comunicado leído</span></div>
    <div class="tile cero">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">—</span></div>
    <div class="tile cero">{svg("cuando", 22)}<span class="lbl">Pena acumulada</span><span class="num">0</span><span class="sub">—</span></div>
    <div class="tile cero">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">n/d</span><span class="sub">—</span></div>
    <div class="tile cero">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">0</span><span class="sub">—</span></div>
  </div>
  <p class="muted-note" style="margin:0 0 6px 0;"><code>SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE</code>: ninguna sentencia con comunicado leído en la ventana.</p>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Sinaloa</b><br>Navolato (El Álamo)</td><td>Acopio de armas: pareja detenida con armamento en junio de 2025 ({RES}) · «FGR sentencia a dos personas detenidas con armamento en Navolato» (Línea Directa 2026-12-06, titular); Argonmexico 2026/12/06; Noroeste, sin fecha en la ruta</td><td>9 años 9 meses 10 días ({RES})</td><td>FGR, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL — NO INTEGRAR AL CONTEO NACIONAL</code> · <code>fgr.org.mx</code> con fallo TLS: comunicado no leído · fecha del fallo no publicada</td><td>Bajo</td></tr>
      <tr><td colspan="6"><code>HEREDADO — NO REVERIFICADO</code>, sin novedad: Durango, Gómez Palacio (<code>POSIBLE CASO HOMÓNIMO — NO INTEGRAR HASTA VALIDACIÓN</code>) · Zacatecas, Tabasco (FGR; sin comunicado; no es el caso de agosto en Villa García) · Tabasco, D'Bar (<code>PENA COMPUESTA — REQUIERE REVISIÓN JURÍDICA</code>; sin boletín de la FGET) · Yucatán, Kanasín (fallo sin pena) · Baja California, boletín 14993 (sin fecha).</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, por búsqueda dirigida; <code>gob.mx/fgr</code> sin entradas posteriores al 13-ene-2023; <code>fgr.org.mx</code> con fallo TLS: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>26 de 32</b>; lectura directa del portal: Yucatán, CDMX, Oaxaca, Guerrero y Coahuila</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>0</b></td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code> en ventana</td><td><b>5</b>: CDMX · Oaxaca · Guerrero · Yucatán · Coahuila (último boletín de agosto)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>21</b>: BC, BCS, Sin, Dgo · Zac, Tamps · Jal, Col, Nay, Ags, Mich, Gto · Mor, Pue, Tlax, Hgo, Qro · Ver, Tab · QRoo, Camp</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>6</b>: Son (solo una convocatoria indexada; tercera edición) · Chih · SLP, NL · Edomex · Chis</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Semar, Defensa, GN), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>fgjcdmx.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code>, <code>ssp.michoacan.gob.mx</code> · <b>denegado por el proxy</b> (403): <code>fgenay.gob.mx</code>, <code>fiscaliasinaloa.mx</code> · <b>fallo TLS</b>: <code>fiscalia.durango.gob.mx</code>, <code>fgr.org.mx</code>, <code>veracruz.gob.mx</code>, <code>spsc.campeche.gob.mx</code> · <b>conexión reiniciada</b>: <code>comunicacion.fiscaliamichoacan.gob.mx</code> · <b>sin respuesta</b>: <code>fiscaliamorelos.gob.mx</code>, <code>fgjtam.gob.mx</code>: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: <b>consulta propia</b> en 25 entidades; solo consulta amplia en 7 (Dgo, BCS, Nay, Tlax, Camp, Yuc, QRoo) · <b>armamento</b>: lectura directa de Semar, SSPC, SSP Zacatecas, SSP Michoacán, FGEO, FGE Guerrero y FGJCDMX; <b>20 de 32 por dominio oficial</b> (Nay, parcial) · <code>NO REVISADA</code> por dominio (12): Son, BCS, Sin, Dgo · NL · Jal, Ags · Pue, Tlax, Hgo · Camp, QRoo</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 2 fichas (9 en total) y 2 renglones de armamento, sin fotografía ni documento íntegro verificado, y con el día de la acción sin publicar, en todas</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Alto impacto solo en el Noreste</b>, en Zacatecas y Tamaulipas; Noroeste, Occidente, Centro, Golfo y Sureste sin rojos en la ventana.
      <br><b>2.</b> <b>Sinaloa concentra la violencia operativa de la ventana</b>, sin homicidio múltiple.
      <br><b>3.</b> <b>Ningún rojo cuenta con comunicado de fiscalía</b>: el nivel nacional se sostiene en dos hechos aún sin acreditación oficial.
      <br><b>4.</b> <b>Respuesta institucional limitada a capturas federales sin día publicado</b>; sin laboratorios ni agregado federal.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES: VENTANA DE 17 H 38 MIN, DOMINGO Y MADRUGADA DEL LUNES, FRENTE A 20 H 10 MIN DE 166; NINGÚN HECHO PROPIO DEL LUNES 7. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. VEHÍCULOS INCENDIADOS CON VÍCTIMAS EN EL SUR DE ZACATECAS</b> (ARG-167-001): camionetas baleadas y quemadas, con fuerzas agredidas a balazos al llegar y un arma larga asegurada (Mesa Estatal, {RES}); restos de tres personas según fuentes de seguridad, cinco cuerpos según otro medio. Sin sustento publicado de motivo o autoría; el municipio coincide con ARG-163-REC-001, sin vínculo acreditado. Línea: <b>solicitar la identificación genética de los restos y vigilar el corredor Villanueva–El Plateado</b>.
      <br><b>2. MILITAR HERIDO EN CULIACÁN, CON DOS VERSIONES DEL HECHO</b> (ARG-167-003): persecución con enfrentamiento por titular; ataque contra varias personas en un domicilio según otra versión ({RES}). Línea: <b>solicitar a la Defensa quién inició y si el civil herido es agresor o ajeno al hecho</b>.
      <br><b>3. MAZATLÁN: CAPTURA DE UN OPERADOR LOGÍSTICO SEÑALADO COMO GENERADOR DE VIOLENCIA</b> (ARG-167-008): integrante de tercer nivel con funciones de intermediación logística, con un arma y dosis de cocaína y metanfetamina; día no publicado. Línea: <b>solicitar a la Marina el tipo y calibre del arma y a la FGE Sinaloa su cotejo en IBIS</b>.
      <br><b>4. VALLE DE BRAVO: DESPLIEGUE FEDERAL DE REFORZAMIENTO</b> (ARG-167-009; antecedente: Operación Enjambre, ARG-164-007): captura con arma y metanfetamina en la carretera a Toluca, con SPF, UNO y FGR. Línea: <b>vigilar si el despliegue produce capturas de mandos locales y solicitar a la FGR la situación jurídica del detenido</b>.
      <br><b>5. EJECUCIÓN A CORTA DISTANCIA CONTRA UN PEATÓN EN CELAYA</b> (ARG-167-007): ataque contra un hombre que caminaba cerca de un hotel, firma de sicariato según el titular. Línea: <b>solicitar a la FGE Guanajuato el calibre y el cotejo en IBIS contra los homicidios recientes de Celaya</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>gabinetedeseguridad.gob.mx</b> — cifras preliminares de homicidio no extraídas en esta edición · <b>SESNSP e INEGI</b>: <code>NO REVISADOS</code> en esta edición.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "el último agregado del Gabinete de Seguridad sigue siendo el de las «acciones relevantes del 03 de diciembre» (publicado el 4-dic 10:59); los de las acciones del 4, 5 y 6-dic no figuran en el listado de <code>gob.mx/sspc</code> releído el 7-dic, ni por día, ni por agregado, ni por título sin dominio (<code>SIN RESULTADO INDEXADO EN VENTANA</code>) · Marina: Mazatlán (6-dic 12:13) y Valle de Bravo (6-dic 16:20) · Defensa: último 3-dic · Guardia Nacional: último 2-dic; sin comunicado operativo en la ventana")
arm2 = arm2.replace("__FED17__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO Y VIOLENCIA OPERATIVA", co1)
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA Y ACCIONES INSTITUCIONALES", co2)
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
# la ventana de 167 toca dos fechas de calendario (6 y 7-dic); la plantilla de 166 ya trae 2
assert script.count("WINDOW_DAYS = 2;") == 1 and "WINDOW_DAYS = 3;" not in script, "plantilla de 166 con WINDOW_DAYS = 2"
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
