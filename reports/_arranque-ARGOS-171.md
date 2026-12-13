# ORDEN DE ARRANQUE — ARGOS 171

El mensaje para pegar está en `reports/_ordenes-ARGOS-171.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 171 hereda» y «Deuda de método (ARGOS 170)»
- `reports/argos-2026-12-12-fuentes.md`, `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-12` (ARGOS 170). Debe haber **450 archivos** en `reports/`.
- ARGOS 169 y 170 están en `claude/sleepy-shannon-mtah3d` (y la revisión posterior de 170 en `claude/eager-ramanujan-ns8gkc`), encima de `claude/argos-168-nacional-jbpalc`. Todas las fusiones deben ser *fast-forward*.
- 170 cubrió del jueves 10 a las 06:22 al sábado 12 a las 08:36 (50 h 14 min).
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 170).
- **Si aparece `argos-2026-12-13`, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 171 |
| Ventana | abre el **2026-12-12 a las 08:36 CDMX** y cierra a la hora real de arranque |
| Serie | 23 h 53 (169) · **50 h 14 (170, ventana larga)** |
| Ciclo | **B** (Noreste + Golfo), después de la prioridad sobre el ciclo |
| Archivo | `argos-2026-12-13.html` · `WINDOW_DAYS` = **2** (12 y 13-dic; la plantilla de 170 trae **3**: reescribe la aserción) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee con `curl` los listados oficiales: SSPC (**agregados del 11 y del 12-dic**; el del 11 no estaba publicado al cierre de 170), Semar y Defensa; WordPress de Guerrero, Oaxaca y SSP Zacatecas; SSP Michoacán; Yucatán y Coahuila. Relee FGEO (Matías Romero) y FGE Guerrero (Cuajinicuilapa).
3. Ola de los equipos. **El coordinador lee los «Ajenos» de los seis informes y verifica cada rojo antes de cerrar la ola**, y busca la muerte posterior de los heridos de cada ficha amarilla.
4. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
5. Controles: R1 en paralelo y R2 en serie. Procedencia R2 sin pasar de 6 búsquedas.
6. Antes de R2, repite la triple consulta. **Cualquier hecho que aparezca en ella se ficha.**

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 170

| Trampa | Control |
|---|---|
| Herido que muere y se publica el día de cierre (-014) | Buscar «pierde la vida» de los heridos antes de cerrar la ola |
| Rojo sostenido solo por titulares sin fecha en la ruta (-005, -008) | Declararlo en título, índice y reserva |
| Titular nuevo con contexto viejo del mismo municipio (Paso Guayabo; dirigente ganadero de junio) | Cotejar lugar y víctima con el hecho |
| Una nota con dos ataques en dos colonias (Mazatlán) | Dos fichas si las víctimas difieren |
| Hora local fuera del huso de CDMX (BC −2 h; Son, Sin, BCS −1 h) | Convertir antes de comparar con la ventana |
| Armas de un hecho ya publicado que llegan en el agregado federal del día siguiente (Campo El Diez) | Renglón EAP y fe de erratas compacta |
| Alias de detenido en un comunicado federal (Culiacán, 10-dic) | No va al cartelón ni a FED17 |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-170.py` a `datos-argos-171.py`.
2. Usa como plantilla `reports/argos-2026-12-12.html`:
   - título: «ARGOS 170 — Reporte Nacional de Seguridad — 2026-12-12»;
   - `WINDOW_DAYS = 3` → 2, con una sola aparición asertada.
3. Contenido de 170 que hay que vaciar o reescribir: 17 fichas (con `F` criminológico), REC 1, ARM 12 renglones (7 EAP), MED, `DETF = {"016": 2, "017": 1}`, `DETVENT == 9`, `TOTV`/`TOTP` (ventana y anteriores, nunca sumados), SEN 3, `EAPN == 22`, `EAPC == [3217, 257, 16]`, `PENA_M == 3360`.
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 171 <FECHA> 170 2026-12-12 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-12 <FECHA>`
5. `ARGOS_CONSULTA=HH:MM`, `ARGOS_FED17` (texto del boletín federal, sin alias) y `ARGOS_BORRADOR=1` para el borrador.
