# ORDEN DE ARRANQUE — ARGOS 172

El mensaje para pegar está en `reports/_ordenes-ARGOS-172.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 172 hereda» y «Deuda de método (ARGOS 171)»
- `reports/argos-2026-12-13-fuentes.md` (en especial §7 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-13` (ARGOS 171). Debe haber **458 archivos** en `reports/`.
- ARGOS 171 está en `claude/confident-allen-19da54`, encima de `claude/eager-ramanujan-ns8gkc` (revisión posterior de 170), que va encima de `claude/sleepy-shannon-mtah3d`. Todas las fusiones deben ser *fast-forward*.
- 171 cubrió del sábado 12 a las 08:36 al domingo 13 a las 09:17 (24 h 41 min).
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 171).
- **Si aparece `argos-2026-12-14`, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 172 |
| Ventana | abre el **2026-12-13 a las 09:17 CDMX** y cierra a la hora real de arranque |
| Serie | 50 h 14 (170) · **24 h 41 (171)** |
| Ciclo | **C** (Occidente + Sureste), después de la prioridad sobre el ciclo |
| Archivo | `argos-2026-12-14.html` · `WINDOW_DAYS` = **2** (13 y 14-dic; la plantilla de 171 ya trae 2) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee con `curl` los listados oficiales: SSPC (**agregados del 11, 12 y 13-dic**; ninguno publicado al cierre de 171), Semar y Defensa; WordPress de Guerrero, Oaxaca y SSP Zacatecas; SSP Michoacán; Yucatán y Coahuila.
3. **Encargo propio para las cláusulas de 170, 169 y 168 no consultadas** (Mazatlán y otras): dos ediciones sin presupuesto.
4. Ola de los equipos. El coordinador lee los «Ajenos» y verifica cada rojo; busca la muerte posterior de los heridos (en 171: -001, -002, -003, -004, -005, -008).
5. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
6. Controles: R1 en paralelo y R2 en serie. Antes de R2, repite la triple consulta.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 171

| Trampa | Control |
|---|---|
| Titular de temporada («festejos guadalupanos») tomado como fecha (Acapulco) | Ruta con fecha o comunicado; si no, DÍA SOLO POR RESUMEN |
| Cifras de un aseguramiento solo en el resumen del buscador (Arteaga) | «Reportado por medios» exige titular o fragmento |
| Rescate publicado el día de apertura, de operativos de días antes (Tierra Blanca) | Fecha del operativo antes de fichar |
| Hora por resumen anterior a la apertura (León, Camino Verde, Acayucan, Juárez) | Cláusula + línea «Sensibilidad de los totales» |
| Fe de erratas sobre algo que la edición anterior no publicó (km 93+500) | Cotejar con el HTML, no con el archivo de fuentes |
| Sentencias arrastradas varias ediciones sin cuerpo leído | Fuera del cartelón |
| Cláusula condicional («si es anterior») en un hecho ya declarado anterior | «Si se confirma, pasa a la edición anterior» |
| Tarjeta de conteo en 0 cuando hubo aseguramiento sin cantidad (Tecámac, corregido el 14-dic) | Tarjeta en **n/d** con la explicación; el 0 se reserva para «no hubo» |
| Valoración que niega capturas ligadas a la ventana mientras una ficha suma detenidos de un enfrentamiento propio (León, corregido el 14-dic) | Cotejar cada línea de la Valoración contra los detenidos de las fichas |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-171.py` a `datos-argos-172.py`.
2. Usa como plantilla `reports/argos-2026-12-13.html`:
   - título: «ARGOS 171 — Reporte Nacional de Seguridad — 2026-12-13»;
   - `WINDOW_DAYS = 2`: la aserción del generador de 171 busca `WINDOW_DAYS = 3;` y debe reescribirse.
3. Contenido de 171 que hay que vaciar o reescribir: 21 fichas (con `F`), R vacío, ARM 2 renglones cualitativos (1 EAP), MED vacío, `DETF = {"012": 2, "017": 2, "018": 1, "019": 2, "021": 1}`, `DETVENT == 11`, `TOTV`/`TOTP`, SEN 1, `EAPC == [0, 0, 4]`, `PENA_M == 112`, `DENS == "0,85"`, `(NAP, NFR, NRET) == (10, 0, 18)`.
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 172 <FECHA> 171 2026-12-13 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-13 <FECHA>`
5. `ARGOS_CONSULTA=HH:MM`, `ARGOS_FED17` (texto del boletín federal, sin alias) y `ARGOS_BORRADOR=1` para el borrador.
