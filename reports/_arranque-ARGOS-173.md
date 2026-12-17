# ORDEN DE ARRANQUE — ARGOS 173

El mensaje para pegar está en `reports/_ordenes-ARGOS-173.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 173 hereda» y «Deuda de método (ARGOS 172)»
- `reports/argos-2026-12-14-fuentes.md` (en especial §7 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-14` (ARGOS 172). Debe haber **466 archivos** en `reports/`.
- ARGOS 172 está en `claude/affectionate-ritchie-xrw2m5`, encima de `claude/confident-allen-19da54` (171). Todas las fusiones deben ser *fast-forward*.
- 172 cubrió del domingo 13 a las 09:17 al lunes 14 a las 12:32 (27 h 15 min).
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 172).
- **Si aparece `argos-2026-12-15`, `-16` o `-17`, para y avisa.**
- ⚠️ **Orden rehecha el 17-dic**: la del 14-dic no se ejecutó (no hay edición del 15 ni del 16).

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 173 |
| Ventana | abre el **2026-12-14 a las 12:32 CDMX** y cierra a la hora real de arranque (**larga**, ~71 h o más; recall nacional por día) |
| Serie | 24 h 41 (171) · **27 h 15 (172)** |
| Ciclo | **A** (Noroeste + Centro), después de la prioridad sobre el ciclo |
| Archivo | `argos-2026-12-17.html` · `WINDOW_DAYS` = **4** (14, 15, 16 y 17-dic; la plantilla de 172 trae 2: cambiar y asertar una sola ocurrencia) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee con `curl` los listados oficiales: SSPC (**agregado del 14-dic**; al cierre de 172 el último era el del 11, 12 y 13, publicado el 14 a las 09:54), Semar y Defensa; WordPress de Guerrero, Oaxaca y SSP Zacatecas; SSP Michoacán; Yucatán y Coahuila. gob.mx/fgr devuelve un listado de 2023: no sirve.
3. **Encargo propio para las cláusulas de 168 no consultadas** (-002, -009, -011, -017, -020, -021): tres ediciones sin presupuesto. Si vuelven a quedar sin consultar, cerrarlas por caducidad con nota en el archivo de fuentes.
4. Ola de los equipos. El coordinador lee los «Ajenos» y verifica cada rojo; busca la muerte posterior de los heridos (en 172: -002, -003, -005, -006, -007, -008, -009).
5. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
6. Controles: R1 en paralelo y R2 en serie. Antes de R2, repite la triple consulta. **Presupuesto de procedencia R2: guarda 6**; en 172 solo quedaron 3.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 172

| Trampa | Control |
|---|---|
| Agregado federal de tres días sin día por renglón | Marca DNP: aparte, sin sumar, con la fecha de publicación en el mapa |
| Categoría repetida en el texto del agregado (Calderitas: «tres… cuatro armas largas») | Se suma y se declara cálculo propio |
| Titulares sin fecha con un muerto frente a ruta fechada con dos heridos (Tuxpan) | SALDO EN DOS TIEMPOS + cláusula de color + renglón propio en la sensibilidad |
| Nota «igual» de otro mes (Avi Veracruz, enero, frente a Coatzintla) | Cotejar lugar y fecha antes de declarar contradicción |
| Dato de fuente abierta en el hecho y «0 abiertas» en la trazabilidad (Las Mercedes) | El recuento de fuentes cuenta también la abierta |
| Conclusión que une dos hechos con un móvil que solo uno sostiene (cobro de piso) | Cada ARG-ID de una conclusión debe sostener el patrón por sí mismo |
| Portada con dos líneas sobre el mismo hecho (Irapuato) | Una línea por hecho o par de hechos |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-172.py` a `datos-argos-173.py`.
2. Usa como plantilla `reports/argos-2026-12-14.html`: el título que se reemplaza es «ARGOS 172 — Reporte Nacional de Seguridad — 2026-12-14».
3. Contenido de 172 que hay que vaciar o reescribir: 20 fichas (con `F`), R vacío, ARM 10 renglones (1 en ventana, 7 aparte, 2 actualizaciones sin sumar), MED vacío, SEN vacío, SENMED 2, `DETF = {"020": 2}`, `DETVENT == 5`, `TOTV == [1,0,0,0,0,1,0,0,0,3]`, `TOTP == [8,2,7,0,3489,71,9,0,0,18]`, `EAPN == 17`, `DENS == "0,73"`, `(NAP, NFR, NRET) == (6, 0, 15)`, conjuntos `SR_ANT`, `SR_AP`, `SR_D`.
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 173 <FECHA> 172 2026-12-14 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-14 <FECHA>`
5. `ARGOS_CONSULTA=HH:MM`, `ARGOS_FED17` (texto del boletín federal, sin alias) y `ARGOS_BORRADOR=1` para el borrador.
