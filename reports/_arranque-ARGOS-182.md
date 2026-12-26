# ORDEN DE ARRANQUE — ARGOS 182

El mensaje para pegar está en `reports/_ordenes-ARGOS-182.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 182 hereda» y «Deuda de método (ARGOS 181)»
- `reports/argos-2026-12-26-fuentes.md` (en especial §3, §4, §7, §8 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-26` (ARGOS 181). Debe haber **538 archivos** en `reports/`.
- ARGOS 181 está en `claude/dreamy-cray-05zh0n`, encima de `claude/inspiring-gauss-86gmmz` (180). Todas las fusiones deben ser *fast-forward*.
- 181 cubrió del jueves 24 a las 09:16 al sábado 26 a las 11:06 (49 h 50 min).
- Comprueba la red portal por portal con `curl` y no reintentes los 19 `PORTAL NO DISPONIBLE` de la orden.
- **Si aparece un archivo con la fecha de hoy, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 182 |
| Ventana | abre el **2026-12-26 a las 11:06 CDMX** y cierra a la hora real de arranque |
| Serie | 25 h 27 (180) · **49 h 50 (181)** |
| Ciclo | **A** (Noroeste + Centro), después de la prioridad sobre el ciclo |
| Archivo | `argos-<FECHA>.html` · `WINDOW_DAYS` = fechas de calendario que toque la ventana (la plantilla de 181 trae 3; con cierre el 27-dic son 2) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. Listados oficiales por lectura directa: SSPC (boletines del 23 al 26), Semar, Defensa, Guardia Nacional, Guerrero (desde el 7851), Oaxaca, SSP Zacatecas, Coahuila, Yucatán y Jalisco (desde el 2380).
3. Antes de fichar un boletín estatal, cruza lugar, delito y fecha del hecho con el índice y los `-lecturas.md` de 179 a 181.
4. Ola de seis equipos, tope de 25: 6 consultas de hechos por ruta y 6 de armamento por nombre de entidad.
5. Arbitraje de los posibles rojos antes del borrador, dentro de las 24 de R1. **Las 6 de R2 no se tocan.**
6. Borrador, R1 en paralelo, triple consulta repetida y R2 en serie.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 181

| Trampa | Control |
|---|---|
| Cocaína en el Pacífico: 14-dic, noviembre y mayo, con cifras parecidas | Fecha del comunicado, peso y distancia a la costa |
| XEU 1444688: patrulla atacada, con policías muertos | Es Tepetongo (22-dic), no un hecho nuevo |
| Notas navideñas de otros años: Coacalco (30-dic-2025), Naucalpan, Morelos, Juárez col. Patria, Amatán | Comprobar el año en la ruta o en el titular |
| Motín de Acapulco: 32 heridos por titular y 18 trasladados por resumen | Son cifras de cosas distintas |
| Cancún: dos sentencias de cinco personas cada una | Mototaxista (50 y 25 años) y Supermanzana 260 (16 y 12 años) |
| Cintillas «hoy» de N+ | Fechan la página, no el hecho |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-181.py` a `datos-argos-182.py`. Plantilla: `reports/argos-2026-12-26.html`.
2. Las fichas se dan de alta con `add(clave, …)` y se citan como `@clave@`; las `-REC-` y sentencias, por su ID completo.
3. Contenido de 181 que hay que vaciar: 34 fichas, R (1), SEN (5), SENMED, MED (1), ARM (1), `DETF`, `DETVENT`, `PREVK`, `SR_*` y textos de panorama, portada, Valoración y Conclusiones.
4. Las regiones de cada entidad deben coincidir con `STATE_REGION` del JS (Durango, Noroeste; Quintana Roo, Sureste): `validar.js` lo comprueba.
5. `ARGOS_VOLCADO=<ruta>` escribe las fichas en JSON para componer la tabla de §10–11.
