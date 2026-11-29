# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 160.
Uso: python3 tools/datos-argos-160.py <plantilla ARGOS 159> <salida>
Ventana: 27-nov 08:03 → 28-nov 16:57 CDMX (32 h 54 min; vie 27 · sáb 28). Archivo: argos-2026-11-28.html.
La hora de «Consulta» se fija al cierre de procedencia-cifras R2 con la variable ARGOS_CONSULTA (HH:MM)."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "160", "2026-11-28", "16:57"
CONSULTA = "2026-11-28, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "32 h 54 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 08:03 DEL 27, ES DE LA VENTANA DE ARGOS 159 Y SE RETIRA DE ESTE TOTAL</code>"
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
 dict(id="ARG-160-001", estado="MX-SIN", region="Noroeste", color="rojo", impacto="grande", fecha="2026-11-27", hora="~18:50 o ~22:00, contradicha (solo por resumen)", mu=1, he=0, cu=0, hk=19,
  ent="Sinaloa", mun="Culiacán (residencial Pontevedra, sector Isla Musala)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; ~18:50 o ~22:00, contradicha, solo por resumen",
  title="SINALOA · CULIACÁN — ASESINAN A BALAZOS A UN REGIDOR DEL AYUNTAMIENTO AL LLEGAR A SU DOMICILIO",
  hecho="Culiacán · regidor del PVEM, por titular (El Diario del Noroeste 2026/nov/28: «Asesinan a balazos a regidor del PVEM en Culiacán»; UnoTV: «Asesinan a regidor de Culiacán en ataque armado cuando intentaba ingresar a su privada») · <code>ISLA MUSALA</code>, por titular (Zeta 2026/11: hombres armados matan al regidor del PVEM en el sector Isla Musala de Culiacán, titular en paráfrasis porque nombra a la víctima); afuera de su condominio, por titular (Quinto Poder 2026/11/27); residencial Pontevedra, " + RES + " · viernes 27-NOV, por ruta (Quinto Poder 2026/11/27; La Razón 2026/11/27; Línea Directa 2026-11-27) · ~18:50 o ~22:00, contradicha, " + RES + " · " + AP + " · " + RET + " · <b>1 servidor público muerto</b>, por titular (Proceso 2026/11/28: muerte del regidor en un ataque a balazos) (🔴 víctima servidor público) · móvil no informado · " + NOD,
  panel="<b>Regidor asesinado</b> al llegar a su domicilio", inst=SB, nac="Proceso · La Razón · Excélsior · UnoTV", conf="★★★☆☆",
  campo="hora contradicha, solo por resumen; ninguna fuente institucional («la Fiscalía investiga» no cuenta)", I=0, N=4, R=4, A=0,
  fechadas=["Quinto Poder (2026/11/27)", "La Razón (2026/11/27)", "Línea Directa (2026-11-27)", "Proceso (2026/11/28)", "El Diario del Noroeste (2026/nov/28)"], estatus="Parcialmente corroborado", arm=None,
  desl="Pontevedra e Isla Musala no figuran en ARGOS 155 a 159; los regidores de ediciones previas (Indaparapeo, Cuernavaca, Texhuacán) son otros hechos. Agresión a un excandidato en Mazatlán el mismo día: ARG-160-008, otro hecho; vínculo no publicado. Identidad: no se reproduce."),
 dict(id="ARG-160-002", estado="MX-SIN", region="Noroeste", color="rojo", impacto="grande", fecha="2026-11-27", hora="mañana (solo por resumen)", mu=0, he=0, cu=0, hk=7,
  ent="Sinaloa", mun="Mazatlán (El Tiro)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; mañana, solo por resumen",
  title="SINALOA · MAZATLÁN — ATACAN A POLICÍAS MUNICIPALES EN EL TIRO: CUATRO AGRESORES ABATIDOS",
  hecho="Mazatlán · <code>EL TIRO</code>, por titular (Noroeste: «Atacan a policías municipales de Mazatlán en El Tiro; abaten a cuatro agresores») · viernes 27-NOV, por ruta (Ríodoce 2026/11/27: «Abaten a cuatro presuntos agresores tras ataque contra policías en Mazatlán»; Línea Directa 2026-11-27: «Policías municipales abaten a cuatro hombres armados que los atacaron en El Tiro, Mazatlán») · mañana, " + RES + "; ningún titular fija la hora · " + AP + " · " + RET + " · <b>el grupo armado ataca a policías municipales</b>, por titular (🔴 ataque contra autoridades) · Grupo de Operaciones Especiales de la policía municipal, " + RES + " · <b>4 agresores abatidos</b>, por titular (fuera de muertos por agresión) · <b>ningún policía lesionado</b>, por titular (Canal 44: «Enfrentamiento en Mazatlán: policías salen ilesos tras abatir a cuatro agresores»); confirmación de la SSP de Sinaloa, " + RES + " · armas largas, municiones y el vehículo de los agresores asegurados, " + RES + ": " + CND + " · " + NOD,
  panel="<b>Ataque a policías municipales</b>: 4 agresores abatidos", inst=SB, nac="Infobae · Latinus · López-Dóriga · SDP Noticias", conf="★★★☆☆",
  campo="hora solo por resumen en el día de apertura; SSP citada por medios, sin documento; inventario sin cifra", I=0, N=4, R=6, A=0,
  fechadas=["Ríodoce (2026/11/27)", "Línea Directa (2026-11-27)", "Proyecto Puente (2026/11/27)", "Infobae (2026/11/27)", "Latinus (2026/11/27)", "El Diario del Noroeste (2026/nov/27)"], estatus="Parcialmente corroborado", arm=None, cual=True,
  desl="El Tiro no figura en ediciones previas. Navolato (ARG-159-REC-002): otra agresión, otra corporación, otro día. El Congresista mezcla un policía herido de Navolato: no se integra. Infobae (2026/11/27) agrupa en un titular este hecho y ARG-160-009: una nota, dos hechos. La SSP dice «neutralizados» sin precisar condición (Forbes México: «\'Neutralizan\' a cuatro agresores…»); muertos por titular de Ríodoce, Línea Directa y Noroeste. Identidades de los abatidos: no publicadas."),
 dict(id="ARG-160-003", estado="MX-MIC", region="Occidente", color="rojo", impacto="grande", fecha="2026-11-27", hora="~09:45 (solo por resumen)", mu=2, he=0, cu=0, hk=9,
  ent="Michoacán", mun="Zamora (Chaparaco)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; ~09:45, solo por resumen",
  title="MICHOACÁN · ZAMORA — MATAN A DOS HOMBRES QUE DESAYUNABAN EN UN NEGOCIO DE COMIDA EN CHAPARACO",
  hecho="Zamora · <code>CHAPARACO</code>, negocio de comida, por titular (RED Michoacán 2026/11/27: «Empistolados matan a dos hombres que desayunaban en negocio de Chaparaco») · ubicación contradicha: carretera Zamora–Morelia, Zamora–Tangancícuaro o libramiento Zamora–Jacona Norte, " + RES + " · viernes 27-NOV, por ruta · ~09:45, " + RES + " · " + AP + " · " + RET + " · <b>2 hombres muertos</b>, por titular (La Voz de Michoacán: «Asesinan a balazos a dos personas en un puesto en Zamora») (🔴 homicidio múltiple) · casquillos 9 mm, " + RES + " · agresores huidos en camioneta, " + RES + " · Policía Municipal y Guardia Nacional en el lugar, " + RES + " · " + NOD,
  panel="<b>2 hombres asesinados</b> en un negocio de comida", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen en el día de apertura; ubicación contradicha; ninguna fuente institucional", I=0, N=0, R=7, A=0,
  fechadas=["RED Michoacán (2026/11/27)"], estatus="Parcialmente corroborado", arm=None,
  desl="Chaparaco no figura en ediciones previas; los homicidios de Zamora de ARG-129-REC-001, ARG-141-002 y ARG-153-007 (16-nov) son otros hechos. Quadratín (Zamora–Tangancícuaro): no reconfirmado en la ronda 1. Respuesta, PCM e IMN: misma nota, una fuente. Identidades: no se reproducen."),
 dict(id="ARG-160-004", estado="MX-OAX", region="Sureste", color="rojo", impacto="grande", fecha="2026-11-27", hora="no fijada", mu=0, he=0, cu=3, hk=7,
  ent="Oaxaca", mun="San Pedro Tapanatepec (Los Corazones)", dia="VIE 27-NOV, POR RESUMEN",
  fecha_txt="hallazgo del viernes 27-nov, hora no fijada, solo por resumen; publicación del 28-nov, por ruta",
  title="OAXACA · TAPANATEPEC — HALLAN SIN VIDA AL DIRECTOR O EXDIRECTOR DE PROTECCIÓN CIVIL DE CINTALAPA, CHIAPAS, Y A DOS MUJERES",
  hecho="San Pedro Tapanatepec · <code>LOS CORAZONES</code>, callejón junto al panteón, " + RES + " · <b>3 personas halladas sin vida</b>, por titular (Excélsior: «Hallan muertos en Oaxaca al director de Protección Civil de Cintalapa, Chiapas, y a dos mujeres»; UnoTV: «Localizan sin vida a tres personas en límites de Chiapas y Oaxaca; uno era ex director de Protección Civil en Cintalapa») (🔴 hallazgo de cuerpos; víctimas múltiples; servidor público municipal de Chiapas) · cargo contradicho por titular: «director» (Excélsior; Infobae 2026/11/28: «Encuentran al director de Protección Civil de Chiapas y a dos mujeres sin vida en Oaxaca junto a narcomensaje») o «exdirector» (UnoTV; Síntesis 2026/11/28) · <b>narcomensaje junto a los cuerpos</b>, por titular (Infobae) · publicación del 28-NOV, por ruta (Infobae 2026/11/28; Síntesis 2026/11/28; La Prensa de Coahuila 2026/11/28, republicador) · hallazgo del viernes 27, hora no fijada, " + RES + " · " + DSR + " · " + AP + " · " + RET + " · desaparecidos el 20 o el 21-nov en el trayecto Cintalapa–Tuxtla Gutiérrez, " + RES + " · manos atadas y disparos, " + RES + " · dos cuerpos parcialmente calcinados y una camioneta incinerada (Telediario), " + RES + ": no cambia el número · causa de muerte no informada por autoridad: se cuentan como cuerpos · fiscalías de Oaxaca y Chiapas en investigación conjunta, " + RES + " · " + NOD,
  panel="<b>3 cuerpos</b>, entre ellos un funcionario municipal de Chiapas", inst=SB, nac="Excélsior · Infobae · UnoTV", conf="★★★☆☆",
  campo="día del hallazgo solo por resumen, hora no fijada; cargo de la víctima contradicho; ninguna fuente institucional", I=0, N=3, R=5, A=0,
  fechadas=["Infobae (2026/11/28)", "Síntesis (2026/11/28)", "La Prensa de Coahuila (2026/11/28)"], estatus="Parcialmente corroborado", arm=None,
  desl="Tapanatepec figura por ARG-113-004 (carretera Arriaga–Tapanatepec, agosto) y por ARG-151-003 (14-nov, cuatro cuerpos calcinados en la carretera 190, en límites con Tapanatepec): otros hechos, otras víctimas. Cintalapa figura por ARG-110-003 (agosto): otro hecho. El Congresista fecha el hallazgo el 21-nov, contra la mayoría (viernes 27, " + RES + "). Origen de las víctimas contradicho (Chiapas o Veracruz, El Congresista): se acoge Chiapas, mayoría de titulares. Atribución a un líder criminal en un solo medio: no se integra. Identidades: no se reproducen."),
 # ======================= AMARILLOS
 dict(id="ARG-160-005", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-27", hora="~16:50 (solo por resumen)", mu=1, he=1, cu=0, hk=16,
  ent="Sinaloa", mun="Mazatlán (carretera Internacional, puesto de flores)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; ~16:50, solo por resumen",
  title="SINALOA · MAZATLÁN — ATAQUE ARMADO EN UN PUESTO DE FLORES: UN MUERTO Y UN HERIDO",
  hecho="Mazatlán · puesto de flores, por titular (Línea Directa 2026-11-27: «En un puesto de flores asesinan a un hombre y otro queda herido en Mazatlán»; Noroeste: «Deja ataque armado un muerto y un herido en puesto de flores en Mazatlán») · carretera Internacional y av. Óscar Pérez Escobosa, El Venadillo o Plaza Acaya: tres versiones, " + RES + " · viernes 27-NOV, por ruta · ~16:50, " + RES + " · " + AP + " · " + RET + " · <b>1 hombre muerto y 1 herido</b>, por titular (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto y 1 herido</b> en un puesto de flores", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen; ubicación en tres versiones; ninguna fuente institucional", I=0, N=0, R=4, A=0,
  fechadas=["Línea Directa (2026-11-27)"], estatus="Parcialmente corroborado", arm=None,
  desl="Puesto de flores no figura en ediciones previas. Frente a ARG-160-006: notas separadas de Línea Directa del 27, herido varón aquí y madre herida allá: hechos distintos. No se publicó el deceso del herido. Balance de Meganoticias «Siete muertos y seis heridos dejan hechos violentos en Mazatlán»: no se integra. Identidades: no se reproducen."),
 dict(id="ARG-160-006", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-27", hora="no fijada", mu=1, he=1, cu=0, hk=12,
  ent="Sinaloa", mun="Mazatlán (col. Benito Juárez)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; hora no fijada",
  title="SINALOA · MAZATLÁN — ASESINAN A UN HOMBRE Y HIEREN A SU MADRE EN LA COLONIA BENITO JUÁREZ",
  hecho="Mazatlán · <code>COL. BENITO JUÁREZ</code>, solo en notas sin día en la ruta (Los Noticieristas 2026/11; Azteca Sinaloa), titulares no reconfirmados en la ronda 1 · viernes 27-NOV, por ruta (Línea Directa 2026-11-27: un hombre asesinado y su madre herida, por titular, aquí en paráfrasis porque nombra a las víctimas) · hora no fijada · " + AP + " · " + RET + " · <b>1 hombre muerto y 1 mujer herida</b>, por titular (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto y 1 herida</b> en la colonia Benito Juárez", inst=SB, nac="—", conf="★★★☆☆",
  campo="colonia solo por notas sin día en la ruta; hora no fijada; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Línea Directa (2026-11-27)"], estatus="Parcialmente corroborado", arm=None,
  desl="Frente a ARG-159-001 (cerrajería de la col. Benito Juárez, jueves 26, 4 hombres muertos): la separación descansa en Línea Directa 2026-11-27, que publica una madre herida, víctima que la cerrajería no tuvo; la colonia de este hecho solo consta en notas sin día: " + PD + " frente a ARG-159-001 hasta fijar el día de esas notas. Frente a ARG-160-005: Línea Directa publica los dos en notas separadas del 27 (notas 1746099 y 1746163), con herido varón en una y madre herida en otra: hechos distintos. Identidades: no se reproducen."),
 dict(id="ARG-160-007", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-27", hora="noche (solo por resumen)", mu=1, he=2, cu=0, hk=22,
  ent="Sinaloa", mun="Mazatlán (Jesús García y Shimizú)", dia="PUBL. SÁB 28-NOV, POR RUTA",
  fecha_txt="noche del viernes 27-nov, solo por resumen; publicación sábado 28-nov, por ruta",
  title="SINALOA · MAZATLÁN — DOS ATAQUES A BALAZOS DEJAN UN HOMBRE ASESINADO Y DOS LESIONADOS",
  hecho="Mazatlán · colonias o calles Jesús García y Shimizú, " + RES + " · publicación sábado 28-NOV, por ruta (Línea Directa 2026-11-28: «Un hombre asesinado y dos lesionados dejan dos ataques a balazos en Mazatlán») · noche del viernes 27, " + DSR + " · " + AP + " · " + RET + " · <b>1 hombre muerto y 2 lesionados en dos ataques</b>, por titular (🟡 homicidio doloso único) · ataque en una taquería de la col. Shimizú contra dos hombres, por titular sin fecha (El Sol de Mazatlán: «Atacan a balazos a dos hombres en una taquería de la colonia Shimizu, en Mazatlán»); muerto en una parada de camión, " + RES + " · reparto de víctimas entre los dos ataques no publicado · " + NOD,
  panel="<b>2 ataques</b>: 1 muerto y 2 lesionados", inst=SB, nac="—", conf="★★☆☆☆",
  campo="día solo por resumen; saldo completo en una sola fuente; reparto de víctimas no publicado", I=0, N=0, R=2, A=0,
  fechadas=["Línea Directa (2026-11-28)"], estatus="Pendiente de corroboración", arm=None,
  desl="Saldo completo en " + FU + "; El Sol de Mazatlán sostiene solo el ataque de Shimizú. Bar de la Marina (madrugada del 28): ARG-160-017, otro hecho. Balance de Meganoticias del 27 (7 muertos con los 4 abatidos, 6 heridos, 8 hechos) frente a las fichas de Mazatlán del 27 (3 muertos por agresión más 4 abatidos, 5 heridos, 6 hechos): 1 herido y 2 hechos del balance sin identificar. Balance de Sinaloahoy: no se integra. Identidades: no se reproducen."),
 dict(id="ARG-160-008", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-27", hora="~21:00 (solo por resumen)", mu=0, he=1, cu=0, hk=21,
  ent="Sinaloa", mun="Mazatlán (Hacienda del Seminario)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; ~21:00, solo por resumen",
  title="SINALOA · MAZATLÁN — ATACAN A BALAZOS A UN EXCANDIDATO DEL PRI DENTRO DE UN GIMNASIO",
  hecho="Mazatlán · <code>HACIENDA DEL SEMINARIO</code>, gimnasio, según la ruta de Luz Noticias 2026-11-27 (titular no reconfirmado en la ronda 1); excandidato a diputado, por titular (Revista Espejo 2026/11/28: «Hieren a balazos a priista excandidato a diputado en Mazatlán»); La Silla Rota 2026/11/28: «Claves de la jornada sangrienta en Sinaloa: atentado contra excandidato y crimen de regidor» · viernes 27-NOV, por ruta · ~21:00, versiones divergentes, " + RES + " · " + AP + " · " + RET + " · <b>1 herido</b>, por titular (🟡 agresión armada sin muertos; víctima sin cargo público vigente) · " + NOD,
  panel="<b>Excandidato del PRI herido</b> en un gimnasio", inst=SB, nac="La Silla Rota · TV Azteca", conf="★★★☆☆",
  campo="titular con día del 27 no reconfirmado; hora solo por resumen; ninguna fuente institucional", I=0, N=2, R=2, A=0,
  fechadas=["Luz Noticias (2026-11-27)", "La Silla Rota (2026/11/28)", "Revista Espejo (2026/11/28)"], estatus="Parcialmente corroborado", arm=None,
  desl="Hacienda del Seminario no figura en ediciones previas. Regidor de Culiacán del mismo día: ARG-160-001, otro hecho; vínculo no publicado. Identidad: no se reproduce."),
 dict(id="ARG-160-009", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-27", hora="mañana (solo por resumen)", mu=0, he=0, cu=0, hk=9,
  ent="Sinaloa", mun="Culiacán (Montebello)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; mañana, solo por resumen",
  title="SINALOA · CULIACÁN — UN EXAGENTE DE TRÁNSITO DISPARA CONTRA POLICÍAS DE INVESTIGACIÓN; AGENTES ILESOS",
  hecho="Culiacán · <code>MONTEBELLO</code>, por titular (Línea Directa 2026-11-27: «Un expolicía municipal es el agresor de agente de Investigación en el sector Montebello en Culiacán»; Los Noticieristas 2026/11: «¡Fue agente de Tránsito! Identifican a hombre que se enfrentó a tiros con Policía de Investigación en Montebello de Culiacán, Sinaloa») · viernes 27-NOV, por ruta (Línea Directa 2026-11-27) · mañana, " + RES + " · " + AP + " · " + RET + " · <b>un exagente de tránsito ataca a balazos a policías de Investigación</b>, por titular (Excélsior: «Detienen a exagente de tránsito de Culiacán tras atacar a balazos a policías de Investigación») (🟡 agresión a fuerzas de seguridad sin bajas; agresor individual, vínculo con un grupo criminal no acreditado) · corporación de origen del agresor contradicha: tránsito o policía municipal · persecución de unos 4 km, " + RES + " · <b>ningún agente lesionado</b>, Fiscalía citada por medios, " + RES + " · agresor herido (fuera de heridos) · detención: ARG-160-012",
  panel="<b>Agresión a policías de Investigación</b>: agentes ilesos", inst=SB, nac="Excélsior", conf="★★★☆☆",
  campo="hora solo por resumen; Fiscalía citada por medios, sin documento", I=0, N=1, R=3, A=0,
  fechadas=["Línea Directa (2026-11-27)", "Los Noticieristas (2026/11)"], estatus="Parcialmente corroborado", arm=None,
  desl="Montebello figura por ARG-111-001 (agosto, ataque a un edificio): otro hecho. El Tiro (ARG-160-002): otra escena, otra corporación. Delito y detención en la misma ventana: dos fichas (-009 y -012). Identidad: no se reproduce."),
 dict(id="ARG-160-010", estado="MX-GUA", region="Occidente", color="amarillo", impacto="mediano", fecha="2026-11-27", hora="~22:25 (solo por resumen)", mu=1, he=0, cu=0, hk=22,
  ent="Guanajuato", mun="Silao (plaza Paseo MS)", dia="PUBL. SÁB 28-NOV, POR RUTA",
  fecha_txt="viernes 27-nov ~22:25, solo por resumen; publicación sábado 28-nov, por ruta",
  title="GUANAJUATO · SILAO — BALEAN A UN HOMBRE EN LA PLAZA PASEO MS; MUERE EN EL HOSPITAL",
  hecho="Silao · <code>PLAZA PASEO MS</code>, carretera Silao–Irapuato, por titular (AM 2026/11/28: «Muere en la plancha: Balean a hombre en plaza Paseo MS de Silao y fallece en hospital») · publicación sábado 28-NOV, por ruta · viernes 27 ~22:25, " + RES + " · " + DSR + " · " + AP + " · " + RET + " · <b>1 hombre muerto</b> en el hospital, por titular (🟡 homicidio doloso único) · víctima en proceso de identificación, Fiscalía de Guanajuato citada por el medio, " + RES + " · " + NOD,
  panel="<b>Hombre baleado</b> en una plaza; muere en el hospital", inst=SB, nac="—", conf="★★☆☆☆",
  campo="fuente única; día y hora solo por resumen", I=0, N=0, R=1, A=0,
  fechadas=["AM (2026/11/28)"], estatus="Pendiente de corroboración", arm=None,
  desl=FU + " · Paseo MS no figura en ediciones previas; las fichas de Silao de octubre (col. Sopeña, Barrio Nuevo) son otros hechos. Balance de Guanajuato (Latinus 2026/11/27): no se integra. Identidad: no publicada."),
 dict(id="ARG-160-011", estado="MX-SON", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-28", hora="mañana (solo por resumen)", mu=1, he=0, cu=0, hk=8,
  ent="Sonora", mun="Hermosillo (sur de la ciudad)", dia="SÁB 28-NOV, POR RUTA",
  fecha_txt="sábado 28-nov, por ruta; mañana, solo por resumen",
  title="SONORA · HERMOSILLO — ASESINAN A BALAZOS A UN HOMBRE EN UN DOMICILIO AL SUR DE LA CIUDAD",
  hecho="Hermosillo · domicilio al sur de la ciudad, por titular (Proyecto Puente 2026/11/28: «Asesinan a balazos a un hombre en un domicilio al sur de Hermosillo»); col. Palo Verde, " + RES + " · sábado 28-NOV, por ruta · mañana, " + RES + " · " + FR + " · <b>1 hombre muerto</b>, por titular (🟡 homicidio doloso único) · agresores no localizados, " + RES + " · " + NOD,
  panel="<b>Hombre asesinado</b> en un domicilio", inst=SB, nac="—", conf="★★☆☆☆",
  campo="fuente única; colonia y hora solo por resumen", I=0, N=0, R=1, A=0,
  fechadas=["Proyecto Puente (2026/11/28)"], estatus="Pendiente de corroboración", arm=None,
  desl=FU + " · Adulto mayor hallado sin vida en la col. San Benito el 27: causa no informada por autoridad, no se integra. Identidad: no publicada."),
 dict(id="ARG-160-017", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-28", hora="~00:15 o ~00:30, contradicha (solo por resumen)", mu=1, he=0, cu=0, hk=0,
  ent="Sinaloa", mun="Mazatlán (zona de la Marina)", dia="SÁB 28-NOV, POR RUTA",
  fecha_txt="sábado 28-nov, por ruta; ~00:15 o ~00:30, solo por resumen",
  title="SINALOA · MAZATLÁN — ASESINAN A UN JOVEN DENTRO DE UN BAR DE LA ZONA DE LA MARINA",
  hecho="Mazatlán · bar del sector de la Marina, por titular (Línea Directa 2026-11-28: un joven asesinado dentro de un bar del sector de la Marina, titular en paráfrasis porque nombra a la víctima; Noroeste: «Asesinan a balazos a un joven de 20 años dentro de un bar de la Marina Mazatlán») · sábado 28-NOV, por ruta · ~00:15 o ~00:30, contradicha, " + RES + " · <b>1 joven muerto</b>, por titular (Meganoticias: «Asesinan a joven de 20 años dentro de centro nocturno en Mazatlán») (🟡 homicidio doloso único) · " + NOD,
  panel="<b>Joven asesinado</b> dentro de un bar", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen; ninguna fuente institucional", I=0, N=0, R=4, A=0,
  fechadas=["Línea Directa (2026-11-28)"], estatus="Parcialmente corroborado", arm=None,
  desl="La zona de la Marina figura por ARG-138-006 y ARG-145-REC-002 (octubre): otros hechos. Frente a ARG-160-007 (viernes en la noche, muerto en una parada de camión, " + RES + "): otro lugar, otra hora: hechos distintos. Quadratín Sinaloa, Sinaloahoy, Reporte18 y Los Noticieristas: misma escena; posibles lesionados, " + RES + ", no se integran. Identidad: no se reproduce."),
 dict(id="ARG-160-018", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-28", hora="noche del 27 o madrugada del 28 (solo por resumen)", mu=0, he=2, cu=0, hk=1,
  ent="Sinaloa", mun="Culiacán (Los Ángeles)", dia="SÁB 28-NOV, POR RUTA",
  fecha_txt="publicación sábado 28-nov, por ruta; noche del 27 o madrugada del 28, solo por resumen",
  title="SINALOA · CULIACÁN — DOS HOMBRES HERIDOS EN UN ATAQUE ARMADO EN LOS ÁNGELES",
  hecho="Culiacán · <code>LOS ÁNGELES</code>, por titular (Línea Directa 2026-11-28: «Dos hombres resultan heridos durante ataque armado en Los Ángeles, Culiacán»; Noroeste: «Hieren a balazos a dos hombres en el Fraccionamiento Los Ángeles, en Culiacán») · afuera de unos departamentos, por titular (Luz Noticias 2026-11-28) · publicación sábado 28-NOV, por ruta · noche del 27 o madrugada del 28, " + RES + " · " + FR + " · <b>2 hombres heridos</b>, por titular; estado no informado (🟡 agresión armada sin muertos) · " + NOD,
  panel="<b>2 heridos</b> en un ataque armado", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora no fijada; ninguna fuente institucional", I=0, N=0, R=4, A=0,
  fechadas=["Línea Directa (2026-11-28)", "Luz Noticias (2026-11-28)"], estatus="Parcialmente corroborado", arm=None,
  desl="Extraoficial: misma escena. «Asesinan a joven y dejan a dos lesionados en Culiacán» (N+, sin fecha): probable otro hecho, no se integra. Los Ángeles de Culiacán no figura en ARGOS 155 a 159. Identidades: no publicadas."),
 # ======================= VERDES
 dict(id="ARG-160-012", estado="MX-SIN", region="Noroeste", color="verde", impacto="mediano", fecha="2026-11-27", hora="mañana (solo por resumen)", mu=0, he=0, cu=0, hk=10,
  ent="Sinaloa", mun="Culiacán (Montebello)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta del hecho asociado; hora no fijada",
  title="SINALOA · CULIACÁN — DETIENEN AL EXAGENTE DE TRÁNSITO QUE ATACÓ A POLICÍAS DE INVESTIGACIÓN",
  hecho="Culiacán · Montebello · <b>1 detenido</b>, por titular (Excélsior: «Detienen a exagente de tránsito de Culiacán tras atacar a balazos a policías de Investigación») · policías de Investigación de la Fiscalía de Sinaloa, " + RES + " · viernes 27-NOV, por la ruta del hecho asociado (Línea Directa 2026-11-27); detención sin ruta propia · hora no fijada · " + AP + " · " + RET + " · detenido herido, " + RES + " (🟢 detención) · arma abandonada por el agresor, " + RES + ": " + CND,
  panel="<b>1 detenido</b> tras agredir a policías", inst=SB, nac="Excélsior", conf="★★★☆☆",
  campo="día de la detención fijado solo por la ruta del hecho asociado; Fiscalía citada por medios", I=0, N=1, R=2, A=0,
  fechadas=["Línea Directa (2026-11-27)"], estatus="Parcialmente corroborado", arm=None, cual=True,
  desl="Detención del agresor de ARG-160-009: dos fichas por regla. Arma abandonada: en «no integrados» del módulo de armamento. Identidad: no se reproduce."),
 dict(id="ARG-160-013", estado="MX-SON", region="Noroeste", color="verde", impacto="mediano", fecha="2026-11-28", hora="no fijada", mu=0, he=0, cu=0, hk=10,
  ent="Sonora", mun="Hermosillo", dia="PUBL. SÁB 28-NOV, POR RUTA",
  fecha_txt="publicación sábado 28-nov, por ruta; día de la detención no fijado",
  title="SONORA · HERMOSILLO — LA AMIC DETIENE A TRES HOMBRES ARMADOS EN UNA CASA ASEGURADA POR LA FISCALÍA",
  hecho="Hermosillo · casa asegurada por la FGJES, por titular · <b>3 detenidos</b>, por titular de medio (Proyecto Puente y Tribuna 2026/11/28; El Imparcial 2026/11/28: «AMIC detiene a tres hombres armados en Hermosillo tras irrumpir en una casa asegurada por la FGJES; decomisan armas y 65 envoltorios con droga») · Agencia Ministerial de Investigación Criminal, por titular · publicación sábado 28-NOV, por ruta · día de la detención no fijado · " + FR + " · armas sin cifra por titular; 2 pistolas 9 mm y 33 cartuchos, " + RES + ": " + CND + " · 65 envoltorios de droga, por titular (🟢 detención y aseguramiento)",
  panel="<b>3 detenidos</b>, armas sin cifra citable", inst=SB, nac="—", conf="★★★☆☆",
  campo="cifra de detenidos de medio, no de autoridad; armas solo por resumen", I=0, N=0, R=3, A=0,
  fechadas=["El Imparcial (2026/11/28)", "Proyecto Puente (2026/11/28)", "Tribuna (2026/11/28)"], estatus="Parcialmente corroborado", arm=None, cual=True,
  desl="Detenidos fuera del conteo de detenidos en aseguramiento (cifra de medio). Identidades: no se reproducen."),
 dict(id="ARG-160-014", estado="MX-OAX", region="Sureste", color="verde", impacto="mediano", fecha="2026-11-27", hora="no fijada", mu=0, he=0, cu=0, hk=12,
  ent="Oaxaca", mun="San Antonio de la Cal", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; hora no fijada",
  title="OAXACA · SAN ANTONIO DE LA CAL — LA FISCALÍA ASEGURA UN TIGRE, SIETE VEHÍCULOS Y DROGA EN UN CATEO: DOS DETENIDOS",
  hecho="San Antonio de la Cal · cateo en una vivienda · <b>2 detenidos</b>, por titular (La Razón 2026/11/28: «Detienen a dos hombres tras asegurar un tigre, droga y siete vehículos en Oaxaca»; Página 3: «Fiscalía de Oaxaca asegura un tigre, siete vehículos, un ave exótica y droga en una vivienda de San Antonio de la Cal; hay dos detenidos») · boletín 3020 de la FGEO, título por buscador, no reconfirmado en la ronda 1 · viernes 27-NOV, por ruta de un solo medio (ABC Noticias 2026/11/27, no reconfirmado en la ronda 1); El Heraldo de México y La Razón 2026/11/28 · hora no fijada · " + AP + " · " + RET + " · (🟢 cateo y detención) · <b>7 vehículos</b>, un tigre, un ave exótica y marihuana, por titular · participación de Defensa, GN, Semar y Policía Estatal, " + RES + " · armas: no publicadas",
  panel="<b>2 detenidos</b>; 7 vehículos, droga y fauna", inst="FGEO, boletín 3020 (título no reconfirmado)", nac="El Heraldo de México · La Razón", conf="★★★☆☆",
  campo="día del 27 en una sola ruta no reconfirmada; boletín conocido solo por su título; hora no fijada", O=1, I=0, N=2, R=1, A=0,
  fechadas=["ABC Noticias (2026/11/27)", "El Heraldo de México (2026/11/28)", "La Razón (2026/11/28)"], estatus="Parcialmente corroborado", arm=None,
  desl="San Antonio de la Cal no figura en ediciones previas. Los tres medios replican el boletín: corroboración débil por construcción. Boletines 3018 (Santa Lucía del Camino) y 3019 (Miahuatlán): sin ruta, no se fichan. Identidades: no se reproducen."),
 dict(id="ARG-160-015", estado="MX-VER", region="Golfo", color="verde", impacto="mediano", fecha="2026-11-27", hora="no fijada", mu=0, he=0, cu=0, hk=12,
  ent="Veracruz", mun="Coatzacoalcos y Omealca", dia="PUBL. VIE 27-NOV, POR RUTA",
  fecha_txt="publicación viernes 27-nov, por ruta del boletín de la SSP; día de las acciones no fijado",
  title="VERACRUZ · COATZACOALCOS Y OMEALCA — FUERZAS DE SEGURIDAD LOCALIZAN A TRES PERSONAS",
  hecho="Coatzacoalcos y Omealca · <b>3 personas localizadas</b>, por título del boletín de la SSP de Veracruz (veracruz.gob.mx 2026/11/27: «Fuerzas de seguridad localizan a tres personas en Coatzacoalcos y Omealca»; cuerpo no leído) · dos víctimas de secuestro virtual en Coatzacoalcos y una persona privada de la libertad en Omealca, " + RES + " (🟢 rescate) · 3 detenidos por portación, 1 arma corta, 1 arma larga, cargadores y cartuchos, " + RES + ": " + CND + " · publicación viernes 27-NOV, por ruta (veracruz.gob.mx; Municipio Sur; Coatza Diario) · acciones del miércoles 25 y el jueves 26, " + RES + " (La Nigua): <code>POSIBLE EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code> · " + AP + " · " + RET,
  panel="<b>3 personas localizadas</b>; armas sin cifra citable", inst="SSP Veracruz (por título)", nac="—", conf="★★★☆☆",
  campo="boletín conocido solo por su título; detenidos y armas solo por resumen; día de las acciones no fijado", O=1, I=0, N=0, R=3, A=0,
  fechadas=["veracruz.gob.mx (2026/11/27)", "Municipio Sur (2026/11/27)", "Coatza Diario (2026/11/27)"], estatus="Parcialmente corroborado", arm=None, cual=True,
  desl="Omealca figura por ARG-116-001 (con su fe de erratas de ARGOS 117) y ARG-125-008 (agosto y septiembre): otros hechos. Tres detenidos por portación: en «no integrados» del módulo de armamento. Republicaciones del boletín: una fuente. Identidades: no se reproducen."),
 dict(id="ARG-160-016", estado="MX-JAL", region="Occidente", color="verde", impacto="mediano", fecha="2026-11-27", hora="no fijada", mu=0, he=0, cu=0, hk=12,
  ent="Jalisco", mun="Zapopan (aprehensión en Michoacán)", dia="PUBL. VIE 27-NOV, POR RUTA",
  fecha_txt="publicación viernes 27-nov, por ruta del comunicado; día de la aprehensión no fijado",
  title="JALISCO · ZAPOPAN — APREHENDEN EN MICHOACÁN A OTRO PRESUNTO IMPLICADO EN EL FEMINICIDIO DE UNA INFLUENCER",
  hecho="Zapopan · <b>1 aprehendido</b> en la col. Anexo San Rafael, Uruapan, Mich., por comunicado leído (FGE Jalisco, comunicado-2201-20261127) · orden de aprehensión del Juzgado Décimo Tercero de Control y Juicio Oral · colaboración Fiscalías de Jalisco y Michoacán y SSPC · feminicidio de 2025 · <b>suman 3 detenidos</b> por el caso, por titular (Línea Directa 2026-11-27) · publicación viernes 27-NOV, por ruta · día de la aprehensión no fijado · " + AP + " · " + RET + " · feminicidio anterior a la ventana (🟢 orden de aprehensión cumplimentada)",
  panel="<b>1 aprehendido</b> por un feminicidio", inst="FGE Jalisco, comunicado 2201", nac="El Financiero", conf="★★★★☆",
  campo="día de la aprehensión no fijado", I=1, N=1, R=2, A=0,
  fechadas=["El Financiero (2026/11/27)", "Línea Directa (2026-11-27)", "Informador (20261127)", "fiscalia.jalisco.gob.mx (20261127)"], estatus="Confirmado", arm=None,
  desl="El feminicidio, anterior a la ventana, no figura en ediciones previas («influencer»: sin coincidencia); las dos detenciones anteriores del caso no se ficharon. Identidades: no se reproducen."),
 dict(id="ARG-160-019", estado="MX-QUE", region="Centro", color="verde", impacto="grande", fecha="2026-11-28", hora="comunicado publicado a las 11:35; día de los cateos no fijado", mu=0, he=0, cu=0, hk=11,
  ent="Querétaro y Baja California", mun="Corregidora (El Pueblito) y Tijuana", dia="PUBL. SÁB 28-NOV 11:35",
  fecha_txt="comunicado del sábado 28-nov, 11:35 (gob.mx/sspc); día de los cateos no fijado",
  title="QUERÉTARO Y BAJA CALIFORNIA — MARINA, SSPC Y FGR DETIENEN A CUATRO INTEGRANTES DE UNA RED DE TRÁFICO DE PERSONAS",
  hecho="Corregidora (El Pueblito), Qro., y Tijuana, BC · <b>4 detenidos</b>, por comunicado leído (SSPC, gob.mx/sspc, 28-nov 11:35: «En Querétaro y Baja California, Marina, SSPC y FGR detienen a cuatro integrantes de una organización dedicada al tráfico de personas») · una mujer señalada como líder, con antecedente por trata en EU (2012) · 3 hombres en Tijuana, uno de nacionalidad china · cateos · dinero en efectivo, celulares, tarjetas SIM, pasaportes brasileños y documentación (🟢 detención)",
  panel="<b>4 detenidos</b> de una red de tráfico de personas", inst="SSPC, comunicado del 28-nov", nac="—", conf="★★★☆☆",
  campo="fuente institucional única; día de los cateos no fijado", I=1, N=0, R=0, A=0,
  fechadas=["gob.mx/sspc (2026-11-28 11:35)"], estatus="Confirmado", arm=None,
  desl="Primera publicación localizada: el comunicado. Corregidora figura por otros hechos (ataque de Corregidora, sentencia de un adolescente, 25-nov): no relacionados. Identidades: no se reproducen."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
F = {
 "001": dict(tipo="homicidio", lug="Acceso del residencial Pontevedra, sector Isla Musala, Culiacán", cuando="Vie 27-nov · ~18:50 o ~22:00 (resumen)", vic="1 hombre, <b>regidor del PVEM</b> del Ayuntamiento de Culiacán · <b>muerto</b>", agr="Hombres armados no identificados · <b>0 detenidos</b>", modus="Ataque a balazos dentro de su vehículo al llegar a su domicilio", armas="Arma de fuego; calibre no publicado", aut="Fiscalía de Sinaloa (investiga)", rsv="hora por resumen"),
 "002": dict(tipo="autoridad", lug="Inmediaciones del poblado El Tiro, Mazatlán", cuando="Vie 27-nov · mañana (resumen)", vic="Policías municipales del Grupo de Operaciones Especiales · <b>ilesos</b>", agr="Civiles armados en camioneta · <b>4 abatidos</b> · 0 detenidos", modus="El grupo armado <b>ataca a la unidad policial</b>; la policía repele", armas="Armas largas y municiones aseguradas, <b>sin cifra</b>; vehículo de los agresores", aut="Policía Municipal de Mazatlán · SSP Sinaloa (resumen)", rsv="hora por resumen; SSP citada por medios"),
 "003": dict(tipo="homicidio", lug="Negocio de comida en Chaparaco, Zamora (Zamora–Jacona o Zamora–Tangancícuaro)", cuando="Vie 27-nov · ~09:45 (resumen)", vic="<b>2 hombres</b> adultos que desayunaban · <b>muertos</b>", agr="Sujetos armados; huyeron en camioneta (resumen) · <b>0 detenidos</b>", modus="Irrupción y disparos directos contra los comensales", armas="Casquillos 9 mm (resumen)", aut="Policía Municipal y Guardia Nacional (resumen) · Fiscalía (investiga)", rsv="hora y ubicación por resumen"),
 "004": dict(tipo="hallazgo", lug="Callejón junto al panteón de Los Corazones, Tapanatepec, Oax. — límite con Chiapas", cuando="Hallazgo vie 27-nov · hora no fijada", vic="<b>3</b>: hombre de 61 años, <b>director o exdirector de Protección Civil de Cintalapa</b>, y dos mujeres de 18 y 31 años (resumen)", agr="No identificados · <b>narcomensaje</b> en el lugar (titular) · 0 detenidos", modus="Privados de la libertad el 20 o 21-nov en el tramo Cintalapa–Tuxtla; cuerpos abandonados con manos atadas (resumen)", armas="Disparos de arma de fuego (resumen)", aut="Fiscalías de Oaxaca y Chiapas", rsv="día y hora por resumen; cargo contradicho"),
 "005": dict(tipo="homicidio", lug="Puesto de flores, carretera Internacional, Mazatlán", cuando="Vie 27-nov · ~16:50 (resumen)", vic="2 hombres: <b>1 muerto</b>, <b>1 herido</b>", agr="No identificados · 0 detenidos", modus="Ataque armado contra el puesto", armas="Arma de fuego", aut="—", rsv="hora y punto exacto por resumen"),
 "006": dict(tipo="homicidio", lug="Col. Benito Juárez, Mazatlán (colonia por notas sin día)", cuando="Vie 27-nov · hora no fijada", vic="Un hombre (<b>muerto</b>) y su madre (<b>herida</b>)", agr="No identificados · 0 detenidos", modus="Ataque a balazos", armas="Arma de fuego", aut="—", rsv="posible duplicidad con ARG-159-001"),
 "007": dict(tipo="homicidio", lug="Taquería de la col. Shimizú y una parada de camión, Mazatlán", cuando="Noche del vie 27 (resumen)", vic="<b>1 hombre muerto</b>; <b>2 hombres heridos</b>", agr="No identificados · 0 detenidos", modus="Dos ataques a balazos separados", armas="Arma de fuego", aut="—", rsv="fuente única para el saldo"),
 "008": dict(tipo="agresion", lug="Gimnasio en Hacienda del Seminario, Mazatlán", cuando="Vie 27-nov · ~21:00 (resumen)", vic="1 hombre, <b>excandidato del PRI a diputado</b> · <b>herido</b>", agr="No identificados · 0 detenidos", modus="Ataque a balazos dentro del gimnasio", armas="Arma de fuego", aut="—", rsv="hora por resumen"),
 "009": dict(tipo="autoridad", lug="Sector Montebello, Culiacán", cuando="Vie 27-nov · mañana (resumen)", vic="Policías de Investigación (Delitos Patrimoniales) · <b>ilesos</b>", agr="1 hombre, <b>exagente de tránsito</b> o expolicía municipal · herido y detenido (ARG-160-012)", modus="Dispara contra los agentes; persecución de ~4 km (resumen)", armas="Arma abandonada, sin descripción", aut="Fiscalía de Sinaloa (resumen)", rsv="hora por resumen"),
 "010": dict(tipo="homicidio", lug="Estacionamiento de la plaza Paseo MS, carretera Silao–Irapuato", cuando="Vie 27-nov · ~22:25 (resumen)", vic="1 hombre · <b>murió en el hospital</b>; en identificación", agr="No identificados · 0 detenidos", modus="Ataque a balazos en el estacionamiento", armas="Arma de fuego", aut="Fiscalía de Guanajuato (citada por el medio)", rsv="fuente única"),
 "011": dict(tipo="homicidio", lug="Domicilio al sur de Hermosillo (col. Palo Verde, resumen)", cuando="Sáb 28-nov · mañana (resumen)", vic="1 hombre · <b>muerto</b>", agr="No localizados · 0 detenidos", modus="Ataque a balazos en el domicilio", armas="Arma de fuego", aut="—", rsv="fuente única"),
 "012": dict(tipo="detencion", lug="Montebello, Culiacán", cuando="Vie 27-nov", vic="—", agr="<b>1 detenido</b>, agresor de ARG-160-009, herido", modus="Detención tras persecución", armas="Arma abandonada, sin descripción", aut="Policía de Investigación, Fiscalía de Sinaloa (resumen)", rsv="día por la nota del hecho asociado"),
 "013": dict(tipo="detencion", lug="Casa asegurada por la FGJES, Hermosillo", cuando="Publicación sáb 28-nov", vic="—", agr="<b>3 hombres armados detenidos</b> (titular de medio)", modus="Irrumpieron en una casa sellada por la Fiscalía", armas="Armas sin cifra; 2 pistolas 9 mm y 33 cartuchos (resumen) · 65 envoltorios de droga", aut="AMIC (FGJES)", rsv="cifra de detenidos de medio"),
 "014": dict(tipo="detencion", lug="Vivienda en San Antonio de la Cal, Oax.", cuando="Vie 27-nov (una ruta)", vic="—", agr="<b>2 detenidos</b>", modus="Cateo", armas="No publicadas · tigre, ave exótica, marihuana y <b>7 vehículos</b>", aut="FGEO con Defensa, GN, Semar y Policía Estatal (resumen)", rsv="día por una sola ruta"),
 "015": dict(tipo="rescate", lug="Coatzacoalcos y Omealca, Ver.", cuando="Publicación vie 27-nov (acciones posiblemente del 25-26)", vic="<b>3 personas localizadas</b>: 2 víctimas de secuestro virtual y 1 privada de la libertad (resumen)", agr="3 detenidos por portación (resumen)", modus="Operativos de búsqueda y localización", armas="1 corta, 1 larga, cargadores y cartuchos sin cifra (resumen)", aut="SSP Veracruz", rsv="contenido por resumen; posible evento anterior"),
 "016": dict(tipo="detencion", lug="Col. Anexo San Rafael, Uruapan, Mich. (aprehensión) · feminicidio en Zapopan, 2025", cuando="Publicación vie 27-nov", vic="Mujer influencer, víctima de feminicidio mientras grababa para sus redes (2025)", agr="<b>1 aprehendido</b> con participación «antes, durante y después» (FGE) · 3 detenidos en el caso", modus="Orden de aprehensión cumplimentada; colaboración Jalisco–Michoacán–SSPC", armas="—", aut="Fiscalía de Jalisco, Dirección de Órdenes de Aprehensión", rsv="día de la aprehensión no fijado"),
 "017": dict(tipo="homicidio", lug="Bar del sector de la Marina, Mazatlán (zona turística)", cuando="Sáb 28-nov · ~00:15 o ~00:30 (resumen)", vic="1 joven de 20 años · <b>muerto</b>", agr="No identificados · 0 detenidos", modus="Ataque a balazos dentro del centro nocturno", armas="Arma de fuego", aut="—", rsv="hora por resumen"),
 "018": dict(tipo="agresion", lug="Afuera de unos departamentos, fracc. Los Ángeles, Culiacán", cuando="Noche del 27 o madrugada del 28 (resumen)", vic="<b>2 hombres heridos</b>, estado no informado", agr="No identificados · 0 detenidos", modus="Disparos mientras platicaban en la calle (titular)", armas="Arma de fuego", aut="—", rsv="hora por resumen"),
 "019": dict(tipo="detencion", lug="El Pueblito, Corregidora, Qro., y Tijuana, BC", cuando="Comunicado sáb 28-nov · 11:35", vic="Migrantes captados en São Raimundo das Mangabeiras, Brasil", agr="<b>4 detenidos</b>: mujer señalada como líder (antecedente por trata en EU, 2012) y 3 hombres, uno chino", modus="Red transnacional: traslado Brasil–México–EU con documentos falsos, previo pago", armas="No publicadas · efectivo, celulares, SIM, pasaportes brasileños", aut="Marina, SSPC y FGR (cateos)", rsv="día de los cateos no fijado"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

SEN = [
 dict(id="ARG-160-SEN-001", fis="FGE Jalisco · comunicado 2196 (27-nov, leído)", ent="Jalisco · Tlajomulco (col. San Sebastián)", delito="Homicidio calificado de un adolescente de 15 años y homicidio calificado en grado de tentativa; ataque con cuchillo (30-oct-2023)", n=1, pena="20 años", multa="no informada", rep="$579,684", tipo="Procedimiento abreviado", firme="no informada"),
 dict(id="ARG-160-SEN-002", fis="FGE Jalisco · comunicado 2202 (28-nov, leído)", ent="Jalisco · Zapopan (col. Los Pinos)", delito="Homicidio calificado con ventaja de un repartidor (9-jul-2019, pistola .45); uno también por robo calificado con arma de fuego (29-jun-2019)", n=2, pena="20 años y 20 años 3 días", multa="$2,535 (robo)", rep="$508,919 + $75,000", tipo="Juicio oral", firme="no informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (2, 3)

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []
for r in R:
    r["color"] = "rec"; r["impacto"] = "grande" if r["col_orig"] == "rojo" else "mediano"

# ---------------------------------------------------------------- ARMAMENTO (solo hechos propios)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
BF26 = "gob.mx/sspc, «El Gabinete de Seguridad del Gobierno de México informa acciones relevantes del 26 de noviembre de 2026», publicado el 27-nov 08:59 (leído)"
ARM = [
 dict(id="ARG-160-ARM-001", estado="MX-BCN", region="Noroeste", color="verde", ent="Baja California", mun="San Quintín (San Ignacito)", fecha="2026-11-26", hora="no publicada", fecha_txt="26-nov · <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>",
  c=[0, 0, 0, 0, 1103, 49, 0, 0, 0, 0], corp="Ejército (recorridos)", conf="Medio", nota="fuente oficial única; 4 chalecos, 8 placas balísticas, 2 vehículos", integra=True, ficha="ARG-160-ARM-001", fuentes=[BF26]),
 dict(id="ARG-160-ARM-002", estado="MX-JAL", region="Occidente", color="verde", ent="Jalisco", mun="Ocotlán", fecha="2026-11-26", hora="no publicada", fecha_txt="26-nov · <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>",
  c=[1, 1, 0, 0, 0, 0, 0, 0, 0, 1], nd=[4], corp="FGR, SSPC y Marina (3 cateos)", conf="Medio", nota="fuente oficial única; «una caja de cartuchos» sin cifra; dron, 6 vehículos, efectivo", integra=True, ficha="ARG-160-ARM-002", fuentes=[BF26]),
 dict(id="ARG-160-ARM-003", estado="MX-QUE", region="Centro", color="verde", ent="Querétaro", mun="Querétaro (Centro y Jardines de la Corregidora)", fecha="2026-11-26", hora="no publicada", fecha_txt="26-nov · <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>",
  c=[0, 1, 0, 0, 12, 0, 0, 0, 0, 4], corp="GN, Ejército, Fiscalía, policías estatal y municipal (2 cateos)", conf="Medio", nota="fuente oficial única; 4 kg de metanfetamina", integra=True, ficha="ARG-160-ARM-003", fuentes=[BF26]),
 dict(id="ARG-160-ARM-004", estado="MX-SIN", region="Noroeste", color="verde", ent="Sinaloa", mun="Escuinapa (Ojo de Agua de Palmillas)", fecha="2026-11-26", hora="no publicada", fecha_txt="26-nov · <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>",
  c=[0, 0, 0, 0, 942, 2, 0, 0, 0, 0], corp="Marina (2 campamentos inhabilitados)", conf="Medio", nota="fuente oficial única; 2 placas balísticas", integra=True, ficha="ARG-160-ARM-004", fuentes=[BF26]),
 dict(id="ARG-160-ARM-005", estado="MX-JAL", region="Occidente", color="verde", ent="Jalisco", mun="Chapala", fecha="2026-11-26", hora="no publicada", fecha_txt="26-nov · <code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code> con ARG-158-016 (Ajijic)",
  c=[0, 6, 0, 2, 1507, 73, 10, 0, 0, 0], corp="FGR y SSPC (cateo)", conf="Medio", nota="2 lanzagranadas en «especial»; equipo táctico, 2 vehículos", integra=False, ficha="ARG-160-ARM-005", fuentes=[BF26]),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("ARG-160-013", "Sonora", "Hermosillo", "2 pistolas 9 mm · 33 cartuchos · 3 detenidos", "El Imparcial, Proyecto Puente y Tribuna (2026/11/28); cifras de armas por resumen"),
 ("ARG-160-015", "Veracruz", "Coatzacoalcos y Omealca", "1 arma corta · 1 arma larga · cargadores y cartuchos sin cifra · 3 detenidos", "boletín de la SSP (título) y republicadores 2026/11/27; cifras por resumen"),
 ("ARG-160-002", "Sinaloa", "Mazatlán, El Tiro", "armas largas y municiones, sin cifra", "SSP citada por medios (resumen)"),
]

TOT = [sum(a["c"][i] for a in ARM if a["integra"]) for i in range(10)]
ARMAS = TOT[0] + TOT[1] + TOT[2] + TOT[3]
ND = [True] * 10 if not any(a["integra"] for a in ARM) else [all(i in a.get("nd", []) for a in ARM if a["integra"]) for i in range(10)]
def tv(i, f=str): return "n/d" if ND[i] else f(TOT[i])
cnt = {k: sum(1 for e in E if e["color"] == k) for k in ("rojo", "amarillo", "verde")}
cnt_rec = {k: sum(1 for r in R if r["col_orig"] == k) for k in ("rojo", "amarillo", "verde")}
ENT = sorted(set(e["estado"] for e in E))
MU = sum(e["mu"] for e in E); HE = sum(e["he"] for e in E); CU = sum(e["cu"] for e in E)
NFR = sum(1 for e in E if "FRONTERA DE VENTANA" in e["hecho"])
NAP = sum(1 for e in E if "DÍA DE APERTURA" in e["hecho"])
NRET = sum(1 for e in E if "SE RETIRA DE ESTE TOTAL" in e["hecho"])
HORAS = 32 + 54 / 60
DENS = f"{len(E) / HORAS:.2f}".replace(".", ",")
RPH = f"{cnt['rojo'] / HORAS:.2f}".replace(".", ",")
ENT_ROJO = sorted(set(e["estado"] for e in E if e["color"] == "rojo"))
RREG = {g: sum(1 for e in E if e["color"] == "rojo" and e["region"] == g) for g in ("Noroeste", "Noreste", "Occidente", "Centro", "Golfo", "Sureste")}
MAZ = sum(1 for e in E if e["color"] == "amarillo" and e["mun"].startswith("Mazatlán"))
assert TOT == [1, 2, 0, 0, 2057, 51, 0, 0, 0, 5] and ARMAS == 3, (TOT, ND)
assert cnt == {"rojo": 4, "amarillo": 9, "verde": 6}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (9, 7, 3), (MU, HE, CU)
assert DENS == "0,58" and RPH == "0,12", (DENS, RPH)
assert (NAP, NFR, NRET) == (14, 3, 14), (NAP, NFR, NRET)
assert len(ENT) == 8 and len(ENT_ROJO) == 3, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 2, "Noreste": 0, "Occidente": 1, "Centro": 0, "Golfo": 0, "Sureste": 1}, RREG
assert MAZ == 5, MAZ
assert sorted(e["id"] for e in E) == [f"ARG-160-{i+1:03d}" for i in range(len(E))]
for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] == "★★☆☆☆"), x["id"]
    assert "2026-11-27" <= x["fecha"] <= "2026-11-28", x["id"]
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
    if "SE RETIRA DE ESTE TOTAL" in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 08:03 del 27, pasa a ARGOS 159")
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
head = head.replace("<title>ARGOS 159 — Reporte Nacional de Seguridad — 2026-11-27</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA SSP DE SINALOA EL PARTE DEL ATAQUE A POLICÍAS MUNICIPALES EN EL TIRO, MAZATLÁN: HORA OFICIAL E INVENTARIO DE LO ASEGURADO</b> (ARG-160-002).
      <br><b>2. SOLICITE A LA FISCALÍA DE SINALOA LA LÍNEA DE INVESTIGACIÓN DEL HOMICIDIO DEL REGIDOR DE CULIACÁN Y VALORE CON EL AYUNTAMIENTO MEDIDAS DE PROTECCIÓN PARA EL CABILDO</b> (ARG-160-001).
      <br><b>3. SOLICITE A LAS FISCALÍAS DE OAXACA Y CHIAPAS LA HORA DEL HALLAZGO DE TAPANATEPEC, LA CAUSA DE MUERTE Y EL PUNTO DE LA PRIVACIÓN DE LA LIBERTAD</b> (ARG-160-004).
      <br><b>4. SOLICITE A LA FISCALÍA DE MICHOACÁN LA UBICACIÓN EXACTA DEL NEGOCIO DE CHAPARACO, LA HORA DEL ATAQUE Y EL CALIBRE DE LOS CASQUILLOS</b> (ARG-160-003).
      <br><b>5. SOLICITE A LA FISCALÍA DE JALISCO Y A LA FGR LOS COMUNICADOS ÍNTEGROS DE LAS CONDENAS DE TLAJOMULCO Y CANCÚN PARA SU INTEGRACIÓN AL CONTEO</b> (página de sentencias).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-11-27", "2026-11-28")}
assert DIA == {"2026-11-27": 14, "2026-11-28": 5}, DIA
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "homicidio, autoridad, cuerpos"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "homicidio único, agresiones"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "detenciones, rescates"),
 ptile("muertos", "Muertos por agresión", MU, "abatidos, fuera"),
 ptile("heridos", "Heridos", HE, "cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "sin causa oficial"),
 ptile("armas", "Armas aseguradas", ARMAS, f"{fmt(TOT[4])} cartuchos · {TOT[5]} cargadores"),
 ptile("detenidos", "Detenidos en aseguramiento", TOT[9], "boletín federal"),
 ptile("sentencia", "Sentencias", NSEN, f"{NPERS} personas · Jalisco"),
 ptile("recup", "Recuperaciones", len(R), "ventana de 159"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>27-nov 08:03 → 28-nov 16:57 CDMX</b> (<b>{DUR}</b>) · vie 27 (desde 08:03; 15 h 57) · sáb 28 (hasta 16:57; 16 h 57) · <b>{len(E)} hechos propios</b> en <b>{len(ENT)} entidades</b> ·
    <b>densidad {DENS} hechos/hora</b> · por fecha asignada: vie 27 <b>{DIA["2026-11-27"]}</b> · sáb 28 <b>{DIA["2026-11-28"]}</b>; duración, densidad y reparto, <b>cálculo propio</b> · <b>ninguna recuperación de la ventana de ARGOS 159</b>
  </p>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Entidad · Municipio</th><th>Hecho</th><th>Nivel de riesgo</th><th>Fuente institucional</th><th>Fuente nacional</th><th>Confianza</th><th>ARG-ID</th></tr></thead>
    <tbody>
{rows_own}
    </tbody>
  </table></div>

  <div class="section-head" style="margin-top:10px;">TOTALES DEL CORTE — CÁLCULO PROPIO DE ARGOS</div>
  <p class="muted-note" style="margin:0 0 6px 0;">
    <code>NINGUNA AUTORIDAD PUBLICÓ UN AGREGADO NACIONAL DE ESTA VENTANA.</code>
  </p>
  <div class="conteo">
{ptiles}
  </div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <b>Armamento</b>: {ARMAS} armas, {fmt(TOT[4])} cartuchos, {TOT[5]} cargadores y {TOT[9]} detenidos del boletín federal del 26, publicado el 27 a las 08:59: <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>; detalle en la página de armamento · <b>muertos por agresión</b>: {MU}, cálculo propio (agresores abatidos en El Tiro, fuera) · <b>heridos</b>: {HE}, cálculo propio · <b>cuerpos</b>: {CU} (Tapanatepec, causa de muerte no informada por autoridad) · Sinaloa concentra {sum(1 for e in E if e["estado"] == "MX-SIN")} de los {len(E)} hechos (cálculo propio) · <b>marcas</b>: {NAP} <code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code> · {NFR} <code>FRONTERA DE VENTANA — HORA NO FIJADA</code> · <b>{NRET} cláusulas de retiro</b>; ningún rojo con hora fijada por titular (detalle en cada ficha).
    <br><code>BALANCES, NO SE INTEGRAN</code>: Mazatlán, «Siete muertos y seis heridos dejan hechos violentos» (Meganoticias: 1 herido y 2 hechos sin identificar frente a las fichas) y «Cinco ataques armados…» (Sinaloahoy) · Guanajuato, «Jornada violenta… deja siete muertos» (Latinus 2026/11/27) · Chihuahua, «Cerró estado el viernes con tres homicidios» (Tiempo) · Tabasco, informe semanal del 23 al 26-nov (Diario de Tabasco 2026/11/27).
    <br><b>Vistos, fuera de totales</b>: Juan José Ríos y Mocorito, Sin., dos y dos cuerpos junto a la México 15, día {RES} (UnoTV, sin fecha en la ruta) · Tijuana, col. Primer Ayuntamiento, hombre asesinado y vivienda quemada, madrugada del 27 {RES}: ventana probable de 159 · Chihuahua, ejido Sacramento, noche del 26 (El Diario de Chihuahua 2026/nov/28): ventana de 159 · † Poza Rica, Ver., taxista asesinado: ahora con ruta del 27 (Formato Siete y Diario Gráfico 2026/11/27), deja de ser fuente única; noche del 26 {RES}: ventana de 159, 🟡, no se recupera · Guanajuato, sin ruta propia: Apaseo el Grande (pareja de adultos mayores, muerte «días antes»), Valle de Santiago, Purísima del Rincón, León e Irapuato (los marcados † ya eran vistos) · Puebla: «Los Toscano», 5 detenidos en el Mercado Morelos, día {RES}; «Los Gavilanes», 10 detenidos y 5 policías heridos en Guadalupe Victoria, sin fecha · Chilpancingo, sargento en retiro herido, y Oaxaca de Juárez, puente Valerio Trujano, 1 muerto y 1 herida: sin fecha en la ruta · † Reynosa, estación Anzaldúas, restos óseos: sigue sin día por ruta (vistos de 158 y 159) · Huimanguillo, Tab., restos y dos ejecutados: misma secuencia publicada meses antes, descartado.
    <br><code>FE DE ERRATAS — ARGOS 159</code>: <b>Zinapécuaro (ARG-159-002)</b>: <b>3 heridos</b>, por titulares con ruta del 27 (Media News: «Ataque armado contra vehículos en Zinapécuaro deja un niño muerto y tres heridos»; Herqles: «Una emboscada en Michoacán mata a un niño de 5 años e hiere a tres»; Potosinoticias), frente a 2 (Meganoticias, sin fecha en la ruta): se cuentan 3; Contramuro sitúa el ataque el miércoles 25 {RES}: reserva de fecha · <b>efecto</b> (cálculo propio): <b>ARGOS 159</b>: 5 hechos · 2 🔴 · 2 🟡 · 1 🟢 · 2 recuperaciones · 7 muertos por agresión · <b>3 heridos</b> · 0 cuerpos · 3 entidades · <b>Tamazula (ARG-159-003)</b>: cifras confirmadas por comunicado de la SSPC del 26-nov 15:31 (leído): <b>4 armas largas, 8 cargadores, 260 cartuchos y 6 chalecos</b>, 4 detenidos entre ellos un menor, cerca del poblado Cupia · <b>armamento de ARGOS 159</b> (cálculo propio): 4 largas · 260 cartuchos · 8 cargadores · 4 detenidos.
    <br><b>Seguimiento, fuera del semáforo</b>: <b>Cerro del Cuatro (ARG-158-004)</b>: «van 4 cuerpos localizados», por titular (El Informador 20261126); 5 {RES}; ningún lote nuevo en la ventana · <b>Texhuacán (ARG-151-001)</b>: sin orden por homicidio (Plumas Libres 2026/11/25) · <b>Pueblo Nuevo (ARG-156-004)</b>: día fijado por ruta del 20 (Proceso; Diario de Yucatán).
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-160-{i:03d}"]) for i in (1, 2, 3, 4))
co2 = "\n".join(ficha(byid[f"ARG-160-{i:03d}"]) for i in (5, 6, 7, 17, 8, 9, 18, 10, 11))
co3 = "\n".join(ficha(byid[f"ARG-160-{i:03d}"]) for i in (12, 13, 14, 15, 16, 19))
assert sorted(re.findall(r'id="(ARG-160-0\d\d)"', co1 + co2 + co3)) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
NDR = "solo por resumen: <b>cantidad no determinada</b>"
tiles = "\n".join([
 tile(0, "Armas cortas", tv(0), "Ocotlán"),
 tile(1, "Armas largas", tv(1), "Ocotlán · Querétaro"),
 tile(2, "Sin categoría", tv(2), "—"),
 tile(3, "Cartuchos", tv(4, fmt), "San Quintín · Escuinapa · Querétaro; más una caja sin cifra"),
 tile(4, "Cargadores", tv(5), "San Quintín · Escuinapa"),
 tile(5, "Granadas", tv(6), "Chapala: 10, no integradas (posible duplicidad)"),
 tile(6, "AEI", tv(7), "ninguno publicado"),
 tile(7, "Explosivos", tv(8), "ninguno publicado"),
 tile(8, "Armamento especial", tv(3), "Chapala: 2 lanzagranadas, no integradas"),
 tile(9, "Detenidos", tv(9), "Ocotlán 1 · Querétaro 4"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama.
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
    return f'      <tr id="{a["id"]}"{st}><td><code>{a["id"]}</code></td><td>{a["ent"]}</td><td>{a["mun"]}</td><td>{a["fecha_txt"]}</td>{cells}<td>{det}</td><td>{a["corp"]}</td><td><b>{a["conf"]}</b><br><span class="muted-note">{a["nota"]}</span></td></tr>'

medrows = "\n".join(f'      <tr><td><a href="#{m[0]}"><code>{m[0]}</code></a></td><td><b>{m[1]}</b><br>{m[2]}</td><td>{m[3]}</td><td><span class="muted-note">{m[4]}</span></td></tr>' for m in MED)
armrows = "\n".join(armrow(a) for a in ARM) or '      <tr style="opacity:.72;"><td colspan="16"><code>SIN ARMAMENTO INTEGRABLE EN LA VENTANA</code> (23 entidades por dominio; 9 <code>NO REVISADA</code>) · ningún aseguramiento de la ventana con día fijado y cantidad publicada por titular o por autoridad</td></tr>'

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
    <b>Fuente</b>: boletín del Gabinete de Seguridad del 26-nov, <b>leído en gob.mx/sspc</b> (publicado el 27 a las 08:59): <code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code> · <b>Lectura regional</b> (cálculo propio): Noroeste 2,045 cartuchos y 51 cargadores (San Quintín, Escuinapa) · Occidente 2 armas, 1 detenido (Ocotlán) · Centro 1 arma larga, 12 cartuchos, 4 detenidos (Querétaro).
  </p>
  <div class="section-head" style="margin-top:10px;">REPORTADO POR MEDIOS — NO SE SUMA AL TOTAL</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Ficha</th><th>Entidad · Municipio</th><th>Cifra publicada</th><th>Quién la publica</th></tr></thead>
    <tbody>
{medrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <br><b>BOLETÍN FEDERAL</b>: __FED17__ · un agregado no fija la hora de cada acción.
    <br><code>NO INTEGRADOS</code>: <b>ARG-160-ARM-005 Chapala</b>: posible duplicidad con ARG-158-016 (Ajijic) · <b>ARG-160-012 Culiacán</b>: arma abandonada, sin descripción · <b>ARG-159-003 Tamazula</b>: cifras confirmadas por comunicado de la SSPC del 26 (ver fe de erratas en el panorama) · <b>Peribán–Jilotlán, 25 y 26-nov</b>: fuera de ventana; posible duplicidad con ARG-158-013 · Tabasco, informe semanal del 23 al 26-nov: agregado.
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
sent = f'''  <div class="conteo">
    <div class="tile">{svg("sentencia", 22)}<span class="lbl">Sentencias condenatorias</span><span class="num">{NSEN}</span><span class="sub">1 abreviado · 1 juicio oral</span></div>
    <div class="tile">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">homicidio calificado</span></div>
    <div class="tile">{svg("cuando", 22)}<span class="lbl">Pena acumulada</span><span class="num">60 años 3 días</span><span class="sub">cálculo propio, 3 personas</span></div>
    <div class="tile">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">$1,163,603</span><span class="sub">cálculo propio</span></div>
    <div class="tile">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">1</span><span class="sub">Jalisco</span></div>
  </div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
''' + f'''  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Quintana Roo</b><br>Cancún</td><td>Portación de arma de fuego; comunicado FGR DPE/5420/2026, 27-nov-2026, por fragmento del listado de <code>fgr.org.mx</code></td><td>4 años, por fragmento del listado</td><td>FGR</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · sin URL propia · año del listado a verificar · sin dos campos individualizadores · {AP}</td><td>No confirmado</td></tr>
      <tr><td><b>Quintana Roo</b><br>Playa del Carmen y Tulum</td><td>Portación de arma de uso exclusivo; dos casos (Noticaribe 2026/11/27: «Cuatro años de prisión por portar arma de uso exclusivo de las Fuerzas Armadas en Playa del Carmen»; «Condenan a cuatro años de prisión a hombre por portar arma de uso exclusivo del Ejército en Tulum»)</td><td>4 años cada uno, por titular</td><td>No nombrada en el titular</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · solo medio · relación con el comunicado de Cancún no acreditada</td><td>Bajo</td></tr>
      <tr><td><b>Sonora</b><br>Cajeme</td><td>Siete detenidos con fusiles; condenas de 14 a 17 años (NX Noticias: «FGR obtiene condenas contra siete hombres detenidos con fusiles en Sonora»; sin fecha en la ruta)</td><td>Hasta 17 años, por titular</td><td>FGR {RES}</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · fuente periodística única · fecha no fijada</td><td>Bajo</td></tr>
      <tr><td><b>Tamaulipas</b><br>Reynosa · <b>candidato de ARGOS 159, segunda edición</b></td><td>Desaparición cometida por particulares y homicidio calificado de un empresario (Hoy Tamaulipas, El Mañana, Milenio; sin fecha en la ruta); boletín FGJE-476-2026 {RES}</td><td>125 años a cada uno de dos sentenciados, por titular</td><td>FGJE Tamaulipas</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · sin URL propia del boletín · día de publicación no fijado · <b>si llega a ARGOS 161 sin boletín, se retira</b></td><td>Bajo</td></tr>
      <tr><td colspan="6"><b>Fuera de ventana</b>: FGR 846/26 (26-nov; más de 177 años; Puente Grande) · Jiquipilco, Edomex, 181 años (publicado el 26; sin boletín de la FGJEM) · Campeche, 39 años (PorEsto 2026/11/26; sentencia del 25 {RES}) · Tabasco, boletines 5119 a 5127 (17 y 18-nov) · Mayatecún II, Champotón, 66 años (PorEsto 2026/11/6). <b>Retirado de candidatos</b>: Chihuahua, 16 años y 8 meses por homicidio (tercera edición; publicado el 25-nov: La Opción, Al Instante y El Bordo 20261125; sin boletín identificable).</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, por búsqueda dirigida a <code>fgr.org.mx</code> (portada y listados; contenido {RES}); comunicado DPE/5420/2026 del 27-nov listado en portada</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>20 de 32</b>, por búsqueda dirigida que devolvió páginas del dominio; acceso directo: 0 · BC, BCS, Chih, Dgo · NL · Jal, Col, Nay, Ags, Gto, Mich · Edomex, Pue · Ver, Tab · Gro, Oax, Chis, Yuc, QRoo</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Jalisco, comunicados 2196 y 2202, <b>leídos en el portal</b></td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>19</b> fiscalías estatales (búsqueda hecha antes de abrir el acceso a los portales)</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code></td><td><b>0</b></td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>12</b>: Son (dominio sin páginas), Sin · Coah, Tamps, SLP, Zac · CDMX, Mor, Tlax, Hgo, Qro · Camp (dominio no localizado, séptima edición)</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td><b>Fuentes con error de acceso</b>: bloqueo de egreso: <code>curl</code> a <code>www.gob.mx/fgr</code>, 28-nov 16:57: código <code>000</code>; <b>acceso abierto el 29-nov</b> (gob.mx, FGR, Gabinete y 41 portales estatales en la red del entorno): Jalisco y gob.mx/sspc leídos directamente · sin páginas: <code>fiscalia.sonora.gob.mx</code>, <code>ssp.guerrero.gob.mx</code>, <code>tabasco.gob.mx</code>, dominio de la FGE de Campeche</td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: <b>consulta propia</b> en 18 entidades; solo consulta amplia en 14 —BC, BCS, Son, Chih, Dgo · Jal, Col, Ags · Qro · Gro, Oax, Chis, Yuc, QRoo— · <b>armamento: 23 de 32 por dominio oficial</b>, todas <code>SIN RESULTADO INDEXADO EN VENTANA</code> salvo el boletín de la SSP de Veracruz del 27 (por título) · <code>NO REVISADA</code> (9): Son, Chih · Mor, Tlax, Hgo · Tab · Gro, Oax, QRoo</td></tr>
      <tr><td><b>Boletín federal</b></td><td>__FED17C__ · Defensa: último indexado, 14-nov · Guardia Nacional: sin aseguramientos de la ventana indexados · Semar: comunicados locales de noviembre (27-nov, {RES})</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b> en esta edición; con el acceso abierto, el techo de política se levanta desde ARGOS 161</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Alto impacto</b>: {cnt["rojo"]} eventos en {len(ENT_ROJO)} entidades (ARG-160-001 a -004); {RPH} rojos por hora (cálculo propio).
      <br><b>2.</b> <b>Rojos por región</b>: Noroeste {RREG["Noroeste"]} · Occidente {RREG["Occidente"]} · Sureste {RREG["Sureste"]} · Noreste, Centro y Golfo 0 (cálculo propio).
      <br><b>3.</b> <b>Violencia operativa</b>: {cnt["amarillo"]} eventos, {MAZ} de ellos en Mazatlán; ninguna baja de las fuerzas de seguridad.
      <br><b>4.</b> <b>Respuesta institucional</b>: {cnt["verde"]} acciones; {ARMAS} armas y {fmt(TOT[4])} cartuchos del boletín federal del 26; {NSEN} sentencias por homicidio en Jalisco ({NPERS} personas).
      <br><b>5.</b> <code>TOTALES NO COMPARABLES SIN MÁS CON LOS DE OTRAS EDICIONES: VENTANA DE 32 H 54 MIN FRENTE A 18 H 19 MIN DE ARGOS 159; CATORCE HECHOS DEL DÍA DE APERTURA SIN HORA POR TITULAR. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. DOS CORPORACIONES AGREDIDAS EN SINALOA EN UN MISMO DÍA</b> (ARG-160-002 y -009): policía municipal en El Tiro y policías de Investigación en Culiacán, dos días después de Navolato (ARG-159-REC-002); vínculo no acreditado. Línea: <b>vigilar la exposición de unidades municipales en los accesos rurales del norte de Mazatlán</b>.
      <br><b>2. VIOLENCIA CONTRA ACTORES POLÍTICOS EN SINALOA</b> (ARG-160-001 y -008): regidor asesinado en Culiacán y excandidato herido en Mazatlán el viernes 27; vínculo no acreditado. Línea: <b>mapear las agresiones a regidores, excandidatos y funcionarios municipales de Sinaloa en noviembre</b>.
      <br><b>3. VÍCTIMAS PRIVADAS DE LA LIBERTAD EN CHIAPAS Y HALLADAS EN EL ISTMO</b> (ARG-160-004; ARG-151-003): segundo hallazgo de cuerpos en el límite Chiapas–Oaxaca, junto a Tapanatepec, en catorce días; narcomensaje por titular; vínculo entre ambos no acreditado. Línea: <b>establecer si el corredor Cintalapa–Tapanatepec funciona como ruta de traslado de víctimas</b>.
      <br><b>4. HOMICIDIO MÚLTIPLE EN UN COMERCIO EN HORARIO DIURNO</b> (ARG-160-003): ataque a comensales en Chaparaco con huida en camioneta {RES}; vínculo con otros hechos no acreditado. Línea: <b>establecer si los ataques a comercios del libramiento Zamora–Jacona responden a cobro de piso</b>.
      <br><b>5. RED DE TRÁFICO DE PERSONAS BRASIL–MÉXICO–EU</b> (ARG-160-019): nodos en Corregidora y Tijuana, documentos falsos y un integrante de nacionalidad china. Línea: <b>solicitar a la FGR el cruce de los pasaportes asegurados con los ingresos por el aeropuerto de Querétaro y la garita de Tijuana</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>gabinetedeseguridad.gob.mx</b> — sin lectura directa; cifras preliminares de homicidio de la ventana no vistas · <b>SESNSP e INEGI</b>: <code>NO REVISADOS</code> en esta edición.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "acciones del 26-nov: <b>leído en <code>gob.mx/sspc</code></b>, publicado el 27-nov a las 08:59 · acciones del 27 y del 28-nov: <code>SIN ACTUALIZACIÓN CONSTATADA</code> en el listado de prensa de <code>gob.mx/sspc</code> leído el 29-nov (último boletín diario: el del 26) · comunicado propio del 28-nov 11:35: red de tráfico de personas (ARG-160-019)")
arm2 = arm2.replace("__FED17__", FED17)
sent = sent.replace("__FED17C__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — REGIDOR ASESINADO EN CULIACÁN; ATAQUE A POLICÍAS EN EL TIRO; ZAMORA; TAPANATEPEC", co1)
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA: MAZATLÁN, CULIACÁN, SILAO Y HERMOSILLO", co2)
 + page("CRIMEN ORGANIZADO (III) — ACCIONES INSTITUCIONALES: CULIACÁN, HERMOSILLO, OAXACA, VERACRUZ Y JALISCO", co3)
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
# la ventana de 160 toca dos fechas de calendario (27 y 28-nov); la plantilla de 159 ya trae 2: sin reemplazo
assert script.count("WINDOW_DAYS = 2;") == 1, "plantilla de 159 con WINDOW_DAYS = 2"
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
