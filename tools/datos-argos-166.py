# -*- coding: utf-8 -*-
"""Generador de datos de ARGOS 166.
Uso: python3 tools/datos-argos-166.py reports/argos-2026-12-05.html reports/argos-2026-12-06.html
Ventana: 5-dic 13:22 → 6-dic 09:32 CDMX (20 h 10 min; sáb 5 · dom 6). Archivo: argos-2026-12-06.html.
La hora de «Consulta» se fija con la variable ARGOS_CONSULTA (HH:MM) desde la primera vuelta."""
import sys, re, json, os, html as H

NUM, FECHA, HORA = "166", "2026-12-06", "09:32"
CONSULTA = "2026-12-06, última búsqueda " + os.environ.get("ARGOS_CONSULTA", "__CONSULTA__")
DUR = "20 h 10 min"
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
RET = "<code>SI RESULTA ANTERIOR A LAS 13:22 DEL 5, ES DE LA VENTANA DE ARGOS 165 Y SE RETIRA DE ESTE TOTAL</code>"
RETP = "<code>DÍA DE LA ACCIÓN NO PUBLICADO: SI ES ANTERIOR A LAS 13:22 DEL 5, ES EVENTO ANTERIOR Y SE RETIRA DE ESTE TOTAL</code>"
FU = "<code>FUENTE ÚNICA</code>"
DSR = "<code>DÍA SOLO POR RESUMEN</code>"
NOD = "<b>ningún detenido publicado</b>"
QNI = "<code>QUIÉN INICIÓ NO DETERMINADO</code>"
CND = "<code>CANTIDAD NO DETERMINADA</code>"
EAP = "<code>EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE</code>"
PD = "<code>POSIBLE DUPLICIDAD — NO INTEGRAR AL TOTAL HASTA VALIDACIÓN</code>"
SEMC = "gob.mx/semar, «Tras repeler una agresión armada en Concordia, Sinaloa, elementos de Marina y SSPC detienen a dos personas», 6-dic 09:13 (leído)"
FGEG = "fiscaliaguerrero.gob.mx, aprehensión de Gregorio «N», 5-dic 15:22 (leído)"
# ---------------------------------------------------------------- HECHOS PROPIOS
# mu = muertos por agresión, he = heridos, cu = cuerpos o restos hallados sin causa de muerte informada por autoridad
# (cálculo propio derivado del arreglo, nunca escrito a mano). Agresores abatidos y agresores heridos: fuera de mu y he.
def _am(i, mun, colonia, tit, fech, mu=1, he=0, conf="★★★☆☆", R=2, N=0, desl="", hk=10, hora="tarde del sábado (solo por resumen)", panel=None, vic="1 hombre muerto", campo="hora solo por resumen; ninguna fuente institucional", estado="MX-SIN", region="Noroeste", ent="Sinaloa", title=None, extra="", fecha="2026-12-05", dia="SÁB 5-DIC, POR RUTA", marca=None, ftxt=None):
    return dict(id=f"ARG-166-{i:03d}", estado=estado, region=region, color="amarillo", impacto="pequeno", fecha=fecha, hora=hora, mu=mu, he=he, cu=0, hk=hk,
      ent=ent, mun=f"{mun} ({colonia})", dia=dia, fecha_txt=ftxt or f"sábado 5-dic, por ruta; {hora}",
      title=title, hecho=f"{mun} · <code>{colonia.upper()}</code> · {tit} · " + (marca or (AP + " · " + RET)) + f" · <b>{vic}</b>, por titular{extra} · " + NOD,
      panel=panel or f"<b>{vic}</b>", inst=SB, nac="—" if not N else "El Universal (balance)", conf=conf, campo=campo, I=0, N=N, R=R, A=0,
      fechadas=fech, estatus="Parcialmente corroborado" if conf == "★★★☆☆" else "Pendiente de corroboración", arm=None, desl=desl)

E = [
 # ======================= ROJOS
 dict(id="ARG-166-001", estado="MX-SIN", region="Noroeste", color="rojo", impacto="grande", fecha="2026-12-05", hora="día y hora del hecho no publicados; difundido el sábado 5, por ruta", mu=0, he=0, cu=0, hk=20,
  ent="Sinaloa", mun="Concordia (poblado La Escondida)", dia="SÁB 5-DIC, POR RUTA DE PUBLICACIÓN",
  fecha_txt="difundido el sábado 5-dic, por ruta; día y hora del hecho no publicados",
  title="SINALOA · CONCORDIA — AGREDEN A MARINA Y SSPC DURANTE LABORES DE BÚSQUEDA DE PERSONAS DESAPARECIDAS EN LA ESCONDIDA: OCHO AGRESORES ABATIDOS, LANZAGRANADAS ASEGURADO",
  hecho="Poblado La Escondida, Concordia · comunicado Marina–SSPC del 6-dic 09:13 (leído): «personal naval y de SSPC se trasladó a la zona para realizar labores de búsqueda de personas desaparecidas. Durante estas acciones, los elementos fueron agredidos con disparos de arma de fuego» · difundido el sábado 5-DIC, por ruta (Los Noticieristas 2026/12/5: «Abaten 8 y detienen a 2 tras ataque a marinos y policías en Concordia»; Expansión 2026/12/05; La Razón 2026/12/05) · día y hora del hecho no publicados · " + AP + " · " + RET + " · <b>8 agresores abatidos</b> (comunicado) · sin bajas federales publicadas · en seguimiento a la acción del 28-nov en Mazatlán contra una célula de «Los Chapitos» (comunicado) · <b>5 armas largas, 1 lanzagranadas, «más de 2 mil 300 cartuchos»</b> (" + CND + "), cargadores sin cifra, chalecos y placas balísticas (comunicado) · detención de dos: ARG-166-017 · ARG-166-ARM-001",
  panel="<b>Agresión a personal en búsqueda de desaparecidos</b>: 8 agresores abatidos; lanzagranadas", inst="Marina · SSPC (comunicado leído)", nac="El Universal · Heraldo · Expansión · La Razón · Infobae", conf="★★★★☆",
  campo="día y hora del hecho no publicados", I=2, N=8, R=4, A=0,
  fechadas=["gob.mx/semar (6-dic 09:13)", "Los Noticieristas (2026/12/5)", "Expansión (2026/12/05)"], estatus="Confirmado", arm="ARG-166-ARM-001",
  desl="Sin ficha previa de La Escondida. Homicidio junto al panteón de Mesillas (ARG-165-010) y aseguramiento del Ejército en Mesillas (ARG-165-ARM-006): otro poblado y otro día; no se atan. SSPC republicó el comunicado a las 09:34 del 6, después del cierre."),
 dict(id="ARG-166-002", estado="MX-VER", region="Golfo", color="rojo", impacto="mediano", fecha="2026-12-05", hora="«noche», por titular; minutos después de las 18:00 (solo por resumen)", mu=2, he=0, cu=0, hk=19,
  ent="Veracruz", mun="Coatzacoalcos (col. Rafael Hernández Ochoa)", dia="SÁB 5-DIC, NOCHE POR TITULAR",
  fecha_txt="sábado 5-dic, por ruta; «noche», por titular",
  title="VERACRUZ · COATZACOALCOS — ASESINAN EN SU DOMICILIO A UN DIRIGENTE O EXDIRIGENTE REGIONAL DE LA CATEM Y A SU CHOFER",
  hecho="Coatzacoalcos · <code>COL. RAFAEL HERNÁNDEZ OCHOA</code>, calle Nuño de Balboa " + PR + " · sábado 5-DIC, por ruta (La Jornada 2026/12/05: «Asesinan a dirigente regional de CATEM y a su chofer en Coatzacoalcos, Veracruz»; Latinus 2026/12/5) · «Noche de violencia en Coatzacoalcos: se registra ataque armado en la colonia Rafael Hernández Ochoa», por titular (Diario del Istmo 20261205) · minutos después de las 18:00 " + PR + " · <b>2 hombres muertos</b>: dirigente regional de la CATEM, o exdirigente, y su chofer, por titular (🔴 homicidio múltiple) · ataque en su domicilio " + PR + " · FGE Veracruz abrió carpeta " + PR + " · " + NOD,
  panel="<b>2 muertos</b>: dirigente sindical y su chofer", inst=SB, nac="La Jornada · Latinus · La Silla Rota · Proceso", conf="★★★☆☆",
  campo="cargo vigente contradicho; ninguna fuente institucional", I=0, N=5, R=4, A=0,
  fechadas=["La Jornada (2026/12/05)", "Latinus (2026/12/5)", "Proceso (2026/12/6)"], estatus="Parcialmente corroborado", arm=None,
  desl="Sin ficha previa en la col. Rafael Hernández Ochoa. Distinto de ARG-165-011 (col. Fertimex). La CATEM se deslinda: habría dejado el sindicato en 2021 (Diario del Istmo 20261206, " + RES + ")."),
 dict(id="ARG-166-003", estado="MX-OAX", region="Sureste", color="rojo", impacto="mediano", fecha="2026-12-05", hora="mañana del sábado (solo por resumen)", mu=2, he=0, cu=0, hk=18,
  ent="Oaxaca", mun="Santo Domingo Tehuantepec (col. Benito Juárez)", dia="SÁB 5-DIC, POR RUTA",
  fecha_txt="sábado 5-dic, por ruta; mañana, solo por resumen",
  title="OAXACA · TEHUANTEPEC — ATACAN A BALAZOS UN MOTOTAXI: MUEREN UNA PASAJERA Y EL CONDUCTOR; UN NIÑO DE DOS AÑOS SOBREVIVE",
  hecho="Santo Domingo Tehuantepec · <code>COL. BENITO JUÁREZ</code>, cerca del parque Badu Huinni " + PR + " · sábado 5-DIC, por ruta (Primera Línea 2026/12/05: «En ataque armado asesinan a mujer y a mototaxista en Tehuantepec y, también en el Istmo, disparan contra autobús de pasajeros») · mañana " + PR + ": si se acredita, es de la ventana de 165, que no lo publicó · " + AP + " · " + RET + " · <b>2 muertos: una mujer, pasajera, y el mototaxista</b>, por titular (🔴 homicidio múltiple); 25 o 26 años y ~45 años " + PR + "; el conductor murió en el hospital " + PR + " · <b>niño de ~2 años ileso</b>, bajo resguardo del DIF municipal " + PR + " · " + NOD,
  panel="<b>2 muertos</b> en un mototaxi; un niño ileso", inst=SB, nac="Meganoticias", conf="★★★☆☆",
  campo="hora solo por resumen; ninguna fuente institucional", I=0, N=1, R=4, A=0,
  fechadas=["Primera Línea (2026/12/05)"], estatus="Parcialmente corroborado", arm=None,
  desl="Sin ficha previa. Distinto de ARG-166-007 (autobús de la Transístmica, mismo día): Primera Línea los publica juntos; otro lugar y otro blanco. Taller de Tehuantepec con tres muertos (Imparcial de Oaxaca, sin fecha): no se ata."),
 dict(id="ARG-166-004", estado="MX-SIN", region="Noroeste", color="rojo", impacto="mediano", fecha="2026-12-05", hora="~15:30 local, ~16:30 CDMX (solo por resumen)", mu=1, he=3, cu=0, hk=17,
  ent="Sinaloa", mun="Mazatlán (col. Valles del Ejido)", dia="SÁB 5-DIC, POR RUTA",
  fecha_txt="sábado 5-dic, por ruta; ~15:30 local, solo por resumen",
  title="SINALOA · MAZATLÁN — ATAQUE A BALAZOS EN VALLES DEL EJIDO: UN ADOLESCENTE DE 16 AÑOS MUERTO Y TRES HERIDOS, DOS DE ELLOS MENORES",
  hecho="Mazatlán · <code>COL. VALLES DEL EJIDO</code> (Valle del Ejido en Noroeste) · sábado 5-DIC, por ruta (Línea Directa 2026-12-05: «Ataque a balazos deja un adolescente sin vida y tres lesionados en Valles del Ejido en Mazatlán»; Luz Noticias 2026-12-05: «Adolescente de 16 años fallece en ataque armado en Valles del Ejido») · ~15:30 local " + PR + " · " + AP + " · " + RET + " · <b>1 adolescente de 16 años muerto y 3 heridos</b>, por titular; Los Noticieristas titula «dos heridos»; dos heridos menores y un adulto de 29 " + PR + " (🔴 víctimas múltiples con menores) · " + NOD,
  panel="<b>1 adolescente muerto y 3 heridos</b>, dos menores", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora y edades de los heridos solo por resumen; heridos 3 o 2 entre titulares", I=0, N=0, R=6, A=0,
  fechadas=["Línea Directa (2026-12-05)", "Luz Noticias (2026-12-05)", "Los Noticieristas (2026/12/5)"], estatus="Parcialmente corroborado", arm=None,
  desl="Sin ficha previa en Valles del Ejido. Distinto de ARG-166-011 a -014 (otras colonias de Mazatlán, el mismo sábado). Heridos: 3 (Línea Directa, Noroeste) o 2 (Los Noticieristas); un herido se retiró por su cuenta " + PR + "."),
 dict(id="ARG-166-005", estado="MX-BCN", region="Noroeste", color="rojo", impacto="mediano", fecha="2026-12-05", hora="mañana del sábado (solo por resumen)", mu=0, he=0, cu=0, hk=16,
  ent="Baja California", mun="Mexicali (zona de la Miguel Alemán)", dia="SÁB 5-DIC, POR RUTA",
  fecha_txt="sábado 5-dic, por ruta; mañana, solo por resumen",
  title="BAJA CALIFORNIA · MEXICALI — LOCALIZAN RESTOS ÓSEOS EN LA MIGUEL ALEMÁN, PUNTO DE HALLAZGOS PREVIOS",
  hecho="Mexicali · <code>MIGUEL ALEMÁN</code> · sábado 5-DIC, por ruta (El Imparcial 2026/12/05: «Nuevamente localizan restos óseos en la Miguel Alemán») · mañana " + PR + ": si se acredita, es de la ventana de 165, que no lo publicó · " + AP + " · " + RET + " · <b>restos óseos</b>, número de víctimas no publicado (🔴 hallazgo de restos humanos) · localizados por la Célula de Búsqueda e Investigación de Desaparición Forzada de BC " + PR + " · " + FU,
  panel="<b>Restos óseos</b>; número de víctimas no publicado", inst=SB, nac="—", conf="★★☆☆☆",
  campo="fuente única; número de víctimas y hora no publicados", I=0, N=0, R=1, A=0,
  fechadas=["El Imparcial (2026/12/05)"], estatus="Pendiente de corroboración", arm=None,
  desl="FUENTE ÚNICA. Mismo sitio que ARG-146-011 (fosa del 2-nov y segundo hallazgo del 3-nov): otro hallazgo, no actualización de aquel."),
 # ======================= AMARILLOS
 dict(id="ARG-166-006", estado="MX-MIC", region="Occidente", color="amarillo", impacto="pequeno", fecha="2026-12-05", hora="minutos antes de las 17:00 (solo por resumen)", mu=1, he=1, cu=0, hk=15,
  ent="Michoacán", mun="Uruapan (col. Ampliación Morelos o Sol Azteca, inmediaciones del Cereso)", dia="SÁB 5-DIC, POR RUTA",
  fecha_txt="sábado 5-dic, por ruta; ~17:00, solo por resumen",
  title="MICHOACÁN · URUAPAN — ATAQUE ARMADO EN LAS INMEDIACIONES DEL CERESO: UN MUERTO Y UN HERIDO",
  hecho="Uruapan · <code>COL. AMPLIACIÓN MORELOS O SOL AZTECA</code>, inmediaciones del Cereso; colonias contiguas " + PR + " · sábado 5-DIC, por ruta (Red Michoacán 2026/12/05: «Ataque armado deja un muerto y un herido, en las inmediaciones del Cereso de Uruapan»; Changoonga 2026/12/05) · minutos antes de las 17:00 " + PR + " · " + AP + " · " + RET + " · <b>1 muerto y 1 herido</b>, por titular (🟡 homicidio doloso único) · herido bajo custodia " + PR + " · " + NOD,
  panel="<b>1 muerto y 1 herido</b> junto al Cereso", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora y colonia solo por resumen; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Red Michoacán (2026/12/05)", "Changoonga (2026/12/05)"], estatus="Parcialmente corroborado", arm=None,
  desl="Republicaciones (IMN, MiMorelia, Respuesta, La Voz de Michoacán) cuentan como una fuente. Colonia: Ampliación Morelos (calle Águilas) o Sol Azteca (calle Sauco, Quadratín sin fecha); contiguas " + PR + "."),
 dict(id="ARG-166-007", estado="MX-OAX", region="Sureste", color="amarillo", impacto="pequeno", fecha="2026-12-05", hora="~15:45 (solo por resumen)", mu=0, he=0, cu=0, hk=14,
  ent="Oaxaca", mun="Tehuantepec–Salina Cruz (carretera Transístmica)", dia="SÁB 5-DIC, POR RUTA",
  fecha_txt="sábado 5-dic, por ruta; ~15:45, solo por resumen",
  title="OAXACA · ISTMO — DISPARAN DESDE UN VEHÍCULO CONTRA UN AUTOBÚS DE PASAJEROS EN LA TRANSÍSTMICA; SIN HERIDOS",
  hecho="Carretera Transístmica, tramo Tehuantepec–Salina Cruz, cerca de una tienda Zetuna " + PR + " · sábado 5-DIC, por ruta (Oaxaca Capital 2026/12/05: «A balazos atacan autobús en el Istmo; pasajeros viven momentos de terror»; Primera Línea 2026/12/05) · ~15:45 " + PR + " · " + AP + " · " + RET + " · autobús de Transportes Istmeños rumbo a Juchitán " + PR + "; «saldo blanco», por titular (El Piñero, sin fecha en la ruta) (🟡 agresión armada focalizada) · " + NOD,
  panel="<b>Autobús de pasajeros baleado</b>; sin heridos", inst=SB, nac="—", conf="★★★☆☆",
  campo="hora y tramo solo por resumen; ninguna fuente institucional", I=0, N=0, R=3, A=0,
  fechadas=["Oaxaca Capital (2026/12/05)", "Primera Línea (2026/12/05)"], estatus="Parcialmente corroborado", arm=None,
  desl="Distinto de ARG-166-003. Municipio: Tehuantepec o Salina Cruz (El Piñero titula Salina Cruz)."),
 _am(8, "Chihuahua", "av. Desarrollo, frente a Palma Real", "sábado 5-DIC, por ruta (El Diario de Chihuahua 2026/dec/05: «Ataque armado deja un muerto y un vehículo volcado al norte de la ciudad»; En Blanco y Negro 2026/12/05: «Ejecutan a conductor en la avenida Desarrollo; choca y vuelca otro auto») · noche " + PR,
     ["El Diario de Chihuahua (2026/dec/05)", "En Blanco y Negro (2026/12/05)"], hk=13, hora="noche del sábado (solo por resumen)", estado="MX-CHH", ent="Chihuahua",
     vic="1 hombre muerto", extra=", ~30 años " + PR + " (🟡 homicidio doloso único) · atacado al conducir; su auto choca con otro estacionado, que vuelca; atacantes en un Tsuru " + PR,
     title="CHIHUAHUA · CHIHUAHUA — EJECUTAN A UN CONDUCTOR EN LA AVENIDA DESARROLLO; SU AUTO CHOCA Y VUELCA OTRO VEHÍCULO",
     panel="<b>1 muerto</b>, conductor atacado en marcha", desl="Sin ficha previa en la av. Desarrollo."),
 _am(9, "Cuauhtémoc", "fracc. Independencia, calle Ferrocarril", "sábado 5-DIC, por ruta (El Diario de Chihuahua 2026/dec/05: «Ataque armado deja un herido y un adolescente muerto»)",
     ["El Diario de Chihuahua (2026/dec/05)"], he=1, R=3, hk=12, hora="no publicada", estado="MX-CHH", ent="Chihuahua",
     vic="1 adolescente muerto y 1 herido", extra="; 16 años el fallecido; herido adulto, 22 años " + PR + " (🟡 homicidio doloso único) · casquillos .223 y 9 mm; SUV café se retiró " + PR + " · FGE Zona Occidente " + PR,
     title="CHIHUAHUA · CUAUHTÉMOC — ATAQUE ARMADO EN EL FRACCIONAMIENTO INDEPENDENCIA: UN ADOLESCENTE MUERTO Y UN HERIDO",
     panel="<b>1 adolescente muerto y 1 herido</b>", campo="hora no publicada; colonia, edades y calibres solo por resumen",
     desl="El Observador de Chihuahua y La Parada Digital, sin fecha en la ruta: mismo hecho. Valle Escondido (adolescente de 14 años): otro hecho y otra fecha."),
 _am(10, "Culiacán", "fracc. Villa Bonita", "sábado 5-DIC, por ruta (Los Noticieristas 2026/12/5: «Ejecutan a balazos a intendente en Villa Bonita de Culiacán, Sinaloa»; Línea Directa 2026-12-05) · ~12:00–12:30 local, 13:00–13:30 CDMX " + PR,
     ["Los Noticieristas (2026/12/5)", "Línea Directa (2026-12-05)"], N=1, R=3, hk=12, hora="~12:00–12:30 local, ~13:00–13:30 CDMX (solo por resumen)",
     vic="1 hombre muerto", extra=", intendente de secundaria, 40 años " + PR + " (🟡 homicidio doloso único) · dos hombres en motocicleta, en la cochera de una vivienda " + PR,
     title="SINALOA · CULIACÁN — ASESINAN A UN INTENDENTE DE SECUNDARIA EN LA COCHERA DE UNA VIVIENDA DE VILLA BONITA",
     panel="<b>1 muerto</b>, intendente escolar", campo="hora solo por resumen, en la frontera de apertura",
     desl="Villa Bonita en ARG-97-001 y ARG-140-004: otros hechos. Detención de dos por militares (Línea Directa 2026-12-05, titular) sin confirmación oficial " + PR + ": no se abre ficha verde."),
 _am(11, "Mazatlán", "col. Montuosa", "sábado 5-DIC, por ruta (Línea Directa 2026-12-05; Los Noticieristas 2026/12/5: «Ejecutan a balazos a un hombre en la colonia Montuosa en Mazatlán»)",
     ["Línea Directa (2026-12-05)", "Los Noticieristas (2026/12/5)"], hk=11, vic="1 hombre muerto", extra=", en su domicilio (🟡 homicidio doloso único)",
     title="SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN HOMBRE EN SU DOMICILIO DE LA COLONIA MONTUOSA", panel="<b>1 muerto</b> en su domicilio",
     desl="Distinto de ARG-166-004, -012 a -014."),
 _am(12, "Mazatlán", "fracc. Santa Fe, av. Del Toro", "sábado 5-DIC, por ruta (Línea Directa 2026-12-05: «Asesinan a balazos a Hilda dentro de un negocio de agua purificada en Santa Fe, Mazatlán»; Los Noticieristas 2026/12/5: «Ataque armado en purificadora deja sin vida a una mujer en Mazatlán»)",
     ["Línea Directa (2026-12-05)", "Los Noticieristas (2026/12/5)"], N=1, hk=11, vic="1 mujer muerta", extra=", 40 años " + PR + ", dentro de un negocio de agua purificada (🟡 homicidio doloso único; sin calificación de feminicidio por autoridad)",
     title="SINALOA · MAZATLÁN — ASESINAN A UNA MUJER DENTRO DE UN NEGOCIO DE AGUA PURIFICADA EN SANTA FE", panel="<b>1 mujer muerta</b> en un negocio",
     desl="El Universal titula un balance del fin de semana («…atacan a mujer en negocio de agua purificada», sin fecha en la ruta): agregado, no fuente del hecho."),
 _am(13, "Mazatlán", "fracc. Villa Galaxia", "sábado 5-DIC, por ruta (Línea Directa 2026-12-05: «Hombre es asesinado a balazos en calles del fraccionamiento Villa Galaxia, en Mazatlán»)",
     ["Línea Directa (2026-12-05)"], conf="★★☆☆☆", R=1, hk=10, hora="no publicada", vic="1 hombre muerto", extra=", en la calle (🟡 homicidio doloso único) · " + FU,
     title="SINALOA · MAZATLÁN — ASESINAN A BALAZOS A UN HOMBRE EN CALLES DEL FRACCIONAMIENTO VILLA GALAXIA", panel="<b>1 muerto</b> en la calle",
     campo="fuente única; hora no publicada", desl="FUENTE ÚNICA."),
 _am(14, "Mazatlán", "col. Constitución", "sábado 5-DIC, por ruta (Los Noticieristas 2026/12/5: «Ejecutan a balazos a hombre en la colonia Constitución en Mazatlán») · tarde " + PR,
     ["Los Noticieristas (2026/12/5)"], conf="★★☆☆☆", R=1, hk=10, vic="1 hombre muerto", extra=" (🟡 homicidio doloso único) · " + FU,
     title="SINALOA · MAZATLÁN — EJECUTAN A BALAZOS A UN HOMBRE EN LA COLONIA CONSTITUCIÓN", panel="<b>1 muerto</b>",
     campo="fuente única; hora solo por resumen", desl="FUENTE ÚNICA. Cláusula de ARG-164-002 (Constitución u Olímpica): otro hecho, del 2-dic."),
 _am(15, "Cosoleacaque", "autopista Nuevo Teapa–Cosoleacaque", "sábado 5-DIC, por ruta (Diario del Istmo 20261205: «Hallan a hombre ejecutado a un costado de la autopista Nuevo Teapa-Cosoleacaque»)",
     ["Diario del Istmo (20261205)"], conf="★★☆☆☆", R=1, hk=9, hora="no publicada", estado="MX-VER", region="Golfo", ent="Veracruz",
     vic="1 hombre muerto", extra=", hallado ejecutado (🟡 homicidio doloso único) · " + FU,
     title="VERACRUZ · COSOLEACAQUE — HALLAN A UN HOMBRE EJECUTADO A UN COSTADO DE LA AUTOPISTA NUEVO TEAPA–COSOLEACAQUE", panel="<b>1 muerto</b>, hallado en la autopista",
     campo="fuente única; hora no publicada", desl="FUENTE ÚNICA. Distinto de ARG-166-002 y de ARG-165-011."),
 _am(16, "Culiacán", "fracc. Cañadas", "publicado el domingo 6-DIC, por ruta (Línea Directa 2026-12-06: «Hieren a balazos a conductor de automóvil en Cañadas, Culiacán») · minutos antes de las 23:00 " + PR + "; día del hecho no fijado",
     ["Línea Directa (2026-12-06)"], mu=0, he=1, conf="★★☆☆☆", R=1, hk=9, hora="minutos antes de las 23:00 (solo por resumen); día no fijado",
     vic="1 herido", extra=", conductor de un automóvil (🟡 agresión armada focalizada) · " + FU, marca=FR, fecha="2026-12-06", dia="PUBL. DOM 6-DIC, POR RUTA",
     ftxt="publicado el domingo 6-dic, por ruta; día del hecho no fijado",
     title="SINALOA · CULIACÁN — HIEREN A BALAZOS A UN CONDUCTOR EN EL FRACCIONAMIENTO CAÑADAS", panel="<b>1 herido</b>, conductor",
     campo="fuente única; día y hora del hecho no fijados", desl="FUENTE ÚNICA."),
 # ======================= VERDES
 dict(id="ARG-166-017", estado="MX-SIN", region="Noroeste", color="verde", impacto="mediano", fecha="2026-12-05", hora="día y hora no publicados; difundida el sábado 5, por ruta", mu=0, he=0, cu=0, hk=12,
  ent="Sinaloa", mun="Concordia (poblado La Escondida)", dia="SÁB 5-DIC, POR RUTA DE PUBLICACIÓN",
  fecha_txt="difundida el sábado 5-dic, por ruta; día y hora no publicados",
  title="SINALOA · CONCORDIA — MARINA Y SSPC DETIENEN A DOS PRESUNTOS INTEGRANTES DE «LOS CHAPITOS» TRAS LA AGRESIÓN DE LA ESCONDIDA",
  hecho="Poblado La Escondida, Concordia · comunicado Marina–SSPC del 6-dic 09:13 (leído) · " + AP + " · " + RET + " · Marina y SSPC · <b>2 detenidos</b>, Jean Eduardo «N», 24 años, y Carlos Bernardo «N», 22 años, presuntamente vinculados con «Los Chapitos» (comunicado) · puestos a disposición del Ministerio Público con lo asegurado (comunicado) · agresión: ARG-166-001 · ARG-166-ARM-001",
  panel="<b>2 detenidos</b> tras la agresión de La Escondida", inst="Marina · SSPC (comunicado leído)", nac="Heraldo · La Razón · Expansión", conf="★★★★☆",
  campo="día y hora de la detención no publicados", I=2, N=3, R=2, A=0,
  fechadas=["gob.mx/semar (6-dic 09:13)", "La Razón (2026/12/05)"], estatus="Confirmado", arm="ARG-166-ARM-001",
  desl="Mismo operativo que ARG-166-001: dos fichas por regla (agresión y detención). Los 2 detenidos son los de ARG-166-ARM-001: se cuentan una sola vez."),
 dict(id="ARG-166-018", estado="MX-GRO", region="Sureste", color="verde", impacto="pequeno", fecha="2026-12-05", hora="comunicado del 5-dic a las 15:22; día de la captura no publicado", mu=0, he=0, cu=0, hk=11,
  ent="Guerrero", mun="Ometepec (Zacualpan); lugar de la captura no publicado", dia="PUBL. SÁB 5-DIC 15:22",
  fecha_txt="publicado el sábado 5-dic a las 15:22; día de la captura no publicado",
  title="GUERRERO · OMETEPEC — APREHENDEN AL SEGUNDO IMPLICADO EN EL HOMICIDIO DE DOS MUJERES, UNA DE ELLAS DOCENTE, EN ZACUALPAN",
  hecho="Comunicado de la FGE Guerrero del sábado 5-DIC 15:22 (leído); día de la captura no publicado · " + RETP + " · FGE Guerrero, con Defensa y GN · <b>1 detenido</b>, Gregorio «N», por orden de aprehensión por homicidio calificado (comunicado) · hecho del 9-sep-2026 en Zacualpan: dos mujeres atacadas a balazos en un domicilio, una de ellas docente de secundaria (comunicado) · segundo detenido; el primero, Eduardo «N», el 2-dic en Juchitán (comunicado) · no figura en los agregados federales del 2 y del 3-dic",
  panel="<b>1 detenido</b> por el homicidio de dos mujeres", inst="FGE Guerrero (comunicado leído)", nac="—", conf="★★★★☆",
  campo="día de la captura no publicado", I=1, N=0, R=2, A=0,
  fechadas=["fiscaliaguerrero.gob.mx (5-dic 15:22)"], estatus="Confirmado", arm=None,
  desl="Captura de Eduardo «N» (2-dic): vista por ARGOS 165, hecho anterior. Quadratín («Cae segundo implicado en crimen de maestra y comerciante en Ometepec») y El Sur, sin fecha en la ruta: mismo hecho."),
]

# ---------------------------------------------------------------- CAMPOS CRIMINOLÓGICOS (lo que lee el mando)
F = {
 "001": dict(tipo="autoridad", lug="Poblado La Escondida, Concordia; campamentos improvisados (comunicado)", cuando="Difundido sáb 5-dic (ruta) · día y hora del hecho no publicados", vic="<b>Personal de Marina y SSPC en labores de búsqueda de personas desaparecidas</b> (comunicado) · sin bajas publicadas", agr="<b>Célula de «Los Chapitos»</b>, presuntamente (comunicado) · <b>8 abatidos</b> · <b>2 detenidos</b> (ARG-166-017)", modus="<b>Agresión con armas de fuego contra brigada de búsqueda</b> en zona de campamentos (comunicado)", armas="<b>5 armas largas, 1 lanzagranadas</b>; «más de 2 mil 300 cartuchos», sin cifra exacta; cargadores sin cifra; chalecos y placas balísticas (comunicado)", aut="Marina · SSPC", rsv="día y hora no publicados"),
 "002": dict(tipo="homicidio", lug="Domicilio en la col. Rafael Hernández Ochoa, Coatzacoalcos (titular); calle Nuño de Balboa (resumen)", cuando="Sáb 5-dic · noche (titular); ~18:00 (resumen)", vic="<b>2 hombres muertos</b>: dirigente o exdirigente regional de la CATEM y su chofer (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado en domicilio</b> contra un dirigente sindical (titulares)", armas="Arma de fuego; calibre no publicado", aut="FGE Veracruz (resumen)", rsv="cargo vigente contradicho"),
 "003": dict(tipo="homicidio", lug="Col. Benito Juárez, cerca del parque Badu Huinni, Tehuantepec (resumen)", cuando="Sáb 5-dic · mañana (resumen)", vic="<b>2 muertos</b>: mujer pasajera, 25 o 26 años, y mototaxista, ~45 (titular y resumen) · <b>niño de ~2 años ileso</b> (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra un mototaxi en servicio</b> (titulares)", armas="Arma de fuego; calibre no publicado", aut="FGE Oaxaca · DIF municipal (resumen)", rsv="hora por resumen"),
 "004": dict(tipo="homicidio", lug="Col. Valles del Ejido, Mazatlán (titulares)", cuando="Sáb 5-dic · ~15:30 local (resumen)", vic="<b>1 adolescente de 16 años muerto</b> (titular) · <b>3 heridos</b> (titular): dos menores y un adulto de 29 (resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos contra un grupo en la vía pública</b> (titulares)", armas="Arma de fuego; calibre no publicado", aut="FGE Sinaloa (resumen)", rsv="heridos 3 o 2"),
 "005": dict(tipo="hallazgo", lug="Zona de la Miguel Alemán, Mexicali (titular); punto de hallazgos previos", cuando="Sáb 5-dic · mañana (resumen)", vic="<b>Restos óseos</b>; número de víctimas no publicado (titular)", agr="—", modus="Restos en un sitio de hallazgos recurrentes (titular: «nuevamente»)", armas="—", aut="Célula de Búsqueda e Investigación de Desaparición Forzada de BC (resumen)", rsv="fuente única"),
 "006": dict(tipo="homicidio", lug="Inmediaciones del Cereso de Uruapan; col. Ampliación Morelos o Sol Azteca (resumen)", cuando="Sáb 5-dic · minutos antes de las 17:00 (resumen)", vic="<b>1 muerto y 1 herido</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado en la vía pública</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="colonia por resumen"),
 "007": dict(tipo="agresion", lug="Carretera Transístmica, tramo Tehuantepec–Salina Cruz (resumen)", cuando="Sáb 5-dic · ~15:45 (resumen)", vic="Pasajeros de un autobús de Transportes Istmeños · <b>sin heridos</b> (titular: «saldo blanco»)", agr="Disparos desde un vehículo (resumen) · <b>0 detenidos</b>", modus="<b>Disparos contra un autobús de pasajeros en marcha</b> (titulares)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "008": dict(tipo="homicidio", lug="Av. Desarrollo, frente a Palma Real, norte de Chihuahua (titular y resumen)", cuando="Sáb 5-dic · noche (resumen)", vic="<b>1 hombre muerto</b>, ~30 años, conductor (titular y resumen)", agr="Atacantes en un Tsuru; huyen (resumen) · <b>0 detenidos</b>", modus="<b>Ataque a un conductor en marcha</b>; su auto choca y vuelca otro (titulares)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "009": dict(tipo="homicidio", lug="Calle Ferrocarril, fracc. Independencia, Cuauhtémoc (resumen)", cuando="Sáb 5-dic · hora no publicada", vic="<b>1 adolescente muerto</b>, 16 años, y <b>1 herido</b>, adulto (titular y resumen)", agr="SUV café se retira (resumen) · <b>0 detenidos</b>", modus="<b>Ataque armado en la vía pública</b> (titular)", armas="<b>Casquillos .223 y 9 mm</b> (resumen)", aut="FGE Zona Occidente (resumen)", rsv="calibres por resumen"),
 "010": dict(tipo="homicidio", lug="Cochera de una vivienda, fracc. Villa Bonita, Culiacán (titulares)", cuando="Sáb 5-dic · ~12:00–12:30 local (resumen)", vic="<b>1 hombre muerto</b>, intendente de secundaria, 40 años (titular y resumen)", agr="Dos hombres en motocicleta (resumen) · detención no confirmada oficialmente", modus="<b>Ejecución al llegar a un domicilio</b> (titulares)", armas="Arma de fuego; calibre no publicado", aut="Ejército, según medios", rsv="frontera de apertura"),
 "011": dict(tipo="homicidio", lug="Domicilio en la col. Montuosa, Mazatlán (titulares)", cuando="Sáb 5-dic · tarde (resumen)", vic="<b>1 hombre muerto</b> (titulares)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos en su domicilio</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "012": dict(tipo="homicidio", lug="Negocio de agua purificada, fracc. Santa Fe, av. Del Toro, Mazatlán (titulares y resumen)", cuando="Sáb 5-dic · tarde (resumen)", vic="<b>1 mujer muerta</b>, 40 años (titular y resumen)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque armado dentro de un comercio</b> (titulares)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="hora por resumen"),
 "013": dict(tipo="homicidio", lug="Calles del fracc. Villa Galaxia, Mazatlán (titular)", cuando="Sáb 5-dic · hora no publicada", vic="<b>1 hombre muerto</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a balazos en la calle</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="fuente única"),
 "014": dict(tipo="homicidio", lug="Col. Constitución, Mazatlán (titular)", cuando="Sáb 5-dic · tarde (resumen)", vic="<b>1 hombre muerto</b> (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ejecución a balazos</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="fuente única"),
 "015": dict(tipo="homicidio", lug="Costado de la autopista Nuevo Teapa–Cosoleacaque (titular)", cuando="Sáb 5-dic · hora no publicada", vic="<b>1 hombre muerto</b>, «ejecutado» (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Cuerpo abandonado junto a la autopista</b> (titular)", armas="No publicadas", aut="—", rsv="fuente única"),
 "016": dict(tipo="agresion", lug="Fracc. Cañadas, Culiacán (titular)", cuando="Publicado dom 6-dic · minutos antes de las 23:00 (resumen); día no fijado", vic="<b>1 herido</b>, conductor de un automóvil (titular)", agr="No identificados · <b>0 detenidos</b>", modus="<b>Ataque a un conductor</b> (titular)", armas="Arma de fuego; calibre no publicado", aut="—", rsv="día no fijado"),
 "017": dict(tipo="detencion", lug="Poblado La Escondida, Concordia (comunicado)", cuando="Difundida sáb 5-dic (ruta) · día y hora no publicados", vic="—", agr="<b>2 detenidos</b>: Jean Eduardo «N», 24, y Carlos Bernardo «N», 22; presuntos integrantes de «Los Chapitos» (comunicado)", modus="Detención tras repeler la agresión a la brigada de búsqueda (comunicado)", armas="Las de ARG-166-ARM-001", aut="Marina · SSPC", rsv="día no publicado"),
 "018": dict(tipo="detencion", lug="Lugar de la captura no publicado; hecho en Zacualpan, Ometepec (comunicado)", cuando="Comunicado sáb 5-dic · 15:22 · día de la captura no publicado", vic="Dos mujeres asesinadas el 9-sep-2026, una de ellas docente de secundaria (comunicado)", agr="<b>1 detenido</b>, Gregorio «N»; segundo del caso (comunicado)", modus="Homicidio calificado con arma de fuego en un domicilio (comunicado)", armas="Arma de fuego (comunicado)", aut="FGE Guerrero · Defensa · GN", rsv="día no publicado"),
}
for x in E:
    x["F"] = F[x["id"][-3:]]

SEN = [
 dict(id="ARG-166-SEN-001", fis="FGE Yucatán · listado del 5-dic (leído); hora de publicación no visible", ent="Yucatán · Mérida (fracc. Montecarlo)", delito="Robo calificado en casa habitación: dinero y joyería (hecho del 23-abr-2025; causa 249/2025)", n=1, pena="7 años 11 meses 29 días (comunicado)", multa="199 días multa (comunicado)", rep="no publicada", tipo="Procedimiento abreviado con sentencia; Juzgado Primero de Control, Primer Distrito", firme="no informada"),
]
NSEN = len(SEN); NPERS = sum(x["n"] for x in SEN)
assert (NSEN, NPERS) == (1, 1)

# ---------------------------------------------------------------- RECUPERACIONES (fuera de todos los totales)
R = []

# ---------------------------------------------------------------- ARMAMENTO (solo cifras leídas en portal de autoridad)
# cortas, largas, sincat, especial, cartuchos, cargadores, granadas, aei, explosivos, detenidos
def A(i, est, reg, ent, mun, c, corp, nota, fecha, ftxt, nd=None, ficha=None, fuentes=None, color="verde"):
    d = dict(id=f"ARG-166-ARM-{i:03d}", estado=est, region=reg, color=color, ent=ent, mun=mun, fecha=fecha, hora="no publicada", fecha_txt=ftxt,
             c=c, corp=corp, conf="Medio", nota=nota, integra=True, ficha=ficha or f"ARG-166-ARM-{i:03d}", fuentes=fuentes)
    if nd: d["nd"] = nd
    return d
ARM = [
 A(1, "MX-SIN", "Noroeste", "Sinaloa", "Concordia (La Escondida)", [0, 5, 0, 1, 0, 0, 0, 0, 0, 2], "Marina y SSPC",
   "comunicado del 6-dic 09:13 (leído); especial: 1 lanzagranadas; «más de 2 mil 300 cartuchos» y cargadores abastecidos y vacíos: " + CND + "; 8 agresores abatidos; chalecos y placas balísticas",
   "2026-12-05", "difundido sáb 5-dic, por ruta; día del hecho no publicado · <code>APERTURA</code>", nd=[4, 5], ficha="ARG-166-001", fuentes=[SEMC], color="rojo"),
]
# REPORTADO POR MEDIOS: cifras publicadas por medios y no leídas en fuente primaria. NUNCA se suman al total.
MED = [
 ("—", "Ciudad de México", "Iztacalco", "4 detenidos (titular) · 3 largas · 1 corta · 51 cartuchos (" + RES + ")", "La Silla Rota 2026/12/5 y La Razón 2026/12/05, titulares; detención tras ataque a viviendas, ya difundida antes del cierre de 165: vista, sin ficha"),
 ("—", "Baja California", "cruce Arizona–Baja California", "400 cartuchos: 200 de calibre .50 y 200 de 7.62 mm (" + RES + ")", "Infobae 2026/12/06, titular sobre la vinculación a proceso de un estadounidense; aseguramiento sin fecha publicada, " + EAP),
]


TOT = [sum(a["c"][i] for a in ARM if a["integra"]) for i in range(10)]
ARMAS = TOT[0] + TOT[1] + TOT[2]  # los morteros artesanales («especial») no se cuentan como armas
ND = [True] * 10 if not any(a["integra"] for a in ARM) else [all(i in a.get("nd", []) for a in ARM if a["integra"]) for i in range(10)]
def tv(i, f=str): return "n/d" if ND[i] else f(TOT[i])
cnt = {k: sum(1 for e in E if e["color"] == k) for k in ("rojo", "amarillo", "verde")}
cnt_rec = {k: sum(1 for r in R if r["col_orig"] == k) for k in ("rojo", "amarillo", "verde")}
ENT = sorted(set(e["estado"] for e in E))
MU = sum(e["mu"] for e in E); HE = sum(e["he"] for e in E); CU = sum(e["cu"] for e in E)
NFR = sum(1 for e in E if "FRONTERA DE VENTANA" in e["hecho"])
NAP = sum(1 for e in E if "DÍA DE APERTURA" in e["hecho"])
NRET = sum(1 for e in E if "SE RETIRA DE ESTE TOTAL" in e["hecho"])
HORAS = 20 + 10 / 60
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
assert TOT == [0, 5, 0, 1, 0, 0, 0, 0, 0, 2] and ARMAS == 5, (TOT, ND)
assert EAPN == 0, EAPN
assert AREG == {"Noroeste": [5, 0, 0, 2]}, AREG
assert cnt == {"rojo": 5, "amarillo": 11, "verde": 2}, cnt
assert cnt_rec == {"rojo": 0, "amarillo": 0, "verde": 0}, cnt_rec
assert (MU, HE, CU) == (14, 6, 0), (MU, HE, CU)
assert DENS == "0,89" and RPH == "0,25", (DENS, RPH)
assert (NAP, NFR, NRET) == (15, 1, 16), (NAP, NFR, NRET)
assert len(ENT) == 7 and len(ENT_ROJO) == 4, (ENT, ENT_ROJO)
assert RREG == {"Noroeste": 3, "Noreste": 0, "Occidente": 0, "Centro": 0, "Golfo": 1, "Sureste": 1}, RREG
assert sorted(e["id"] for e in E) == [f"ARG-166-{i+1:03d}" for i in range(len(E))]

for x in E:
    assert x["I"] + x["N"] + x["R"] + x["A"] + x.get("O", 0) > 0 and (x["fechadas"] or x["conf"] in ("★★☆☆☆", "★★★☆☆")), x["id"]
    assert "2026-12-05" <= x["fecha"] <= "2026-12-06", x["id"]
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
    if RET in e["hecho"]: marcas.append("cláusula de retiro: si es anterior a las 13:22 del 5, pasa a ARGOS 165")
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
head = head.replace("<title>ARGOS 165 — Reporte Nacional de Seguridad — 2026-12-05</title>", f"<title>ARGOS {NUM} — Reporte Nacional de Seguridad — {FECHA}</title>")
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
      <b>1. SOLICITE A LA MARINA Y A LA SSPC EL DÍA Y LA HORA DE LA AGRESIÓN DE LA ESCONDIDA, CONCORDIA, Y LA CIFRA EXACTA DE CARTUCHOS Y CARGADORES ASEGURADOS; VIGILE LA PROTECCIÓN DE LAS BRIGADAS DE BÚSQUEDA EN EL SUR DE SINALOA</b> (ARG-166-001).
      <br><b>2. SOLICITE A LA FISCALÍA DE VERACRUZ LA LÍNEA DE INVESTIGACIÓN DEL ATAQUE CONTRA EL DIRIGENTE SINDICAL DE COATZACOALCOS Y SU CARGO VIGENTE EN LA CATEM</b> (ARG-166-002).
      <br><b>3. SOLICITE A LA FISCALÍA DE OAXACA LA HORA DEL ATAQUE AL MOTOTAXI DE TEHUANTEPEC Y SI LO VINCULA CON LOS DISPAROS CONTRA EL AUTOBÚS DE LA TRANSÍSTMICA</b> (ARG-166-003 y -007).
      <br><b>4. SOLICITE A LA FISCALÍA DE SINALOA EL COTEJO BALÍSTICO DE LOS ATAQUES DEL SÁBADO EN MAZATLÁN Y EL PARTE DE VALLES DEL EJIDO, CON LAS EDADES DE LOS HERIDOS</b> (ARG-166-004 y -011 a -014).
      <br><b>5. SOLICITE A LA FISCALÍA DE BAJA CALIFORNIA EL DICTAMEN DE LOS RESTOS ÓSEOS DE LA MIGUEL ALEMÁN Y VIGILE ESE PUNTO DE HALLAZGOS RECURRENTES</b> (ARG-166-005).
    </p>
  </div>

{footer()}</section>
'''

ORD = {"rojo": 0, "amarillo": 1, "verde": 2}
rows_rec = "\n".join(prow(r, True) for r in R)
rows_own = "\n".join(prow(e) for e in sorted(E, key=lambda x: (ORD[x["color"]], [-ord(ch) for ch in x["fecha"]], -x["hk"])))
DIA = {d: sum(1 for e in E if e["fecha"] == d) for d in ("2026-12-05", "2026-12-06")}
assert DIA == {"2026-12-05": 17, "2026-12-06": 1}, DIA
DETF = {"017": 2, "018": 1}
NDETF = sum(DETF.values())
assert NDETF == 3 and all({e["id"]: e for e in E}[f"ARG-166-{k}"]["color"] == "verde" for k in DETF)
def ptile(k, lbl, num, sub=""):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{svg(k, 22)}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
ptiles = "\n".join([
 ptile("hechos", "Hechos propios", len(E), f"{len(ENT)} entidades · {DENS} por hora"),
 ptile("homicidio", "🔴 Alto impacto", cnt["rojo"], "Sinaloa (2) · Veracruz · Oaxaca · Baja California"),
 ptile("agresion", "🟡 Violencia operativa", cnt["amarillo"], "homicidio único y agresión armada focalizada"),
 ptile("detencion", "🟢 Acción institucional", cnt["verde"], "capturas en Concordia y por el caso Ometepec"),
 ptile("muertos", "Muertos por agresión", MU, "sin los 8 agresores abatidos; cálculo propio"),
 ptile("heridos", "Heridos", HE, "Mazatlán · Uruapan · Cuauhtémoc · Culiacán; cálculo propio"),
 ptile("cuerpos", "Cuerpos hallados", CU, "restos óseos de Mexicali sin número de víctimas"),
 ptile("armas", "Armas aseguradas", ARMAS, "cifra de autoridad; Concordia"),
 ptile("detenidos", "Detenidos", NDETF, "Sinaloa · Guerrero; cálculo propio"),
 ptile("sentencia", "Sentencias", NSEN, f"{NPERS} persona · Yucatán"),
 ptile("recup", "Recuperaciones", len(R), "ninguna"),
 ptile("entidades", "Entidades", len(ENT), "con hechos propios"),
])
panorama_body = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    Ventana <b>5-dic 13:22 → 6-dic 09:32 CDMX</b> (<b>{DUR}</b>) · sáb 5 (desde 13:22; 10 h 38) · dom 6 (hasta 09:32; 9 h 32) · <b>{len(E)} hechos propios</b> en <b>{len(ENT)} entidades</b> ·
    <b>densidad {DENS} hechos/hora</b> · por fecha asignada (verdes sin día publicado, por publicación): sáb 5 <b>{DIA["2026-12-05"]}</b> · dom 6 <b>{DIA["2026-12-06"]}</b>; duración, densidad y reparto, <b>cálculo propio</b> · <b>ninguna recuperación</b>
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
    <b>Detenidos</b>: suma de las fichas verdes; los 2 de armamento son los mismos de Concordia (ARG-166-017) · <b>muertos</b>: sin los 8 agresores abatidos en Concordia · <b>armas</b>: total de la página de armamento
    <br><b>Vistos, fuera de totales</b>: <b>Concepción Carrizal, Juxtlahuaca, Oax.</b>, agente municipal asesinado (gpsnoticias 2026/12/04; «Confirma Fiscalía de Oaxaca el asesinato de agente municipal…», Primera Línea 2026/12/05, titular); noche del viernes 4 ({RES}): ventana de 165, sin hora por titular ni comunicado; 🔴 · <b>Acatzingo, Pue.</b>, trailero baleado y privado de la libertad en la autopista (Síntesis 2026/12/04); mañana del viernes 4 ({RES}): ventana de 165 · <b>Iztacalco, CDMX</b>, 4 detenidos tras ataque a viviendas (La Silla Rota 2026/12/5); difundido antes del cierre de 165 · <b>Culiacán, Villa Bonita</b>: detención de dos por militares sin confirmación oficial · <b>Viesca, Coah.</b>, fosas con restos en el ejido Salitrillo (N+ y Vanguardia, sin fecha en la ruta) · <b>Culiacán, Lomas del Bulevar</b>, cuerpo envuelto en plástico (N+, sin fecha en la ruta) · <b>Orizaba o Córdoba, Ver.</b>, joven hallado con vida en una cueva por un colectivo (Debate 20261205; Infobae 2026/12/05), sin hora ni autoridad · <b>Tuxpan, Ver.</b>, segundo muerto de la noche del jueves 3 (Noticias Veracruz 2026/12/04): ventana de 164.
    <br><code>FE DE ERRATAS — ARGOS 165</code>: <b>Fertimex (ARG-165-011)</b>: hallazgo «la mañana de este sábado 5», por encabezado (municipiosur 2026/12/05): la frontera de ventana se resuelve a favor de 165 y se levanta la marca; total sin cambio · <b>Bar de Mazatlán (-002)</b>: nombre <b>«El Famoso»</b>, por titular (Sinaloa Hoy, sin fecha en la ruta: «…deja un hombre sin vida en el bar El Famoso de Mazatlán»); se levanta la contradicción del nombre · <b>Invasión Canaco (-007)</b>: deja de ser fuente única: Noroeste, «Asesinan a joven en la colonia Invasión Canaco, en Mazatlán» (sin fecha en la ruta) · cláusulas de retiro de 165: ninguna hora publicada antes de las 08:00 del 4; siguen vigentes.
    <br><b>Seguimiento, fuera del semáforo</b>: <b>Operación Enjambre (ARG-164-007)</b>: 28 detenidos, sin vinculación a proceso publicada (Infobae 2026/12/06) · <b>Texhuacán (ARG-161-014)</b>: imputación y prisión preventiva, proceso 696/2026; vinculación no publicada · <b>Irapuato (ARG-163-003)</b>: «Tiene Fiscalía línea de investigación del ataque a familia en Irapuato» (AM 2026/12/03); móvil no publicado · <b>Chenalhó (ARG-163-002)</b> y <b>Nayarit (ARG-163-001 y -011)</b>: sin novedad publicada · <b>Juchitán, Gro.</b>: segundo detenido del caso Ometepec, ARG-166-018.
  </p>
'''

byid = {e["id"]: e for e in E}
co1 = "\n".join(ficha(byid[f"ARG-166-{i:03d}"]) for i in (1, 2, 3, 4, 5, 6, 7, 8))
co2 = "\n".join(ficha(byid[f"ARG-166-{i:03d}"]) for i in (9, 10, 11, 12, 13, 14, 15, 16, 17, 18))
assert sorted(re.findall(r'id="(ARG-166-0\d\d)"', co1 + co2)) == sorted(byid)
assert not R

ico = re.findall(r'<div class="tile[^"]*"><svg class="ico ico-lg"[^>]*>.*?</svg>', tpl)
icos = [re.search(r'<svg.*</svg>', x).group(0) for x in ico]
def tile(i, lbl, num, sub):
    cero = " cero" if num in (0, "0", "n/d") else ""
    return f'    <div class="tile{cero}">{icos[i]}<span class="lbl">{lbl}</span><span class="num">{num}</span><span class="sub">{sub}</span></div>'
NI = "<code>SIN RESULTADO INDEXADO EN VENTANA</code>"
tiles = "\n".join([
 tile(0, "Armas cortas", tv(0), "ninguna con cifra de autoridad"),
 tile(1, "Armas largas", tv(1), "Concordia 5"),
 tile(2, "Sin categoría", tv(2), "ninguna"),
 tile(3, "Cartuchos", tv(4, fmt), "Concordia: «más de 2 mil 300», sin cifra exacta"),
 tile(4, "Cargadores", tv(5), "Concordia: abastecidos y vacíos, sin cifra"),
 tile(5, "Granadas", tv(6), "ninguna con cifra de autoridad"),
 tile(6, "AEI", tv(7), "ninguno con cifra de autoridad"),
 tile(7, "Explosivos", tv(8), "ninguno con cifra de autoridad"),
 tile(8, "Armamento especial", tv(3), "lanzagranadas, Concordia"),
 tile(9, "Detenidos", tv(9), "en eventos con aseguramiento de armas"),
])
assert len(icos) == 10, len(icos)

arm1 = f'''  <p class="muted-note" style="margin:0 0 6px 0;">
    <b>Total nacional del corte</b>: en la página de panorama · un solo aseguramiento con cifra de autoridad en la ventana, ligado a un evento rojo.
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
    <b>Fuente</b>: comunicado Marina–SSPC del 6-dic 09:13, <b>leído en el portal</b> · <b>Lectura regional</b> (cálculo propio): {REG}; cartuchos y cargadores de Concordia, sin cifra exacta, fuera de la suma.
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
    <br><b>Leídas en la ventana, sin armas</b>: FGE Oaxaca 3,045 (aprehensión por violencia familiar de 2025, Tehuantepec); FGJCDMX CS2026-432 (aprehensión por tentativa de feminicidio) y CS2026-433 (vinculación de tres por narcomenudeo, Álvaro Obregón).
  </p>
'''

senrows = "\n".join(f'      <tr id="{x["id"]}"><td><code>{x["id"]}</code></td><td>{x["fis"]}</td><td>{x["ent"]}</td><td>{x["delito"]}</td><td><b>{x["n"]}</b></td><td><b>{x["pena"]}</b></td><td>{x["multa"]}</td><td>{x["rep"]}</td><td>{x["tipo"]}</td><td>{x["firme"]}</td><td>Fuente oficial leída</td><td>Medio</td></tr>' for x in SEN)
sent = f'''  <div class="conteo">
    <div class="tile">{svg("sentencia", 22)}<span class="lbl">Sentencias condenatorias</span><span class="num">{NSEN}</span><span class="sub">comunicado leído · firmeza no informada</span></div>
    <div class="tile">{svg("detenidos", 22)}<span class="lbl">Personas sentenciadas</span><span class="num">{NPERS}</span><span class="sub">robo calificado en casa habitación</span></div>
    <div class="tile">{svg("cuando", 22)}<span class="lbl">Pena acumulada</span><span class="num">7 años 11 meses 29 días</span><span class="sub">una sola sentencia</span></div>
    <div class="tile cero">{svg("rescate", 22)}<span class="lbl">Reparación del daño</span><span class="num">n/d</span><span class="sub">no publicada</span></div>
    <div class="tile">{svg("aut", 22)}<span class="lbl">Fiscalías con resultado</span><span class="num">1</span><span class="sub">Yucatán</span></div>
  </div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>ARG-ID</th><th>Fiscalía</th><th>Entidad</th><th>Delito</th><th>Sentenciados</th><th>Pena</th><th>Multa</th><th>Reparación del daño</th><th>Tipo de sentencia</th><th>Firmeza</th><th>Fuente oficial</th><th>Confianza</th></tr></thead>
    <tbody>
{senrows}
    </tbody>
  </table></div>
  <p class="muted-note" style="margin:6px 0 0 0;">ARG-166-SEN-001: publicada el sábado 5-dic, sin hora en el portal · <code>PUBLICADO EL DÍA DE APERTURA SIN HORA</code> · <code>SI RESULTA ANTERIOR A LAS 13:22 DEL 5, PERTENECE A ARGOS 165</code> · fallo condenatorio en procedimiento abreviado; se dispensó la audiencia de lectura de sentencia; amonestación pública, suspensión de derechos políticos y negativa de sustitutivos (comunicado) · nombre: iniciales, como en el comunicado.</p>
  <div class="section-head" style="margin-top:10px;">REPORTADAS POR MEDIOS O SIN COMUNICADO LEÍDO — NO SE INTEGRAN</div>
  <div class="table-wrap"><table class="exec wide">
    <thead><tr><th>Entidad · Municipio</th><th>Caso</th><th>Pena publicada</th><th>Autoridad</th><th>Por qué NO se integra</th><th>Confianza</th></tr></thead>
    <tbody>
      <tr><td><b>Yucatán</b><br>Kanasín</td><td>«Hallado culpable por robo de motocicleta», juicio oral, causa 04/2025 (listado del 4-dic)</td><td>ninguna publicada aún</td><td>FGE Yucatán</td><td>Fallo de culpabilidad sin pena impuesta</td><td>Oficial, sin pena</td></tr>
      <tr><td><b>Durango</b><br>Gómez Palacio</td><td>Abuso sexual agravado contra un niño (Milenio y El Siglo de Torreón, sin día en la ruta)</td><td>8 años 9 meses ({RES})</td><td>FGE Durango, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · sin boletín del corte · <code>POSIBLE CASO HOMÓNIMO — NO INTEGRAR HASTA VALIDACIÓN</code>: al menos cinco casos de Gómez Palacio con la misma pena y multas distintas</td><td>Bajo</td></tr>
      <tr><td><b>Zacatecas</b><br>Tabasco</td><td>Dos personas por portar explosivo y cartuchos (Imagen Zacatecas; NTR, ruta de mes sin día)</td><td>11 años 8 meses y 3 años 11 meses ({RES})</td><td>FGR, citada</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · sin comunicado de la FGR; posible caso de agosto (NTR 2026/08)</td><td>Bajo</td></tr>
      <tr><td><b>Morelos</b><br>Atlatlahucan y Cuernavaca</td><td>Comunicados 11716 y 11712</td><td>55 años y 16 años 8 meses, por titular del portal</td><td>FGE Morelos</td><td><code>PENDIENTE DE CONFIRMACIÓN OFICIAL</code> · cuerpo no leído; fecha de publicación solo por resumen (3-dic)</td><td>Titular oficial, cuerpo no leído</td></tr>
      <tr><td colspan="6"><b>Ya consignadas o fuera de ventana</b>: Tabasco, masacre del D'Bar, <code>PENA COMPUESTA — REQUIERE REVISIÓN JURÍDICA</code>, sin boletín de la FGET (último visible: 31-ago) · FGE Baja California, 35 años por homicidio calificado (boletín 17283): fecha no fijada, julio de 2026 {RES}.</td></tr>
    </tbody>
  </table></div>
  <div class="section-head" style="margin-top:10px;">INDICADOR DE COBERTURA</div>
  <div class="table-wrap"><table class="exec">
    <thead><tr><th>Renglón</th><th>Resultado</th></tr></thead>
    <tbody>
      <tr><td><b>FGR revisada</b></td><td><b>Sí</b>, por búsqueda dirigida y por los comunicados conjuntos leídos en <code>gob.mx</code>; <code>fgr.org.mx</code> denegado por el proxy</td></tr>
      <tr><td><b>Fiscalías revisadas en sentencias</b></td><td><b>28 de 32</b>; lectura directa del portal: Yucatán, CDMX, Oaxaca, Guerrero y Coahuila</td></tr>
      <tr><td><b>Fiscalías con sentencia publicada en la ventana</b></td><td><b>1</b>: Yucatán, <b>leída en el portal</b></td></tr>
      <tr><td><code>SIN ACTUALIZACIÓN CONSTATADA</code></td><td><b>4</b>: CDMX · Oaxaca · Guerrero · Coahuila (último boletín de agosto)</td></tr>
      <tr><td><code>SIN RESULTADO INDEXADO EN VENTANA</code></td><td><b>23</b>: BC, Chih, Dgo · NL, Tamps, SLP, Zac · Nay, Jal, Col, Ags, Mich, Gto · Edomex, Pue, Mor, Tlax, Hgo · Ver, Tab · Camp, Chis, QRoo</td></tr>
      <tr><td><code>NO REVISADA</code> — sentencias</td><td><b>4</b>: Son (dominio sin páginas indexadas), Sin, BCS · Qro</td></tr>
      <tr><td><b>Páginas no disponibles · errores de acceso</b></td><td>Respuesta 200 por <code>curl</code>: <code>gob.mx</code> (SSPC, Semar, Defensa, GN), <code>fiscaliaguerrero.gob.mx</code>, <code>portal.fgeo.gob.mx</code>, <code>fge.yucatan.gob.mx</code>, <code>fgjcdmx.gob.mx</code>, <code>sitio.fgecoahuila.gob.mx</code>, <code>ssp.zacatecas.gob.mx</code>, <code>ssp.michoacan.gob.mx</code> · <b>denegado por el proxy</b>: <code>fgjtam.gob.mx</code>, <code>fgr.org.mx</code> · <b>fallo TLS o sin respuesta</b>: <code>fiscalia.durango.gob.mx</code>, <code>veracruz.gob.mx</code>, <code>spsc.campeche.gob.mx</code>: <code>PORTAL NO DISPONIBLE</code></td></tr>
      <tr><td><b>Alto impacto y armamento</b></td><td><b>Alto impacto</b>: <b>consulta propia</b> en 14 entidades —Sin, Chih, BC, Son · Zac, Tamps · Mich, Jal, Gto · Ver · Oax, Chis, Gro, Camp—; solo consulta amplia en 17; <code>NO REVISADA</code>: BCS · <b>armamento</b>: lectura directa de Semar, SSPC, SSP Zacatecas, SSP Michoacán, FGEO, FGE Guerrero y FGJCDMX; <b>19 de 32 por dominio oficial</b> · <code>NO REVISADA</code> por dominio (13): BC, BCS, Son, Chih, Sin, Dgo · Gto · CDMX, Edomex, Mor, Qro · Tab · Gro</td></tr>
      <tr><td><b>Boletín federal</b></td><td>ver página de armamento</td></tr>
      <tr><td><b>Techo de confianza del producto</b></td><td><b>★★★★☆</b>: documento oficial leído en 3 fichas (18 en total), 1 renglón de armamento y 1 sentencia, sin fotografía ni documento íntegro verificado, o con un campo sin publicar, en todas</td></tr>
    </tbody>
  </table></div>
'''

cierre = f'''  <div class="alerta contexto">
    <div class="flag">VALORACIÓN ARGOS — NIVEL DE RIESGO NACIONAL</div>
    <p>
      <b>1.</b> <b>Alto impacto en cuatro entidades</b>: agresión a personal federal en Sinaloa, homicidios múltiples en Veracruz y Oaxaca, hallazgo de restos en Baja California y ataque con víctimas menores en Mazatlán.
      <br><b>2.</b> <b>El rojo de mayor peso es Concordia</b>: el grupo criminal agredió a una brigada federal de búsqueda de desaparecidos; es ataque contra autoridades.
      <br><b>3.</b> <b>Sinaloa concentra la violencia de la ventana</b>, con Mazatlán como foco de la tarde del sábado; Chihuahua aparece con homicidios en la capital y en Cuauhtémoc.
      <br><b>4.</b> <b>Respuesta institucional limitada a capturas</b>: la de Concordia, ligada al rojo, y la del caso Ometepec, de un hecho de septiembre; ningún laboratorio ni aseguramiento federal más en la ventana.
      <br><b>5.</b> <code>TOTALES NO COMPARABLES: VENTANA DE 20 H 10 MIN FRENTE A 29 H 22 MIN DE 165; LA MAYORÍA DE LOS HECHOS DEL SÁBADO SIN HORA FIJADA, CON CLÁUSULA DE RETIRO. CÁLCULO PROPIO.</code>
    </p>
  </div>

  <div class="alerta contexto" style="margin-top:8px;">
    <div class="flag">CONCLUSIONES DE INTELIGENCIA CRIMINAL</div>
    <p>
      <b>1. BRIGADAS DE BÚSQUEDA COMO BLANCO</b> (ARG-166-001): agresión con lanzagranadas en una zona de campamentos que la autoridad liga a «Los Chapitos», en seguimiento de la acción del 28-nov en Mazatlán; es consistente con defensa de territorio, no confirmada. Línea: <b>solicitar el peritaje balístico de las cinco largas y vigilar la escolta de brigadas en el sur de Sinaloa</b>.
      <br><b>2. ADOLESCENTES COMO VÍCTIMAS EN LA VÍA PÚBLICA</b> (ARG-166-004 y -009): dos de 16 años asesinados el mismo sábado en Mazatlán y Cuauhtémoc, Chih., con heridos menores en Mazatlán; casquillos .223 y 9 mm en Cuauhtémoc (resumen). Línea: <b>solicitar a ambas fiscalías el perfil de víctimas y el cotejo balístico</b>.
      <br><b>3. LIDERAZGO SINDICAL ATACADO EN EL SUR DE VERACRUZ</b> (ARG-166-002): dirigente o exdirigente de la CATEM y su chofer, en su domicilio. Línea: <b>solicitar a la FGE Veracruz si investiga disputa sindical o cobro a obras, y vigilar a dirigencias del corredor Coatzacoalcos–Minatitlán</b>.
      <br><b>4. TRANSPORTE PÚBLICO COMO BLANCO EN EL ISTMO</b> (ARG-166-003 y -007): mototaxi con pasajeros y autobús de Transportes Istmeños baleados el mismo sábado; cobro de piso a transportistas es hipótesis, no confirmada. Línea: <b>solicitar a la FGEO si hay denuncias de extorsión al transporte y vigilar la Transístmica</b>.
      <br><b>5. MAZATLÁN: CINCO PUNTOS DE ATAQUE EN UNA SOLA TARDE</b> (ARG-166-004 y -011 a -014): Valles del Ejido, Montuosa, Santa Fe, Villa Galaxia y Constitución, con una mujer asesinada dentro de un comercio. Línea: <b>solicitar a la FGE Sinaloa el cotejo balístico entre los cinco puntos y reforzar patrullaje vespertino en esas colonias</b>.
    </p>
  </div>

  <div class="section-head" style="margin-top:10px;">INDICADORES OFICIALES</div>
  <p class="muted-note" style="margin:0;">
    <b>gabinetedeseguridad.gob.mx</b> — cifras preliminares de homicidio no extraídas en esta edición · <b>SESNSP e INEGI</b>: <code>NO REVISADOS</code> en esta edición.
    <br><b>Toda cifra de este cartelón sin emisor nombrado es cálculo propio de ARGOS.</b>
  </p>
'''

FED17 = os.environ.get("ARGOS_FED17", "el último agregado del Gabinete de Seguridad sigue siendo el de las «acciones relevantes del 03 de diciembre» (publicado el 4-dic 10:59); los de las acciones del 4 y del 5-dic no figuran en el listado de <code>gob.mx/sspc</code> releído a las 09:49 del 6-dic, ni por día, ni por agregado, ni por título sin dominio (<code>SIN RESULTADO INDEXADO EN VENTANA</code>) · Marina: Concordia (6-dic 09:13) · Defensa y Guardia Nacional: sin comunicado operativo en la ventana (último, 3-dic)")
arm2 = arm2.replace("__FED17__", FED17)

body = (port
 + page("PANORAMA DEL CORTE — ÍNDICE EJECUTIVO POR ENTIDAD", panorama_body)
 + page("CRIMEN ORGANIZADO (I) — ALTO IMPACTO: AGRESIÓN A BRIGADA FEDERAL DE BÚSQUEDA EN CONCORDIA, HOMICIDIOS MÚLTIPLES EN COATZACOALCOS Y TEHUANTEPEC, ATAQUE CON MENORES HERIDOS EN MAZATLÁN Y RESTOS ÓSEOS EN MEXICALI; VIOLENCIA OPERATIVA EN URUAPAN, EL ISTMO Y CHIHUAHUA", co1)
 + page("CRIMEN ORGANIZADO (II) — VIOLENCIA OPERATIVA EN CUAUHTÉMOC, CULIACÁN, MAZATLÁN Y COSOLEACAQUE; CAPTURAS EN CONCORDIA Y POR EL CASO OMETEPEC", co2)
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
# la ventana de 166 toca dos fechas de calendario (5 y 6-dic); la plantilla de 165 ya trae 2
assert script.count("WINDOW_DAYS = 2;") == 1 and "WINDOW_DAYS = 3;" not in script, "plantilla de 165 con WINDOW_DAYS = 2"
open(sys.argv[2], "w", encoding="utf-8").write(head + body + script + tail)
print("ok", cnt, cnt_rec, TOT, ARMAS, len(E), len(R), NFR, NAP, NRET, MU, HE, CU, DENS, RPH)
