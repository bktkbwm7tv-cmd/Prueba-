# ORDEN DE ARRANQUE — ARGOS 164

El mensaje para pegar está en `reports/_ordenes-ARGOS-164.txt`. Continuidad: `CLAUDE.md`, `reports/_pendientes.md` («Abiertos que ARGOS 164 hereda», «Deuda de método (ARGOS 163)»), `reports/argos-2026-12-03-fuentes.md` y `-equipos.md`.

## BLOQUE 0
Última edición `argos-2026-12-03` (ARGOS 163), **__NARCH__ archivos** en `reports/`. 163 vive en `claude/argos-163-nacional-9hrgbk`, encima de `claude/argos-162-startup-uajgir`. Todas las fusiones *fast-forward*. Comprobar la red portal por portal con `curl` (ver §5 del archivo de fuentes de 163). **Si se arranca el mismo jueves 3-dic, el nombre del archivo choca con 163: parar y avisar.**

## BLOQUE 1 — IDENTIDAD
| Campo | Valor |
|---|---|
| Número | ARGOS 164 |
| Ventana | abre **2026-12-03 06:28 CDMX** y cierra a la hora real de arranque |
| Serie | 17 h 51 (162) · **46 h 17 (163)** |
| Ciclo | **A** (Noroeste + Centro), tras la prioridad sobre el ciclo |
| Archivo | `argos-<fecha>.html` · `WINDOW_DAYS` = fechas de calendario de la ventana (plantilla de 163: **3**) |

## BLOQUE 2 — ORDEN DE TRABAJO
(1) Bloque 0 y control · (2) **lectura de listados oficiales con `curl` por el coordinador, con CUERPO de los comunicados de SSP estatales que hablen de operativo, despliegue, hechos o agresión** (gob.mx/sspc, Semar, Defensa, GN; Guerrero, Oaxaca y SSP Zacatecas por API de WordPress; Yucatán, CDMX, Coahuila) · (3) ola · (4) desarrollo de cada rojo y Sinaloa por día en Luz Noticias y Los Noticieristas · (5) borrador · (6) controles R1 en paralelo, R2 en serie · (7) repetición de la triple consulta antes de R2.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 163
| Trampa | Control |
|---|---|
| Rojo en un comunicado estatal con título neutro (Villanueva: «despliegue operativo») | leer el cuerpo |
| Dos estallidos el mismo día a ambos lados de la apertura | uno `-REC-` (hora por comunicado), otro con cláusula de retiro |
| Mismo operativo con 3 (Semar) y 4 (agregado) detenidos | integrar la cifra del comunicado específico; la otra, a «medios» o reserva |
| Evento anterior en boletín de la ventana (Colotepec, 27-nov, en boletín del 1-dic) | `EVENTO ANTERIOR PUBLICADO DURANTE EL CORTE` |
| *Slug* de sentencia que devuelve un boletín de otro año (Yucatán) | `POSIBLE CASO HOMÓNIMO` |
| Rojo de la víspera con cuerpos calcinados (Guasave) | era del 21-nov: cotejar la fecha antes de fichar |
| Entrada intrusa en inglés en la API de Guerrero | no es comunicado |

## BLOQUE 4 — CONSTRUCCIÓN
Copiar `tools/datos-argos-163.py` a `datos-argos-164.py`; plantilla `reports/argos-2026-12-03.html` (título «ARGOS 163 — Reporte Nacional de Seguridad — 2026-12-03»; `WINDOW_DAYS = 3` en la plantilla: ajustar la aserción). 163 trae ARM, MED y una recuperación (R): vaciar o reescribir. Móvil: `python3 tools/gen-movil.py 164 <FECHA> 163 2026-12-03 <HORA>`. Texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`. Validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-03 <FECHA>`. La hora de «Consulta» va con `ARGOS_CONSULTA=HH:MM`; el borrador se construye con `ARGOS_BORRADOR=1`.
