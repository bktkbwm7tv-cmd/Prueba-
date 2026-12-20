# ORDEN DE ARRANQUE — ARGOS 177

El mensaje para pegar está en `reports/_ordenes-ARGOS-177.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 177 hereda» y «Deuda de método (ARGOS 176)»
- `reports/argos-2026-12-20-fuentes.md` (en especial §3, §4, §5, §7, §8 y §12), `-equipos.md` (con su tabla de equivalencia de ARG-ID) y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-20` (ARGOS 176). Debe haber **498 archivos** en `reports/`.
- ARGOS 176 está en `claude/eager-mayer-z6le9g`, encima de `claude/gracious-feynman-cnruq6` (175). Todas las fusiones deben ser *fast-forward*.
- 176 cubrió del sábado 19 a las 08:16 al domingo 20 a las 10:37 (26 h 21 min).
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 176 y `-lecturas.md`).
- `PORTAL NO DISPONIBLE`, no se reintentan salvo que el Comisario diga que amplió la red:
  - 403 del proxy del entorno: Morelos, Colima, Tamaulipas, Aguascalientes, CDMX, Chiapas y, desde 176, **`gabinetedeseguridad.gob.mx`** y **`ssp.guerrero.gob.mx`**.
  - 403 del propio sitio: Nuevo León y la API de SSP Michoacán.
  - Sin respuesta: Chihuahua.
- **Si aparece un archivo con la fecha de hoy, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 177 |
| Ventana | abre el **2026-12-20 a las 10:37 CDMX** y cierra a la hora real de arranque |
| Serie | 25 h 57 (175) · **26 h 21 (176)** |
| Ciclo | **B** (Noreste + Golfo), después de la prioridad sobre el ciclo |
| Archivo | `argos-<FECHA>.html` · `WINDOW_DAYS` = fechas de calendario que toque la ventana (la plantilla de 176 trae 2: ajustar y asertar una sola ocurrencia) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee con `curl` los listados oficiales:
   - SSPC: **boletines del 18 y del 19**, no publicados a las 11:34 del 20. Sus renglones van con marca APB de su día, aparte y sin sumar, con sensibilidad. También la entrada del 20-dic 10:55 (aduana del AICM), que es de 177.
   - Semar, Defensa y Guardia Nacional.
   - WordPress de Guerrero, Oaxaca (incluido el 3,091 del 20-dic 11:01), SSP Zacatecas y Coahuila.
   - FGE Yucatán.
3. Antes de fichar un boletín estatal, el coordinador cruza lugar, delito y fecha del hecho con `indice-arg-id.md` y con los `-lecturas.md` de 174 a 176.
4. Ola de los equipos, con un **tope de 25 escrito en el encabezado del informe**. Antes de marcar FUENTE ÚNICA, una búsqueda por el titular sin `site:`. Comprobar el **año** del hecho en todo *liveblog*.
5. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
6. Controles: R1 en paralelo y R2 en serie. **Regenera el archivo de fuentes tras cada corrección** y comprueba los `##`. Antes de R2, repite la triple consulta.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 176

| Trampa | Control |
|---|---|
| Boletín estatal que repite uno ya fichado (FGEO 3,090 = ARG-174-018) | Cruce de lugar, delito y fecha del hecho con el índice y los `-lecturas.md` antes de fichar |
| Dos notas del mismo municipio y noche tomadas como un hecho (terminal de Mazatlán) | Dos campos individualizadores; si no, una fuente y ★★, identidad «sin arbitrar» |
| Agregado de medios con más víctimas que las fichas (Mazatlán, «cuatro asesinadas y cuatro heridas») | Recorrer por número de nota los portales con ruta fechada; declarar subregistro en la sensibilidad |
| *Liveblog* «hoy 20 de diciembre» con un hecho de 2024 | Comprobar el año del hecho |
| Hecho del día de apertura con hora anterior solo por resumen (Churipitzeo) | Cláusula y sensibilidad, no `-REC-`; declarar «anterior a la apertura solo por resumen» |
| Valoración con recuentos o lectura de patrón | La Valoración aplica criterios; el patrón va a Conclusiones |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-176.py` a `datos-argos-177.py`.
2. Usa como plantilla `reports/argos-2026-12-20.html`: el título que se reemplaza es «ARGOS 176 — Reporte Nacional de Seguridad — 2026-12-20».
3. Contenido de 176 que hay que vaciar o reescribir:
   - E: 9 fichas, con `F` (claves «001»…«009»).
   - R: 0. ARM: 0. MED: 2 (Apatzingán, Pénjamo). SEN: 1. SENMED: 0.
   - `DETF = {"009": 1}` y `DETVENT == 1`.
   - `TOTV` y `TOTP` en cero.
   - `SR_AP`, `SR_D` y `SR_P`.
   - `GRUPOS`: 3 páginas de CO.
   - `DIA` con 2 fechas.
   - Constantes SEM19, SGB, FG90, APB, RET, RETD y RETP, con «08:16 DEL 19 … ARGOS 175».
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 177 <FECHA> 176 2026-12-20 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-20 <FECHA>`. El móvil lo comprueba `gen-movil.py` (el validador falla sobre el móvil igual que en 175 y 176).
5. `ARGOS_CONSULTA=HH:MM` (hora real de la última búsqueda), `ARGOS_FED17` (texto del boletín federal, sin alias) y `ARGOS_BORRADOR=1` para el borrador.
