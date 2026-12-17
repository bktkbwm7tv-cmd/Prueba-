# ORDEN DE ARRANQUE — ARGOS 174

El mensaje para pegar está en `reports/_ordenes-ARGOS-174.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 174 hereda» y «Deuda de método (ARGOS 173)»
- `reports/argos-2026-12-17-fuentes.md` (en especial §5, §7 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-17` (ARGOS 173). Debe haber **474 archivos** en `reports/`.
- ARGOS 173 está en `claude/eloquent-noether-d2w9am`, encima de `claude/affectionate-ritchie-xrw2m5` (172). Todas las fusiones deben ser *fast-forward*.
- 173 cubrió del lunes 14 a las 12:32 al jueves 17 a las 11:25 (70 h 53 min).
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 173).
- **Lectura AUTORIZADA por el Comisario (17-dic)** con `curl` de Morelos, Colima, Tamaulipas, Nuevo León y el listado de SSP Michoacán, denegada en 173 por el modo automático. Una petición por portal; si el proxy o el portal la rechaza, `PORTAL NO DISPONIBLE`, sin rodeo.
- **Si aparece `argos-2026-12-18`, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 174 |
| Ventana | abre el **2026-12-17 a las 11:25 CDMX** y cierra a la hora real de arranque |
| Serie | 27 h 15 (172) · **70 h 53 (173, larga)** |
| Ciclo | **B** (Noreste + Golfo), después de la prioridad sobre el ciclo |
| Archivo | `argos-2026-12-18.html` · `WINDOW_DAYS` = **2** (17 y 18-dic; la plantilla de 173 trae 4: cambiar y asertar una sola ocurrencia) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee con `curl` los listados oficiales:
   - SSPC: boletín diario del 17, que sale el 18. Se integra con la marca APB.
   - Semar y Defensa.
   - WordPress de Guerrero, Oaxaca y SSP Zacatecas.
   - FGE Yucatán y Coahuila.
   - **FGEO 3,083 y 3,084**: sentencias publicadas después del cierre de 173.
3. Ola de los equipos, con un **tope de 25 escrito en el encabezado del informe**. El coordinador lee los «Ajenos» y verifica cada rojo. Busca la muerte posterior de los heridos de 173: -001, -002, -009, -010, -013 y -015.
4. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
5. Controles: R1 en paralelo y R2 en serie. **Regenera el archivo de fuentes tras cada corrección.** Antes de R2, repite la triple consulta.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 173

| Trampa | Control |
|---|---|
| Boletín diario del día de apertura sin hora por renglón | Marca APB y sensibilidad de armamento sin esos renglones |
| Dos rutas fechadas con cifras distintas (Villa Unión 5 / 6) | Se suma la menor, como cota inferior declarada |
| Detenidos solo por medios (Apatzingán 3 o 2) | Aparte, fuera del total de detenidos |
| Hora por resumen anterior a la apertura el mismo día (Faja de Oro) | Cláusula y sensibilidad. Si un titular fija la hora: -REC- |
| AM rehace el titular del saldo con la misma URL (velorio) | La versión temprana va en la reserva |
| Herido solo en un titular sin fecha (carretera 307) | Marca y sensibilidad de color |
| Valoración y Conclusiones que reenuncian los hechos de la portada | La Valoración aplica el semáforo; las líneas de las Conclusiones son distintas de la portada |
| Al regenerar el archivo de fuentes por empalme, se borraron secciones | Comprueba los `##` después de cada regeneración |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-173.py` a `datos-argos-174.py`.
2. Usa como plantilla `reports/argos-2026-12-17.html`: el título que se reemplaza es «ARGOS 173 — Reporte Nacional de Seguridad — 2026-12-17».
3. Contenido de 173 que hay que vaciar o reescribir:
   - E: 29 fichas, con `F`.
   - R: vacío.
   - ARM: 14 renglones, todos integrados (7 con APB).
   - MED: vacío.
   - SEN: 5.
   - SENMED: 4.
   - `DETF = {"023": 1, "024": 1, "028": 3}` y `DETVENT == 21`.
   - `TOTV == [12,32,0,2,13360,160,4,0,0,16]`.
   - `SA`, `SR_AP`, `SR_D` y `SR_P`.
   - `GRUPOS`: 7 páginas de CO.
   - `DIA` con 4 fechas.
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 174 <FECHA> 173 2026-12-17 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-17 <FECHA>`. El validador no sirve para la versión móvil: también falla con la de 172. El móvil lo comprueba `gen-movil.py`.
5. `ARGOS_CONSULTA=HH:MM`, `ARGOS_FED17` (texto del boletín federal, sin alias) y `ARGOS_BORRADOR=1` para el borrador.
