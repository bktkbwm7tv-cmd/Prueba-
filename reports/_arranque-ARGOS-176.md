# ORDEN DE ARRANQUE — ARGOS 176

El mensaje para pegar está en `reports/_ordenes-ARGOS-176.txt`. Para la continuidad, lee:
- `CLAUDE.md`
- `reports/_pendientes.md`, secciones «Abiertos que ARGOS 176 hereda» y «Deuda de método (ARGOS 175)»
- `reports/argos-2026-12-19-fuentes.md` (en especial §3, §5, §7, §8 y §12), `-equipos.md` y `-lecturas.md`

## BLOQUE 0

- Última edición: `argos-2026-12-19` (ARGOS 175). Debe haber **490 archivos** en `reports/`.
- ARGOS 175 está en `claude/gracious-feynman-cnruq6`, encima de `claude/relaxed-feynman-xlgyfu` (174). Todas las fusiones deben ser *fast-forward*.
- 175 cubrió del viernes 18 a las 06:19 al sábado 19 a las 08:16 (25 h 57 min).
- Comprueba la red portal por portal con `curl` (ver §5 del archivo de fuentes de 175 y `-lecturas.md`).
- `PORTAL NO DISPONIBLE`, no se reintentan salvo que el Comisario diga que amplió la red:
  - 403 del proxy del entorno: Morelos, Colima, Tamaulipas, Aguascalientes, CDMX y, desde 175, **Chiapas** (`fge.chiapas.gob.mx`).
  - 403 del propio sitio: Nuevo León y la API de SSP Michoacán.
  - Sin respuesta: Chihuahua.
- **Si aparece un archivo con la fecha de hoy, para y avisa.**

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | ARGOS 176 |
| Ventana | abre el **2026-12-19 a las 08:16 CDMX** y cierra a la hora real de arranque |
| Serie | 18 h 54 (174) · **25 h 57 (175)** |
| Ciclo | **A** (Noroeste + Centro), después de la prioridad sobre el ciclo |
| Archivo | `argos-<FECHA>.html` · `WINDOW_DAYS` = fechas de calendario que toque la ventana (la plantilla de 175 trae 2: ajustar y asertar una sola ocurrencia) |

## BLOQUE 2 — ORDEN DE TRABAJO

1. Bloque 0 y consulta de control.
2. El coordinador lee con `curl` los listados oficiales:
   - SSPC: **boletín diario del 18**, no publicado a las 10:30 del 19. Sus renglones van con marca APB del 18, aparte y sin sumar, con sensibilidad. También el boletín del 19.
   - Semar y Defensa.
   - WordPress de Guerrero, Oaxaca, SSP Zacatecas y Coahuila.
   - FGE Yucatán.
3. Ola de los equipos, con un **tope de 25 escrito en el encabezado del informe**. Antes de marcar FUENTE ÚNICA, una búsqueda por el titular sin `site:`. Antes de fichar varios hechos de un mismo municipio, cotejar con el recuento del titular agregado («tres muertos»…).
4. Borrador con `ARGOS_CONSULTA` desde la primera vuelta.
5. Controles: R1 en paralelo y R2 en serie. **Regenera el archivo de fuentes tras cada corrección** y comprueba los `##`. Antes de R2, repite la triple consulta.

## BLOQUE 3 — TRAMPAS VERIFICADAS EN 175

| Trampa | Control |
|---|---|
| Titular agregado con «tres muertos» y dos fichas (Pénjamo) | Contar las fichas contra el recuento: faltaba Corral de Piedra (ARG-175-020) |
| Mismo saldo en la misma colonia con día solo por resumen (Ampliación Municipal, Monterrey: vie 20:55 en la calle frente a sáb de madrugada dentro de una casa) | `POSIBLE DUPLICIDAD`, en vistos; ficha solo con fecha propia |
| Medio citado sin verificar (TV Azteca, Récord, Excélsior) | No se cita como fuente; R1 los retiró |
| *Slug* institucional y cuerpo con cifras distintas («más de 700» y «aproximadamente 725») | Ninguna se integra; se anota en la reserva |
| Sentencias de medios anteriores a la apertura (Morelos, Colima, Aguascalientes) | No se arrastran al cartelón; van a `_pendientes.md` |
| Portada y Conclusiones con la misma solicitud | La portada pide; las Conclusiones dan patrón y línea de vigilancia |

## BLOQUE 4 — CONSTRUCCIÓN

1. Copia `tools/datos-argos-175.py` a `datos-argos-176.py`.
2. Usa como plantilla `reports/argos-2026-12-19.html`: el título que se reemplaza es «ARGOS 175 — Reporte Nacional de Seguridad — 2026-12-19».
3. Contenido de 175 que hay que vaciar o reescribir:
   - E: 20 fichas, con `F`.
   - R: 1 (REC-001).
   - ARM: 7 (4 de ventana y 3 aparte).
   - MED: 3. SEN: 0. SENMED: 0.
   - `DETF = {"017": 1}` y `DETVENT == 9`.
   - `TOTV` y `TOTP`.
   - `SR_AP`, `SR_D`, `SR_FR` y `SR_P`.
   - `GRUPOS`: 5 páginas de CO.
   - `DIA` con 2 fechas.
   - Constantes F17, G17, APB, RET, RETD y RETP, con «08:16 DEL 19 … ARGOS 175».
4. Comandos:
   - móvil: `python3 tools/gen-movil.py 176 <FECHA> 175 2026-12-19 <HORA DE CORTE>`
   - texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`
   - validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-12-19 <FECHA>`. El móvil lo comprueba `gen-movil.py`.
5. `ARGOS_CONSULTA=HH:MM`, `ARGOS_FED17` (texto del boletín federal, sin alias; la variable conserva el nombre aunque el boletín sea el del 18) y `ARGOS_BORRADOR=1` para el borrador.
