# ORDEN DE ARRANQUE — ARGOS 178

El mensaje para pegar está en `reports/_ordenes-ARGOS-178.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 178 hereda» y «Deuda de método (ARGOS 177)»
- `reports/argos-2026-12-21-fuentes.md` (en especial §3, §4, §7, §9 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-21` (ARGOS 177). Debe haber **506 archivos** en `reports/`.
- ARGOS 177 está en `claude/nice-albattani-35ky10`, encima de `claude/eager-mayer-z6le9g` (176). Todas las fusiones deben ser *fast-forward*.
- 177 cubrió del domingo 20 a las 10:37 al lunes 21 a las 13:38 (27 h 01 min).
- Comprueba la red portal por portal con `curl` y no reintentes los `PORTAL NO DISPONIBLE` de la orden.
- **Si aparece un archivo con la fecha de hoy, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 178 |
| Ventana | abre el **2026-12-21 a las 13:38 CDMX** y cierra a la hora real de arranque |
| Serie | 26 h 21 (176) · **27 h 01 (177)** |
| Ciclo | **C** (Occidente + Sureste), después de la prioridad sobre el ciclo |
| Archivo | `argos-<FECHA>.html` · `WINDOW_DAYS` = fechas de calendario que toque la ventana (la plantilla de 177 trae 2) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee los listados oficiales: SSPC (boletín del 21), Semar, Defensa, Guardia Nacional, Guerrero, Oaxaca (desde el 3,095), SSP Zacatecas, Coahuila, Yucatán y **Jalisco por su API** (desde el 2354).
3. Antes de fichar un boletín estatal, cruza lugar, delito y fecha del hecho con el índice y los `-lecturas.md` de 175 a 177.
4. Ola de seis equipos, tope de 25, con un mínimo de 6 consultas para sentencias y 6 para armamento en cada uno.
5. Arbitraje de los posibles rojos y de las fichas de fuente única con `procedencia-cifras`, antes del borrador (cuenta en su tope de R1).
6. Borrador, R1 en paralelo, triple consulta repetida y R2 en serie. Regenera el archivo de fuentes tras cada corrección.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 177

| Trampa | Control |
|---|---|
| «Fuente única» con otros emisores (Jacona, Lomas del Mar, Zuazua) | Búsqueda por titular sin `site:` antes de marcar |
| Titular de otro caso con el mismo municipio (Milenio, Minatitlán) | Dos campos individualizadores si la ruta no lleva fecha |
| Hora de Sinaloa escrita como si fuera de CDMX (malecón) | Hora local y equivalencia |
| «0 detenidos» sin emisor | «Sin detenidos publicados» |
| El agregado federal, sin indexar horas después de publicarse | Leer primero el listado de `gob.mx/sspc` |
| *Slugs* con el nombre de víctimas o detenidos | Citar emisor y número de nota |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-177.py` a `datos-argos-178.py`. Plantilla: `reports/argos-2026-12-21.html`; el título que se reemplaza es «ARGOS 177 — Reporte Nacional de Seguridad — 2026-12-21».
2. Las fichas se dan de alta con `add(clave, …)` y se citan como `@clave@`: el ARG-ID lo da el orden del arreglo.
3. Contenido de 177 que hay que vaciar: 28 fichas, 7 renglones de ARM (aparte), MED 2, SEN 4, SENMED 2, `DETF`, `DETVENT`, `TOTP`, `SR_*` (11, 6, 6), `GRUPOS` y textos de panorama, portada, Valoración y Conclusiones.
4. Comandos: los de la orden. `ARGOS_CONSULTA=HH:MM` con la hora real de la última búsqueda. El móvil lo comprueba `gen-movil.py`.
