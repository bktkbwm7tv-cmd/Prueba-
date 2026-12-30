# ORDEN DE ARRANQUE — ARGOS 183

El mensaje para pegar está en `reports/_ordenes-ARGOS-183.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 183 hereda» y «Deuda de método (ARGOS 182)»
- `reports/argos-2026-12-27-fuentes.md` (en especial §3, §4, §7, §8 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-27` (ARGOS 182). Debe haber **546 archivos** en `reports/`.
- ARGOS 182 está en `claude/determined-hamilton-5cdpc7`, encima de `claude/dreamy-cray-05zh0n` (181). Todas las fusiones deben ser *fast-forward*.
- 182 cubrió del sábado 26 a las 11:06 al domingo 27 a las 10:56 (23 h 50 min).
- Comprueba la red portal por portal con `curl` y no reintentes los 21 `PORTAL NO DISPONIBLE` de la orden.
- **Si aparece un archivo con la fecha de hoy, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 183 |
| Ventana | abre el **2026-12-27 a las 10:56 CDMX** y cierra a la hora real de arranque |
| Serie | 25 h 27 (180) · 49 h 50 (181) · **23 h 50 (182)** |
| Ciclo | **B** (Noreste + Golfo), después de la prioridad sobre el ciclo |
| Archivo | `argos-<FECHA>.html` · `WINDOW_DAYS` = fechas de calendario que toque la ventana (la plantilla de 182 trae 2; con cierre el 30-dic son 4: 27, 28, 29 y 30) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. Listados oficiales por lectura directa: SSPC (boletines del 23 al 29), Semar, Defensa, Guardia Nacional, Guerrero (desde el 7851), Oaxaca (desde el 3,113), SSP Zacatecas, Coahuila, Yucatán y Jalisco (desde el 2382).
3. Antes de fichar un boletín estatal, cruza lugar, delito y fecha del hecho con el índice y los `-lecturas.md` de 180 a 182.
4. Ola de seis equipos, tope de 25: 6 consultas de hechos (una general), 6 de armamento por nombre de entidad y 5 de sentencias.
5. Arbitraje de los posibles rojos antes del borrador, dentro de las 24 de R1. **Las 6 de R2 no se tocan.**
6. Borrador, R1 en paralelo, triple consulta repetida y R2 en serie.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 182

| Trampa | Control |
|---|---|
| Ataque al Cereso de Playa del Carmen | Es del 25-dic-2025 |
| Tlaquepaque, col. San Juan | Es de 2025 |
| Río Frío y explosión en Gustavo A. Madero | 22-dic y 24-dic o antes; la segunda, pirotecnia |
| Ayutla, frontera con Guatemala | Es Guatemala, no Guerrero |
| Mazatlán, artefactos «neutralizados» | Segunda parte de un ataque con explosivos a un restaurante |
| Mazatlán, Loma Bonita | Hay ataques de noviembre y del 17-dic en la misma colonia |
| «Decomisan explosivos» (Línea Directa 1755754) | Son los dos artefactos de Mazatlán |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-182.py` a `datos-argos-183.py`. Plantilla: `reports/argos-2026-12-27.html`.
2. Las fichas se dan de alta con `add(clave, …)` y se citan como `@clave@`; las sentencias, por su ID completo.
3. Contenido de 182 que hay que vaciar: 14 fichas, SEN (1), SENMED, MED (6 renglones), `DETF`, `DETVENT`, `PREVK`, `SR_*`, sensibilidad, vistos, seguimientos, erratas, cobertura y textos de panorama, portada, Valoración y Conclusiones. ARM y R ya están vacíos.
4. Aserción nueva recomendada: toda ficha con al menos una fuente fechada o un comunicado leído.
5. Las regiones de cada entidad deben coincidir con `STATE_REGION` del JS: `validar.js` lo comprueba.
6. `ARGOS_VOLCADO=<ruta>` escribe las fichas en JSON para componer la tabla de §10–11.
