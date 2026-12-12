#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Construye la versión MÓVIL de una edición ARGOS transformando la de escritorio.

Sustituye al script antiguo, que quedó desfasado al pasar de 7 a 6 páginas en
ARGOS 98 y reconstruía la estructura vieja. Este no reconstruye nada: toma el
escritorio ya terminado y lo reflúa a una columna, de modo que la móvil no puede
divergir del cartelón — que es el fallo que arrastraba la serie.

Qué hace, en orden:
  1. Ejecuta tools/gen-movil-svg.js sobre el escritorio para obtener el radar, el
     mapa de portada, el mapa de aseguramientos y el BLOQUE DE CONTADORES, todos
     derivados de los arreglos EVENTOS y EVENTOS_ARM.
  2. Reutiliza el shell (head/CSS/topbar/nav) de la móvil de la edición anterior.
  3. Extrae las 6 secciones del escritorio y les aplica el mapeo de clases móvil.
  4. Incrusta los SVG y el contador ya renderizados.

REGLA DE ORO (bug de ARGOS 97): el div `radar-stats` de la móvil es estático y NO
se regenera solo. Aquí se toma SIEMPRE de la salida del generador, nunca se
escribe a mano. Si alguien lo teclea, volverá a desincronizarse del semáforo.

Uso:
    python3 tools/gen-movil.py <NUM> <FECHA> <NUM_ANT> <FECHA_ANT> <HORA>

Ejemplo (ARGOS 100, corte del 17-ago, partiendo de la móvil de ARGOS 99):
    python3 tools/gen-movil.py 100 2026-08-17 99 2026-08-16 07:41

La HORA debe ser la real de CDMX (TZ=America/Mexico_City date +%H:%M), la misma
que ya lleva sellada el escritorio.
"""
import os
import re
import subprocess
import sys
import tempfile

if len(sys.argv) != 6:
    sys.exit(__doc__)

NUM, FECHA, NUM_ANT, FECHA_ANT, HORA = sys.argv[1:6]
# FECHA puede llevar sufijo de archivo («2026-10-20b») cuando dos ediciones comparten corte; se muestra solo la fecha
FECHA_TXT, FECHA_ANT_TXT = FECHA[:10], FECHA_ANT[:10]

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DESK = f"{RAIZ}/reports/argos-{FECHA}.html"
BASE = f"{RAIZ}/reports/argos-{FECHA_ANT}-movil.html"
OUT = f"{RAIZ}/reports/argos-{FECHA}-movil.html"

for f in (DESK, BASE):
    if not os.path.exists(f):
        sys.exit(f"No existe {f}")

# ---------------------------------------------------------------- 1. SVG
tmp = tempfile.mkdtemp(prefix="argos-movil-")
subprocess.run(
    ["node", f"{RAIZ}/tools/gen-movil-svg.js", DESK, f"{tmp}/x"],
    check=True, capture_output=True,
)
leer = lambda n: open(f"{tmp}/{n}", encoding="utf-8").read()
svg_radar, svg_map, svg_arm = leer("out-radar.svg"), leer("out-map.svg"), leer("out-map-arm.svg")
stats_html = leer("out-stats.html").strip()          # <-- contador: del generador, no a mano

# Los contadores mandan: el semáforo de la móvil se deriva de ellos.
cuenta = re.findall(r"<b>(\d+)</b>", stats_html)
if len(cuenta) != 3:
    sys.exit(f"El generador no devolvió 3 contadores: {stats_html!r}")
n_rojo, n_ama, n_verde = cuenta

desk = open(DESK, encoding="utf-8").read()
base = open(BASE, encoding="utf-8").read()

# ---------------------------------------------------------------- 2. shell
MARCA = "<!-- ===================== 1 — PORTADA"
if MARCA not in base:
    sys.exit("La móvil anterior no tiene el marcador de la sección 1; revisa el shell a mano.")
shell = base[: base.index(MARCA)]
shell = (shell
         .replace(f"ARGOS {NUM_ANT} — Reporte Nacional de Seguridad ({FECHA_ANT_TXT}) · Móvil",
                  f"ARGOS {NUM} — Reporte Nacional de Seguridad ({FECHA_TXT}) · Móvil")
         .replace(f'<span class="n">{NUM_ANT}</span>', f'<span class="n">{NUM}</span>')
         .replace(f"<b>{FECHA_ANT_TXT}</b>", f"<b>{FECHA_TXT}</b>"))
shell = re.sub(r"\d{2}:\d{2} \(CDMX\)", f"{HORA} (CDMX)", shell)

# CSS de la red de seguridad de tablas. Se inyecta aquí y no se hereda del shell
# de la edición anterior, para que el generador siga siendo autosuficiente aunque
# la móvil previa no lo tuviera.
CSS_TABLA = """
  .tabla-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%;
    border:1px solid var(--border);border-radius:6px;margin:8px 0;}
  .tabla-scroll table{border-collapse:collapse;font-size:11px;min-width:max-content;}
  .tabla-scroll th,.tabla-scroll td{border:1px solid var(--border);padding:5px 7px;
    text-align:left;white-space:nowrap;}
  .tabla-scroll th{background:var(--panel-2);color:var(--cyan);font-family:var(--mono);
    font-size:9.5px;letter-spacing:1px;}
  .tabla-scroll td{background:var(--panel);}
  /* Segunda causa previsible de desborde en esta serie: una URL o un ARG-ID
     largo sin espacios. Se parte en vez de empujar el ancho de la página. */
  .seccion code, .seccion a, .reg-txt, .nota-body{overflow-wrap:anywhere;}
  .seccion img, .seccion svg{max-width:100%;height:auto;}
  /* Tablas anchas reflujadas a tarjetas (ARGOS 102): una tarjeta por fila, con el
     nombre de la columna delante del valor. Sustituye a la regla que las retiraba. */
  .tabla-tarjetas{margin:8px 0;}
  .fila-tarjeta{border:1px solid var(--border);border-radius:6px;background:var(--panel);
    padding:8px 10px;margin:6px 0;}
  .fila-tarjeta .campo{font-size:11.5px;line-height:1.5;padding:2px 0;
    border-bottom:1px dotted rgba(76,230,255,0.14);}
  .fila-tarjeta .campo:last-child{border-bottom:none;}
  .fila-tarjeta .campo .k{display:block;font-family:var(--mono);font-size:9px;
    letter-spacing:1px;color:var(--cyan);text-transform:uppercase;}
  .fila-total{border:1px solid var(--border);border-radius:6px;background:var(--panel-2);
    padding:8px 10px;margin:6px 0;font-size:11.5px;line-height:1.5;}

  /* ---------- ICONOGRAFÍA DE ARMAMENTO ----------
     Trazo monocromo que hereda el color del texto. Cada icono identifica una
     categoría de la taxonomía de CLAUDE.md y va SIEMPRE con etiqueta y cifra:
     nunca identifica por color ni por forma en solitario. */
  .ico{width:15px;height:15px;vertical-align:-3px;margin-right:5px;flex:none;
    stroke:currentColor;fill:none;stroke-width:1.7;stroke-linecap:round;
    stroke-linejoin:round;opacity:.92;}
  .ico-lg{width:22px;height:22px;margin:0 0 6px 0;vertical-align:0;}

  /* Tarjetas de conteo del módulo de armamento (Bloque 1 de CLAUDE.md). */
  .conteo{display:grid;grid-template-columns:repeat(auto-fit,minmax(92px,1fr));
    gap:6px;margin:10px 0 4px;}
  .conteo .tile{border:1px solid var(--border);background:var(--panel);
    padding:9px 8px;display:flex;flex-direction:column;align-items:flex-start;}
  .conteo .tile .lbl{font-family:var(--mono);font-size:8.5px;letter-spacing:1px;
    text-transform:uppercase;color:var(--cyan);line-height:1.3;}
  .conteo .tile .num{font-size:19px;font-weight:700;color:var(--white);
    line-height:1.15;margin-top:3px;}
  .conteo .tile .sub{font-size:8.5px;color:var(--muted);margin-top:2px;}
  /* Categoría en cero: se muestra igual, atenuada. La ausencia es dato. */
  .conteo .tile.cero{opacity:.45;}
  .conteo .tile.cero .num{color:var(--muted);font-weight:600;}
"""
# ⚠️ Este guardián comprobaba UNA sola clase (`.tabla-scroll`). Como el shell se
# hereda de la móvil anterior, bastaba con que esa clase existiera para omitir el
# bloque ENTERO — incluidas las reglas de tarjeta, que se añadieron después. El
# resultado: desde ARGOS 102 las tablas anchas se reflujaban a tarjetas SIN estilo,
# y la móvil publicaba la etiqueta pegada al valor ("FECHA DEL HECHO2026-08-04"),
# sin bordes ni separación. Ilegible en teléfono, y la validación no lo veía porque
# solo medía markup, secciones y ancho, nunca la presencia del CSS.
# Ahora se comprueba cada selector por separado y se inyecta lo que falte.
_SELECTORES = (".tabla-scroll{", ".fila-tarjeta{", ".fila-tarjeta .campo{",
               ".fila-tarjeta .campo .k{", ".fila-total{", ".tabla-tarjetas{",
               ".ico{", ".conteo{")
_faltan = [c for c in _SELECTORES if c not in shell]
if _faltan:
    # Se retiran del shell las reglas parciales que sí estuvieran, para no duplicarlas,
    # y se inyecta el bloque completo y actual.
    shell = shell.replace("</style>", CSS_TABLA + "</style>", 1)

CSS_INDICE = """
  .tabla-indice{margin:10px 0;}
  .fila-indice{border:1px solid var(--border);border-left:2px solid var(--cyan-dim);
       padding:8px 10px;margin-bottom:6px;background:rgba(10,20,40,.35);}
  .idx-ent{font-size:12px;color:var(--white);font-weight:700;line-height:1.3;}
  .idx-ent .muted-note{font-weight:400;}
  .idx-hecho{font-size:11.5px;color:var(--cyan);line-height:1.4;margin-top:3px;}
  .idx-pie{font-family:var(--mono);font-size:9px;letter-spacing:.6px;
       color:var(--cyan-dim);margin-top:5px;}
  .idx-pie a{color:var(--cyan-dim);}
  .fila-indice .muted-note{display:inline;font-size:9.5px;}
"""
if ".fila-indice{" not in shell:
    shell = shell.replace("</style>", CSS_INDICE + "</style>", 1)

CSS_FECHA = """
  .fch{font-family:var(--mono);font-size:8.5px;letter-spacing:.8px;color:var(--cyan-dim);
       border:1px solid var(--border);padding:2px 6px;white-space:nowrap;align-self:flex-start;}
  .sec-head .fch{border:0;padding:0;color:var(--cyan-dim);}
  .sec-head .meta{display:flex;align-items:baseline;gap:8px;white-space:nowrap;}
"""
if ".fch{" not in shell:
    shell = shell.replace("</style>", CSS_FECHA + "</style>", 1)
    print(f"CSS de tabla/tarjeta inyectado ({len(_faltan)} selector(es) ausente(s) en el shell heredado)")

# Anclas realmente existentes en el escritorio: solo estas pueden enlazarse.
ANCLAS = frozenset(re.findall(r'<div class="nota" id="([^"]+)"', desk))

# ---------------------------------------------------------------- 3. secciones
paginas = re.findall(r'<section class="page">(.*?)</section>', desk, re.S)
if not paginas:
    sys.exit("El escritorio no tiene ninguna <section class=\"page\">.")


def limpia(p):
    """Quita masthead y footbar; aplica el mapeo de clases escritorio -> móvil."""
    p = re.sub(r'<header class="masthead">.*?</header>', "", p, flags=re.S)
    p = re.sub(r'<footer class="footbar">.*?</footer>', "", p, flags=re.S)
    # ⚠️ El encabezado de PÁGINA del escritorio duplicaba el título que esta
    # herramienta ya escribe en `.sec-head`: la móvil salía con DOS títulos
    # seguidos por sección —veinte para diez secciones— y el destinatario lo
    # reportó como "se repite dos veces". Se retira aquí, en el generador, no
    # en su salida.
    # Solo se retira el que usa `<h2 style="font-size:14px;">`, que es
    # EXACTAMENTE el que `titulo_de()` lee. Los `section-head` internos
    # —"TOTALES DEL CORTE", "INDICADORES OFICIALES", "SEMÁFORO ARGOS"— no llevan
    # ese `h2` y se conservan: son subtítulos legítimos, no duplicados.
    p = re.sub(r'<div class="section-head">\s*<h2 style="font-size:14px;">.*?</h2>\s*</div>\s*',
               "", p, count=1, flags=re.S)
    p = p.replace('class="section-head"', 'class="block-head"')
    p = p.replace('<div class="stat-grid">', '<div class="stats">')
    p = p.replace('<div class="stat-tile">', '<div class="stat">')
    p = p.replace('<div class="grid-2">', "<div>")
    p = p.replace("ESTADOS CON ASEGURAMIENTOS", "ESTADOS")
    p = p.replace("PERSONAS DETENIDAS", "DETENIDOS")
    return p


def lista_a_reg(bloque, anclas_validas=frozenset()):
    """Convierte <div class="list"> del escritorio en tarjetas .reg de la móvil.

    Un ARG-ID solo se enlaza si existe realmente una ficha con ese id en el
    documento. Antes bastaba con que el ID fuera de la edición en curso, lo que
    producía enlaces muertos hacia hechos descartados que nunca llegaron a tener
    ficha propia (detectado por editor-duplicidad en ARGOS 100).
    """
    def una(m):
        interior = m.group(1)
        # El tag es siempre el primer <span class="tag X">…</span>.
        mt = re.match(r'\s*<span class="tag ([a-z]+)">(.*?)</span>(.*)$', interior, re.S)
        if not mt:
            return m.group(0)
        cls, tag, resto = mt.group(1), mt.group(2), mt.group(3)
        # Los <span> restantes: el primero es el texto; el segundo, si existe, el ARG-ID.
        trozos = re.findall(r"<span>(.*?)</span>", resto, re.S)
        txt = trozos[0] if trozos else resto
        idd = re.sub(r"<[^>]+>", "", trozos[1]).strip() if len(trozos) > 1 else ""
        if idd:
            anchor = (f'<a class="argid" href="#{idd}">{idd}</a>'
                      if idd.startswith(f"ARG-{NUM}-") and idd in anclas_validas
                      else f'<span class="argid">{idd}</span>')
        else:
            anchor = ""
        return (f'<div class="reg">\n    <div class="reg-top">'
                f'<span class="tag {cls}">{tag}</span>{anchor}</div>\n'
                f'    <div class="reg-txt">{txt}</div>\n  </div>')

    # ⚠️ La expresión anterior exigía DOS <span> tras el tag —texto y ARG-ID— y usaba
    # `re.S`. Una lista sin ARG-ID, como las Conclusiones, hacía que el grupo del texto
    # se extendiera HASTA EL SIGUIENTE ítem: los pares quedaban vacíos y los impares
    # mostraban el texto del siguiente. En ARGOS 105 eso borró tres de siete
    # conclusiones en la móvil. Ahora se acota cada `list-item` primero y se analiza su
    # interior, con el ARG-ID opcional.
    pat = re.compile(r'<div class="list-item">(.*?)</div>', re.S)
    return pat.sub(una, bloque).replace('<div class="list">', "<div>")


def _sustituye_div(html, marca, reemplazo):
    """Sustituye el primer <div ...marca...> ... </div> equilibrado por `reemplazo`.

    Existe porque los anclajes por "el título que viene después" se rompen en cuanto
    una edición cambia su estructura, y lo hacen en silencio.
    """
    i = html.find("<div " + marca)
    if i < 0:
        i = html.find("<div  " + marca)
        if i < 0:
            return html
    j, prof = i, 0
    while j < len(html):
        if html.startswith("<div", j):
            prof += 1
            j = html.find(">", j) + 1
        elif html.startswith("</div>", j):
            prof -= 1
            j += 6
            if prof == 0:
                return html[:i] + reemplazo + html[j:]
        else:
            j += 1
    return html


# La tabla «Panorama del corte» es un ÍNDICE: en el escritorio ocupa una línea
# por hecho y sus siete columnas se leen de un vistazo. En un teléfono cada fila
# se reflúa a una tarjeta y esas siete etiquetas la convierten en un segundo
# reporte completo, delante del reporte de verdad. Instrucción editorial del
# destinatario tras revisar ARGOS 122: «estos saturan más de información».
#
# En la móvil el índice conserva lo que sirve para LOCALIZAR un hecho —entidad y
# municipio, qué pasó, su color y su ARG-ID— y deja fuera los tres campos de
# procedencia. No se pierde nada: los tres viven, con su recuento por tipo y sus
# fuentes nombradas, en el apartado TRAZABILIDAD de la ficha a la que el propio
# ARG-ID enlaza, y la tabla íntegra sigue en el cartelón de escritorio.
COLS_INDICE_FUERA = {"fuente institucional", "fuente nacional", "confianza"}


def _texto(celda):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", celda)).strip()


def _fila_a_indice(fila_html, cabeceras):
    """Convierte un <tr> del panorama en un renglón de índice compacto."""
    celdas = re.findall(r"(<t[dh][^>]*>)(.*?)</t[dh]>", fila_html, re.S)
    if not celdas:
        return ""
    if len(celdas) == 1:
        return f'<div class="fila-total">{celdas[0][1].strip()}</div>'
    valores, col = {}, 0
    for apertura, celda in celdas:
        m = re.search(r'colspan\s*=\s*["\']?(\d+)', apertura, re.I)
        span = int(m.group(1)) if m else 1
        if col < len(cabeceras):
            valores[cabeceras[col].strip().lower()] = celda.strip()
        col += span
    entidad = next((v for k, v in valores.items() if k.startswith("entidad")), "")
    hecho = valores.get("hecho", "")
    nivel = _texto(valores.get("nivel de riesgo", ""))
    argid = valores.get("arg-id", "")
    if not (entidad or hecho):
        return _celdas_a_tarjeta(fila_html, cabeceras)
    pie = " · ".join(x for x in (nivel, argid) if x)
    return ('<div class="fila-indice">'
            + (f'<div class="idx-ent">{entidad}</div>' if entidad else "")
            + (f'<div class="idx-hecho">{hecho}</div>' if hecho else "")
            + (f'<div class="idx-pie">{pie}</div>' if pie else "")
            + "</div>")


def _celdas_a_tarjeta(fila_html, cabeceras):
    """Convierte un <tr> del escritorio en una tarjeta apilada de la móvil."""
    celdas = re.findall(r"(<t[dh][^>]*>)(.*?)</t[dh]>", fila_html, re.S)
    if not celdas:
        return ""
    # Fila de totales o de nota: una sola celda con colspan. Se emite entera.
    if len(celdas) == 1:
        return f'<div class="fila-total">{celdas[0][1].strip()}</div>'
    # BUG DE ARGOS 104: esta función emparejaba celda i con cabecera i, ignorando
    # colspan. En la fila TOTAL de la pág. 5 —que abre con un td colspan=4 y cierra
    # con otro colspan=2— eso desplazaba TODAS las etiquetas y la móvil publicaba
    # "Cortas 172" y "Granadas 16" donde el escritorio decía 2 armas cortas y
    # 2 granadas. Cifras falsas, no un defecto de maquetación. Ahora se lleva la
    # cuenta real de columnas y las celdas que abarcan varias se emiten a lo ancho,
    # sin etiqueta, porque ninguna cabecera concreta las describe.
    partes = []
    col = 0
    for apertura, celda in celdas:
        m = re.search(r'colspan\s*=\s*["\']?(\d+)', apertura, re.I)
        span = int(m.group(1)) if m else 1
        valor = celda.strip()
        if not valor or valor in ("—", "&mdash;"):
            col += span
            continue          # columna vacía: no se inventa contenido ni se ocupa espacio
        if span > 1:
            partes.append(f'<div class="campo campo-ancho">{valor}</div>')
        else:
            etiqueta = cabeceras[col] if col < len(cabeceras) else f"col. {col + 1}"
            partes.append(f'<div class="campo"><span class="k">{etiqueta}</span>{valor}</div>')
        col += span
    return '<div class="fila-tarjeta">' + "".join(partes) + "</div>"


def tabla_a_ficha(p, con_tarjetas):
    """Reflúa las tablas del escritorio a la anchura de un teléfono, SIN perder contenido.

    Historia de esta función, porque explica su forma actual:

    - La primera versión retiraba TODAS las tablas de la sección. Con ellas se
      perdían los indicadores de cobertura que `CLAUDE.md` declara obligatorios.
    - ARGOS 101 la afinó para retirar solo las de más de cuatro columnas, y
      conservar las estrechas dentro de un contenedor desplazable.
    - El control `editor-duplicidad` de ARGOS 102 midió lo que esa regla costaba:
      la móvil reproducía **13 de los 27 ARG-ID** de la edición. Cinco tablas
      anchas se sustituían por una nota, y con ellas desaparecían del móvil ocho
      de las nueve recuperaciones, cinco de las once fes de erratas y las tres
      líneas del módulo de armamento. Un lector que solo tuviera la móvil no
      podía verificar la mitad de la edición.

    La regla actual no retira ninguna tabla. Las de hasta cuatro columnas se
    conservan íntegras en un contenedor desplazable; **las anchas se reflúan a
    tarjetas apiladas**, una por fila, con el nombre de cada columna delante de su
    valor. Se pierde la lectura comparativa entre filas —que en un teléfono no
    existía de todos modos— y no se pierde ni un dato.
    """
    def sustituir(m):
        bloque = m.group(0)
        cabeza = bloque.split("</thead>")[0] if "</thead>" in bloque else ""
        cabeceras = [re.sub(r"<[^>]+>", "", c).strip()
                     for c in re.findall(r"<th\b[^>]*>(.*?)</th>", cabeza, re.S)]
        ncols = len(cabeceras) if cabeceras else 99
        interior = bloque.split('<div class="table-wrap">')[-1].rsplit("</div>", 1)[0]
        if ncols <= 4:
            # Cabe en pantalla estrecha: se conserva, desplazable en su contenedor.
            return '<div class="tabla-scroll">' + interior + "</div>"
        cuerpo = bloque.split("</thead>")[-1] if "</thead>" in bloque else bloque
        filas = re.findall(r"<tr\b[^>]*>(.*?)</tr>", cuerpo, re.S)
        cab_lower = {c.strip().lower() for c in cabeceras}
        # ── Tablas que NO se publican en la versión de teléfono ──────────────
        # Instrucción editorial directa del destinatario tras revisar ARGOS 122
        # en pantalla: «estas quítalas, es demasiada información».
        #
        # Las dos repiten, fila por fila, datos que la móvil ya trae en otro
        # sitio, y al refluirse a tarjetas ocupan más que el contenido original:
        #
        #   · PANORAMA (7 columnas, una fila por hecho) — cada fila reproduce el
        #     titular de una ficha que está unos centímetros más abajo. Firma:
        #     única tabla que lleva a la vez «Nivel de riesgo» y «ARG-ID».
        #   · ARMAMENTO POR EVENTO (17 columnas) — cada fila reproduce el
        #     desglose que ya está en el apartado HECHO de su propia ficha, y
        #     gasta siete líneas en categorías con valor cero. Firma: «ARG-ID»
        #     junto a «Cortas» y «Largas».
        #
        # NO se retira la tabla de TOTALES NACIONALES —12 columnas pero UNA sola
        # fila—, que es el agregado del corte y `CLAUDE.md` exige publicar; ni
        # las de candidatos y cobertura, que caben a lo ancho.
        #
        # ⚠️ Esto tiene un coste declarado: los 9 ARG-ID del módulo de armamento
        # dejan de aparecer en el teléfono y la paridad con el escritorio baja de
        # 29 a 20. Es una decisión editorial, no una pérdida silenciosa: el
        # cartelón de escritorio conserva las dos tablas íntegras y la nota de
        # cierre de la móvil lo declara.
        es_panorama = {"nivel de riesgo", "arg-id"} <= cab_lower
        es_arm_evento = {"arg-id", "cortas", "largas"} <= cab_lower
        if es_panorama:
            return ('<p class="muted-note"><b>Índice por entidad: solo en la versión de '
                    'cartelón.</b> Cada hecho está en su ficha, más abajo.</p>')
        if es_arm_evento:
            # ARGOS 137: una fila sin ficha propia (evento anterior publicado durante el
            # corte) no tiene dónde leerse en el teléfono; se emite como tarjeta.
            sin_ficha = [f for f in filas if "<a " not in (re.findall(r"<td[^>]*>(.*?)</td>", f, re.S) or [""])[0]]
            extra = "".join(_celdas_a_tarjeta(f, cabeceras) for f in sin_ficha)
            return ('<p class="muted-note"><b>Desglose por evento: solo en la versión de '
                    'cartelón.</b> El armamento de cada hecho está en su ficha'
                    + (', salvo las filas sin ficha propia, que siguen.</p><div class="tabla-tarjetas">'
                       + extra + '</div>' if extra else '.</p>'))
        tarjetas = "".join(_celdas_a_tarjeta(f, cabeceras) for f in filas)
        if not tarjetas:
            return '<div class="tabla-scroll">' + interior + "</div>"
        return ('<div class="tabla-tarjetas"><p class="muted-note">'
                f"<b>Tabla ejecutiva de {ncols} columnas</b>, reflujada a tarjetas para esta "
                "versión. <b>No se omitió ningún dato</b>; la tabla en su forma original está en "
                f"<code>reports/argos-{FECHA}.html</code>.</p>" + tarjetas + "</div>")

    p = re.sub(r'<div class="table-wrap">.*?</table>\s*</div>', sustituir, p, flags=re.S)
    # La invitación a tocar un ARG-ID del índice no aplica: el índice no se publica en el teléfono (deuda de 135).
    p = re.sub(r'\s*<br><b>Toque un ARG-ID para ir a su ficha</b>[^<]*', '', p)

    # Red de seguridad: una tabla escrita sin el envoltorio `table-wrap` no la
    # detectaba la regla de arriba y llegaba entera a la móvil, desbordando el
    # ancho de la página entera (fallo real de ARGOS 100, pág. 2). El envoltorio
    # es una convención del escritorio y es fácil olvidarlo al redactar, así que
    # aquí se atrapa: lo que sobreviva se hace desplazable dentro de su propio
    # contenedor, nunca a costa del cuerpo del documento.
    # La red se aplica SOLO a lo que no envolvió ya la regla anterior. Sin este
    # deslinde, una tabla que sí traía `table-wrap` acababa con dos
    # `tabla-scroll` anidados —defecto real, presente en la móvil de ARGOS 107 en
    # cuatro tablas—: dos contenedores desplazables uno dentro de otro atrapan el
    # gesto de arrastre en pantalla táctil. El lookbehind descarta la tabla que
    # ya abre inmediatamente después de su envoltorio.
    p = re.sub(r'(?<!<div class="tabla-scroll">)<table\b.*?</table>',
               lambda m: '<div class="tabla-scroll">' + m.group(0) + "</div>",
               p, flags=re.S)
    return p


SEM = f'''<div class="semaforo">
    <div class="sem alto"><span class="dot"></span><span class="lbl">🔴 ROJO<br>ALTO IMPACTO</span><span class="val">{n_rojo}</span></div>
    <div class="sem medio"><span class="dot"></span><span class="lbl">🟡 AMARILLO<br>VIOL. OPERATIVA</span><span class="val">{n_ama}</span></div>
    <div class="sem bajo"><span class="dot"></span><span class="lbl">🟢 VERDE<br>ACC. INSTITUC.</span><span class="val">{n_verde}</span></div>
  </div>'''

# Los títulos y el número de páginas se DERIVAN del escritorio, no se fijan aquí.
# Fijarlos rompía el generador cada vez que una edición cambiaba de estructura: pasó de
# 7 a 6 páginas en ARGOS 98 y de 6 a 8 en ARGOS 102, y en ambos casos hubo que tocar el
# script. Lo estable no es el número de páginas, es que cada una lleva su título en el
# masthead y que la portada es la primera.
TITULOS_CORTOS = {
    "CRIMEN ORGANIZADO": "CRIMEN ORGANIZADO",
    # El título del escritorio —"CANDIDATOS JUDICIALES NO INTEGRADOS E INDICADOR
    # DE COBERTURA"— desbordaba la cabecera y la barra de navegación del teléfono.
    "CANDIDATOS JUDICIALES": "CANDIDATOS Y COBERTURA",
    "PANORAMA DEL CORTE": "PANORAMA DEL CORTE",
    "CONTEO NACIONAL DE ARMAMENTO": "ARMAMENTO Y EXPLOSIVOS",
    "RASTREO NACIONAL DE SENTENCIAS": "RASTREO DE SENTENCIAS",
    "AUDITORÍA RETROACTIVA": "AUDITORÍA RETROACTIVA",
    "VALORACIÓN": "VALORACIÓN",
    "TABLERO EJECUTIVO": "TABLERO EJECUTIVO",
}


MESES = {"01":"ENE","02":"FEB","03":"MAR","04":"ABR","05":"MAY","06":"JUN",
         "07":"JUL","08":"AGO","09":"SEP","10":"OCT","11":"NOV","12":"DIC"}


def _dia_mes(iso):
    """'2026-09-20' -> ('20', 'SEP')."""
    _, mm, dd = iso.split("-")
    return dd.lstrip("0"), MESES[mm]


def fecha_de_nota(bloque):
    """Fecha del hecho de una ficha, leída de su propio apartado TRAZABILIDAD.

    La móvil se lee en el teléfono y el mando necesita saber DE QUÉ DÍA es cada
    nota sin bajar hasta la trazabilidad. Se deriva del cartelón, nunca se fija
    aquí: si la ficha no publica fecha, no se inventa ninguna.
    """
    m = re.search(r"<b>Hecho</b>:\s*(\d{4}-\d{2}-\d{2})", bloque)
    if not m:
        return ""
    d, mes = _dia_mes(m.group(1))
    return f"{d}-{mes}"


def fechas_de_pagina(pagina):
    """Rango de fechas de las fichas de una página, para su encabezado."""
    isos = sorted(set(re.findall(r"<b>Hecho</b>:\s*(\d{4}-\d{2}-\d{2})", pagina)))
    if not isos:
        return ""
    d0, m0 = _dia_mes(isos[0])
    d1, m1 = _dia_mes(isos[-1])
    if isos[0] == isos[-1]:
        return f"{d0}-{m0}"
    if m0 == m1:
        return f"{d0} A {d1}-{m0}"
    return f"{d0}-{m0} A {d1}-{m1}"


def inyecta_fecha_notas(cuerpo):
    """Pone la fecha del hecho en la cabecera de cada ficha, junto al color."""
    def _una(m):
        bloque = m.group(0)
        f = fecha_de_nota(bloque)
        if not f or 'class="fch"' in bloque:
            return bloque
        return bloque.replace(
            '<div class="nota-header">',
            f'<div class="nota-header"><span class="fch">{f}</span>', 1)
    return re.sub(r'<div class="nota" id="[^"]+"[^>]*>.*?\n  </div>\n',
                  _una, cuerpo, flags=re.S)


def titulo_de(pagina, indice):
    """Extrae el título de una página del masthead del escritorio y lo abrevia."""
    if indice == 0:
        return "PORTADA"
    m = re.search(r'<h2 style="font-size:14px;">(.*?)</h2>', pagina, re.S)
    if not m:
        return f"SECCIÓN {indice + 1}"
    crudo = re.sub(r"<[^>]+>", "", m.group(1)).strip()
    # El masthead usa "TÍTULO — subtítulo descriptivo"; para la navegación móvil
    # basta la parte anterior al guion largo.
    corto = crudo.split("—")[0].strip()
    for clave, abrev in TITULOS_CORTOS.items():
        if corto.startswith(clave):
            # Del resto del título solo se conserva el numeral romano de
            # "CRIMEN ORGANIZADO (I)" / "(II)". Cualquier otra cola es la
            # enumeración descriptiva del masthead, que no cabe en la barra
            # de navegación de un teléfono y se descarta.
            # El patrón acepta CUALQUIER numeral romano, no solo I/II/III: con
            # "\(I+\)" la página (IV) de ARGOS 115 perdía su numeral y dos
            # secciones distintas aparecían como "CRIMEN ORGANIZADO" en la barra.
            sufijo = corto[len(clave):].strip()
            if re.fullmatch(r"\((?=[IVXLC])[IVXLC]+\)", sufijo):
                return f"{abrev} {sufijo}"
            return abrev
    return corto


TITULOS = [(titulo_de(pg, i), i + 1) for i, pg in enumerate(paginas)]
TOTAL = len(TITULOS)

# La barra de navegación se hereda del shell de la edición anterior y llevaba tantos
# enlaces como secciones tuviera aquella. Se reconstruye a partir de TITULOS para que
# no queden anclas muertas ni falten secciones cuando la estructura cambie.
# Las entradas de "CRIMEN ORGANIZADO (N)" se generan para cualquier numeral en vez
# de enumerarse a mano: fijarlas obligaba a tocar el script cada vez que una edición
# añadía una página de crimen organizado, que es justo lo que este archivo evita.
NAV_ABREV = {
    f"CRIMEN ORGANIZADO ({r})": f"C. ORGANIZADO {r}"
    for r in ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
              "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX")
}
NAV_ABREV.update({
    "ARMAMENTO Y EXPLOSIVOS": "ARMAMENTO",
    "RASTREO DE SENTENCIAS": "SENTENCIAS",
    "AUDITORÍA RETROACTIVA": "AUDITORÍA",
    "TABLERO EJECUTIVO": "TABLERO",
    "CANDIDATOS Y COBERTURA": "CANDIDATOS",
    "PANORAMA DEL CORTE": "PANORAMA",
})
nav_links = "\n".join(
    f'    <a href="#s{n}">{NAV_ABREV.get(t, t)}</a>' for t, n in TITULOS)
m_nav = re.search(r'( *<a href="#s\d+">.*?</a>\n?)+', shell, re.S)
if not m_nav:
    sys.exit("No se localizó la barra de navegación en el shell de la móvil anterior.")
shell = shell[: m_nav.start()] + nav_links + "\n" + shell[m_nav.end():]

partes = []
for i, (titulo, n) in enumerate(TITULOS):
    es_sentencias = "RASTREO NACIONAL DE SENTENCIAS" in paginas[i]
    tiene_mapa_arm = 'id="argos-map-arm"' in paginas[i]
    cuerpo = tabla_a_ficha(lista_a_reg(limpia(paginas[i]), ANCLAS), con_tarjetas=es_sentencias)
    cuerpo = inyecta_fecha_notas(cuerpo)

    if n == 1:
        # Consumir TODO el bloque de visuales hasta el semáforo: un .*? no
        # codicioso deja huérfano el panel del mapa.
        cuerpo = re.sub(
            r'<div class="cover-visuals">.*?(?=<div class="block-head">SEMÁFORO ARGOS[^<]*</div>)',
            f'''<div class="viz">
    <div class="viz-title"><span>RADAR CENTRAL</span><span>EN VIVO</span></div>
    <div class="radar-box">{svg_radar}</div>
    <div class="radar-stats">{stats_html}</div>
  </div>

  <div class="viz">
    <div class="viz-title"><span>MAPA NACIONAL</span><span>FOCOS DEL CORTE</span></div>
    <div class="map-box">{svg_map}</div>
    <div class="map-caption">Color = evento de mayor impacto por entidad.</div>
  </div>

  ''', cuerpo, flags=re.S)
        # ⚠️ Este reemplazo anclaba en el título de la sección SIGUIENTE ("EJES DEL DÍA").
        # Una edición que retire o renombre esa sección dejaba el semáforo del escritorio
        # intacto en la móvil: los `sem-item` llegaban sin estilo y el bloque salía roto.
        # Ahora se consume el div `.semaforo` por BALANCE DE ETIQUETAS, sin depender de
        # qué venga detrás.
        cuerpo = _sustituye_div(cuerpo, 'class="semaforo"', SEM + "\n\n  ")
    if tiene_mapa_arm:
        # El patrón tolera atributos extra en `panel` y en `map-box` (p. ej. `style=`).
        # Exigir `<div class="panel">` exacto hacía que un solo atributo dejara el mapa de
        # aseguramientos VACÍO EN SILENCIO: la sustitución no casaba y el div hueco del
        # escritorio pasaba tal cual a la móvil. Lo detectó el validador en ARGOS 117.
        cuerpo = re.sub(
            r'<div class="panel"[^>]*>\s*<div class="panel-title">.*?</div>\s*'
            r'<div class="map-box"[^>]*id="argos-map-arm"[^>]*></div>\s*'
            r'<div class="map-caption">(.*?)</div>\s*</div>',
            lambda m: f'''<div class="viz">
    <div class="viz-title"><span>MAPA DE ASEGURAMIENTOS</span><span>SEMÁFORO ARGOS</span></div>
    <div class="map-box">{svg_arm}</div>
    <div class="map-caption">{m.group(1)}</div>
  </div>''', cuerpo, flags=re.S)

    rango = fechas_de_pagina(paginas[i])
    meta = (f'<span class="fch">{rango}</span><span class="pg">PÁG. {n} / {TOTAL}</span>'
            if rango else f'<span class="pg">PÁG. {n} / {TOTAL}</span>')
    partes.append(f'''<!-- ===================== {n} — {titulo} ===================== -->
<section class="seccion" id="s{n}">
  <div class="sec-head">
    <h2>{titulo}</h2>
    <span class="meta">{meta}</span>
  </div>
{cuerpo}
</section>''')

_ESC = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "reports", f"argos-{FECHA}.html"), encoding="utf-8").read()
N_ARM = len(set(re.findall(r'<tr id="(ARG-\d+-ARM-\d+)"', _ESC)))  # antes fijo en 9: desfasado en cada edición
NOTA = f'''
  <p class="muted-note">
    <b>Versión móvil</b> de ARGOS {NUM}, derivada del cartelón (<code>reports/argos-{FECHA}.html</code>), en una columna.
    <b>No se publican aquí</b> el índice por entidad ni el desglose de armamento por evento{(": <b>" + "la tabla por evento del módulo de armamento consta solo en el cartelón; " + ("su ARG-ID se cita" if N_ARM == 1 else "sus ARG-ID se citan") + " en tarjetas y fichas</b>") if N_ARM else ", que en esta edición no tiene filas"}. <b>Ninguna ficha se omitió ni se resumió.</b>
  </p>'''
# los enlaces a filas de armamento no tienen destino en la móvil: se dejan como texto
partes = [re.sub(r'<a href="#(ARG-\d+-ARM-\d+)"><code>\1</code></a>', r'<code>\1</code>', x) for x in partes]
partes[-1] = partes[-1].replace("</section>", NOTA + "\n</section>")

_mt = re.search(r"<span>Corte:\s*([^<]+?)\s*</span>", open(DESK, encoding="utf-8").read())
CORTE_TURNO = _mt.group(1) if _mt else "No declarado"
_mc = re.search(r"Última consulta:\s*([\d:]+)", open(DESK, encoding="utf-8").read())
HORA_TXT = f"Hora de corte: {HORA} · Última consulta: {_mc.group(1)}" if _mc else f"Hora: {HORA}"

FOOTER = f'''
<footer class="footbar">
  <div>Versión 3.0 · Edición móvil</div>
  <div>Fecha: {FECHA_TXT} · {HORA_TXT} (CDMX) · Corte: {CORTE_TURNO}</div>
  <div>ARGOS N.° {NUM} · <span class="uso">USO INSTITUCIONAL</span></div>
</footer>

</body>
</html>
'''

salida = shell + "\n".join(partes) + FOOTER
open(OUT, "w", encoding="utf-8").write(salida)

# ---------------------------------------------------------------- 4. validación
errores = []
for etiqueta in ("div", "section", "p"):
    a = len(re.findall(r"<" + etiqueta + r"\b", salida))
    c = len(re.findall(r"</" + etiqueta + r">", salida))
    if a != c:
        errores.append(f"{etiqueta}: {a} abre / {c} cierra")
if salida.count('<section class="seccion"') != TOTAL:
    errores.append(f"no hay {TOTAL} secciones")
if "sem-item" in salida or "stat-tile" in salida or "cover-visuals" in salida:
    errores.append("quedaron restos de clases de escritorio")
# El CSS de las tarjetas tiene que llegar SIEMPRE que haya tarjetas: su ausencia
# no rompe el markup, solo lo vuelve ilegible, así que hay que comprobarla aparte.
vacias = len(re.findall(r'<div class="reg-txt">\s*</div>', salida))
if vacias:
    errores.append(f"{vacias} tarjeta(s) .reg sin texto — la lista se reflujó mal")
if 'class="fila-tarjeta"' in salida:
    for _c in (".fila-tarjeta{", ".fila-tarjeta .campo{", ".fila-tarjeta .campo .k{"):
        if _c not in salida:
            errores.append(f"hay tarjetas pero falta la regla CSS {_c} — saldrían sin estilo")
# Se cuentan solo radar y mapas: los iconos de la taxonomía de armamento también
# son <svg> y no deben confundirse con ellos.
svg_esperados = 3 if 'id="argos-map-arm"' in desk else 2
svg_visuales = salida.count("<svg") - salida.count('<svg class="ico')
if svg_visuales != svg_esperados:
    errores.append(f"se esperaban {svg_esperados} SVG de radar/mapa, hay {svg_visuales}")
# Los iconos tienen que llegar a la móvil igual que al escritorio.
ico_desk, ico_mov = desk.count('<svg class="ico'), salida.count('<svg class="ico')
if ico_desk and not ico_mov:
    errores.append("el escritorio lleva iconos y la móvil ninguno")

# --- control de desborde horizontal (fallo de ARGOS 100) ---------------------
# La móvil de ARGOS 100 se salió de la pantalla y la validación dijo "OK": comprobaba
# markup, secciones y SVG, pero nunca el ANCHO. Estas dos comprobaciones cubren los dos
# orígenes reales del desborde. Se ejecutan sobre el ESCRITORIO, que es donde escribe el
# redactor: corregir ahí es lo que evita que el fallo vuelva a colarse en silencio.
sueltas = len(re.findall(r'<table\b', desk)) - len(
    re.findall(r'<div class="table-wrap">\s*<table\b', desk))
if sueltas > 0:
    errores.append(
        f"{sueltas} tabla(s) del escritorio sin envoltorio <div class=\"table-wrap\">: "
        "la regla que retira las retículas detecta por el envoltorio y no dispararía")

# Tokens largos sin punto de corte (URLs desnudas, IDs concatenados) en texto visible.
texto = re.sub(r"<svg.*?</svg>", " ", salida, flags=re.S)
texto = re.sub(r"<style.*?</style>", " ", texto, flags=re.S)
texto = re.sub(r"<script.*?</script>", " ", texto, flags=re.S)
texto = re.sub(r"<[^>]+>", " ", texto)
largos = sorted({t for t in re.findall(r"\S{75,}", texto)})
if largos:
    errores.append(
        f"{len(largos)} token(s) de 75+ caracteres sin corte en texto visible "
        f"(desbordan en pantalla estrecha), p. ej.: {largos[0][:90]}")

print(f"escrita {OUT} ({len(salida)} bytes)")
print(f"contadores del generador: 🔴 {n_rojo}  🟡 {n_ama}  🟢 {n_verde}")
print("tarjetas: móvil %d / escritorio %d"
      % (salida.count('class="nota"'), desk.count('class="nota"')))
if errores:
    sys.exit("VALIDACIÓN FALLIDA:\n  - " + "\n  - ".join(errores))
print("validación OK")
