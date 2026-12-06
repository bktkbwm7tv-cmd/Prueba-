# ORDEN DE ARRANQUE — ARGOS 167

El mensaje para pegar está en `reports/_ordenes-ARGOS-167.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 167 hereda» y «Deuda de método (ARGOS 166)»
- `reports/argos-2026-12-06-fuentes.md`, `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-06` (ARGOS 166). Debe haber **417 archivos** en `reports/`.
- ARGOS 166 está en `claude/argos-166-nacional-f1ru1h`, encima de `claude/argos-165-criminal-3zk9w2`. Todas las fusiones deben ser *fast-forward*.
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 166).
- **Si arrancas el mismo domingo 6-dic, el nombre del archivo choca con el de 166: para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 167 |
| Ventana | Abre el **2026-12-06 a las 09:32 CDMX** y cierra a la hora real de arranque |
| Serie | 29 h 22 (165) · **20 h 10 (166)** |
| Ciclo | **A** (Noroeste + Centro), después de la prioridad sobre el ciclo |
| Archivo | `argos-2026-12-07.html` · `WINDOW_DAYS` = **2** (6 y 7-dic; la plantilla de 166 ya trae **2**) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee con `curl` los listados oficiales y el **CUERPO** de los comunicados sobre operativo, despliegue, hechos o agresión: SSPC y **Semar** (`gob.mx/semar`); WordPress de Guerrero, Oaxaca, SSP Zacatecas y SSP Michoacán; Yucatán, CDMX y Coahuila. Relee Semar y SSPC por si hay comunicado sobre el día y la hora de La Escondida (-001).
3. Ola de los equipos (plantilla `tools/plantilla-equipos-166.md` → 167). **La hora de cada hecho del domingo 6 por la mañana se busca en la primera ola.**
4. Desarrollo de cada rojo. Sinaloa, día por día, en Línea Directa, Luz Noticias, Los Noticieristas y Ríodoce.
5. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
6. Controles: R1 en paralelo y R2 en serie.
7. Antes de R2, repetir la triple consulta. **Cualquier hecho que aparezca en ella se ficha.**

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 166

| Trampa | Control |
|---|---|
| Comunicado federal publicado un día después de los medios (La Escondida) | Color y cifras por el comunicado; día por las rutas de los medios; la hora del comunicado no fecha el hecho |
| Apertura a mediodía: casi todo el día de apertura sin hora | Buscar la hora en la primera ola; marca de apertura y cláusula si no aparece |
| Número correlativo o posición en portada usados como hora | El orden no fija hora ni frontera |
| Recuento de fuentes nacionales mayor que los emisores nombrados | El recuento coincide con los nombrados en la ficha o en el archivo de fuentes |
| Arma asegurada descrita como arma usada (lanzagranadas) | Usar el verbo del comunicado: «agredidos con disparos de arma de fuego»; lo asegurado, como asegurado |
| «La mayor parte» cuando es la mitad | Toda proporción en Valoración o Conclusiones se declara con su cálculo propio |
| Hechos de otros años en el resumen (Querétaro, Los Cantaritos, 2024) | Cotejar año en la ruta antes de abrir candidato |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-166.py` a `datos-argos-167.py`.
2. Usa como plantilla `reports/argos-2026-12-06.html`:
   - título: «ARGOS 166 — Reporte Nacional de Seguridad — 2026-12-06»;
   - `WINDOW_DAYS = 2`: ajusta la aserción.
3. 166 trae ARM (1 renglón), MED (2 filas), `DETF = {"016": 2, "017": 1}`, `R` vacío, SEN (1), las constantes `SEMC` y `FGEG`, la marca `RETP` y el helper `_am`: vacíalos o reescríbelos.
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 167 <FECHA> 166 2026-12-06 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-06 <FECHA>`
5. La hora de «Consulta» va en `ARGOS_CONSULTA=HH:MM`. El borrador se construye con `ARGOS_BORRADOR=1`.
