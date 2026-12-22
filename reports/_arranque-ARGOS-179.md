# ORDEN DE ARRANQUE — ARGOS 179

El mensaje para pegar está en `reports/_ordenes-ARGOS-179.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 179 hereda» y «Deuda de método (ARGOS 178)»
- `reports/argos-2026-12-22-fuentes.md` (en especial §3, §4, §7, §8 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-22` (ARGOS 178). Debe haber **514 archivos** en `reports/`.
- ARGOS 178 está en `claude/quirky-tesla-e48o6y`, encima de `claude/nice-albattani-35ky10` (177). Todas las fusiones deben ser *fast-forward*.
- 178 cubrió del lunes 21 a las 13:38 al martes 22 a las 08:12 (18 h 34 min).
- Comprueba la red portal por portal con `curl` y no reintentes los `PORTAL NO DISPONIBLE` de la orden.
- **Si aparece un archivo con la fecha de hoy, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 179 |
| Ventana | abre el **2026-12-22 a las 08:12 CDMX** y cierra a la hora real de arranque |
| Serie | 27 h 01 (177) · **18 h 34 (178)** |
| Ciclo | **A** (Noroeste + Centro), después de la prioridad sobre el ciclo |
| Archivo | `argos-<FECHA>.html` · `WINDOW_DAYS` = fechas de calendario que toque la ventana (la plantilla de 178 trae 2) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. Listados oficiales por lectura directa: SSPC (boletines del 21 y del 22), Semar, Defensa, Guardia Nacional, Guerrero (desde el 7824), Oaxaca (desde el 3,097), SSP Zacatecas, Coahuila, Yucatán y Jalisco (desde el 2356).
3. Antes de fichar un boletín estatal, cruza lugar, delito y fecha del hecho con el índice y los `-lecturas.md` de 176 a 178.
4. Ola de seis equipos, tope de 25, con un mínimo de 6 consultas para sentencias y 6 para armamento.
5. Arbitraje de los posibles rojos antes del borrador, dentro de las 24 de R1. **Las 6 de R2 no se tocan.**
6. Borrador, R1 en paralelo, triple consulta repetida y R2 en serie.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 178

| Trampa | Control |
|---|---|
| Boletines federales de 2025 y 2024 con el mismo día | Comprobar el año en la ruta |
| Vehículo de la SSP incendiado en San Andrés Tuxtla: es de febrero | Buscar la ruta fechada antes de contar un «martes» del resumen |
| Cuernavaca y Acapulco: «21 o 22 de diciembre» solo en el resumen; el calendario coincide con 2020 | Sin año en ruta o titular, visto |
| Dos cuerpos en San Lucas Patoni: son de octubre (ARG-134-004) | Cruzar con el índice |
| Entradas ajenas sobre casinos en el portal de FGE Guerrero | Cotejar con otro emisor |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-178.py` a `datos-argos-179.py`. Plantilla: `reports/argos-2026-12-22.html`.
2. Las fichas se dan de alta con `add(clave, …)` y se citan como `@clave@`, también dentro de otras fichas.
3. Contenido de 178 que hay que vaciar: 12 fichas, MED 1, SENMED 2, `DETF`, `DETVENT`, `SR_*` (6, 2, 3), `GK` y textos de panorama, portada, Valoración y Conclusiones. ARM, SEN y R están vacíos: para rellenarlos, copia el formato de `datos-argos-177.py`.
4. `ARGOS_VOLCADO=<ruta>` escribe las fichas en JSON para componer la tabla de §10–11.
