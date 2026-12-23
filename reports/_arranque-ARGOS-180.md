# ORDEN DE ARRANQUE — ARGOS 180

El mensaje para pegar está en `reports/_ordenes-ARGOS-180.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 180 hereda» y «Deuda de método (ARGOS 179)»
- `reports/argos-2026-12-23-fuentes.md` (en especial §3, §4, §7, §8 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-23` (ARGOS 179). Debe haber **522 archivos** en `reports/`.
- ARGOS 179 está en `claude/keen-cori-doca20`, encima de `claude/quirky-tesla-e48o6y` (178). Todas las fusiones deben ser *fast-forward*.
- 179 cubrió del martes 22 a las 08:12 al miércoles 23 a las 07:49 (23 h 37 min).
- Comprueba la red portal por portal con `curl` y no reintentes los `PORTAL NO DISPONIBLE` de la orden.
- **Si aparece un archivo con la fecha de hoy, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 180 |
| Ventana | abre el **2026-12-23 a las 07:49 CDMX** y cierra a la hora real de arranque |
| Serie | 18 h 34 (178) · **23 h 37 (179)** |
| Ciclo | **B** (Noreste + Golfo), después de la prioridad sobre el ciclo |
| Archivo | `argos-<FECHA>.html` · `WINDOW_DAYS` = fechas de calendario que toque la ventana (la plantilla de 179 trae 2) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. Listados oficiales por lectura directa: SSPC (boletines del 22 y del 23), Semar, Defensa, Guardia Nacional, Guerrero (desde el 7825), Oaxaca (desde el 3,100), SSP Zacatecas, Coahuila, Yucatán y Jalisco (desde el 2364).
3. Antes de fichar un boletín estatal, cruza lugar, delito y fecha del hecho con el índice y los `-lecturas.md` de 177 a 179.
4. Ola de seis equipos, tope de 25, con una consulta de penales y una por titular para cada ficha de un solo medio.
5. Arbitraje de los posibles rojos antes del borrador, dentro de las 24 de R1. **Las 6 de R2 no se tocan.**
6. Borrador, R1 en paralelo, triple consulta repetida y R2 en serie.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 179

| Trampa | Control |
|---|---|
| Boletines federales de 2025 y 2024 con el mismo día | Comprobar el año en la ruta |
| SLP, tres civiles armados muertos: probable nota de 2021 | Sin fecha en la ruta, no entra |
| Coyuca de Benítez: ruta de El Sur sin fecha que menciona Tlapa y Puebla | No atribuir origen a las víctimas sin otro emisor |
| Motín de Las Cruces: 18 trasladados y 18 heridos son cifras de titulares distintos | No fundirlas |
| Dos ataques en Mazatlán el 22 (Montuosa y av. del Mar) y uno en la Zona Dorada | Son tres hechos |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-179.py` a `datos-argos-180.py`. Plantilla: `reports/argos-2026-12-23.html`.
2. Las fichas se dan de alta con `add(clave, …)` y se citan como `@clave@`, también dentro de otras fichas.
3. Contenido de 179 que hay que vaciar: 27 fichas, R (1), SEN (4), SENMED (4), MED (3), `DETF`, `DETVENT`, `PREV`, `SR_*` (20, 1, 4) y textos de panorama, portada, Valoración y Conclusiones. ARM está vacío: su formato está en `datos-argos-177.py`.
4. `ARGOS_VOLCADO=<ruta>` escribe las fichas en JSON para componer la tabla de §10–11.
