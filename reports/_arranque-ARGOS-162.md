# ORDEN DE ARRANQUE — ARGOS 162

El mensaje para pegar está en `reports/_ordenes-ARGOS-162.txt`. Continuidad: `CLAUDE.md`, `reports/_pendientes.md` («Abiertos que ARGOS 162 hereda», «Deuda de método (ARGOS 161)»), `reports/argos-2026-11-30-fuentes.md` y `-equipos.md`.

## BLOQUE 0
Última edición `argos-2026-11-30` (ARGOS 161), **374 archivos** en `reports/`. 161 vive en `claude/argos-161-startup-ym72cv`, encima de `claude/clever-bohr-u9rie3`. Todas las fusiones *fast-forward*. Comprobar la red portal por portal con `curl` (ver §10 del archivo de fuentes de 161).

## BLOQUE 1 — IDENTIDAD
| Campo | Valor |
|---|---|
| Número | ARGOS 162 |
| Ventana | abre **2026-11-30 14:20 CDMX** y cierra a la hora real de arranque |
| Serie | 32 h 54 (160) · **45 h 23 (161)** |
| Ciclo | **B** (Noreste + Golfo), tras la prioridad sobre el ciclo |
| Archivo | `argos-<fecha>.html` · `WINDOW_DAYS` = fechas de calendario de la ventana (plantilla de 161: **3**) |

## BLOQUE 2 — ORDEN DE TRABAJO
(1) Bloque 0 y control · (2) **lectura de listados oficiales con `curl` por el coordinador** (gob.mx/sspc, Guerrero por API de WordPress, Oaxaca, Yucatán, CDMX, Coahuila, Querétaro) y recall por día · (3) ola · (4) desarrollo de cada rojo y búsqueda «municipio + fecha en la ruta» del medio local (Sinaloa: Línea Directa y Luz Noticias por día) · (5) borrador · (6) controles R1 en paralelo, R2 en serie · (7) repetición de la triple consulta antes de R2.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 161
| Trampa | Control |
|---|---|
| Hora local de Sinaloa | 13:30 en Mazatlán = 14:30 CDMX |
| Balance «este sábado» de otro mes | Zócalo, 8-nov |
| WebFetch de agentes sin red | lectura con `curl` por el coordinador |
| Aditamento lanzagranadas | «especial», fuera de «armas» |
| Hechos de Mazatlán que la ola no ve | Luz Noticias y Línea Directa por día |
| Sentencia de la ventana anterior omitida | Querétaro (fe de erratas, no `-REC-`) |

## BLOQUE 4 — CONSTRUCCIÓN
Copiar `tools/datos-argos-161.py` a `datos-argos-162.py`; plantilla `reports/argos-2026-11-30.html` (título «ARGOS 161 — Reporte Nacional de Seguridad — 2026-11-30»; `WINDOW_DAYS = 3` en la plantilla: ajustar la aserción y el reemplazo). Móvil: `python3 tools/gen-movil.py 162 <FECHA> 161 2026-11-30 <HORA>`. Texto: `gen-texto.py`. Validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-11-30 <FECHA>`.
