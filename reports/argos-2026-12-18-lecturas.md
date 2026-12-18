# ARGOS 174 — Lecturas directas del coordinador (curl, 18-dic-2026 06:19–06:45 CDMX)

Ventana: **jue 17-dic-2026 11:25 → vie 18-dic-2026 06:19 CDMX (18 h 54 min)**. Bloque 0 a las 06:19; «Procede» a las 06:21 (dentro del margen de dos horas).
Todo lo de este archivo se leyó con `curl` en el portal emisor. Los nombres y alias de detenidos y víctimas se omiten.

## Red (Bloque 0, 06:19)

- **200**: gob.mx/sspc/archivo/prensa, gob.mx/semar (y /archivo/prensa), gob.mx/defensa (y /archivo/prensa), fiscaliaguerrero.gob.mx (API WP), portal.fgeo.gob.mx (API `noticias`), fge.yucatan.gob.mx (y /comunicacion-social/listado), sitio.fgecoahuila.gob.mx (API: 0 entradas desde el 17), ssp.zacatecas.gob.mx (API WP).
- **Lecturas autorizadas por el Comisario (17-dic), una petición por portal**:
  - `fiscaliamorelos.gob.mx/noticias/` → 307 a `www.fiscaliamorelos.gob.mx`; ese host, **403 del proxy del entorno** → `PORTAL NO DISPONIBLE`.
  - `www.fgecolima.mx/boletines` → **403 del proxy** → `PORTAL NO DISPONIBLE`.
  - `www.fgjtam.gob.mx` → **403 del proxy** → `PORTAL NO DISPONIBLE`.
  - `fiscalianl.gob.mx` → **403 del propio sitio** (cortafuegos con «Transaction ID») → `PORTAL NO DISPONIBLE`.
  - `ssp.michoacan.gob.mx/wp-json/wp/v2/posts` → **403 del propio sitio** → `PORTAL NO DISPONIBLE`.
- `www.fgjcdmx.gob.mx` → 403 del proxy · `fiscalia.chihuahua.gob.mx` → sin respuesta (000) → `PORTAL NO DISPONIBLE`.
- No se pidió ampliar la red: la orden dice «no se rodea ningún bloqueo».

## Boletín federal (gob.mx/sspc/archivo/prensa, página 1)

- Último diario publicado: **«acciones relevantes del 16 de diciembre»** (17-dic 10:14), ya leído íntegro por ARGOS 173.
- **«Acciones relevantes del 17 de diciembre»: NO PUBLICADO a las 06:25 del 18.** Se repite la triple consulta antes de R2. Si se publica, sus renglones van con la marca APB («17-DIC, HORA NO PUBLICADA: APERTURA SIN HORA»).
- Consulta de control (06:22): `standard` no trajo nada de 2026; `extended` trajo el del 16 (Milenio, Red113, Certeza, Tallapolítica) y nada del 17.

### Comunicados sueltos en ventana (leídos)
- **SSPC / Marina / FGR, 17-dic 14:13 — Cosalá, Sin.**: laboratorio clandestino inhabilitado (Cuarta Región Naval): **2.5 t de presunta metanfetamina en purificación y 2,000 L en cocción**, precursores; en tres puntos más, **7 vehículos, 20 kg de marihuana, 800 L de ácido clorhídrico**; valor estimado 558.5 MDP. **Sin detenidos, sin armas. Día de la acción no publicado** (→ RETP).
- **Semar, 17-dic 15:09 — Operación Gusano Blanco (Cártel Independiente de Colima, «Los Mezcales»)**: **3 órdenes de aprehensión cumplimentadas en prisión** contra dos presuntos líderes (dos por homicidio calificado, una también por desaparición, en el Altiplano, Edomex; una por homicidio calificado en un Cereso de Oaxaca). Marina, SSP y FGE Colima, FGJEM, FGEO y SSP Oaxaca. Día de la cumplimentación no publicado.
- Semar 18-dic 05:55: Operación Salvavidas Invierno (no es hecho delictivo).
- Defensa: último comunicado del 16-dic 17:55 (Zapopan, ya ARG-173-027). **Nada en ventana.**

## fiscaliaguerrero.gob.mx — API WordPress (`after=2026-12-17`)
- 17-dic 07:41 — vinculación a proceso de tres presuntos integrantes de LNFM por la agresión contra personal militar (seguimiento de Totolapan; **anterior a la apertura**).
- 17-dic 09:06, 13:49, 13:56, 15:30 — cuatro fichas de colaboración para localizar personas (no son hechos del semáforo; sin aviso «localizado sin vida»).

## portal.fgeo.gob.mx — API `noticias` (`after=2026-12-17`)
- **3,083 (17-dic 11:32): SENTENCIA CONDENATORIA de 22 años de prisión por violación equiparada** contra un menor de 10 años, comunidad La Luz, Villa de Tututepec (Costa); hechos del 22-ago-2022; Vicefiscalía Regional de la Costa; «lectura de sentencia condenatoria». Cuerpo del boletín, literal: «…sentenciado a 22 años de prisión por su responsabilidad en el delito de violación equiparada cometido en agravio de un menor de edad, **además del pago de una multa de 178 mil pesos**». Firmeza no informada. **Publicado después del cierre de 173 (11:25) → ventana de 174.**
- 3,084 (17-dic 11:42): aprehensión en Tehuantepec de un investigado por robo de motocicleta con violencia (**no es sentencia**; detención por orden, 🟢 si se ficha). Cuerpo, literal: orden «por el delito de robo específico, cometido en Santo Domingo Tehuantepec»; «los hechos ocurrieron el 4 de enero de 2026», la víctima fue interceptada por dos hombres que «la amagaron con armas de fuego»; «amenazaron a las personas que se encontraban en el lugar, advirtiéndoles que podrían privarlas de la vida si denunciaban»; «la FGEO -a través de la Vicefiscalía Regional del Istmo- obtuvo la orden de aprehensión correspondiente, la cual fue ejecutada por elementos de la Agencia Estatal de Investigaciones (AEI), sobre la calle del Trabajo, en el barrio Santa Cruz» (frase completa transcrita en R2). Día de la ejecución no publicado.
- 3,085 (17-dic 17:30): orden de aprehensión por violencia familiar (no es hecho del semáforo de alto impacto).
- 3,082 (17-dic 09:00): ya ARG-173-028.

## fge.yucatan.gob.mx/comunicacion-social/listado
- **«Hombres pasarán 6 años en prisión por robo» (Mérida, 17 de diciembre de 2026)**: procedimiento abreviado, **2 sentenciados a 6 años de prisión** y 133 días de multa por **robo calificado** (Kanasín, hechos del 10-ene; causa penal 02/2026; Juez Primero de Control del Segundo Distrito; «fallo condenatorio»). Cuerpo, literal (releído en R2 de la copia guardada de la lectura con `curl`): los dos «fueron declarados penalmente responsables del delito de robo calificado, siendo condenados a 6 años de prisión por los hechos registrados el pasado 10 de enero en Kanasín»; «la sentencia correspondiente, la cual, además de la pena privativa de la libertad, también establece el pago de 133 días de multa»; «los hombres irrumpieron en un pozo de agua potable ubicado en el fraccionamiento San Pedro Noh Pat». Hora de publicación no visible; **173 leyó el listado entre las 11:25 y las 12:50 del 17 y no la vio** → se integra en 174 con marca de frontera.
- Resto del listado en ventana: vinculaciones y prisión preventiva (no son sentencias).

## ssp.zacatecas.gob.mx — API
- 6 entradas del 17-dic: recuperación de vehículos robados (Fresnillo), secuestro virtual evitado (10:10, antes de la apertura), acompañamiento a migrantes. **Sin armamento ni alto impacto.**

## sitio.fgecoahuila.gob.mx — API
- 0 entradas desde el 17-dic.

## Resumen para los equipos
- No busquen el boletín federal del 17: lo hace el coordinador.
- **Noroeste**: fija el DÍA de la acción de Cosalá si un medio lo da; ¿hubo detenidos o enfrentamiento?
- **Occidente / Centro / Sureste**: Gusano Blanco es seguimiento; no fichar salvo que un medio fije día.

## Lecturas posteriores a la ola (controles R1)

- **06:39** — `gob.mx/sspc/archivo/prensa`: «acciones relevantes del 17 de diciembre» sigue sin publicarse; entradas del 17 a las 11:02, 17:42 y 20:38, ninguna de hechos delictivos.
- **06:45** — `boletines.guanajuato.gob.mx/2026/12/17/detienen-autoridades-estatales-y-federales-a-nueve-personas-en-valle-de-santiago-aseguran-12-de-armas-de-fuego/` (hallado por procedencia-cifras): **403 del proxy del entorno** → `PORTAL NO DISPONIBLE`. Una petición; no se rodea. El titular (texto de la autoridad en la ruta) sostiene 9 detenidos y 12 armas; el desglose no se leyó.
