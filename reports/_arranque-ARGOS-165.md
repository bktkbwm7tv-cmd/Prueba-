# ORDEN DE ARRANQUE — ARGOS 165

El mensaje para pegar está en `reports/_ordenes-ARGOS-165.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 165 hereda» y «Deuda de método (ARGOS 164)»
- `reports/argos-2026-12-04-fuentes.md`, `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-04` (ARGOS 164). Debe haber **399 archivos** en `reports/`.
- ARGOS 164 está en `claude/argos-164-nacional-ud9om9`, encima de `claude/argos-163-nacional-9hrgbk`. Todas las fusiones deben ser *fast-forward*.
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 164).
- **Si arrancas el mismo viernes 4-dic, el nombre del archivo choca con el de 164: para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 165 |
| Ventana | Abre el **2026-12-04 a las 08:00 CDMX** y cierra a la hora real de arranque |
| Serie | 46 h 17 (163) · **25 h 32 (164)** |
| Ciclo | **B** (Noreste + Golfo), después de la prioridad sobre el ciclo |
| Archivo | `argos-2026-12-05.html` · `WINDOW_DAYS` = **2** (4 y 5-dic; la plantilla de 164 ya trae **2**) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee los listados oficiales con `curl` y lee el **CUERPO** de los comunicados de las SSP estatales sobre operativo, despliegue, hechos o agresión. Portales:
   - federales: gob.mx/sspc, Semar, Defensa y GN;
   - por la API de WordPress: Guerrero, Oaxaca, SSP Zacatecas y SSP Michoacán;
   - además: Yucatán, CDMX y Coahuila.
3. Ola de los equipos.
4. Desarrollo de cada rojo. Sinaloa, día por día, en Línea Directa, Luz Noticias y Los Noticieristas.
5. Borrador.
6. Controles: R1 en paralelo y R2 en serie.
7. Antes de R2, repetir la triple consulta. **Cualquier hecho que aparezca en ella se ficha.**

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 164

| Trampa | Control |
|---|---|
| Hecho que solo aparece en la triple consulta (Apatzingán) | Hacer una búsqueda propia por entidad de «agresión a fuerzas de seguridad» |
| Agresión a fuerzas de seguridad sin contexto publicado | 🟡 con `PATRULLAJE U OPERATIVO NO DETERMINADO`; sube a 🔴 si se acredita patrullaje |
| Resumen que mezcla cifras de otros años en un municipio recurrente | Cotejar el año de cada cifra; el «explosivo» de Apatzingán se retiró |
| Día de una detención «2 o 3» según el medio (Tiripetío) | Regla de frontera con cláusula de retiro; no marcar EAP sin acreditar el día anterior |
| Cifra en un titular atribuida a otro medio («sin alta en el SNSP») | Distinguir titular de resumen en cada fragmento |
| Comunicado federal sin día de las detenciones (Enjambre) | Regla de frontera; nombrar aparte la detención fechada en la ventana anterior |
| Comunicado de Marina citado por medios que no está en `gob.mx/semar` | Tratarlo como cita de medios |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-164.py` a `datos-argos-165.py`.
2. Usa como plantilla `reports/argos-2026-12-04.html`:
   - título: «ARGOS 164 — Reporte Nacional de Seguridad — 2026-12-04»;
   - `WINDOW_DAYS = 2`: ajusta la aserción.
3. 164 trae las constantes `CTX` y `QNI`, ARM (5 renglones), MED (4 filas), `DETF` y `R` vacío: vacíalos o reescríbelos.
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 165 <FECHA> 164 2026-12-04 <HORA>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-04 <FECHA>`
5. La hora de «Consulta» va en `ARGOS_CONSULTA=HH:MM`. El borrador se construye con `ARGOS_BORRADOR=1`.
