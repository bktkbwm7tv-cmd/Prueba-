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
 dict(id="ARG-160-001", estado="MX-SIN", region="Noroeste", color="rojo", impacto="grande", fecha="2026-11-27", hora="~19:00 o ~22:00, versiones contradichas (solo por resumen)", mu=1, he=0, cu=0, hk=19,
  ent="Sinaloa", mun="Culiacán (residencial Pontevedra, sector Isla Musala)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; hora contradicha, solo por resumen",
  title="SINALOA · CULIACÁN — ASESINAN A BALAZOS A UN REGIDOR DEL AYUNTAMIENTO AL LLEGAR A SU DOMICILIO",
  hecho="Culiacán · regidor del Ayuntamiento, por titular (Latinus 2026/11/27: «Asesinan a balazos a regidor del Ayuntamiento de Culiacán al llegar a su domicilio»); fracción del PVEM, por titular (El Imparcial 2026/11/27) · sector Isla Musala, por titular (El Imparcial 2026/11/28); acceso del residencial Pontevedra, dentro de su vehículo, " + RES + " · viernes 27-NOV, por ruta (primera publicación localizada: El Imparcial 2026/11/27) · ~19:00 o ~22:00, versiones contradichas, " + RES + " · " + AP + " · " + RET + " · <b>1 servidor público muerto</b> (🔴 víctima servidor público) · aspirante previo a la alcaldía, por titular (El Heraldo de México 2026/11/28) · móvil no informado · " + NOD,
  panel="<b>Regidor asesinado</b> al llegar a su domicilio", inst=SB, nac="Latinus · Infobae · El Heraldo de México", conf="★★★☆☆",
  campo="hora contradicha solo por resumen; ninguna fuente institucional («la Fiscalía investiga» no cuenta)", I=0, N=3, R=2, A=0,
  fechadas=["Latinus (2026/11/27)", "El Imparcial (2026/11/27)", "Infobae (2026/11/28)", "El Heraldo de México (2026/11/28)", "El Diario (2026/nov/28)"], estatus="Parcialmente corroborado", arm=None,
  desl="Pontevedra e Isla Musala no figuran en ARGOS 155 a 159; los regidores de ediciones previas (Indaparapeo, Cuernavaca, Texhuacán) son otros hechos. Agresión a un excandidato en Mazatlán el mismo día: ARG-160-008, otro hecho; vínculo no publicado. Identidad: no se reproduce."),
 dict(id="ARG-160-002", estado="MX-SIN", region="Noroeste", color="rojo", impacto="grande", fecha="2026-11-27", hora="07:20 a 07:30 según vecinos (solo por resumen)", mu=0, he=0, cu=0, hk=7,
  ent="Sinaloa", mun="Mazatlán (El Tiro)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; 07:20 a 07:30 según vecinos, solo por resumen",
  title="SINALOA · MAZATLÁN — ATACAN A POLICÍAS MUNICIPALES EN EL TIRO: CUATRO AGRESORES ABATIDOS",
  hecho="Mazatlán · <code>EL TIRO</code>, por titular (Noroeste: «Atacan a policías municipales de Mazatlán en El Tiro; abaten a cuatro agresores») · viernes 27-NOV, por ruta (Ríodoce 2026/11/27: «Abaten a cuatro presuntos agresores tras ataque contra policías en Mazatlán»; Línea Directa 2026-11-27: «Policías municipales abaten a cuatro hombres armados que los atacaron en El Tiro, Mazatlán») · entre 07:20 y 07:30, según vecinos citados por Línea Directa, " + RES + " · " + AP + " · " + RET + " · <b>el grupo armado ataca a policías municipales</b>, por titular (🔴 ataque contra autoridades) · Grupo de Operaciones Especiales de la policía municipal, " + RES + " · <b>4 agresores abatidos</b>, por titular (fuera de muertos por agresión) · <b>ningún policía lesionado</b>, SSP de Sinaloa citada por medios, " + RES + " · armas largas, municiones y el vehículo de los agresores asegurados, " + RES + ": " + CND + " · " + NOD,
  panel="<b>Ataque a policías municipales</b>: 4 agresores abatidos", inst=SB, nac="Infobae · Latinus · López-Dóriga · SDP Noticias", conf="★★★☆☆",
  campo="hora solo por resumen y anterior a la apertura; SSP citada por medios, sin documento; inventario sin cifra", I=0, N=4, R=5, A=0,
  fechadas=["Ríodoce (2026/11/27)", "Línea Directa (2026-11-27)", "Proyecto Puente (2026/11/27)", "Infobae (2026/11/27)", "Latinus (2026/11/27)", "El Diario del Noroeste (2026/nov/27)"], estatus="Parcialmente corroborado", arm=None, cual=True,
  desl="El Tiro no figura en ediciones previas. Navolato (ARG-159-REC-002): otra agresión, otra corporación, otro día. El Congresista mezcla un policía herido de Navolato: no se integra. Si un titular fija la hora antes de las 08:03, pasa a la ventana de ARGOS 159 como recuperación. Identidades de los abatidos: no publicadas."),
 dict(id="ARG-160-003", estado="MX-MIC", region="Occidente", color="rojo", impacto="grande", fecha="2026-11-27", hora="~09:45 (solo por resumen)", mu=2, he=0, cu=0, hk=9,
  ent="Michoacán", mun="Zamora (Chaparaco)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; ~09:45, solo por resumen",
  title="MICHOACÁN · ZAMORA — MATAN A DOS HOMBRES QUE DESAYUNABAN EN UN NEGOCIO DE COMIDA EN CHAPARACO",
  hecho="Zamora · <code>CHAPARACO</code>, negocio de comida, por titular (RED Michoacán 2026/11/27: «Empistolados matan a dos hombres que desayunaban en negocio de Chaparaco») · ubicación contradicha: carretera Zamora–Morelia, Zamora–Tangancícuaro o libramiento Zamora–Jacona Norte, " + RES + " · viernes 27-NOV, por ruta · ~09:45, " + RES + " · " + AP + " · " + RET + " · <b>2 hombres muertos</b>, por titular (La Voz de Michoacán: «Asesinan a balazos a dos personas en un puesto en Zamora»; Quadratín: «Atacan hombres armados restaurante en la Zamora-Tangancícuaro; 2 muertos») (🔴 homicidio múltiple) · casquillos 9 mm, " + RES + " · agresores huidos en camioneta, " + RES + " · Policía Municipal y Guardia Nacional en el lugar, " + RES + " · " + NOD,
  panel="<b>2 hombres asesinados</b> en un negocio de comida", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen en el día de apertura; ubicación contradicha; ninguna fuente institucional", I=0, N=0, R=7, A=0,
  fechadas=["RED Michoacán (2026/11/27)"], estatus="Parcialmente corroborado", arm=None,
  desl="Chaparaco no figura en ediciones previas; los homicidios de Zamora de septiembre y octubre (ARG-129-REC-001 y otros) son otros hechos. Respuesta, PCM e IMN: misma nota, una fuente. Identidades: no se reproducen."),
 dict(id="ARG-160-004", estado="MX-OAX", region="Sureste", color="rojo", impacto="grande", fecha="2026-11-27", hora="~07:30 (solo por resumen)", mu=0, he=0, cu=3, hk=7,
  ent="Oaxaca", mun="San Pedro Tapanatepec (Los Corazones)", dia="VIE 27-NOV, POR RESUMEN",
  fecha_txt="hallazgo del viernes 27-nov, ~07:30, solo por resumen; publicación del 28-nov, por ruta",
  title="OAXACA · TAPANATEPEC — HALLAN SIN VIDA A UN EXDIRECTOR DE PROTECCIÓN CIVIL DE CINTALAPA, CHIAPAS, Y A DOS MUJERES",
  hecho="San Pedro Tapanatepec · <code>LOS CORAZONES</code>, callejón junto al panteón, " + RES + " · <b>3 personas halladas sin vida</b>, por titular (Excélsior: «Hallan muertos en Oaxaca al director de Protección Civil de Cintalapa, Chiapas, y a dos mujeres»; UnoTV: «Localizan sin vida a tres personas en límites de Chiapas y Oaxaca; uno era ex director de Protección Civil en Cintalapa») (🔴 hallazgo de cuerpos; víctimas múltiples) · un exservidor público municipal de Chiapas entre las víctimas, por titular · publicación del 28-NOV, por ruta (La Prensa de Coahuila 2026/11/28; Síntesis 2026/11/28) · hallazgo del viernes 27, ~07:30, " + RES + " · " + DSR + " · " + AP + " · " + RET + " · desaparecidos el 20 o el 21-nov en el trayecto Cintalapa–Tuxtla Gutiérrez, " + RES + " · manos atadas, disparos y un mensaje atribuido a un grupo criminal, " + RES + " · causa de muerte no informada por autoridad: se cuentan como cuerpos · fiscalías de Oaxaca y Chiapas en investigación conjunta, " + RES + " · " + NOD,
  panel="<b>3 cuerpos</b>, entre ellos un exfuncionario municipal de Chiapas", inst=SB, nac="Excélsior · UnoTV", conf="★★★☆☆",
  campo="día y hora del hallazgo solo por resumen, hora anterior a la apertura; ninguna fuente institucional", I=0, N=2, R=5, A=0,
  fechadas=["La Prensa de Coahuila (2026/11/28)", "Síntesis (2026/11/28)"], estatus="Parcialmente corroborado", arm=None,
  desl="Tapanatepec figura solo por ARG-113-004 (carretera Arriaga–Tapanatepec, agosto): otro hecho. Cintalapa figura por ARG-110-003 (agosto): otro hecho. Origen de las víctimas contradicho (Chiapas o Veracruz, El Congresista): se acoge Chiapas, mayoría de titulares. Atribución a un líder criminal en un solo medio: no se integra. Identidades: no se reproducen."),
 # ======================= AMARILLOS
 dict(id="ARG-160-005", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-27", hora="~16:50 (solo por resumen)", mu=1, he=1, cu=0, hk=16,
  ent="Sinaloa", mun="Mazatlán (carretera Internacional, puesto de flores)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; ~16:50, solo por resumen",
  title="SINALOA · MAZATLÁN — ATAQUE ARMADO EN UN PUESTO DE FLORES: UN MUERTO Y UN HERIDO",
  hecho="Mazatlán · puesto de flores, por titular (Línea Directa 2026-11-27: «En un puesto de flores asesinan a un hombre y otro queda herido en Mazatlán»; Noroeste: «Deja ataque armado un muerto y un herido en puesto de flores en Mazatlán») · carretera Internacional y av. Óscar Pérez Escobosa, El Venadillo o Plaza Acaya: tres versiones, " + RES + " · viernes 27-NOV, por ruta · ~16:50, " + RES + " · " + AP + " · " + RET + " · <b>1 hombre muerto y 1 herido</b>, por titular (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto y 1 herido</b> en un puesto de flores", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora solo por resumen; ubicación en tres versiones; ninguna fuente institucional", I=0, N=0, R=4, A=0,
  fechadas=["Línea Directa (2026-11-27)"], estatus="Parcialmente corroborado", arm=None,
  desl="Puesto de flores no figura en ediciones previas. Escena distinta de ARG-160-006 (col. Benito Juárez). Balance de Meganoticias «Siete muertos y seis heridos dejan hechos violentos en Mazatlán»: no se integra. Identidades: no se reproducen."),
 dict(id="ARG-160-006", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-27", hora="no fijada", mu=1, he=1, cu=0, hk=12,
  ent="Sinaloa", mun="Mazatlán (col. Benito Juárez)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; hora no fijada",
  title="SINALOA · MAZATLÁN — ASESINAN A UN HOMBRE Y HIEREN A SU MADRE EN LA COLONIA BENITO JUÁREZ",
  hecho="Mazatlán · <code>COL. BENITO JUÁREZ</code>, por titular (Los Noticieristas 2026/11: «Ataque a balazos en la colonia Juárez de Mazatlán deja un hombre muerto y una mujer herida»; Azteca Sinaloa: «Ataque armado deja un hombre muerto y una mujer herida en la Benito Juárez, Mazatlán») · viernes 27-NOV, por ruta (Línea Directa 2026-11-27: hombre asesinado y su madre herida, por titular) · hora no fijada · " + AP + " · " + RET + " · <b>1 hombre muerto y 1 mujer herida</b>, por titular (🟡 homicidio doloso único) · " + NOD,
  panel="<b>1 muerto y 1 herida</b> en la colonia Benito Juárez", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora no fijada; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Línea Directa (2026-11-27)"], estatus="Parcialmente corroborado", arm=None,
  desl="La col. Benito Juárez figura por ARG-159-001 (cerrajería, jueves 26, 4 muertos): otro día, otro saldo, otro hecho. Línea Directa, Los Noticieristas y Azteca Sinaloa: un solo hecho en tres notas. Identidades: no se reproducen."),
 dict(id="ARG-160-007", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-27", hora="noche (solo por resumen)", mu=1, he=2, cu=0, hk=22,
  ent="Sinaloa", mun="Mazatlán (Jesús García y Shimizú)", dia="PUBL. SÁB 28-NOV, POR RUTA",
  fecha_txt="noche del viernes 27-nov, solo por resumen; publicación sábado 28-nov, por ruta",
  title="SINALOA · MAZATLÁN — DOS ATAQUES A BALAZOS DEJAN UN HOMBRE ASESINADO Y DOS LESIONADOS",
  hecho="Mazatlán · colonias o calles Jesús García y Shimizú, " + RES + " · publicación sábado 28-NOV, por ruta (Línea Directa 2026-11-28: «Un hombre asesinado y dos lesionados dejan dos ataques a balazos en Mazatlán») · noche del viernes 27, " + DSR + " · " + AP + " · " + RET + " · <b>1 hombre muerto y 2 lesionados en dos ataques</b>, por titular (🟡 homicidio doloso único) · reparto de víctimas entre los dos ataques no publicado · " + NOD,
  panel="<b>2 ataques</b>: 1 muerto y 2 lesionados", inst=SB, nac="—", conf="★★☆☆☆",
  campo="día solo por resumen; fuente única; reparto de víctimas no publicado", I=0, N=0, R=1, A=0,
  fechadas=["Línea Directa (2026-11-28)"], estatus="Pendiente de corroboración", arm=None,
  desl=FU + " · joven asesinado en un bar de la Marina Mazatlán, madrugada del 28 " + RES + " (Noroeste, sin fecha en la ruta): " + PD + " frente a este hecho; no se ficha. Balance de Sinaloahoy «Cinco ataques armados en Mazatlán…»: no se integra. Identidades: no se reproducen."),
 dict(id="ARG-160-008", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-27", hora="~21:00 (solo por resumen)", mu=0, he=1, cu=0, hk=21,
  ent="Sinaloa", mun="Mazatlán (Hacienda del Seminario)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; ~21:00, solo por resumen",
  title="SINALOA · MAZATLÁN — ATACAN A BALAZOS A UN EXCANDIDATO DEL PRI DENTRO DE UN GIMNASIO",
  hecho="Mazatlán · <code>HACIENDA DEL SEMINARIO</code>, gimnasio, por titular (Luz Noticias 2026-11-27: «Atacan a balazos a excandidato del PRI dentro de un gimnasio en Hacienda del Seminario, en Mazatlán») · viernes 27-NOV, por ruta · ~21:00, versiones divergentes, " + RES + " · " + AP + " · " + RET + " · <b>1 herido</b>, excandidato a un cargo de elección, " + RES + " (🟡 agresión armada sin muertos; víctima sin cargo público vigente) · " + NOD,
  panel="<b>Excandidato del PRI herido</b> en un gimnasio", inst=SB, nac="La Silla Rota", conf="★★★☆☆",
  campo="hora solo por resumen; ninguna fuente institucional", I=0, N=1, R=1, A=0,
  fechadas=["Luz Noticias (2026-11-27)", "La Silla Rota (2026/11/28)"], estatus="Parcialmente corroborado", arm=None,
  desl="Hacienda del Seminario no figura en ediciones previas. Regidor de Culiacán del mismo día: ARG-160-001, otro hecho; vínculo no publicado. Identidad: no se reproduce."),
 dict(id="ARG-160-009", estado="MX-SIN", region="Noroeste", color="amarillo", impacto="mediano", fecha="2026-11-27", hora="mañana (solo por resumen)", mu=0, he=0, cu=0, hk=9,
  ent="Sinaloa", mun="Culiacán (Montebello)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; mañana, solo por resumen",
  title="SINALOA · CULIACÁN — UN EXAGENTE DE TRÁNSITO DISPARA CONTRA POLICÍAS DE INVESTIGACIÓN; AGENTES ILESOS",
  hecho="Culiacán · <code>MONTEBELLO</code>, por titular (Los Noticieristas 2026/11: «Un civil armado resulta herido al enfrentarse con policías de investigación en Montebello en Culiacán, Sinaloa») · viernes 27-NOV, por ruta (Infobae 2026/11/27: «Sicarios agreden a disparos a policías en Mazatlán y agentes de investigación en Culiacán: hay cuatro abatidos y un lesionado») · mañana, " + RES + " · " + AP + " · " + RET + " · <b>un exagente de tránsito ataca a balazos a policías de Investigación</b>, por titular (Excélsior: «Detienen a exagente de tránsito de Culiacán tras atacar a balazos a policías de Investigación») (🟡 agresión a fuerzas de seguridad sin bajas; agresor individual, vínculo con un grupo criminal no acreditado) · persecución de unos 4 km, " + RES + " · <b>ningún agente lesionado</b>, Fiscalía citada por medios, " + RES + " · agresor herido (fuera de heridos) · detención: ARG-160-012",
  panel="<b>Agresión a policías de Investigación</b>: agentes ilesos", inst=SB, nac="Infobae · Excélsior", conf="★★★☆☆",
  campo="hora solo por resumen; Fiscalía citada por medios, sin documento", I=0, N=2, R=2, A=0,
  fechadas=["Infobae (2026/11/27)"], estatus="Parcialmente corroborado", arm=None,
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
 # ======================= VERDES
 dict(id="ARG-160-012", estado="MX-SIN", region="Noroeste", color="verde", impacto="mediano", fecha="2026-11-27", hora="mañana (solo por resumen)", mu=0, he=0, cu=0, hk=10,
  ent="Sinaloa", mun="Culiacán (Montebello)", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta del hecho asociado; hora no fijada",
  title="SINALOA · CULIACÁN — DETIENEN AL EXAGENTE DE TRÁNSITO QUE ATACÓ A POLICÍAS DE INVESTIGACIÓN",
  hecho="Culiacán · Montebello · <b>1 detenido</b>, por titular (Excélsior: «Detienen a exagente de tránsito de Culiacán tras atacar a balazos a policías de Investigación») · policías de Investigación de la Fiscalía de Sinaloa, " + RES + " · viernes 27-NOV, por la ruta del hecho asociado (Infobae 2026/11/27) · hora no fijada · " + AP + " · " + RET + " · detenido herido, " + RES + " (🟢 detención) · arma abandonada por el agresor, " + RES + ": " + CND,
  panel="<b>1 detenido</b> tras agredir a policías", inst=SB, nac="Excélsior · Infobae", conf="★★★☆☆",
  campo="día de la detención fijado solo por la ruta del hecho asociado; Fiscalía citada por medios", I=0, N=2, R=1, A=0,
  fechadas=["Infobae (2026/11/27)"], estatus="Parcialmente corroborado", arm=None, cual=True,
  desl="Detención del agresor de ARG-160-009: dos fichas por regla. Identidad: no se reproduce."),
 dict(id="ARG-160-013", estado="MX-SON", region="Noroeste", color="verde", impacto="mediano", fecha="2026-11-28", hora="no fijada", mu=0, he=0, cu=0, hk=10,
  ent="Sonora", mun="Hermosillo", dia="PUBL. SÁB 28-NOV, POR RUTA",
  fecha_txt="publicación sábado 28-nov, por ruta; día de la detención no fijado",
  title="SONORA · HERMOSILLO — LA AMIC DETIENE A TRES HOMBRES ARMADOS EN UNA CASA ASEGURADA POR LA FISCALÍA",
  hecho="Hermosillo · casa asegurada por la FGJES, por titular · <b>3 detenidos</b>, por titular de medio (El Imparcial 2026/11/28: «AMIC detiene a tres hombres armados en Hermosillo tras irrumpir en una casa asegurada por la FGJES; decomisan armas y 65 envoltorios con droga») · Agencia Ministerial de Investigación Criminal, por titular · publicación sábado 28-NOV, por ruta · día de la detención no fijado · " + FR + " · armas sin cifra por titular; 2 pistolas 9 mm y 33 cartuchos, " + RES + ": " + CND + " · 65 envoltorios de droga, por titular (🟢 detención y aseguramiento)",
  panel="<b>3 detenidos</b>, armas sin cifra citable", inst=SB, nac="—", conf="★★☆☆☆",
  campo="fuente única; cifra de detenidos de medio, no de autoridad; armas solo por resumen", I=0, N=0, R=1, A=0,
  fechadas=["El Imparcial (2026/11/28)"], estatus="Pendiente de corroboración", arm=None, cual=True,
  desl=FU + " · detenidos fuera del conteo de detenidos en aseguramiento (cifra de medio). Identidades: no se reproducen."),
 dict(id="ARG-160-014", estado="MX-OAX", region="Sureste", color="verde", impacto="mediano", fecha="2026-11-27", hora="no fijada", mu=0, he=0, cu=0, hk=12,
  ent="Oaxaca", mun="San Antonio de la Cal", dia="VIE 27-NOV, POR RUTA",
  fecha_txt="viernes 27-nov, por ruta; hora no fijada",
  title="OAXACA · SAN ANTONIO DE LA CAL — LA FISCALÍA ASEGURA UN TIGRE, SIETE VEHÍCULOS Y DROGA EN UN CATEO: DOS DETENIDOS",
  hecho="San Antonio de la Cal · cateo, por título del boletín 3020 de la FGEO: «Asegura Fiscalía de Oaxaca un tigre, siete vehículos, un ave exótica y droga tras intervención legal en San Antonio de la Cal; hay dos detenidos» (cuerpo no leído) · viernes 27-NOV, por ruta (ABC Noticias 2026/11/27); El Heraldo de México y La Razón 2026/11/28 · hora no fijada · " + AP + " · " + RET + " · <b>2 detenidos</b>, por título del boletín (🟢 cateo y detención) · <b>7 vehículos</b>, un tigre, un ave exótica y marihuana, por titular · participación de Defensa, GN, Semar y Policía Estatal, " + RES + " · armas: no publicadas",
  panel="<b>2 detenidos</b>; 7 vehículos, droga y fauna", inst="FGEO, boletín 3020 (por título)", nac="El Heraldo de México · La Razón", conf="★★★☆☆",
  campo="boletín conocido solo por su título; hora no fijada", O=1, I=0, N=2, R=1, A=0,
  fechadas=["ABC Noticias (2026/11/27)", "El Heraldo de México (2026/11/28)", "La Razón (2026/11/28)"], estatus="Parcialmente corroborado", arm=None,
  desl="San Antonio de la Cal no figura en ediciones previas. Los tres medios replican el boletín: corroboración débil por construcción. Boletines 3018 (Santa Lucía del Camino) y 3019 (Miahuatlán): sin ruta, no se fichan. Identidades: no se reproducen."),
 dict(id="ARG-160-015", estado="MX-VER", region="Golfo", color="verde", impacto="mediano", fecha="2026-11-27", hora="no fijada", mu=0, he=0, cu=0, hk=12,
  ent="Veracruz", mun="Coatzacoalcos y Omealca", dia="PUBL. VIE 27-NOV, POR RUTA",
  fecha_txt="publicación viernes 27-nov, por ruta del boletín de la SSP; día de las acciones no fijado",
  title="VERACRUZ · COATZACOALCOS Y OMEALCA — FUERZAS DE SEGURIDAD LOCALIZAN A TRES PERSONAS",
  hecho="Coatzacoalcos y Omealca · <b>3 personas localizadas</b>, por título del boletín de la SSP de Veracruz (veracruz.gob.mx 2026/11/27: «Fuerzas de seguridad localizan a tres personas en Coatzacoalcos y Omealca»; cuerpo no leído) · dos víctimas de secuestro virtual en Coatzacoalcos y una persona privada de la libertad en Omealca, " + RES + " (🟢 rescate) · 3 detenidos por portación, 1 arma corta, 1 arma larga, cargadores y cartuchos, " + RES + ": " + CND + " · publicación viernes 27-NOV, por ruta · día de las acciones no fijado · " + AP + " · " + RET,
  panel="<b>3 personas localizadas</b>; armas sin cifra citable", inst="SSP Veracruz (por título)", nac="—", conf="★★★☆☆",
  campo="boletín conocido solo por su título; detenidos y armas solo por resumen; día de las acciones no fijado", O=1, I=0, N=0, R=3, A=0,
  fechadas=["veracruz.gob.mx (2026/11/27)", "Municipio Sur (2026/11/27)", "Horacero (2026/11/27)"], estatus="Parcialmente corroborado", arm=None, cual=True,
  desl="Omealca figura por ARG-116-001 y ARG-125-008 (agosto y septiembre): otros hechos. Republicaciones del boletín: una fuente. Identidades: no se reproducen."),
 dict(id="ARG-160-016", estado="MX-JAL", region="Occidente", color="verde", impacto="mediano", fecha="2026-11-27", hora="no fijada", mu=0, he=0, cu=0, hk=12,
  ent="Jalisco", mun="Zapopan (aprehensión en Michoacán)", dia="PUBL. VIE 27-NOV, POR RUTA",
  fecha_txt="publicación viernes 27-nov, por ruta del comunicado; día de la aprehensión no fijado",
  title="JALISCO · ZAPOPAN — APREHENDEN EN MICHOACÁN A OTRO PRESUNTO IMPLICADO EN EL FEMINICIDIO DE UNA INFLUENCER",
  hecho="Zapopan · <b>1 aprehendido</b> en Michoacán, por título del comunicado 2201 de la Fiscalía de Jalisco (fiscalia.jalisco.gob.mx, comunicado-2201-20261127: «Aprehenden en Michoacán a otro presunto implicado en el feminicidio de una influencer en Zapopan»; cuerpo no leído) · publicación viernes 27-NOV, por ruta · día de la aprehensión no fijado · " + AP + " · " + RET + " · feminicidio anterior a la ventana (🟢 orden de aprehensión cumplimentada)",
  panel="<b>1 aprehendido</b> por un feminicidio", inst="FGE Jalisco, comunicado 2201 (por título)", nac="—", conf="★★☆☆☆",
  campo="fuente única: comunicado conocido solo por su título", I=0, N=0, R=0, A=0, O=1,
  fechadas=["fiscalia.jalisco.gob.mx (20261127)"], estatus="Pendiente de corroboración", arm=None,
  desl=FU + " · el feminicidio no figura en ediciones previas («influencer»: sin coincidencia). «Otro presunto implicado»: detención anterior no fichada. Identidades: no se reproducen."),
]

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []
for r in R:
    r["color"] = "rec"; r["impacto"] = "grande" if r["col_orig"] == "rojo" else "mediano"

# ---------------------------------------------------------------- ARMAMENTO (solo hechos propios)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
ARM = []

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
assert TOT == [0] * 10 and ARMAS == 0, (TOT, ND)
assert cnt == {"rojo": 4, "amarillo": 7, "verde": 5}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (8, 5, 3), (MU, HE, CU)
assert DENS == "0,49" and RPH == "0,12", (DENS, RPH)
assert (NAP, NFR, NRET) == (14, 2, 14), (NAP, NFR, NRET)
assert len(ENT) == 7 and len(ENT_ROJO) == 3, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 2, "Noreste": 0, "Occidente": 1, "Centro": 0, "Golfo": 0, "Sureste": 1}, RREG
assert MAZ == 4, MAZ
assert sorted(e["id"] for e in E) == [f"ARG-160-{i+1:03d}" for i in range(len(E))]
for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] == "★★☆☆☆"), x["id"]
    assert "2026-11-27" <= x["fecha"] <= "2026-11-28", x["id"]
    assert x["conf"] != "★★★☆☆" or len(x["fechadas"]) + (x["N"] + x["R"]) >= 2, x["id"]
    assert x["conf"] != "★★★★☆" or x["I"] >= 1, x["id"]
    assert x["conf"] != "★★☆☆☆" or "FUENTE ÚNICA" in x["desl"] or x["N"] + x["R"] <= 1, x["id"]

def fmt(n): return f"{n:,}"

def ficha(e, rec=False):
    cls, lab = FLAG[e["color"]]
    op = ' style="opacity:.72;"' if rec else ""
    nivel = ESTR[e["conf"]]
    fech = " · ".join(f"<b>{x}</b>" for x in e["fechadas"]) if e["fechadas"] else "<span class=\"muted-note\">ninguna</span>"
    if rec:
        armtxt = "<b>Ventana de origen</b>: " + e["orig"] + " — <b>fuera de todos los totales</b>"
    else:
        armtxt = "<b>Conteo de armamento</b>: " + (e["armtxt"] if e.get("armtxt") else f'<a href="#{e["arm"]}"><code>{e["arm"]}</code></a>' if e["arm"] else ("sin fila — evento cualitativo, cantidad no determinada" if e.get("cual") else "sin fila — armamento asegurado: no publicado"))
    return f'''  <div class="nota" id="{e["id"]}"{op}>
    <div class="nota-header"><h3>{e["title"]}</h3><span class="risk-flag {cls}">{lab}</span></div>
    <div class="nota-body">
      <div class="apartado"><span class="k">HECHO</span>
        {e["hecho"]}
      </div>
      <div class="apartado"><span class="k">TRAZABILIDAD</span>
        <code>{e["id"]}</code> · <b>Confianza</b>: {nivel} ({e["conf"]}), <b>la fija el campo peor sostenido</b>: {e["campo"]} ·
        <b>Fuentes</b>: <b>Institucional {e["I"]}</b> · <b>Nacional {e["N"]}</b> · <b>Regional {e["R"]}</b> · <b>Abierta {e["A"]}</b>{" · <b>comunicado oficial conocido solo por su título</b>" if e.get("O") else ""} ·
        con fecha en la ruta: {fech}
        · <b>Hecho</b>: {e.get("fecha_txt", e["fecha"])} · <b>Hora</b>: {e["hora"]} · <b>Consulta</b>: {CONSULTA} ·
        <b>Estatus</b>: {e.get("estatus", "Parcialmente corroborado")} · {armtxt}<br><b>Deslindes y reservas</b>: {e["desl"]}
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
    return f'      <tr{st}><td><b>{e["ent"]}</b><br>{mun}<br><span class="muted-note">{dia}</span></td><td>{e["panel"]}</td><td>{sem}</td><td>{e["inst"]}</td><td>{e["nac"]}</td><td>{e["conf"]}</td><td><a href="#{e["id"]}"><code>{e["id"]}</code></a></td></tr>'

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
      <br><b>4. SOLICITE A LA FISCALÍA DE MICHOACÁN LOS INDICIOS BALÍSTICOS DE CHAPARACO Y SU COTEJO CON OTROS HOMICIDIOS DE ZAMORA Y JACONA</b> (ARG-160-003).
      <br><b>5. SOLICITE A LA FISCALÍA DE JALISCO Y A LA FGR LOS COMUNICADOS ÍNTEGROS DE LAS CONDENAS DE TLAJOMULCO Y CANCÚN PARA SU INTEGRACIÓN AL CONTEO</b> (página de sentencias).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-11-27", "2026-11-28")}
assert DIA == {"2026-11-27": 14, "2026-11-28": 2}, DIA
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
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Hechos propios</th><th>🔴</th><th>🟡</th><th>🟢</th><th>Recup.</th><th>Muertos por agresión</th><th>Heridos</th><th>Cuerpos o restos hallados</th><th>Armas cortas</th><th>Armas largas</th><th>Armas sin categoría</th><th>Cartuchos</th><th>Cargadores</th><th>Granadas</th><th>AEI</th><th>Explosivos</th><th>Detenidos en aseguramiento</th><th>Entidades</th></tr></thead>
    <tbody><tr><td><b>{len(E)}</b></td><td><b>{cnt["rojo"]}</b></td><td><b>{cnt["amarillo"]}</b></td><td><b>{cnt["verde"]}</b></td><td><b>{len(R)}</b></td><td><b>{MU}</b></td><td><b>{HE}</b></td><td><b>{CU}</b></td><td><b>{tv(0)}</b></td><td><b>{tv(1)}</b></td><td><b>{tv(2)}</b></td><td><b>{tv(4, fmt)}</b></td><td><b>{tv(5)}</b></td><td><b>{tv(6)}</b></td><td><b>{tv(7)}</b></td><td><b>{tv(8)}</b></td><td><b>{tv(9)}</b></td><td><b>{len(ENT)}</b></td></tr></tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">
    <b>Armamento</b>: ningún aseguramiento de la ventana con cantidad por titular o por autoridad: n/d · <b>muertos por agresión</b>: {MU}, cálculo propio (agresores abatidos en El Tiro, fuera) · <b>heridos</b>: {HE}, cálculo propio · <b>cuerpos</b>: {CU} (Tapanatepec, causa de muerte no informada por autoridad) · Sinaloa concentra {sum(1 for e in E if e["estado"] == "MX-SIN")} de los {len(E)} hechos (cálculo propio) · <b>marcas</b>: {NAP} <code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code> · {NFR} <code>FRONTERA DE VENTANA — HORA NO FIJADA</code> · <b>{NRET} cláusulas de retiro</b>; dos rojos (El Tiro y Tapanatepec) con hora anterior a las 08:03 {RES} (detalle en cada ficha).
    <br><code>BALANCES, NO SE INTEGRAN</code>: Mazatlán, «Siete muertos y seis heridos dejan hechos violentos» (Meganoticias) y «Cinco ataques armados…» (Sinaloahoy) · Guanajuato, «Jornada violenta… deja siete muertos» (Latinus 2026/11/27) · Chihuahua, «Cerró estado el viernes con tres homicidios» (Tiempo) · Tabasco, informe semanal del 23 al 26-nov (Diario de Tabasco 2026/11/27).
    <br><b>Vistos, fuera de totales</b>: Juan José Ríos y Mocorito, Sin., dos y dos cuerpos junto a la México 15, día {RES} (UnoTV, sin fecha en la ruta) · Mazatlán, joven asesinado en un bar de la Marina, madrugada del 28 {RES}: posible parte de ARG-160-007 · Tijuana, col. Primer Ayuntamiento, hombre asesinado y vivienda quemada, madrugada del 27 {RES}: ventana probable de 159 · Chihuahua, ejido Sacramento, noche del 26 (El Diario de Chihuahua 2026/nov/28): ventana de 159 · Poza Rica, Ver., taxista asesinado, noche del 26 {RES} (Formato Siete y Diario Gráfico 2026/11/27): ventana de 159 · Guanajuato, sin ruta propia: Apaseo el Grande (pareja de adultos mayores, muerte «días antes»), Valle de Santiago, Purísima del Rincón, León e Irapuato · Puebla: «Los Toscano», 5 detenidos en el Mercado Morelos, día {RES}; «Los Gavilanes», 10 detenidos y 5 policías heridos en Guadalupe Victoria, sin fecha · Chilpancingo, sargento en retiro herido, y Oaxaca de Juárez, puente Valerio Trujano, 1 muerto y 1 herida: sin fecha en la ruta · Reynosa, estación Anzaldúas, restos óseos: sin día por ruta · Huimanguillo, Tab., restos y dos ejecutados: misma secuencia publicada meses antes, descartado.
    <br><code>FE DE ERRATAS — ARGOS 159</code>: <b>Zinapécuaro (ARG-159-002)</b>: <b>3 heridos</b>, por seis titulares con ruta del 27 (Grupo Marmor, RED Michoacán, Diario de Yucatán, MVS, Proyecto Puente, El Diario de Chihuahua), frente a 2 (Meganoticias, sin fecha en la ruta): se cuentan 3; la versión de «un muerto y un herido» en el entronque de Ucareo (Informaoriente, Contramuro, A Tiempo, Quadratín) es primer parte del mismo hecho · <b>efecto</b> (cálculo propio): <b>ARGOS 159</b>: 5 hechos · 2 🔴 · 2 🟡 · 1 🟢 · 7 muertos por agresión · <b>3 heridos</b> · 0 cuerpos · 3 entidades · <b>Río Bravo (ARG-154-008)</b>: publicación del 18-nov, por ruta (Elefante Blanco y CN Tamaulipas 2026/11/18); hallazgo del martes 17 {RES}.
    <br><b>Seguimiento, fuera del semáforo</b>: <b>Cerro del Cuatro (ARG-158-004)</b>: «van 4 cuerpos localizados», por titular (El Informador 20261126); 5 {RES}; ningún lote nuevo en la ventana · <b>Peribán–Jilotlán (ARG-158-002/-013)</b>: «en límites de Michoacán y Jalisco», por título de la SSP de Michoacán; entidad sin arbitrar · <b>Atzitzintla (ARG-158-018)</b>: sin vinculación publicada · <b>Juchitán (ARG-156-016)</b>: boletín 3004 de la FGEO (Primera Línea y Latinus 2026/11/23); sin vinculación · <b>Texhuacán (ARG-151-001)</b>: sin orden por homicidio (Plumas Libres 2026/11/25) · <b>Pueblo Nuevo (ARG-156-004)</b>: día fijado por ruta del 20 (Proceso; Diario de Yucatán).
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-160-{i:03d}"]) for i in (1, 2, 3, 4))
co2 = "\n".join(ficha(byid[f"ARG-160-{i:03d}"]) for i in (5, 6, 7, 8, 9, 10, 11))
co3 = "\n".join(ficha(byid[f"ARG-160-{i:03d}"]) for i in (12, 13, 14, 15, 16))
assert sorted(re.findall(r'id="(ARG-160-0\d\d)"', co1 + co2 + co3)) == sorted(byid)

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
NDR = "solo por resumen: <b>cantidad no determinada</b>"
tiles = "\n".join([
 tile(0, "Armas cortas", tv(0), "ver ARG-160-013 y -015: " + NDR),
 tile(1, "Armas largas", tv(1), "ver ARG-160-002 y -015: " + NDR),
 tile(2, "Sin categoría", tv(2), NI),
 tile(3, "Cartuchos", tv(4, fmt), "ver ARG-160-013 y -015: " + NDR),
 tile(4, "Cargadores", tv(5), "ver ARG-160-015: " + NDR),
 tile(5, "Granadas", tv(6), NI),
 tile(6, "AEI", tv(7), NI),
 tile(7, "Explosivos", tv(8), NI),
 tile(8, "Armamento especial", tv(3), NI),
 tile(9, "Detenidos", tv(9), "sin aseguramiento integrable"),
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
    <b>Lectura regional</b>: ningún arma integrada en ninguna región. <b>Cálculo propio</b>.
    <br><b>BOLETÍN FEDERAL</b>: __FED17__ · <b>corroboración débil por construcción</b>; <b>un agregado no fija el día ni la hora de cada acción</b>.
    <br><code>NO INTEGRADOS</code>: <b>ARG-160-002 El Tiro</b>: «armas largas y municiones», SSP citada por medios {RES}, sin cifra · <b>ARG-160-013 Hermosillo</b>: 2 pistolas y 33 cartuchos {RES}; 3 detenidos por titular de medio · <b>ARG-160-015 Coatzacoalcos y Omealca</b>: 1 corta, 1 larga, cargadores y cartuchos sin cifra {RES} · <b>ARG-159-003 Tamazula</b>: cifras siguen solo por resumen · <b>Peribán–Jilotlán, 25 y 26-nov</b>: fuera de ventana; posible duplicidad con ARG-158-013 · Tabasco, informe semanal del 23 al 26-nov: agregado.
  </p>
'''

sent = f'''  <div class="conteo">
    <div class="tile cero"><span class="lbl">Sentencias condenatorias</span><span class="num">0</span><span class="sub"><code>NINGUNA SENTENCIA INTEGRABLE EN LA VENTANA</code></span></div>
    <div class="tile cero"><span class="lbl">Personas sentenciadas</span><span class="num">0</span><span class="sub">ningún boletín de la ventana leído</span></div>
    <div class="tile cero"><span class="lbl">Pena acumulada</span><span class="num">0</span><span class="sub"><b>ningún caso integrable</b></span></div>
    <div class="tile cero"><span class="lbl">Reparación del daño</span><span class="num">0</span><span class="sub"><b>ningún monto integrable</b></span></div>
    <div class="tile cero"><span class="lbl">Fiscalías con resultado</span><span class="num">0</span><span class="sub">ver indicador de cobertura</span></div>
  </div>

  <div class="section-head" style="margin-top:10px;">CANDIDATOS</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Jalisco</b><br>Tlajomulco</td><td>Homicidio de un adolescente y lesiones a un hombre; comunicado 2196, por título (fiscalia.jalisco.gob.mx, comunicado-2196-20261127: «Dan sentencia de 20 años de prisión por causar la muerte de un adolescente y herir a un hombre en Tlajomulco»)</td><td>20 años, por título; procedimiento abreviado y reparación del daño {RES}</td><td>FGE Jalisco</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · cuerpo del comunicado no leído (egreso bloqueado) · número de sentenciados, fechas del hecho y de la sentencia no vistos · {AP} · firmeza no informada</td><td>Medio</td></tr>
      <tr><td><b>Quintana Roo</b><br>Cancún</td><td>Portación de arma de fuego; comunicado FGR DPE/5420/2026 en la portada de <code>fgr.org.mx</code> {RES}</td><td>4 años, {RES}</td><td>FGR</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · sin URL propia · sin dos campos individualizadores · {AP}</td><td>No confirmado</td></tr>
      <tr><td><b>Quintana Roo</b><br>Playa del Carmen y Tulum</td><td>Portación de arma de uso exclusivo; dos casos (Noticaribe 2026/11/27: «Cuatro años de prisión por portar arma de uso exclusivo de las Fuerzas Armadas en Playa del Carmen»; «Condenan a cuatro años de prisión a hombre por portar arma de uso exclusivo del Ejército en Tulum»)</td><td>4 años cada uno, por titular</td><td>No nombrada en el titular</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · solo medio · relación con el comunicado de Cancún no acreditada</td><td>Bajo</td></tr>
      <tr><td><b>Jalisco</b><br>Zapopan</td><td>Dos condenas por la muerte de un repartidor, por título lateral del portal de la FGE {RES}</td><td>No vista</td><td>FGE Jalisco</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · sin URL propia ni pena</td><td>No confirmado</td></tr>
      <tr><td><b>Sonora</b><br>Cajeme</td><td>Siete detenidos con fusiles; condenas de 14 a 17 años (NX Noticias: «FGR obtiene condenas contra siete hombres detenidos con fusiles en Sonora»; sin fecha en la ruta)</td><td>Hasta 17 años, por titular</td><td>FGR {RES}</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · fuente periodística única · fecha no fijada</td><td>Bajo</td></tr>
      <tr><td><b>Tamaulipas</b><br>Reynosa</td><td>Desaparición cometida por particulares y homicidio calificado de un empresario (Hoy Tamaulipas, El Mañana, Milenio; sin fecha en la ruta); boletín FGJE-476-2026 {RES}</td><td>125 años a cada uno de dos sentenciados, por titular</td><td>FGJE Tamaulipas</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · sin URL propia del boletín · día de publicación no fijado</td><td>Bajo</td></tr>
      <tr><td colspan="6"><b>Fuera de ventana</b>: FGR 846/26 (26-nov; más de 177 años; Puente Grande) · Jiquipilco, Edomex, 181 años (publicado el 26; sin boletín de la FGJEM) · Campeche, 39 años (PorEsto 2026/11/26; sentencia del 25 {RES}) · Tabasco, boletines 5119 a 5127 (17 y 18-nov) · Mayatecún II, Champotón, 66 años (PorEsto 2026/11/6). <b>Retirado de candidatos</b>: Chihuahua, 16 años y 8 meses por homicidio (tercera edición; publicado el 25-nov: La Opción, Al Instante y El Bordo 20261125; sin boletín identificable).</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, por búsqueda dirigida a <code>fgr.org.mx</code> (portada y listados; contenido {RES}); comunicado DPE/5420/2026 del 27-nov listado en portada</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>20 de 32</b>, por búsqueda dirigida que devolvió páginas del dominio; acceso directo: 0 · BC, BCS, Chih, Dgo · NL · Jal, Col, Nay, Ags, Gto, Mich · Edomex, Pue · Ver, Tab · Gro, Oax, Chis, Yuc, QRoo</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b> por título en dominio estatal (Jalisco, comunicado 2196); cuerpo no leído</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>19</b> fiscalías estatales</td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code></td><td><b>0</b></td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>12</b>: Son (dominio sin páginas), Sin · Coah, Tamps, SLP, Zac · CDMX, Mor, Tlax, Hgo, Qro · Camp (dominio no localizado, séptima edición)</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td><b>Fuentes con error de acceso</b>: bloqueo de egreso: <code>curl</code> a <code>www.gob.mx/fgr</code>, 28-nov 16:57: código <code>000</code> · sin páginas: <code>fiscalia.sonora.gob.mx</code>, <code>ssp.guerrero.gob.mx</code>, <code>tabasco.gob.mx</code>, dominio de la FGE de Campeche</td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: <b>consulta propia</b> en 18 entidades; solo consulta amplia en 14 —BC, BCS, Son, Chih, Dgo · Jal, Col, Ags · Qro · Gro, Oax, Chis, Yuc, QRoo— · <b>armamento: 23 de 32 por dominio oficial</b>, todas <code>SIN RESULTADO INDEXADO EN VENTANA</code> salvo el boletín de la SSP de Veracruz del 27 (por título) · <code>NO REVISADA</code> (9): Son, Chih · Mor, Tlax, Hgo · Tab · Gro, Oax, QRoo</td></tr>
      <tr><td><b>Boletín federal</b></td><td>__FED17C__ · Defensa: último indexado, 14-nov · Guardia Nacional: sin aseguramientos de la ventana indexados · Semar: comunicados locales de noviembre (27-nov, {RES})</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b> (techo de política) · <code>BLOQUEO DE EGRESO REVERIFICADO EL 28-NOV: GOB.MX</code></td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Alto impacto</b>: {cnt["rojo"]} eventos en {len(ENT_ROJO)} entidades (ARG-160-001 a -004); {RPH} rojos por hora (cálculo propio).
      <br><b>2.</b> <b>Rojos por región</b>: Noroeste {RREG["Noroeste"]} · Occidente {RREG["Occidente"]} · Sureste {RREG["Sureste"]} · Noreste, Centro y Golfo 0 (cálculo propio).
      <br><b>3.</b> <b>Violencia operativa</b>: {cnt["amarillo"]} eventos, {MAZ} de ellos en Mazatlán; una agresión a policías de Investigación en Culiacán sin bajas.
      <br><b>4.</b> <b>Respuesta institucional</b>: {cnt["verde"]} acciones (ARG-160-012 a -016); ningún arma con cifra citable; ninguna sentencia integrable.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES SIN MÁS CON LOS DE OTRAS EDICIONES: VENTANA DE 32 H 54 MIN FRENTE A 18 H 19 MIN DE ARGOS 159; DOS ROJOS CON HORA ANTERIOR A LA APERTURA SOLO POR RESUMEN. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. DOS CORPORACIONES AGREDIDAS EN SINALOA EN UN MISMO DÍA</b> (ARG-160-002 y -009): policía municipal en El Tiro y policías de Investigación en Culiacán, dos días después de Navolato (ARG-159-REC-002); vínculo no acreditado. Línea: <b>vigilar la exposición de unidades municipales en los accesos rurales del norte de Mazatlán</b>.
      <br><b>2. VIOLENCIA CONTRA ACTORES POLÍTICOS EN SINALOA</b> (ARG-160-001 y -008): regidor asesinado en Culiacán y excandidato herido en Mazatlán el viernes 27; vínculo no acreditado. Línea: <b>mapear las agresiones a regidores, excandidatos y funcionarios municipales de Sinaloa en noviembre</b>.
      <br><b>3. VÍCTIMAS PRIVADAS DE LA LIBERTAD EN CHIAPAS Y HALLADAS EN EL ISTMO</b> (ARG-160-004): desaparición en el trayecto Cintalapa–Tuxtla {RES} y hallazgo en Tapanatepec, con mensaje atribuido a un grupo {RES}. Línea: <b>establecer si el corredor Cintalapa–Tapanatepec funciona como ruta de traslado de víctimas</b>.
      <br><b>4. HOMICIDIO MÚLTIPLE EN UN COMERCIO EN HORARIO DIURNO</b> (ARG-160-003): ataque a comensales en Chaparaco con huida en camioneta {RES}; vínculo con otros hechos no acreditado. Línea: <b>cruzar con los homicidios en negocios del libramiento Zamora–Jacona</b>.
      <br><b>5. PORTACIÓN DE ARMAS DE USO EXCLUSIVO EN EL CARIBE MEXICANO</b> (página de sentencias): tres condenas de cuatro años publicadas el 27 en Cancún, Playa del Carmen y Tulum, no integradas. Línea: <b>solicitar el rastreo de origen de las armas aseguradas en esos tres casos</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>gabinetedeseguridad.gob.mx</b> — sin lectura directa; cifras preliminares de homicidio de la ventana no vistas · <b>SESNSP e INEGI</b>: <code>NO REVISADOS</code> en esta edición.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "acciones del 26-nov: republicadores (RED113 2026/11; Tallapolítica); la portada de <code>gob.mx/sspc</code> lista Tamazula · acciones del 27-nov: <code>SIN RESULTADO INDEXADO EN VENTANA</code> por día, por agregado y por título · acciones del 28-nov: <code>SIN RESULTADO INDEXADO EN VENTANA</code> · señuelo de año: «27 de noviembre de 2025» · contenido <code>SOLO POR RESUMEN</code>")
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
