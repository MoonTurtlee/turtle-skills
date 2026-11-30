"""Figuras del informe. Cada función que empieza con fig_ se ejecuta sola y guarda un PDF en fig/.

ANTES de escribir una figura, abrir assets/galeria/galeria_1.png y galeria_2.png de la skill, elegir la
figura más parecida, copiar su función desde assets/galeria/galeria.py y adaptarla. Reglas en
references/figuras.md. Reemplazar las funciones de ejemplo.

El nombre que se usa en guardar() es el de \\fig{nombre}{fraccion}{titulo}, y la fracción de tamano()
debe ser la misma de \\fig, para que las letras queden en su tamaño real.
"""
import csv
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, "fig")

# Paleta apta para daltonismo. El mismo color significa lo mismo en todo el documento.
# Orden: AZUL, NARANJO, AGUA y solo si hace falta un cuarto, VINO. El gris es el contexto.
AZUL, NARANJO, AGUA, VINO = "#257de0", "#f47230", "#00b894", "#a8327a"
GRIS, GRIS_CLARO, GRIS_REJILLA = "#8a8a8a", "#d0d0d0", "#e9e9e9"
TXT, TXT2 = "#191919", "#666666"
CAT = [AZUL, NARANJO, AGUA, VINO]
ANCHO_TEXTO = 6.5  # pulgadas: carta 8,5 menos márgenes de 1
MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]

# Sin cuadrícula por defecto. Se activa con rejilla() solo cuando el lector necesita leer valores.
plt.rcParams.update({
    "font.family": "Liberation Sans",
    "font.size": 9.5,
    "axes.titlesize": 11,
    "axes.titleweight": "bold",
    "axes.titlecolor": TXT,
    "axes.titlepad": 8,
    "axes.labelsize": 9.5,
    "axes.labelcolor": TXT2,
    "axes.edgecolor": "#bdbdbd",
    "axes.linewidth": 0.8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": False,
    "axes.axisbelow": True,
    "xtick.color": TXT2,
    "ytick.color": TXT2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "xtick.major.size": 3,
    "ytick.major.size": 3,
    "legend.fontsize": 8.5,
    "legend.frameon": False,
    "lines.linewidth": 2,
    "lines.solid_capstyle": "round",
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.05,
})


# ---------------------------------------------------------------- lienzo y guardado
def tamano(fraccion, alto):
    """figsize para una figura que se incluirá con \\fig{...}{fraccion}{...}."""
    return (ANCHO_TEXTO * fraccion, alto)


def guardar(fig, nombre):
    if fig.get_layout_engine() is None:  # ocupar todo el ancho, para que LaTeX no agrande la letra
        fig.tight_layout(pad=0.2)
    os.makedirs(OUT, exist_ok=True)
    fig.savefig(os.path.join(OUT, nombre + ".pdf"))
    plt.close(fig)


# ---------------------------------------------------------------- quitar lo que no aporta
def sin_numeros(ax, ejes="xy"):
    """Para ejes cuyos valores no significan nada: sin números, sin marcas y sin cuadrícula."""
    for e in ejes:
        getattr(ax, e + "axis").set_ticklabels([])
        ax.tick_params(axis=e, length=0)
        ax.grid(False, axis=e)


def limpio(ax):
    """Panel sin ejes, para dispersión o regiones cuyas posiciones no tienen unidades."""
    ax.set_xticks([])
    ax.set_yticks([])
    for borde in ax.spines.values():
        borde.set_visible(False)


def rejilla(ax, eje="y"):
    """Cuadrícula muy suave. SOLO si el lector necesita leer valores aproximados de un eje con números."""
    ax.grid(True, axis=eje, color=GRIS_REJILLA, linewidth=0.8)
    ax.tick_params(axis=eje, length=0)
    ax.spines["left" if eje == "y" else "bottom"].set_visible(False)


# ---------------------------------------------------------------- números
def numero(v):
    """Número escrito en español, con punto de miles y coma decimal."""
    t = f"{int(round(v)):,}" if abs(v - round(v)) < 1e-9 else f"{v:,.2f}".rstrip("0").rstrip(".")
    return t.replace(",", "_").replace(".", ",").replace("_", ".")


def formato_numeros(ax, ejes="y"):
    """Aplica numero() a los ejes indicados ("x", "y" o "xy"). No usar en ejes con años."""
    for e in ejes:
        getattr(ax, e + "axis").set_major_formatter(FuncFormatter(lambda v, _: numero(v)))


def leer_csv(ruta):
    """Filas de un CSV como diccionarios. La ruta es relativa a la carpeta del informe."""
    with open(os.path.join(AQUI, ruta), encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- rótulos
def rotulo_final(ax, x, y, texto, color, dy=0):
    """Nombre de una línea justo después de su último punto, en el color de la línea (sin leyenda).
    Dejar espacio a la derecha con set_xlim. dy (en puntos) separa rótulos que quedarían encimados."""
    ax.annotate(texto, (x[-1], y[-1]), xytext=(5, dy), textcoords="offset points",
                color=color, va="center", ha="left", fontsize=8.5, annotation_clip=False)


def anotar(ax, texto, punto, donde, **kw):
    """Texto en una zona vacía, unido con una línea fina al punto que se quiere destacar."""
    kw.setdefault("fontsize", 8.5)
    kw.setdefault("color", TXT)
    ax.annotate(texto, punto, donde, arrowprops=dict(arrowstyle="-", color=TXT2, lw=0.8, shrinkB=3), **kw)


# ---------------------------------------------------------------- formas listas
def barras_h(ax, nombres, valores, que_es, destacar=None, color=AZUL, sufijo=""):
    """Barras horizontales ordenadas, con el valor escrito y sin eje. destacar = nombre en color.
    que_es dice qué mide la barra y en qué unidad, como "gasto anual, en miles de pesos"."""
    pares = sorted(zip(valores, nombres))
    for i, (v, n) in enumerate(pares):
        ax.barh(i, v, height=0.65, color=color if destacar in (None, n) else GRIS_CLARO)
        ax.annotate(numero(v) + sufijo, (v, i), xytext=(4, 0), textcoords="offset points",
                    va="center", fontsize=8.5, color=TXT)
    ax.set_yticks(range(len(pares)), [n for _, n in pares])
    ax.tick_params(axis="y", length=0)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.set_xlim(0, max(valores) * 1.18)
    ax.set_xlabel(que_es)


def caja(ax, x, y, ancho, alto, texto, color=AZUL, fondo="#eef3fb", tam=8.5):
    """Caja de un diagrama, centrada en (x, y). Usar con ax.axis("off")."""
    ax.add_patch(FancyBboxPatch((x - ancho / 2, y - alto / 2), ancho, alto,
                                boxstyle="round,pad=0,rounding_size=0.08", facecolor=fondo,
                                edgecolor=color, linewidth=1))
    ax.text(x, y, texto, ha="center", va="center", fontsize=tam, color=TXT)


def flecha(ax, desde, hasta):
    """Flecha entre dos cajas de un diagrama (de borde a borde)."""
    ax.annotate("", hasta, desde, arrowprops=dict(arrowstyle="->", color=TXT2, lw=0.9, shrinkA=0, shrinkB=0))


# ---------------------------------------------------------------- ejemplos con datos inventados (reemplazar)


def fig_ejemplo_lineas():
    x = np.arange(12)
    antes = np.array([310, 295, 420, 455, 470, 440, 400, 465, 480, 500, 470, 360])
    despues = np.array([320, 300, 430, 470, 600, 640, 615, 610, 490, 515, 480, 370])
    fig, ax = plt.subplots(figsize=tamano(0.88, 2.8))
    ax.plot(x, antes, color=GRIS, ls="--")
    ax.plot(x, despues, color=AZUL)
    rotulo_final(ax, x, despues, "este año", AZUL, dy=5)
    rotulo_final(ax, x, antes, "año anterior", TXT2, dy=-5)
    anotar(ax, "el alza se concentra\nentre mayo y agosto", (5, 640), (0.2, 625))
    ax.set_title("Este año subió sobre todo entre mayo y agosto")
    ax.set_xticks(x, MESES)
    ax.set_xlim(-0.3, 12.8)
    ax.set_ylim(250, 690)
    ax.set_ylabel("unidades por mes")
    formato_numeros(ax, "y")
    guardar(fig, "ejemplo_lineas")


def fig_ejemplo_barras():
    fig, ax = plt.subplots(figsize=tamano(0.8, 2.2))
    barras_h(ax, ["Categoría A", "Categoría B", "Categoría C", "Categoría D"], [5400, 2100, 2650, 1250],
             "unidades vendidas en el año", destacar="Categoría A")
    ax.set_title("La categoría A pesa casi tanto como las otras tres juntas")
    guardar(fig, "ejemplo_barras")


def main():
    funciones = [v for k, v in sorted(globals().items()) if k.startswith("fig_") and callable(v)]
    for f in funciones:
        f()
    print(f"{len(funciones)} figuras en {OUT}")


if __name__ == "__main__":
    main()
