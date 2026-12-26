# ORDEN DE ARRANQUE — ARGOS 181

El mensaje para pegar está en `reports/_ordenes-ARGOS-181.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 181 hereda» y «Deuda de método (ARGOS 180)»
- `reports/argos-2026-12-24-fuentes.md` (en especial §3, §4, §7, §8 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-24` (ARGOS 180). Debe haber **530 archivos** en `reports/`.
- ARGOS 180 está en `claude/inspiring-gauss-86gmmz`, encima de `claude/keen-cori-doca20` (179). Todas las fusiones deben ser *fast-forward*.
- 180 cubrió del miércoles 23 a las 07:49 al jueves 24 a las 09:16 (25 h 27 min).
- Comprueba la red portal por portal con `curl` y no reintentes los `PORTAL NO DISPONIBLE` de la orden.
- **Si aparece un archivo con la fecha de hoy, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 181 |
| Ventana | abre el **2026-12-24 a las 09:16 CDMX** y cierra a la hora real de arranque |
| Serie | 23 h 37 (179) · **25 h 27 (180)** |
| Ciclo | **C** (Occidente + Sureste), después de la prioridad sobre el ciclo |
| Archivo | `argos-<FECHA>.html` · `WINDOW_DAYS` = fechas de calendario que toque la ventana (la plantilla de 180 trae 2; con cierre el 26-dic son 3) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. Listados oficiales por lectura directa: SSPC (boletines del 23, del 24 y del 25), Semar, Defensa, Guardia Nacional, Guerrero (desde el 7833), Oaxaca (desde el 3,104), SSP Zacatecas, Coahuila, Yucatán y Jalisco (desde el 2372).
3. Antes de fichar un boletín estatal, cruza lugar, delito y fecha del hecho con el índice y los `-lecturas.md` de 178 a 180.
4. Ola de seis equipos, tope de 25: primero 6 consultas de hechos por ruta, dos por fecha (24, 25 y 26).
5. Arbitraje de los posibles rojos antes del borrador, dentro de las 24 de R1. **Las 6 de R2 no se tocan.**
6. Borrador, R1 en paralelo, triple consulta repetida y R2 en serie.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 180

| Trampa | Control |
|---|---|
| Boletines federales de 2025 y 2024 con el mismo día | Comprobar el año en la ruta |
| Portal de la FGE Guerrero con entradas ajenas (7814 y 7818) | Segundo emisor para cada comunicado |
| Cuautitlán Izcalli: La Piedad (23-dic), Las Brisas o Santa Bárbara (21-dic) y un taxi con tres cuerpos (2025) | Son hechos distintos; comprobar el año |
| El Ponce de El Rosario (Marina, 4,520 cartuchos) y El Ponce de Mazatlán (547 cartuchos) | No fundirlos |
| San Luis Río Colorado: 7 armas con 430 o 470 cartuchos | Posible duplicidad con ARG-168-ARM-013 |
| Acámbaro: tres muertos (21-dic) y un herido (22-dic); nota de 2023 sobre San Juan Jaripeo | Comprobar el año y el saldo |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-180.py` a `datos-argos-181.py`. Plantilla: `reports/argos-2026-12-24.html`.
2. Las fichas se dan de alta con `add(clave, …)` y se citan como `@clave@`; las `-REC-` y sentencias, por su ID completo.
3. Contenido de 180 que hay que vaciar: 9 fichas, R (4), SEN (2), SENMED (2), MED (1), `DETF`, `DETVENT`, `PREV`, `SR_*` (6, 0, 3) y textos de panorama, portada, Valoración y Conclusiones. ARM está vacío: su formato está en `datos-argos-177.py`.
4. `ARGOS_VOLCADO=<ruta>` escribe las fichas en JSON para componer la tabla de §10–11.
