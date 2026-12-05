# ORDEN DE ARRANQUE — ARGOS 166

El mensaje para pegar está en `reports/_ordenes-ARGOS-166.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 166 hereda» y «Deuda de método (ARGOS 165)»
- `reports/argos-2026-12-05-fuentes.md`, `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-05` (ARGOS 165). Debe haber **408 archivos** en `reports/`.
- ARGOS 165 está en `claude/argos-165-criminal-3zk9w2`, encima de `claude/argos-164-nacional-ud9om9`. Todas las fusiones deben ser *fast-forward*.
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 165).
- **Si arrancas el mismo sábado 5-dic, el nombre del archivo choca con el de 165: para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 166 |
| Ventana | Abre el **2026-12-05 a las 13:22 CDMX** y cierra a la hora real de arranque |
| Serie | 25 h 32 (164) · **29 h 22 (165)** |
| Ciclo | **C** (Occidente + Sureste), después de la prioridad sobre el ciclo |
| Archivo | `argos-2026-12-06.html` · `WINDOW_DAYS` = **2** (5 y 6-dic; la plantilla de 165 ya trae **2**) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee los listados oficiales con `curl` y el **CUERPO** de los comunicados de las SSP estatales sobre operativo, despliegue, hechos o agresión (federales; WordPress de Guerrero, Oaxaca, SSP Zacatecas y SSP Michoacán; Yucatán, CDMX y Coahuila). Relee la SSP Zacatecas: seguimiento de Tlaltenango.
3. Ola de los equipos (plantilla `tools/plantilla-equipos-165.md` → 166).
4. Desarrollo de cada rojo. Sinaloa, día por día, en Línea Directa, Luz Noticias y Los Noticieristas.
5. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
6. Controles: R1 en paralelo y R2 en serie.
7. Antes de R2, repetir la triple consulta. **Cualquier hecho que aparezca en ella se ficha.**

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 165

| Trampa | Control |
|---|---|
| Aprehensión estatal sin día que el federal ya publicó días antes (Juchitán) | Cotejar los agregados federales de los tres días previos antes de abrir ficha verde |
| Mismo hecho con dos colonias en dos medios con ruta (Libertad / Juan Carrasco) | Publicar la colonia contradicha; no arbitrar por mayoría de medios sin fecha |
| Nota sin colonia atribuible a dos hechos (Los Noticieristas, Mazatlán) | Declarar la atribución en el deslinde |
| Comunicado estatal sin día que sí acredita patrullaje (Tlaltenango) | Color por el comunicado; día por titulares; apertura y cláusula |
| Hora solo por resumen antes de la apertura (Carmen ~05:30) | No -REC-; cláusula de retiro y reserva explícita |
| «Sierra» y otros calificativos que el comunicado no usa | Usar el término del comunicado («poblado de…») |
| Borrador sin `ARGOS_CONSULTA` y móvil con hora de elaboración | Construir con la hora real desde el principio; móvil con hora de corte |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-165.py` a `datos-argos-166.py`.
2. Usa como plantilla `reports/argos-2026-12-05.html`:
   - título: «ARGOS 165 — Reporte Nacional de Seguridad — 2026-12-05»;
   - `WINDOW_DAYS = 2`: ajusta la aserción.
3. 165 trae ARM (6 renglones), MED (2 filas), `DETF = {"012": 1}`, `R` vacío, la marca `RETP` y el tipo `laboratorio`: vacíalos o reescríbelos.
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 166 <FECHA> 165 2026-12-05 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-05 <FECHA>`
5. La hora de «Consulta» va en `ARGOS_CONSULTA=HH:MM`. El borrador se construye con `ARGOS_BORRADOR=1`.
