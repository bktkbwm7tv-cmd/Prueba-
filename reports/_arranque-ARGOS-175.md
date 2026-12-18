# ORDEN DE ARRANQUE — ARGOS 175

El mensaje para pegar está en `reports/_ordenes-ARGOS-175.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 175 hereda» y «Deuda de método (ARGOS 174)»
- `reports/argos-2026-12-18-fuentes.md` (en especial §3, §5, §7 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-18` (ARGOS 174). Debe haber **482 archivos** en `reports/`.
- ARGOS 174 está en `claude/relaxed-feynman-xlgyfu`, encima de `claude/eloquent-noether-d2w9am` (173). Todas las fusiones deben ser *fast-forward*.
- 174 cubrió del jueves 17 a las 11:25 al viernes 18 a las 06:19 (18 h 54 min).
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 174).
- Los portales autorizados por el Comisario el 17-dic (Morelos, Colima, Tamaulipas, Nuevo León, SSP Michoacán) **no se pudieron leer en 174**: 403 del proxy del entorno o del propio sitio. No se reintentan salvo que el Comisario diga que amplió la red.
- **Si aparece un archivo con la fecha de hoy, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 175 |
| Ventana | abre el **2026-12-18 a las 06:19 CDMX** y cierra a la hora real de arranque |
| Serie | 70 h 53 (173, larga) · **18 h 54 (174)** |
| Ciclo | **C** (Occidente + Sureste), después de la prioridad sobre el ciclo |
| Archivo | `argos-<FECHA>.html` · `WINDOW_DAYS` = fechas de calendario que toque la ventana (la plantilla de 174 trae 2: ajustar y asertar una sola ocurrencia) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee con `curl` los listados oficiales:
   - SSPC: **boletín diario del 17** (no publicado a las 06:39 del 18) y del 18. Se integran con la marca APB; el del 17 es anterior a la apertura de 175: va aparte con su sensibilidad, sin mezclarse con la ventana.
   - Semar y Defensa.
   - WordPress de Guerrero, Oaxaca, SSP Zacatecas y Coahuila.
   - FGE Yucatán.
3. Ola de los equipos, con un **tope de 25 escrito en el encabezado del informe**. El coordinador lee los «Ajenos» y verifica cada rojo. Busca la muerte posterior de los heridos de 174: -002, -004, -005, -006, -011, -014; y el paradero de los 2 privados de la libertad de -003.
4. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
5. Controles: R1 en paralelo y R2 en serie. **Regenera el archivo de fuentes tras cada corrección** y comprueba los `##`. Antes de R2, repite la triple consulta.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 174

| Trampa | Control |
|---|---|
| Dos medios con dos colonias limítrofes y el mismo saldo (Burócrata / Tierra Blanca) | Un solo hecho, deslinde en la ficha |
| «Patrullaban» solo por resumen (Villanueva) | 🔴 con sensibilidad de color declarada |
| Incendio con muertos sin causa delictiva informada (anexo de Zamora) | Vistos y pendientes; no es hecho del semáforo hasta que la autoridad informe causa |
| Titular con armas y detenidos (Valle de Santiago, Cahuageo) | Era ARG-170-ARM-006, ya publicado: retirado en R2. Cruzar siempre las cifras con las filas `-ARM-` de `indice-arg-id.md` antes de fichar |
| Hora local de Sinaloa y Chihuahua | Una hora detrás de CDMX: el umbral de apertura cambia |
| Armamento sin ningún renglón integrable | Tabla con `SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE`; mosaicos en cero, atenuados |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-174.py` a `datos-argos-175.py`.
2. Usa como plantilla `reports/argos-2026-12-18.html`: el título que se reemplaza es «ARGOS 174 — Reporte Nacional de Seguridad — 2026-12-18».
3. Contenido de 174 que hay que vaciar o reescribir:
   - E: 18 fichas, con `F`.
   - R: vacío.
   - ARM: vacío (la tabla imprime `SIN ACTUALIZACIÓN OFICIAL DURANTE EL CORTE` si sigue vacío).
   - MED: 3.
   - SEN: 2. SENMED: 4.
   - `DETF = {"018": 1}` y `DETVENT == 1`.
   - `TOTV == [0] * 10`.
   - `SR_AP`, `SR_D` y `SR_P`.
   - `GRUPOS`: 5 páginas de CO.
   - `DIA` con 2 fechas.
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 175 <FECHA> 174 2026-12-18 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-18 <FECHA>`. El móvil lo comprueba `gen-movil.py`.
5. `ARGOS_CONSULTA=HH:MM`, `ARGOS_FED17` (texto del boletín federal, sin alias) y `ARGOS_BORRADOR=1` para el borrador.
