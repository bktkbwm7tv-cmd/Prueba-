# ORDEN DE ARRANQUE — ARGOS 169

El mensaje para pegar está en `reports/_ordenes-ARGOS-169.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 169 hereda» y «Deuda de método (ARGOS 168)»
- `reports/argos-2026-12-09-fuentes.md`, `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-09` (ARGOS 168). Debe haber **434 archivos** en `reports/`.
- ARGOS 168 está en `claude/argos-168-nacional-jbpalc`, encima de `claude/argos-167-nacional-bdh2if`. Todas las fusiones deben ser *fast-forward*.
- No hay edición del 8-dic: 168 cubrió del lunes 7 a las 03:10 al miércoles 9 a las 06:29 (51 h 19 min).
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 168).
- **Si aparece `argos-2026-12-10`, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 169 |
| Ventana | abre el **2026-12-09 a las 06:29 CDMX** y cierra a la hora real de arranque |
| Serie | 17 h 38 (167) · **51 h 19 (168, ventana larga)** |
| Ciclo | **C** (Occidente + Sureste), después de la prioridad sobre el ciclo |
| Archivo | `argos-2026-12-10.html` · `WINDOW_DAYS` = **2** (9 y 10-dic; la plantilla de 168 trae **3**: cámbialo y aserta 2) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee con `curl` los listados oficiales y el **CUERPO** de los comunicados sobre operativo, despliegue, hechos o agresión: SSPC (**agregado del 8-dic, no publicado al cierre de 168**), Semar, Defensa; WordPress de Guerrero, Oaxaca, SSP Zacatecas y SSP Michoacán; Yucatán, CDMX y Coahuila. Relee FGE Guerrero por Copalillo (-001) y por la situación jurídica de los detenidos de Totolapan (-018).
3. Ola de los equipos (plantilla `tools/plantilla-equipos-168.md` → 169). **Tuxtuac (ARG-167-001): tercera edición; decide retiro.**
4. Desarrollo de cada rojo. Sinaloa, día por día, en Línea Directa, Luz Noticias, Los Noticieristas y Ríodoce, **antes** de declarar fuente única.
5. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
6. Controles: R1 en paralelo y R2 en serie; procedencia R2 sin pasar de 6 búsquedas.
7. Antes de R2, repetir la triple consulta. **Cualquier hecho que aparezca en ella se ficha.**

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 168

| Trampa | Control |
|---|---|
| Titular con «aparentemente» convertido en cifra (Jabalíes, «2 artefactos») | Se cuenta solo lo que el titular afirma; lo presunto se nombra como presunto |
| Dos titulares del mismo medio y sector repartidos entre dos fichas (Los Ángeles / Las Glorias, Culiacán) | `POSIBLE DUPLICIDAD` mientras no haya hora fijada |
| «Fuente única» declarada sin agotar las rutas fechadas de Sinaloa (-021) | Barrer los cuatro medios por día antes de marcar FU |
| Dato atribuido a un titular que nadie ve (Azteca Sinaloa, «19 años») | Retirar |
| Comunicado que anuncia más detenidos de los que nombra (Defensa: 6 / 5) | Declararlo en la ficha, no completar |
| Hecho de otra fecha en el resumen («niño muerto» de Zinapécuaro, 26-nov) | Cotejar día por ruta antes de atar |
| Agregado federal que llega al día siguiente | Lo hereda la edición siguiente como `EVENTO ANTERIOR` |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-168.py` a `datos-argos-169.py`.
2. Usa como plantilla `reports/argos-2026-12-09.html`:
   - título: «ARGOS 168 — Reporte Nacional de Seguridad — 2026-12-09»;
   - `WINDOW_DAYS = 3`: ajusta a 2 y aserta.
3. 168 trae 21 fichas (con `F` criminológico), ARM 13 renglones (7 EAP del agregado 4-6), MED 2 filas, `DETF = {"018": 6}`, SEN 7 (FGE Guerrero), `EAPN == 35`, cláusula parcial `RETC` de Copalillo: vacíalos o reescríbelos. `NRET` cuenta «SE RETIRA DE ESTE TOTAL»; `NAP`, «DÍA DE APERTURA».
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 169 <FECHA> 168 2026-12-09 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-09 <FECHA>` (no aplica a la versión móvil; `gen-movil` hace su propia verificación).
5. La hora de «Consulta» va en `ARGOS_CONSULTA=HH:MM`. El borrador se construye con `ARGOS_BORRADOR=1`.
