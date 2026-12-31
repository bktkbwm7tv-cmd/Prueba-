# ORDEN DE ARRANQUE — ARGOS 185

El mensaje para pegar está en `reports/_ordenes-ARGOS-185.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 185 hereda» y «Deuda de método (ARGOS 184)»
- `reports/argos-2026-12-31-fuentes.md` (en especial §3, §4, §7, §8 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-31` (ARGOS 184). Debe haber **562 archivos** en `reports/`.
- ARGOS 184 está en `claude/practical-einstein-dj8pjk`, encima de `claude/pensive-brahmagupta-g1hyeh` (183). Todas las fusiones deben ser *fast-forward*.
- 184 cubrió del miércoles 30 a las 12:04 al jueves 31 a las 08:27 (20 h 23 min).
- Comprueba la red portal por portal con `curl` y no reintentes los 21 `PORTAL NO DISPONIBLE` de la orden.
- **Si aparece un archivo con la fecha de hoy, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 185 |
| Ventana | abre el **2026-12-31 a las 08:27 CDMX** y cierra a la hora real de arranque |
| Serie | 23 h 50 (182) · 73 h 08 (183) · **20 h 23 (184)** |
| Ciclo | **A** (Noroeste + Centro), después de la prioridad sobre el ciclo |
| Archivo | `argos-<FECHA>.html`, ya con año 2027 · `WINDOW_DAYS` = fechas de calendario que toque la ventana (la plantilla de 184 trae 2) |

**Hora de arranque**: el boletín federal del día anterior sale entre las 08:41 y las 09:58. Arrancar después de las 10:00 permite integrarlo.

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. Listados oficiales por lectura directa: SSPC, Semar, Defensa, Guardia Nacional, Guerrero, Oaxaca (desde el 3,124), SSP Zacatecas, Coahuila, Yucatán y Jalisco (desde el 2402).
3. Antes de fichar un boletín estatal, cruza lugar, delito y fecha del hecho con el índice y los `-lecturas.md` de 182 a 184.
4. Ola de seis equipos, tope de 25: 6 consultas de hechos (una general por día), 6 de armamento y 5 de sentencias.
5. Arbitraje de los posibles rojos antes del borrador, dentro de las 24 de R1. **Las 6 de R2 no se tocan.**
6. Borrador, R1 en paralelo, triple consulta repetida y R2 en serie.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 184

| Trampa | Control |
|---|---|
| Milenio, «31 dic 2025 y 1 enero 2026» | Boletín del año anterior |
| RED113, «acciones del 30 de noviembre» | Mismo título, otro mes |
| El Heraldo de México, 30-dic, siete estados | Es el boletín del 29, integrado en 183 |
| Culiacán, Costa Rica | Los dos cuerpos del trébol son del 28-dic; los de La 12 o La 19, del 30 (ARG-184-002) |
| Mazatlán, «9 víctimas hoy» | Otros medios dan 9 para el 28 y para el 29 |
| Mazatlán, restaurante de la Marina | 26-dic: es ARG-182-003 |
| La Salada | Es de Ascensión, Chihuahua |
| Acapulco, choferes | Hay una nota de Proceso de 2025 |
| Balances anuales | Son de todo 2026 |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-184.py` a `datos-argos-185.py`. Plantilla: `reports/argos-2026-12-31.html`.
2. Las fichas se dan de alta con `q(clave, …)` o `add(clave, …)` y se citan como `@clave@`; las sentencias, por su ID completo.
3. Contenido de 184 que hay que vaciar: 24 fichas y una recuperación, SEN (2), SENMED (6), ARM (1), MED, `DETF`, `DETVENT`, `SR_*`, sensibilidad, vistos, seguimientos, erratas, cobertura y textos de panorama, portada, Valoración y Conclusiones.
4. Las regiones de cada entidad deben coincidir con `STATE_REGION` del JS: `validar.js` lo comprueba.
5. `ARGOS_VOLCADO=<ruta>` escribe las fichas en JSON para componer la tabla de §10–11.
6. Las asignaciones de fecha por texto («mié 30», «jue 31») deben admitir enero.
