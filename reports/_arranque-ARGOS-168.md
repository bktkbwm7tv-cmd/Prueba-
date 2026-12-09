# ORDEN DE ARRANQUE — ARGOS 168

El mensaje para pegar está en `reports/_ordenes-ARGOS-168.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 168 hereda» y «Deuda de método (ARGOS 167)»
- `reports/argos-2026-12-07-fuentes.md`, `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-07` (ARGOS 167). Debe haber **426 archivos** en `reports/`.
- ARGOS 167 está en `claude/argos-167-nacional-bdh2if`, encima de `claude/argos-166-nacional-f1ru1h`. Todas las fusiones deben ser *fast-forward*.
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 167).
- ⚠️ **Orden rehecha el 9-dic**: la del 7-dic no se ejecutó (no hay edición del 8). **Si aparece `argos-2026-12-08`, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 168 |
| Ventana | **Larga**: abre el **2026-12-07 a las 03:10 CDMX** y cierra a la hora real de arranque del 9-dic (~51 h o más); recall nacional por día (lun 7 · mar 8 · mié 9) |
| Serie | 20 h 10 (166) · **17 h 38 (167)** |
| Ciclo | **B** (Noreste + Golfo), después de la prioridad sobre el ciclo |
| Archivo | `argos-2026-12-09.html` · `WINDOW_DAYS` = **3** (7, 8 y 9-dic; la plantilla de 167 trae **2**: cámbialo y aserta 3) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee con `curl` los listados oficiales y el **CUERPO** de los comunicados sobre operativo, despliegue, hechos o agresión: SSPC y **Semar** (`gob.mx/semar`); WordPress de Guerrero, Oaxaca, SSP Zacatecas y SSP Michoacán; Yucatán, CDMX y Coahuila. Relee Semar y SSPC por si hay comunicado sobre el día de las capturas de Mazatlán y Valle de Bravo (-008, -009).
3. Ola de los equipos (plantilla `tools/plantilla-equipos-167.md` → 168). **El día de -001 Tuxtuac y de -002 Reynosa se busca en la primera ola.**
4. Desarrollo de cada rojo. Sinaloa, día por día, en Línea Directa, Luz Noticias, Los Noticieristas y Ríodoce.
5. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
6. Controles: R1 en paralelo y R2 en serie.
7. Antes de R2, repetir la triple consulta. **Cualquier hecho que aparezca en ella se ficha.**

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 167

| Trampa | Control |
|---|---|
| Rojo publicado el día de apertura que el resumen sitúa en la ventana anterior (Tuxtuac) | -REC- solo con hora por titular o comunicado; si no, cláusula en la edición que lo ve |
| Rojo sin ruta con día (Reynosa) | `DÍA SOLO POR RESUMEN` + `RETD`; nunca descartarlo en silencio |
| Titular de hallazgo leído como hora del hecho | «Localizan sin vida» fija el hallazgo, no el homicidio |
| Ataque de otro día y municipio con titular parecido (El Imparcial 2026/12/05 = Tlaltenango 4-dic) | Cotejar lugar y día con el índice antes de atar |
| Medio de otro estado contado como regional (El Diario de Chihuahua) | Regional = medio del estado del hecho |
| Conclusión que rehace la ficha | Patrón + línea, sin repetir modus, víctimas ni arma |
| Capturas de Semar sin día | Ficha con `RETP`; armamento con `EVENTO ANTERIOR` condicional, se integra |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-167.py` a `datos-argos-168.py`.
2. Usa como plantilla `reports/argos-2026-12-07.html`:
   - título: «ARGOS 167 — Reporte Nacional de Seguridad — 2026-12-07»;
   - `WINDOW_DAYS = 2`: ajusta la aserción.
3. 167 trae ARM (2 renglones, EAP condicional), MED (2 filas), `DETF = {"008": 1, "009": 1}`, `R` vacío, SEN vacío, las constantes `SEMM`, `SEMV`, `RETD` y `RETP`, `EAPN == 2` y el helper `_am`: vacíalos o reescríbelos.
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 168 <FECHA> 167 2026-12-07 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-07 <FECHA>`
5. La hora de «Consulta» va en `ARGOS_CONSULTA=HH:MM`. El borrador se construye con `ARGOS_BORRADOR=1`.
