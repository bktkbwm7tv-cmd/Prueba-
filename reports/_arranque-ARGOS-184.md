# ORDEN DE ARRANQUE — ARGOS 184

El mensaje para pegar está en `reports/_ordenes-ARGOS-184.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 184 hereda» y «Deuda de método (ARGOS 183)»
- `reports/argos-2026-12-30-fuentes.md` (en especial §3, §4, §7, §8 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-30` (ARGOS 183). Debe haber **554 archivos** en `reports/`.
- ARGOS 183 está en `claude/pensive-brahmagupta-g1hyeh`, encima de `claude/determined-hamilton-5cdpc7` (182). Todas las fusiones deben ser *fast-forward*.
- 183 cubrió del domingo 27 a las 10:56 al miércoles 30 a las 12:04 (73 h 08 min).
- Comprueba la red portal por portal con `curl` y no reintentes los 21 `PORTAL NO DISPONIBLE` de la orden.
- **Si aparece un archivo con la fecha de hoy, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 184 |
| Ventana | abre el **2026-12-30 a las 12:04 CDMX** y cierra a la hora real de arranque |
| Serie | 49 h 50 (181) · 23 h 50 (182) · **73 h 08 (183)** |
| Ciclo | **C** (Occidente + Sureste), después de la prioridad sobre el ciclo |
| Archivo | `argos-<FECHA>.html` · `WINDOW_DAYS` = fechas de calendario que toque la ventana (la plantilla de 183 trae 4) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. Listados oficiales por lectura directa: SSPC, Semar, Defensa, Guardia Nacional, Guerrero (desde el 7876), Oaxaca (desde el 3,123), SSP Zacatecas, Coahuila, Yucatán y Jalisco (desde el 2398; el 2397 ya está leído).
3. Antes de fichar un boletín estatal, cruza lugar, delito y fecha del hecho con el índice y los `-lecturas.md` de 181 a 183.
4. Ola de seis equipos, tope de 25: 6 consultas de hechos (una general por día), 6 de armamento y 5 de sentencias.
5. Arbitraje de los posibles rojos antes del borrador, dentro de las 24 de R1. **Las 6 de R2 no se tocan.**
6. Borrador, R1 en paralelo, triple consulta repetida y R2 en serie.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 183

| Trampa | Control |
|---|---|
| Pénjamo, Temixco, Arroyo Seco | Notas de 2025 |
| Cuernavaca, col. Estrada Cajigal | Hechos de noviembre |
| Restos en la carretera 26 de Hermosillo | Hay un hallazgo de septiembre en la misma vía |
| Huimanguillo, «emboscada» | Solo en Blog del Narco; la autoridad habla de un accidente |
| León, «cinco muertos» | Son dos viviendas: dos muertos son de ARG-182-002 y tres de ARG-183-007 |
| Mazatlán, «26 asesinatos» | Un medio los da para el 28 y el 29; ARGOS cuenta 25 en esos días y uno del 27 |
| Lázaro Cárdenas, cigarrillos | ARG-179-027 es otro cargamento, de otro origen |
| Balances anuales de Semar, GN y CNI | Son de todo 2026 |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-183.py` a `datos-argos-184.py`. Plantilla: `reports/argos-2026-12-30.html`.
2. Las fichas se dan de alta con `add(clave, …)` y se citan como `@clave@`; las sentencias, por su ID completo.
3. Contenido de 183 que hay que vaciar: 45 fichas, SEN (8), SENMED (4), ARM (8), MED (3), `DETF`, `DETFP`, `DETVENT`, `DETP`, `SR_*`, sensibilidad, vistos, seguimientos, erratas, cobertura y textos de panorama, portada, Valoración y Conclusiones.
4. Armamento y detenidos llevan dos subtotales: con día publicado y sin él.
5. Las regiones de cada entidad deben coincidir con `STATE_REGION` del JS: `validar.js` lo comprueba.
6. `ARGOS_VOLCADO=<ruta>` escribe las fichas en JSON para componer la tabla de §10–11.
