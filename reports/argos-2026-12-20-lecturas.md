# ARGOS 176 — Lecturas directas del coordinador (curl, 20-dic-2026 10:37–11:25 CDMX)

Ventana: **sáb 19-dic-2026 08:16 → dom 20-dic-2026 10:37 CDMX (26 h 21 min)**: sáb 19 15 h 44 · dom 20 10 h 37. Bloque 0 a las 10:37; «Procede» a las 11:08 (dentro del margen de dos horas, que vencía a las 12:37).
Todo lo de este archivo se leyó con `curl` en el portal emisor. Los nombres y alias de detenidos y víctimas se omiten.

## Red (Bloque 0, 10:37)

- **200**: `gob.mx/sspc/archivo/prensa`, `gob.mx/semar/archivo/prensa`, `gob.mx/defensa/archivo/prensa`, `fiscaliaguerrero.gob.mx` (API WP), `portal.fgeo.gob.mx` (API `noticias`), `fge.yucatan.gob.mx/comunicacion-social/listado`, `sitio.fgecoahuila.gob.mx` (API), `ssp.zacatecas.gob.mx` (API WP).
- Lectura añadida (11:12): `gob.mx/guardianacional/archivo/prensa` (200), `gob.mx/fgr/archivo/prensa` (200, listado de 2023: sin utilidad).
- **`www.gabinetedeseguridad.gob.mx`: 403 del proxy del entorno** (en 175 respondió 200). `PORTAL NO DISPONIBLE`; no se rodea. El boletín diario se sigue en `gob.mx/sspc`, que lo publica también.
- No se reintentan (orden del Comisario): Morelos, Colima, Tamaulipas, Aguascalientes, CDMX, Chiapas (403 del proxy); Nuevo León y API de SSP Michoacán (403 del sitio); Chihuahua (sin respuesta). `PORTAL NO DISPONIBLE`.

## Consulta de control (11:09)

- `standard` («Gabinete de Seguridad acciones relevantes del 18 de diciembre de 2026»): nada del 18-dic de 2026 (resultados de 2024 y del 16-dic de 2026).
- `extended`: trae los boletines del 16 y 17 (Milenio, Ultranoticias, SICOM, RED113, Tallapolítica, Certeza Diario) y nada del 18.

## Boletín federal

- **«Acciones relevantes del 18 de diciembre de 2026»: NO PUBLICADO** en el listado de `gob.mx/sspc` a las 10:37 ni a las 11:12. Triple consulta: (1) por día = consulta de control; (2) por rango («18 y 19 de diciembre», extended): solo 2025, el 17 y el 16 de 2026; (3) por título literal sin dominio (extended): solo el 17 y el 16. **Vacío constatado por lectura del listado y triple consulta.** Se repite antes de R2.
- «Acciones relevantes del 19 de diciembre»: no publicado (sale el 20).

## gob.mx/sspc — listado (página 1)

- 19-dic 16:37 · **SSPC/ANAM/Marina/FGR/IMPI — aduana de Lázaro Cárdenas, Mich.**: 71,292 piezas de mercancía presuntamente apócrifa (2,172 juguetes desde Hong Kong; 69,120 pilas desde China). **No es hecho del semáforo.**
- 19-dic 14:52 · mismo texto que Semar 14:41 (Durango, abajo).
- 18-dic (ya leídos por 175): protección civil 19:57, cigarrillos 15:45, aduana SLRC 13:53, boletín del 17 (09:41), Querétaro 07:59.

## gob.mx/semar

- **19-dic 14:41 — Durango, poblado Carricitos**: Marina, SSPC y FGR «localizaron y desmantelaron» un laboratorio clandestino de metanfetamina: «aproximadamente 2 mil litros de metanfetamina en proceso de cocimiento, 4 mil 650 litros de precursor químico, 3 mil 700 litros de químicos esenciales, 770 kilos y 3,200 litros de sustancias de uso dual, así como nueve reactores, 50 tanques de gas»; afectación «244 millones 445 mil 660 pesos». **Sin detenidos, sin armas. Día de la acción no publicado; municipio no publicado.**
- **19-dic 09:54 — Operación Gusano Blanco se extiende a Aguascalientes**: Marina y SSPC Colima con SSP Aguascalientes y fiscalías de ambas entidades. FGE Colima obtuvo órdenes de aprehensión «por secuestro agravado y delitos vinculados con la desaparición de personas» contra dos presuntos integrantes; SSPE Aguascalientes, con Marina y SSPC Colima, **localizó y detuvo a uno** (FGE Ags cumplimentó el mandamiento); la FGE Ags cumplimentó la otra orden contra su hermano, **ya recluido** en un penal de Aguascalientes, señalado como operador logístico. **Día de la detención no publicado; municipio no publicado. Sin armas.**
- 18-dic: ya leídos por 175 (Tlalpan 08:57, cigarrillos, actos).

## gob.mx/defensa

- Último comunicado: 16-dic 17:55 (Zapopan). **Nada en ventana.**

## gob.mx/guardianacional

- Último comunicado: 17-dic 18:28 (Villanueva, = ARG-172-ARM-007). **Nada en ventana.**

## portal.fgeo.gob.mx — API `noticias` (`after=2026-12-19`)

- **3,089 (19-dic 11:15)**: presentación del protocolo de violencia sexual. No es hecho.
- **3,090 (19-dic 16:41) — Santo Domingo Tehuantepec**: AEI (Vicefiscalía Regional del Istmo) ejecutó orden de aprehensión por **robo específico**: el **4-ene-2026** dos hombres interceptaron a la víctima, la **amagaron con armas de fuego** y se llevaron su motocicleta; detenido en la calle del Trabajo, barrio Santa Cruz. **Día de la detención no publicado. Sin armas aseguradas.**
- 3,091 (20-dic 11:01): Istmo, tres detenidos por robo de motocicleta — **publicado después del cierre (10:37)**: ARGOS 177.
- **Ninguna sentencia** en ventana.

## fge.yucatan.gob.mx/comunicacion-social/listado

- **19-dic «Por robo, pagarán con cárcel por más de un año»** (`fge.yucatan.gob.mx/noticias/por-robo-pagaran-con-carcel-por-mas-de-un-ano`), Mérida, 19-dic: «Al término del juicio abreviado … fueron encontrados penalmente responsables del delito robo con violencia y sentenciados a la pena privativa de libertad por un periodo de un año, 11 meses y 29 días»; causa penal 87/2025; casa en la col. Felipe Carrillo Puerto, **Motul**; «40 días multa así como la reparación del daño» (monto no publicado); prohibición de acercarse a la víctima. **2 sentenciados.** Firmeza no informada. **Publicación del 19 posterior a la apertura**: 175 leyó el listado entre las 08:16 y las 10:16 del 19 y su entrada más reciente era del 18. Hora exacta de publicación no publicada.
- 19-dic «Dos a proceso por narcomenudeo» (Progreso, causa 86/2026): vinculación; no es sentencia.
- 19-dic «Por no pagar pensión a sus hijas enfrenta cargos»: no es hecho.
- 18-dic «Dos detenidos por drogas tras cateo» (Chuburná Puerto, Progreso, causa 88/2026): vinculación a proceso tras cateo; publicado el 18 (ventana de 175, que no lo listó). Sin armas. No es hecho del corte.

## fiscaliaguerrero.gob.mx — API (`after=2026-12-19`)

- **0 entradas.**

## sitio.fgecoahuila.gob.mx — API (`after=2026-12-18`)

- **0 entradas.**

## ssp.zacatecas.gob.mx — API (`after=2026-12-19`)

- 19-dic 09:10–20:58: prevención de violencia contra las mujeres (Luis Moya), policía cibernética (Jerez), círculo restaurativo (Guadalupe), celebraciones de migrantes y entrega de pan y café (Apulco). **Sin armamento ni alto impacto.**
