#!/usr/bin/env python3
"""Ejecuta figuras.py y revisa cada figura antes de guardarla.

Uso:
  python3 revisar_figuras.py RUTA/figuras.py [--json salida.json] [--previas carpeta]

Revisa lo que se puede medir: texto cruzado por líneas o puntos, textos encimados, rótulos que
cortan barras o cajas, leyendas sobre los datos, puntos cortados en el borde, cuadrículas que no
aportan, barras que no parten en cero, tortas, 3D, doble eje, colores por defecto y letra chica.
Con --previas guarda un PNG de cada figura con los problemas enmarcados en rojo.
Lo que no se puede medir (si la figura es la correcta y si se entiende) se revisa a ojo.
"""
import argparse
import json
import os
import re
import runpy
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import colors as mcolors
from matplotlib.collections import LineCollection, PathCollection
from matplotlib.contour import ContourSet
from matplotlib.figure import Figure
from matplotlib.patches import FancyArrowPatch, Rectangle, Wedge
from matplotlib.text import Annotation, Text
from matplotlib.transforms import Bbox

RESULTADOS = {}
PREVIAS = None
DEFECTO = {"#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b", "#e377c2", "#bcbd22", "#17becf"}


# ------------------------------------------------------------------ geometría
def segmento_cruza(p0, p1, caja):
    """Liang-Barsky: ¿el segmento p0-p1 pasa por la caja?"""
    x0, y0 = p0
    dx, dy = p1[0] - x0, p1[1] - y0
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x0 - caja.x0), (dx, caja.x1 - x0), (-dy, y0 - caja.y0), (dy, caja.y1 - y0)):
        if p == 0:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def recortar(p0, p1, caja):
    """Parte del segmento que queda dentro de la caja (None si queda fuera)."""
    x0, y0 = p0
    dx, dy = p1[0] - x0, p1[1] - y0
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x0 - caja.x0), (dx, caja.x1 - x0), (-dy, y0 - caja.y0), (dy, caja.y1 - y0)):
        if p == 0:
            if q < 0:
                return None
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return None
    return (x0 + t0 * dx, y0 + t0 * dy), (x0 + t1 * dx, y0 + t1 * dy)


def segmentos(path, transform, recorte=None):
    """Segmentos de un trazado en pixeles, respetando cortes (MOVETO y NaN)."""
    anterior, inicio = None, None
    for vertices, codigo in path.iter_segments(transform, simplify=False, curves=False, remove_nans=True):
        punto = (vertices[-2], vertices[-1])
        if codigo == path.MOVETO:
            anterior = inicio = punto
            continue
        if codigo == path.CLOSEPOLY:
            punto = inicio
        if anterior is not None and punto is not None:
            par = (anterior, punto) if recorte is None else recortar(anterior, punto, recorte)
            if par:
                yield par
        anterior = punto


def achicar(caja, px):
    if caja.width <= 2 * px or caja.height <= 2 * px:
        return caja
    return Bbox.from_extents(caja.x0 + px, caja.y0 + px, caja.x1 - px, caja.y1 - px)


def solape(a, b):
    w = min(a.x1, b.x1) - max(a.x0, b.x0)
    h = min(a.y1, b.y1) - max(a.y0, b.y0)
    return w * h if w > 0 and h > 0 else 0.0


def contiene(grande, chica, holgura=1.5):
    return (grande.x0 - holgura <= chica.x0 and grande.y0 - holgura <= chica.y0
            and grande.x1 + holgura >= chica.x1 and grande.y1 + holgura >= chica.y1)


def corto(texto):
    t = " ".join(texto.split())
    return t if len(t) <= 40 else t[:37] + "…"


# ------------------------------------------------------------------ recolección
def ticks_visibles(eje):
    """Rótulos de marcas que de verdad se dibujan."""
    if not eje.get_visible():
        return []
    lo, hi = sorted(eje.get_view_interval())
    margen = (hi - lo) * 1e-6
    res = []
    for t in eje.get_major_ticks():
        if lo - margen <= t.get_loc() <= hi + margen:
            for lab in (t.label1, t.label2):
                if lab.get_visible() and lab.get_text().strip():
                    res.append(lab)
    return res


def recoger_textos(fig, r):
    """Lista de (artista, caja, tipo, eje) de cada texto visible."""
    res, vistos = [], set()

    def agregar(t, tipo, ax):
        if t is None or id(t) in vistos or not t.get_visible() or not t.get_text().strip():
            return
        if t.get_alpha() == 0:
            return
        vistos.add(id(t))
        if isinstance(t, Annotation):
            t.update_positions(r)
        caja = Text.get_window_extent(t, r)
        if caja.width > 0 and caja.height > 0:
            res.append((t, caja, tipo, ax))

    for ax in fig.axes:
        if not ax.get_visible():
            continue
        if ax.axison:
            for eje in (ax.xaxis, ax.yaxis):
                for lab in ticks_visibles(eje):
                    agregar(lab, "marca", ax)
                agregar(eje.label, "eje", ax)
        for t in (ax.title, ax._left_title, ax._right_title):
            agregar(t, "titulo", ax)
        for t in ax.texts:
            agregar(t, "rotulo", ax)
        leyenda = ax.get_legend()
        if leyenda:
            for t in leyenda.get_texts():
                agregar(t, "leyenda", ax)
    for t in fig.texts:
        agregar(t, "rotulo", None)
    for leyenda in fig.legends:
        for t in leyenda.get_texts():
            agregar(t, "leyenda", None)
    return res


def sin_relleno(p):
    return not p.get_fill() or p.get_facecolor()[3] == 0


def recoger_lineas(fig):
    """Lista de (eje, segmentos, nombre, artista_dueño, zorder) de líneas de datos, contornos y guías."""
    res = []
    for ax in fig.axes:
        caja = ax.bbox
        for ln in ax.lines:
            if not ln.get_visible() or ln.get_linestyle() in ("None", "", " ") or ln.get_alpha() == 0:
                continue
            recorte = caja if ln.get_clip_on() else None
            res.append((ax, list(segmentos(ln.get_path(), ln.get_transform(), recorte)), "una línea", None, ln.get_zorder()))
        for c in ax.collections:
            if not c.get_visible():
                continue
            if isinstance(c, ContourSet) and not c.filled:
                for path in c.get_paths():
                    res.append((ax, list(segmentos(path, c.get_transform(), caja)), "un contorno", None, c.get_zorder()))
            elif isinstance(c, LineCollection) and not isinstance(c, ContourSet):
                for path in c.get_paths():
                    res.append((ax, list(segmentos(path, c.get_transform(), caja)), "una línea", None, c.get_zorder()))
        for p in ax.patches:
            if isinstance(p, FancyArrowPatch) and p.get_visible():
                res.append((ax, list(segmentos(p.get_path(), p.get_transform())), "una flecha", None, p.get_zorder()))
            elif p.get_visible() and sin_relleno(p) and p.get_linewidth() > 0:
                res.append((ax, list(segmentos(p.get_path(), p.get_transform(), caja)), "un contorno", None, p.get_zorder()))
        for t in ax.texts:
            flecha = getattr(t, "arrow_patch", None)
            if isinstance(t, Annotation) and flecha is not None and flecha.get_visible():
                res.append((ax, list(segmentos(flecha.get_path(), flecha.get_transform())), "la línea de una anotación", t,
                            t.get_zorder()))
    return res


def recoger_puntos(fig):
    """Lista de (eje, x, y, radio) en pixeles de dispersión y marcadores."""
    res = []
    for ax in fig.axes:
        for c in ax.collections:
            if not isinstance(c, PathCollection) or isinstance(c, ContourSet) or not c.get_visible():
                continue
            pos = c.get_offsets()
            if len(pos) == 0:
                continue
            pix = c.get_offset_transform().transform(pos)
            tam = c.get_sizes()
            for i, (x, y) in enumerate(pix):
                s = tam[i % len(tam)] if len(tam) else 20
                res.append((ax, float(x), float(y), max(1.0, (s ** 0.5) / 2 * fig.dpi / 72)))
        for ln in ax.lines:
            if ln.get_visible() and ln.get_marker() not in (None, "None", "", " "):
                xy = ln.get_transform().transform(ln.get_xydata())
                for x, y in xy:
                    res.append((ax, float(x), float(y), max(1.0, ln.get_markersize() / 2 * fig.dpi / 72)))
    return [p for p in res if p[1] == p[1] and p[2] == p[2]]


def recoger_parches(fig, r):
    """Barras y cajas (no los fondos muy claros sin borde)."""
    res = []
    for ax in fig.axes:
        for p in ax.patches:
            if isinstance(p, FancyArrowPatch) or not p.get_visible() or sin_relleno(p):
                continue
            cara, borde = p.get_facecolor(), p.get_edgecolor()
            claro = (0.299 * cara[0] + 0.587 * cara[1] + 0.114 * cara[2]) > 0.85
            sin_borde = p.get_linewidth() == 0 or borde[3] == 0
            if sin_borde and (cara[3] < 0.3 or claro):
                continue
            caja = p.get_window_extent(r)
            if ax.bbox.overlaps(caja) or not p.get_clip_on():
                res.append((ax, caja, p))
    return res


# ------------------------------------------------------------------ revisión
def revisar(fig):
    errores, avisos, marcas = [], [], []

    def error(msg, caja=None):
        if msg not in errores:
            errores.append(msg)
        if caja is not None:
            marcas.append(caja)

    def aviso(msg, caja=None):
        if msg not in avisos:
            avisos.append(msg)
        if caja is not None:
            marcas.append(caja)

    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    textos = recoger_textos(fig, r)
    lineas = recoger_lineas(fig)
    puntos = recoger_puntos(fig)
    parches = recoger_parches(fig, r)
    px = fig.dpi / 72  # un punto tipográfico en pixeles

    # 1. Texto cruzado por líneas o sobre puntos
    for t, caja, tipo, ax in textos:
        nucleo = achicar(caja, 1.0 * px)
        # Una caja opaca que contiene el texto (un nodo de diagrama) tapa las líneas dibujadas debajo.
        tapa = max((p.get_zorder() for _, cp, p in parches
                    if p.get_facecolor()[3] >= 0.9 and contiene(cp, nucleo)), default=None)
        for ax_l, segs, nombre, dueno, z in lineas:
            if dueno is t or (tapa is not None and z <= tapa):
                continue
            if tipo in ("marca", "eje", "titulo") and ax_l is ax and nombre == "una línea":
                continue
            if any(segmento_cruza(a, b, nucleo) for a, b in segs):
                error(f"El texto «{corto(t.get_text())}» está cruzado por {nombre}. Moverlo a una zona vacía.", caja)
                break
        if tipo in ("rotulo", "leyenda"):
            n = sum(1 for _, x, y, rad in puntos
                    if nucleo.x0 - rad * 0.6 <= x <= nucleo.x1 + rad * 0.6 and nucleo.y0 - rad * 0.6 <= y <= nucleo.y1 + rad * 0.6)
            if n:
                error(f"El texto «{corto(t.get_text())}» está encima de {n} punto(s). Moverlo a una zona vacía.", caja)

    # 2. Textos encimados
    for i, (a, ca, ta, _) in enumerate(textos):
        for b, cb, tb, _ in textos[i + 1:]:
            if solape(achicar(ca, 0.8 * px), achicar(cb, 0.8 * px)) > 2 * px * px:
                if ta == tb == "marca":
                    error(f"Los rótulos de las marcas «{corto(a.get_text())}» y «{corto(b.get_text())}» se enciman. "
                          "Usar menos marcas o barras horizontales.", ca)
                else:
                    error(f"Los textos «{corto(a.get_text())}» y «{corto(b.get_text())}» se enciman.", ca)

    # 3. Texto que corta el borde de una barra o caja
    for t, caja, tipo, ax in textos:
        if tipo not in ("rotulo", "leyenda"):
            continue
        nucleo = achicar(caja, 1.0 * px)
        for ax_p, cp, p in parches:
            if solape(nucleo, cp) > 3 * px * px and not contiene(cp, nucleo):
                error(f"El texto «{corto(t.get_text())}» corta el borde de una barra, área o caja. Dejarlo entero dentro o fuera.", caja)
                break

    # 4. Leyenda sobre los datos
    for ax in fig.axes:
        leyenda = ax.get_legend()
        if not leyenda or not leyenda.get_visible():
            continue
        caja = achicar(leyenda.get_window_extent(r), 3 * px)
        tapa = any(segmento_cruza(a, b, caja) for ax_l, segs, _, _, _ in lineas if ax_l is ax for a, b in segs)
        tapa = tapa or any(ax_p is ax and caja.x0 <= x <= caja.x1 and caja.y0 <= y <= caja.y1 for ax_p, x, y, _ in puntos)
        tapa = tapa or any(ax_p is ax and solape(caja, cp) > 4 * px * px for ax_p, cp, _ in parches)
        if tapa:
            error("La leyenda tapa datos. Moverla a una zona vacía, sacarla fuera del gráfico o rotular directo.", caja)
        if len(leyenda.get_texts()) == 1:
            aviso("Leyenda de una sola serie. Sobra, porque el título ya la nombra.", caja)

    # 5. Rótulos fuera del área del gráfico
    for t, caja, tipo, ax in textos:
        if tipo == "rotulo" and ax is not None and ax.axison and not isinstance(t, Annotation):
            if (solape(caja, ax.bbox) / (caja.width * caja.height)) < 0.85:
                aviso(f"El rótulo «{corto(t.get_text())}» se sale del área del gráfico. Ampliar los límites.", caja)

    # 6. Puntos cortados en el borde
    cortados = {}
    for ax, x, y, rad in puntos:
        b = ax.bbox
        dentro = b.x0 - rad <= x <= b.x1 + rad and b.y0 - rad <= y <= b.y1 + rad
        justo = min(abs(x - b.x0), abs(x - b.x1)) < rad * 0.6 or min(abs(y - b.y0), abs(y - b.y1)) < rad * 0.6
        fuera = not (b.x0 <= x <= b.x1 and b.y0 <= y <= b.y1)
        if dentro and (justo or fuera):
            cortados.setdefault(ax, []).append((x, y, rad))
    for ax, ps in cortados.items():
        x, y, rad = ps[0]
        aviso(f"Hay {len(ps)} punto(s) cortados en el borde del gráfico. Ampliar los límites de los ejes.",
              Bbox.from_extents(x - rad, y - rad, x + rad, y + rad))

    # Toda cantidad dibujada dice qué es, aunque su eje no se vea.
    for ax in fig.axes:
        if not ax.axison or not ax.has_data():
            continue
        barras = [c for c in ax.containers if type(c).__name__ == "BarContainer"]
        sin_ejes = (not any(b.get_visible() for b in ax.spines.values())
                    and not ticks_visibles(ax.xaxis) and not ticks_visibles(ax.yaxis))
        nube = any((isinstance(c, PathCollection) and not isinstance(c, ContourSet))
                   or (isinstance(c, ContourSet) and c.filled) for c in ax.collections)
        sin_rotulos = not ticks_visibles(ax.xaxis) and not ticks_visibles(ax.yaxis)
        if not barras and (sin_ejes or (nube and sin_rotulos)):
            continue  # panel de posiciones sin unidades (dispersión o regiones)
        horizontal = bool(barras) and getattr(barras[0], "orientation", "vertical") == "horizontal"
        subtitulo = any(t.get_transform() is ax.transAxes and t.get_position()[1] >= 0.85 for t in ax.texts)
        for letra, eje in (("x", ax.xaxis), ("y", ax.yaxis)):
            if eje.get_label_text().strip() or (subtitulo and letra == ("x" if horizontal else "y")):
                continue
            rotulos = [t.get_text().strip() for t in ticks_visibles(eje)]
            if any(re.search(r"[^\W\d_]", t) for t in rotulos):
                continue  # categorías o meses, se explican solos
            if rotulos and all(re.fullmatch(r"(19|20)\d\d", t) for t in rotulos):
                continue  # años
            limites = getattr(ax, f"get_{letra}lim")()
            if any(o is not ax and getattr(o, letra + "axis").get_label_text().strip()
                   and all(abs(p - q) < 1e-9 for p, q in zip(getattr(o, f"get_{letra}lim")(), limites))
                   for o in fig.axes):
                continue  # paneles iguales con el nombre puesto en uno
            donde = f" en «{corto(ax.get_title())}»" if ax.get_title() else ""
            error(f"No se dice qué mide el eje {'horizontal' if letra == 'x' else 'vertical'}{donde}. "
                  f"Nombrarlo con set_{letra}label, aunque el eje no se vea.", ax.bbox)

    # 7. Cuadrículas
    for ax in fig.axes:
        if not ax.axison:
            continue
        valores = [t for t in ax.texts if re.search(r"\d", t.get_text())]
        barras = [c for c in ax.containers if type(c).__name__ == "BarContainer"]
        for letra, eje, compartidos in (("x", ax.xaxis, ax.get_shared_x_axes()), ("y", ax.yaxis, ax.get_shared_y_axes())):
            if not any(g.get_visible() for g in eje.get_gridlines()) or not eje._major_tick_kw.get("gridOn"):
                continue
            sentido = "verticales" if letra == "x" else "horizontales"
            con_valores = bool(ticks_visibles(eje)) or any(
                ticks_visibles(getattr(o, letra + "axis")) for o in compartidos.get_siblings(ax) if o is not ax)
            if not con_valores:
                error(f"Líneas de cuadrícula {sentido} sin valores en ese eje. No aportan nada, quitarlas "
                      f"(ax.grid(False, axis=\"{letra}\")).", ax.bbox)
                continue
            if any(re.search(r"[A-Za-zÁÉÍÓÚáéíóúñ]{2,}", t.get_text()) for t in ticks_visibles(eje)) and barras:
                error(f"Cuadrícula {sentido} sobre el eje de categorías. Quitarla.", ax.bbox)
            elif barras and len(valores) >= sum(len(c) for c in barras) > 0:
                aviso("Las barras ya muestran su valor, así que la cuadrícula y el eje de valores sobran.", ax.bbox)

    # 8. Formas que no se usan
    for ax in fig.axes:
        if ax.name == "3d":
            error("Gráfico en 3D. Usar un gráfico plano o varios paneles.")
        if any(isinstance(p, Wedge) for p in ax.patches):
            error("Gráfico de torta o anillo. Usar barras horizontales ordenadas.")
    for i, a in enumerate(fig.axes):
        for b in fig.axes[i + 1:]:
            pa, pb = a.get_position().bounds, b.get_position().bounds
            if all(abs(x - y) < 1e-3 for x, y in zip(pa, pb)) and a.axison and b.axison:
                error("Dos ejes verticales en el mismo gráfico. Usar dos paneles, uno por medida.")
    for ax in fig.axes:
        for c in ax.containers:
            if type(c).__name__ != "BarContainer" or not len(c):
                continue
            vertical = getattr(c, "orientation", "vertical") == "vertical"
            lim = ax.get_ylim() if vertical else ax.get_xlim()
            bases = [(p.get_y() if vertical else p.get_x()) for p in c if isinstance(p, Rectangle)]
            if bases and min(bases) >= 0 and min(lim) > 1e-9:
                error("Las barras no parten en cero. El largo de la barra debe representar el valor.", ax.bbox)

    # 9. Color, bordes y letra
    usados = set()
    for ax in fig.axes:
        crudos = [ln.get_color() for ln in ax.lines]
        crudos += [p.get_facecolor() for p in ax.patches if isinstance(p, Rectangle)]
        for c in ax.collections:
            if isinstance(c, PathCollection) and not isinstance(c, ContourSet):
                crudos += list(c.get_facecolor()[:200])
        for c in crudos:
            hexa = mcolors.to_hex(c)
            h, s, v = mcolors.rgb_to_hsv(mcolors.to_rgb(c))
            if s > 0.35 and v > 0.35:
                usados.add(hexa)
        if ax.axison and (ax.spines["top"].get_visible() and ax.spines["right"].get_visible()):
            aviso("El gráfico tiene marco completo. Quitar las líneas superior y derecha.", ax.bbox)
        if ax.axison:
            for letra, eje in (("x", ax.xaxis), ("y", ax.yaxis)):
                marcas_eje = [t for t in eje.get_major_ticks() if t.tick1line.get_visible() and t.tick1line.get_markersize() > 0]
                if marcas_eje and not ticks_visibles(eje) and len(eje.get_major_ticks()) > 0:
                    aviso(f"El eje {letra} tiene marcas sin números. Quitarlas (sin_numeros o tick_params(length=0)).", ax.bbox)
    if usados & DEFECTO:
        aviso("Usa colores por defecto de matplotlib. Usar la paleta AZUL, NARANJO, AGUA y grises.")
    if len(usados) > 4:
        aviso(f"Hay {len(usados)} colores fuertes. Dejar en gris lo que es contexto y en color solo lo que importa.")
    tamanos = [t.get_fontsize() for t, _, _, _ in textos]
    if tamanos and min(tamanos) < 7.5:
        aviso(f"Hay letra de {min(tamanos):g} puntos. El mínimo legible es 7,5.")
    for t, caja, tipo, _ in textos:
        if t.get_rotation() not in (0, 90, 270):
            aviso(f"El texto «{corto(t.get_text())}» está en diagonal. Ponerlo horizontal o usar barras horizontales.", caja)
    return errores, avisos, marcas


def previa(fig, nombre, marcas):
    """PNG de la figura con los problemas enmarcados en rojo."""
    W, H = fig.bbox.width, fig.bbox.height
    marcos = []
    for c in marcas[:40]:
        m = Rectangle((c.x0 / W, c.y0 / H), c.width / W, c.height / H, fill=False, edgecolor="#e00000",
                      linewidth=1.2, transform=fig.transFigure, zorder=1000)
        fig.add_artist(m)
        marcos.append(m)
    ORIGINAL(fig, os.path.join(PREVIAS, nombre + ".png"), dpi=130, bbox_inches="tight")
    for m in marcos:
        m.remove()


ORIGINAL = Figure.savefig


def guardar_revisando(self, destino, *a, **k):
    nombre = os.path.splitext(os.path.basename(str(destino)))[0]
    marcas = []
    try:
        errores, avisos, marcas = revisar(self)
    except Exception as e:  # el revisor nunca debe impedir que se guarde la figura
        errores, avisos = [], [f"No se pudo revisar ({type(e).__name__}: {e}). Revisarla a ojo."]
    ORIGINAL(self, destino, *a, **k)
    ancho = None
    try:
        self.canvas.draw()
        ancho = self.get_tightbbox(self.canvas.get_renderer()).width
    except Exception:
        pass
    RESULTADOS[nombre] = {"errores": errores, "avisos": avisos, "ancho_pulgadas": ancho}
    if PREVIAS:
        previa(self, nombre, marcas)


def main():
    global PREVIAS
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("script")
    p.add_argument("--json")
    p.add_argument("--previas")
    a = p.parse_args()
    script = os.path.abspath(a.script)
    salida_json = os.path.abspath(a.json) if a.json else None
    if a.previas:
        PREVIAS = os.path.abspath(a.previas)
        os.makedirs(PREVIAS, exist_ok=True)
    Figure.savefig = guardar_revisando
    os.chdir(os.path.dirname(script))
    sys.path.insert(0, os.path.dirname(script))
    sys.argv = [script]
    runpy.run_path(script, run_name="__main__")
    if salida_json:
        with open(salida_json, "w", encoding="utf-8") as f:
            json.dump(RESULTADOS, f, ensure_ascii=False, indent=1)
    else:
        for nombre, res in RESULTADOS.items():
            for clave, rotulo in (("errores", "ERROR"), ("avisos", "aviso")):
                for m in res[clave]:
                    print(f"{rotulo} {nombre}: {m}")
        malas = sum(1 for v in RESULTADOS.values() if v["errores"])
        print(f"{len(RESULTADOS)} figuras revisadas, {malas} con errores.")


if __name__ == "__main__":
    main()
