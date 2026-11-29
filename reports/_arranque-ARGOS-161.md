# ORDEN DE ARRANQUE — ARGOS 161

La continuidad vive en el repositorio: esta orden, `CLAUDE.md`, `reports/_pendientes.md` («Abiertos que ARGOS 161 hereda» y «Deuda de método (ARGOS 160)»), `reports/argos-2026-11-28-fuentes.md` (ARGOS 160) y su archivo de equipos.

⚠️ **El mensaje listo para pegar está en `reports/_ordenes-ARGOS-161.txt`.** Este archivo es el detalle. **Pégalo en una sola sesión.**

## BLOQUE 0 — VERIFICACIÓN DE BASE

Los comandos del mensaje de órdenes. **Estado esperado**: última edición `argos-2026-11-28` (ARGOS 160) y **366 archivos** en `reports/` (incluida la orden de 161). 139 a 160 viven fuera de `main`; **160 en `claude/clever-bohr-u9rie3`** (encima de `claude/argos-160-criminal-intelligence-qk2a17`). Todas las fusiones deben ser *fast-forward*.

## BLOQUE 1 — IDENTIDAD

| Campo | Valor |
|---|---|
| Número | **ARGOS 161** |
| Ventana | **abre 2026-11-28 16:57 CDMX** (cierre de 160) y cierra a la hora real de arranque (o del «Procede», si llega más de dos horas tarde) |
| Serie | 18 h 19 (159) · **32 h 54 (160)** |
| Ciclo | **A** (Noroeste + Centro), tras la prioridad sobre el ciclo |
| Archivo | `argos-<fecha de arranque>.html` · `WINDOW_DAYS` = fechas de calendario que toca la ventana (la plantilla de 160 trae **2**) |

## REDISEÑO DE 160 (obligatorio)

CLAUDE.md, sección **«Rediseño ARGOS 160 — la ficha es criminológica, no de método»**: ficha por campos con icono, trazabilidad en una línea, armamento y sentencias en dos niveles (leído en portal / reportado por medios), panorama con tarjetas e iconos, y **acceso abierto a `gob.mx`, Gabinete, FGR y 41 portales estatales** (el Bloque 0 debe ver `200`).

## BLOQUE 2 — LECTURA OBLIGATORIA

1. `CLAUDE.md` íntegro.
2. `reports/_pendientes.md` — **Abiertos que ARGOS 161 hereda** y **Deuda de método (ARGOS 160)**.
3. `reports/argos-2026-11-28-fuentes.md` §2, §3, §5, §7, §8 y §10.
4. `reports/indice-arg-id.md` y el HTML de las ediciones previas (`argos-2026-11-26`, `-27`, `-28`).

## BLOQUE 3 — PRESUPUESTO Y ORDEN DE TRABAJO

Tope de 200 por turno: control 2 · coordinador 18 (**2 reservadas a repetir la triple consulta antes de R2**) · ola 150 (6 × 25; **4 por equipo reservadas a fecha en la ruta**; tope duro) · `procedencia-cifras` 30 (**R1 24 · R2 6**). Todo `extended`.

**Orden**: (1) Bloque 0 y control · (2) triple consulta federal y recall nacional por día antes de la ola · (3) ola · (4) **una búsqueda de desarrollo por cada rojo** y **una búsqueda «municipio + fecha en la ruta» del medio local por cada rojo urbano** (en Sinaloa, Línea Directa) · (5) borrador · (6) controles R1 en paralelo, R2 en serie · (7) repetición de la triple consulta antes de R2.

## BLOQUE 4 — TRAMPAS VERIFICADAS EN 160

| Trampa | Control |
|---|---|
| **Hora por resumen que mueve un rojo de ventana** | El Tiro «07:20-07:30 según vecinos» y Tapanatepec «~07:30»: no se sostuvieron en la ronda siguiente |
| **Titulares parafraseados entre comillas** | Once titulares no reproducidos (Zinapécuaro, Latinus, El Imparcial, Luz Noticias, Los Noticieristas, Azteca Sinaloa) |
| **Homicidios del mismo municipio que la ola no ve** | Bar de la Marina (Mazatlán) y Los Ángeles (Culiacán): solo por Línea Directa con fecha en la ruta |
| **Fe de erratas sobre lo que el cartelón anterior no publicó** | Río Bravo (ARG-154-008): anulada en R1 |
| **Marcador «__» en el cuerpo** | IDs de Línea Directa (`__1746099`) dispararon la aserción de marcador sin sustituir |
| **Sesión partida** | Bloque 0 en una sesión, «Procede» en otra |

## BLOQUE 5 — FORMA Y CONSTRUCCIÓN

- Parta de `tools/datos-argos-160.py` (copia a `datos-argos-161.py`): cambie `NUM`, `FECHA`, `HORA`, `CONSULTA`, `DUR`, `HORAS`, `RET` («SI RESULTA ANTERIOR A LAS 16:57 DEL 28, ES DE LA VENTANA DE ARGOS 160…»), `DIA`, `FED17`, la ventana del panorama, las aserciones, el `<title>` que reemplaza (**ARGOS 160 — Reporte Nacional de Seguridad — 2026-11-28**, plantilla `reports/argos-2026-11-28.html`), `WINDOW_DAYS` y las listas de fichas por página. Si hay recuperaciones, recupere `R`, `rows_rec` y su página desde `tools/datos-argos-159.py`.
- Móvil: `python3 tools/gen-movil.py 161 <FECHA> 160 2026-11-28 <HORA>`. Texto: `python3 tools/gen-texto.py reports/argos-<FECHA>.html reports/argos-<FECHA>.txt`. Validador: `node tools/validar.js reports/argos-<FECHA>.html 2026-11-28 <FECHA>`.
- Controles: dos rondas; informes en `reports/argos-<FECHA>-equipos.md` y `-fuentes.md`; la ronda 2 en serie.
- Cierre: `_pendientes.md`, `indice-arg-id.md`, orden de ARGOS 162. Commit y push.
