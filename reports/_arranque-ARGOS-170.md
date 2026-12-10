# ORDEN DE ARRANQUE — ARGOS 170

El mensaje para pegar está en `reports/_ordenes-ARGOS-170.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 170 hereda» y «Deuda de método (ARGOS 169)»
- `reports/argos-2026-12-10-fuentes.md`, `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-10` (ARGOS 169). Debe haber **__NFILES__ archivos** en `reports/`.
- ARGOS 169 está en `claude/sleepy-shannon-mtah3d`, encima de `claude/argos-168-nacional-jbpalc`. Todas las fusiones deben ser *fast-forward*.
- 169 cubrió del miércoles 9 a las 06:29 al jueves 10 a las 06:22 (23 h 53 min).
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 169).
- **Si aparece `argos-2026-12-11`, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 170 |
| Ventana | abre el **2026-12-10 a las 06:22 CDMX** y cierra a la hora real de arranque |
| Serie | 51 h 19 (168, ventana larga) · **23 h 53 (169)** |
| Ciclo | **A** (Noroeste + Centro), después de la prioridad sobre el ciclo |
| Archivo | `argos-2026-12-11.html` · `WINDOW_DAYS` = **2** (10 y 11-dic; la plantilla de 169 trae **2**: reescribe la aserción, que en 169 buscaba 3) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee con `curl` los listados oficiales y el **CUERPO** de los comunicados sobre operativo, despliegue, hechos o agresión: SSPC (**agregado del 9-dic, no publicado al cierre de 169**), Semar y Defensa; WordPress de Guerrero, Oaxaca y SSP Zacatecas; listado HTML de SSP Michoacán; Yucatán, CDMX y Coahuila. Relee FGE Guerrero (Cuajinicuilapa, Benito Juárez, Copalillo) y FGEO (vinculación de «Los Santos»).
3. Ola de los equipos (plantilla `tools/plantilla-equipos-169.md` → 170). **El coordinador lee la sección «Ajenos» de los seis informes y verifica cada rojo antes de cerrar la ola.**
4. Desarrollo de cada rojo. En Sinaloa, recorre día por día Línea Directa, Luz Noticias, Los Noticieristas y Ríodoce **antes** de declarar fuente única.
5. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
6. Controles: R1 en paralelo y R2 en serie. Procedencia R2 sin pasar de 6 búsquedas.
7. Antes de R2, repite la triple consulta. **Cualquier hecho que aparezca en ella se ficha.**

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 169

| Trampa | Control |
|---|---|
| Rojos que llegan en la sección «Ajenos» de otro equipo (Cuajinicuilapa, Zapopan) | El coordinador los verifica uno por uno |
| Titular que agrupa hechos de dos regiones («exmando policiaco y otros cinco hombres») | Corrobora la cifra; no fija el día de ninguno |
| Rojo de la apertura con hora por resumen anterior a la apertura (Cuajinicuilapa ~06:00) | Se queda con cláusula: ni -REC- ni retiro sin titular o comunicado |
| Dos notas contiguas del mismo medio y la misma ruta (Los Noticieristas 165893/165894) | Duplicidad solo si coinciden el medio Y el sector |
| Cifras de heridos que no cuadran entre titulares (Piggy Back: 2 / 4 / 5) | Contar solo lo que dos titulares sostienen; el resto, sin arbitrar |
| Detención en flagrancia con cifra contradicha (1 o 2) | No abrir ficha verde hasta fijarla; declararlo |
| Dato de 168 corregido por un titular nuevo (edad de -016) | Fe de erratas compacta |
| Captura con fecha contradicha entre notas recientes («El Chocorrol», ¿19-oct?) | Visto, no ficha |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-169.py` a `datos-argos-170.py`.
2. Usa como plantilla `reports/argos-2026-12-10.html`:
   - título: «ARGOS 169 — Reporte Nacional de Seguridad — 2026-12-10»;
   - `WINDOW_DAYS = 2`: déjalo y aserta una sola aparición.
3. Contenido de 169, que hay que vaciar o reescribir: 13 fichas (con `F` criminológico), ARM 5 renglones (4 EAP), MED 2 filas, `DETF = {"012": 6, "013": 5}`, `DARM_OTROS == 14`, SEN vacío, `EAPN == 26`. `NRET` cuenta «SE RETIRA DE ESTE TOTAL» y `NAP` cuenta «DÍA DE APERTURA».
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 170 <FECHA> 169 2026-12-10 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-10 <FECHA>` (no aplica a la versión móvil, que `gen-movil` verifica por su cuenta).
5. La hora de «Consulta» se pasa en `ARGOS_CONSULTA=HH:MM`. El borrador se construye con `ARGOS_BORRADOR=1`.
