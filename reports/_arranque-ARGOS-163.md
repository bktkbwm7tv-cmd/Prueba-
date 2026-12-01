# ORDEN DE ARRANQUE — ARGOS 163

El mensaje para pegar está en `reports/_ordenes-ARGOS-163.txt`. Continuidad: `CLAUDE.md`, `reports/_pendientes.md` («Abiertos que ARGOS 163 hereda», «Deuda de método (ARGOS 162)»), `reports/argos-2026-12-01-fuentes.md` y `-equipos.md`.

## BLOQUE 0
Última edición `argos-2026-12-01` (ARGOS 162), **382 archivos** en `reports/`. 162 vive en `claude/argos-162-startup-uajgir`, encima de `claude/argos-161-startup-ym72cv`. Todas las fusiones *fast-forward*. Comprobar la red portal por portal con `curl` (ver §5 del archivo de fuentes de 162).

## BLOQUE 1 — IDENTIDAD
| Campo | Valor |
|---|---|
| Número | ARGOS 163 |
| Ventana | abre **2026-12-01 08:11 CDMX** y cierra a la hora real de arranque |
| Serie | 45 h 23 (161) · **17 h 51 (162)** |
| Ciclo | **C** (Occidente + Sureste), tras la prioridad sobre el ciclo |
| Archivo | `argos-<fecha>.html` · `WINDOW_DAYS` = fechas de calendario de la ventana (plantilla de 162: **2**) |

## BLOQUE 2 — ORDEN DE TRABAJO
(1) Bloque 0 y control · (2) **lectura de listados oficiales con `curl` por el coordinador** (gob.mx/sspc, Semar, Defensa, GN; Guerrero y Oaxaca por API de WordPress; Yucatán, CDMX, Coahuila, SSP Zacatecas) · (3) ola · (4) desarrollo de cada rojo y Sinaloa por día en Luz Noticias y Los Noticieristas · (5) borrador · (6) controles R1 en paralelo, R2 en serie · (7) repetición de la triple consulta antes de R2.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 162
| Trampa | Control |
|---|---|
| Rojo de la víspera con día solo por resumen (Tecpan, Corerepe) | buscar titular; si no, cláusula de retiro |
| 1 muerto + 1 herido | 🟡 (práctica de la serie) |
| Edad de menor tomada de otro caso del mismo topónimo | cotejo por fecha (Vista Hermosa, 2025) |
| Agresor contado entre los muertos | fuera del saldo (Corerepe) |
| Ola que no ve Sinaloa del día | Luz Noticias y Los Noticieristas por día |
| Oaxaca por API | `/wp-json/wp/v2/noticias`, no `posts` |

## BLOQUE 4 — CONSTRUCCIÓN
Copiar `tools/datos-argos-162.py` a `datos-argos-163.py`; plantilla `reports/argos-2026-12-01.html` (título «ARGOS 162 — Reporte Nacional de Seguridad — 2026-12-01»; `WINDOW_DAYS = 2` en la plantilla: ajustar la aserción). ARM está vacío en 162: para una edición con armamento, restaurar el bloque ARM/MED y la tabla de `tools/datos-argos-161.py`. Móvil: `python3 tools/gen-movil.py 163 <FECHA> 162 2026-12-01 <HORA>`. Texto: `gen-texto.py`. Validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-01 <FECHA>`.
