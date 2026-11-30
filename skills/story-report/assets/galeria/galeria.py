"""Galería de figuras modelo. Copiar la función más parecida a figuras.py y adaptarla.

Cada figura pasa el revisor sin errores ni avisos. Usan las ayudas de plantilla/figuras.py (que la
carpeta de un informe ya trae). Al copiar una función, copiar también las auxiliares que nombra,
las que empiezan con _ (como _campana). Los datos son inventados y solo sirven de ejemplo.
Para regenerarlas:  python3 ../../scripts/revisar_figuras.py galeria.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "plantilla"))
import figuras  # noqa: E402
from figuras import (AGUA, AZUL, GRIS, GRIS_CLARO, MESES, NARANJO, TXT, TXT2, VINO,  # noqa: E402
                     anotar, barras_h, caja, flecha, formato_numeros, guardar, limpio, np, numero,
                     plt, rejilla, rotulo_final, sin_numeros, tamano)

figuras.OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig")


# ------------------------------------------------------------------ 1. varias curvas
def fig_curvas_comparadas():
    """Úsala para comparar cómo se comportan pocas curvas (2 o 3) en un mismo eje.
    Claves: color Y estilo de línea distintos, leyenda en una esquina vacía, una anotación en una zona
    libre, sin cuadrícula y sin números en el eje x porque no se van a leer."""
    d = np.linspace(0, 3, 300)
    fig, ax = plt.subplots(figsize=tamano(0.88, 2.8))
    for g, color, estilo, nombre in [(0.15, AGUA, "-", "gamma chico"), (0.9, AZUL, "--", "gamma medio"),
                                     (6, NARANJO, "-.", "gamma grande")]:
        ax.plot(d, np.exp(-g * d ** 2), color=color, ls=estilo, label=nombre)
    ax.text(0.06, 1.09, "misma observación: parecido 1", fontsize=8.5, color=TXT)
    ax.set_title("Cuanto mayor es gamma, más rápido cae el parecido")
    ax.set_xlabel("distancia entre las dos observaciones")
    ax.set_ylabel("parecido")
    ax.set_ylim(0, 1.25)
    ax.set_yticks([0, 0.5, 1], ["0", "0,5", "1"])
    sin_numeros(ax, "x")
    ax.legend(loc="upper right")
    guardar(fig, "curvas_comparadas")


# ------------------------------------------------------------------ 2. paneles iguales
def _lunas(n=180, ruido=0.2, semilla=5):
    rng = np.random.default_rng(semilla)
    t = rng.uniform(0, np.pi, n // 2)
    a = np.c_[np.cos(t), np.sin(t)]
    b = np.c_[1 - np.cos(t), 0.45 - np.sin(t)]
    X = np.vstack([a, b]) + rng.normal(0, ruido, (n, 2))
    return X, np.r_[np.zeros(n // 2), np.ones(n // 2)].astype(int)


def _clasificador(X, y, gamma, lam, corte):
    nucleo = lambda P: np.exp(-gamma * ((P[:, None] - X[None]) ** 2).sum(-1))
    alfa = np.linalg.solve(nucleo(X) + lam * np.eye(len(X)), 2.0 * y - 1)
    return lambda P: nucleo(P) @ alfa - corte


def fig_paneles_regiones():
    """Úsala para mostrar cómo cambia un resultado al mover un solo parámetro, con los mismos datos.
    Copiar también _lunas y _clasificador.
    Claves: paneles del mismo tamaño y escala, título de dos o tres palabras, sin ejes ni marcas,
    fondos muy suaves del mismo color que sus puntos y una sola línea de frontera."""
    X, y = _lunas()
    xx, yy = np.meshgrid(np.linspace(-1.6, 2.6, 260), np.linspace(-1.2, 1.6, 260))
    malla = np.c_[xx.ravel(), yy.ravel()]
    fig, axs = plt.subplots(1, 3, figsize=tamano(0.98, 1.9))
    for ax, (gamma, lam, corte, titulo) in zip(axs, [(0.08, 1.0, -0.04, "gamma chico"), (0.5, 1.0, -0.04, "gamma medio"),
                                                     (80, 0.02, 0.25, "gamma grande")]):
        z = _clasificador(X, y, gamma, lam, corte)(malla).reshape(xx.shape)
        ax.contourf(xx, yy, z, levels=[-1e9, 0, 1e9], colors=["#e3eefb", "#fdece2"])
        ax.contour(xx, yy, z, levels=[0], colors=[TXT], linewidths=0.9)
        for clase, color in [(0, AZUL), (1, NARANJO)]:
            ax.scatter(*X[y == clase].T, s=6, color=color, linewidth=0, zorder=3)
        ax.set_title(titulo, fontsize=9.5)
        limpio(ax)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "paneles_regiones")


# ------------------------------------------------------------------ 3. razonamiento en pasos
def _campana(x, m, s):
    return np.exp(-0.5 * ((x - m) / s) ** 2) / (s * np.sqrt(2 * np.pi))


def fig_tres_pasos():
    """Úsala para explicar en orden por qué ocurre algo que parece contradictorio. Copiar también _campana.
    Claves: un panel por paso, numerado y titulado con su conclusión, cada cosa con el mismo color en
    los tres, nombres escritos junto a cada curva y valores sobre las barras, sin cuadrícula."""
    g = np.linspace(0, 10, 200)
    fig, axs = plt.subplots(1, 3, figsize=tamano(0.99, 2.6), gridspec_kw={"width_ratios": [1.2, 1.2, 0.8]})
    for m, s, color in [(3.4, 1.4, NARANJO), (7.0, 1.2, AZUL)]:
        axs[0].fill_between(g, 0, _campana(g, m, s), color=color, alpha=0.2, lw=0)
        axs[0].plot(g, _campana(g, m, s), color=color)
    axs[0].text(2.9, 0.355, "en B, casos\nleves", color=NARANJO, fontsize=8.5, ha="center")
    axs[0].text(7.4, 0.405, "en A, casos\ngraves", color=AZUL, fontsize=8.5, ha="center")
    axs[0].set_ylim(0, 0.48)
    axs[0].set_ylabel("cantidad de pacientes")
    pa = 1 / (1 + np.exp(-(g - 6.2) * 1.2))
    pb = 1 / (1 + np.exp(-(g - 5.0) * 1.2))
    axs[1].plot(g, pb, color=NARANJO)
    axs[1].plot(g, pa, color=AZUL)
    axs[1].text(3.6, 0.6, "hospital B", color=NARANJO, fontsize=8.5, ha="right")
    axs[1].text(6.9, 0.28, "hospital A", color=AZUL, fontsize=8.5, ha="left")
    axs[1].set_ylabel("probabilidad de fallecer")
    axs[1].set_ylim(0, 1.05)
    for i, (valor, color) in enumerate([(0.69, AZUL), (0.21, NARANJO)]):
        axs[2].bar(i, valor, width=0.6, color=color)
        axs[2].text(i, valor + 0.02, f"{valor:.0%}".replace("%", " %"), ha="center", fontsize=8.5, color=TXT)
    axs[2].set_xticks([0, 1], ["A", "B"])
    axs[2].tick_params(axis="x", length=0)
    axs[2].set_yticks([])
    axs[2].spines["left"].set_visible(False)
    axs[2].set_ylim(0, 0.82)
    axs[2].set_ylabel("proporción de fallecidos")  # el eje no se dibuja, pero se dice qué mide
    for ax in axs[:2]:
        ax.set_yticks([])
        ax.set_xticks([0, 10], ["leve", "grave"])
        ax.tick_params(axis="x", length=0)
        ax.set_xlabel("gravedad al llegar")
    for ax, t in zip(axs, ["1. Qué pacientes\nrecibe cada uno", "2. A igual gravedad,\nen A se fallece menos",
                           "3. En total,\nen A se fallece más"]):
        ax.set_title(t, fontsize=9.5)
    fig.tight_layout(w_pad=1.4)
    guardar(fig, "tres_pasos")


# ------------------------------------------------------------------ 4. dos distribuciones y un umbral
def fig_umbral():
    """Úsala cuando un corte divide dos grupos que se traslapan y genera dos tipos de error. Copiar también _campana.
    Claves: nombre de cada curva sobre su punto más alto, textos de explicación BAJO la línea base,
    donde no hay curvas, unidos con una línea fina a la zona que nombran. Ningún texto toca una curva."""
    p = np.linspace(0, 1, 400)
    no, si = _campana(p, 0.3, 0.12), _campana(p, 0.68, 0.13)
    m = no.max()
    fig, ax = plt.subplots(figsize=tamano(0.9, 3.0))
    ax.fill_between(p[p <= 0.5], 0, si[p <= 0.5], color=NARANJO, alpha=0.35, lw=0)
    ax.fill_between(p[p >= 0.5], 0, no[p >= 0.5], color=AZUL, alpha=0.35, lw=0)
    ax.plot(p, no, color=AZUL)
    ax.plot(p, si, color=NARANJO)
    ax.plot([0.5, 0.5], [0, m * 1.2], color=TXT, lw=1)
    ax.text(0.5, m * 1.24, "umbral", ha="center", fontsize=8.5, color=TXT)
    ax.text(0.3, m * 1.05, "casos «no»", ha="center", color=AZUL, fontsize=9, fontweight="bold")
    ax.text(0.68, si.max() * 1.06, "casos «sí»", ha="center", color=NARANJO, fontsize=9, fontweight="bold")
    ax.text(0.47, m * 1.36, "← se predice «no»", ha="right", fontsize=8.5, color=TXT2)
    ax.text(0.53, m * 1.36, "se predice «sí» →", ha="left", fontsize=8.5, color=TXT2)
    anotar(ax, "falsos negativos\neran «sí» y se dijo «no»", (0.445, m * 0.08), (0.12, -m * 0.36), ha="left")
    anotar(ax, "falsos positivos\neran «no» y se dijo «sí»", (0.545, m * 0.08), (0.88, -m * 0.36), ha="right")
    ax.set_xlim(0, 1)
    ax.set_ylim(-m * 0.42, m * 1.5)
    ax.set_title("Mover el umbral cambia cuántos errores hay de cada tipo")
    ax.set_xlabel("probabilidad de «sí» que entrega el modelo")
    ax.set_xticks([0, 0.5, 1], ["0", "0,5", "1"])
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_ylabel("cantidad de casos")
    guardar(fig, "umbral")


# ------------------------------------------------------------------ 5. proceso paso a paso
def fig_pasos_algoritmo():
    """Úsala para mostrar los pasos de un procedimiento sobre los mismos datos.
    Claves: secuencia numerada de izquierda a derecha, lo que todavía no está decidido en gris,
    sin ejes ni marcas."""
    rng = np.random.default_rng(2)
    X = np.vstack([rng.normal(c, 0.55, (60, 2)) for c in [(-2, 1), (2, 1.2), (0, -2)]])
    centros = np.array([[-2.6, 2.0], [-1.6, 0.0], [0.9, -2.2]])
    pasos = [(None, centros)]
    etiquetas = ((X[:, None] - centros[None]) ** 2).sum(-1).argmin(1)
    pasos.append((etiquetas, centros))
    nuevos = np.array([X[etiquetas == k].mean(0) for k in range(3)])
    pasos.append((etiquetas, nuevos))
    for _ in range(10):
        etiquetas = ((X[:, None] - nuevos[None]) ** 2).sum(-1).argmin(1)
        nuevos = np.array([X[etiquetas == k].mean(0) for k in range(3)])
    pasos.append((etiquetas, nuevos))
    fig, axs = plt.subplots(1, 4, figsize=tamano(0.99, 1.85))
    for ax, (et, c), titulo in zip(axs, pasos, ["1. Centros al azar", "2. Asignar", "3. Mover centros", "4. Al final"]):
        colores = GRIS if et is None else [[AZUL, NARANJO, AGUA][k] for k in et]
        ax.scatter(*X.T, s=5, c=colores, linewidth=0)
        ax.scatter(*c.T, marker="X", s=70, color=TXT if et is None else [AZUL, NARANJO, AGUA],
                   edgecolor=TXT, linewidth=0.8, zorder=3)
        ax.set_title(titulo, fontsize=9.5)
        ax.margins(0.08)
        limpio(ax)
    fig.tight_layout(w_pad=0.6)
    guardar(fig, "pasos_algoritmo")


# ------------------------------------------------------------------ 6. comparar categorías
def fig_barras_ordenadas():
    """Úsala para comparar categorías. Claves: horizontales y ordenadas, el valor escrito al final de
    cada barra, sin eje ni cuadrícula pero diciendo qué se mide, gris para el contexto y color solo
    en lo que importa."""
    fig, ax = plt.subplots(figsize=tamano(0.82, 2.4))
    barras_h(ax, ["Arriendo", "Remuneraciones", "Energía", "Insumos", "Transporte"],
             [4200, 9800, 6900, 2300, 1500], "gasto anual, en miles de pesos", destacar="Energía", color=NARANJO)
    ax.set_title("La energía ya es el segundo mayor gasto")
    guardar(fig, "barras_ordenadas")


# ------------------------------------------------------------------ 7. una serie entre varias
def fig_serie_destacada():
    """Úsala cuando hay varias líneas y solo una cuenta la historia (evita el «gráfico tallarín»).
    Claves: las demás en gris y finas, nombre al final de cada línea en vez de leyenda, valor escrito
    solo donde importa y el hecho que explica el cambio anotado en su lugar."""
    x = np.arange(12)
    series = {
        "Centro": [52, 54, 53, 55, 56, 55, 57, 58, 57, 59, 60, 61],
        "Sur": [44, 43, 45, 44, 46, 45, 46, 47, 46, 47, 48, 48],
        "Oriente": [33, 34, 33, 35, 34, 35, 36, 35, 36, 37, 36, 37],
        "Norte": [24, 25, 24, 26, 25, 31, 39, 46, 52, 58, 66, 72],
    }
    fig, ax = plt.subplots(figsize=tamano(0.9, 2.9))
    for nombre, y in series.items():
        foco = nombre == "Norte"
        ax.plot(x, y, color=AZUL if foco else GRIS_CLARO, lw=2.6 if foco else 1.4, zorder=3 if foco else 2)
        rotulo_final(ax, x, y, f"{nombre}  {y[-1]}" if foco else nombre, AZUL if foco else TXT2)
    ax.plot([4], [25], "o", color=AZUL, ms=6, zorder=4)
    anotar(ax, "en mayo abrió la\nsegunda tienda", (4, 25), (5.6, 14))
    ax.set_title("La zona Norte pasó del último al primer lugar en ventas")
    ax.text(0, 0.98, "ventas al mes, en millones de pesos", transform=ax.transAxes, fontsize=8.5, color=TXT2,
            va="top")
    ax.set_xticks(x, MESES)
    ax.tick_params(axis="x", length=0)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlim(-0.4, 12.8)
    ax.set_ylim(8, 78)
    guardar(fig, "serie_destacada")


# ------------------------------------------------------------------ 8. cuando la cuadrícula sí ayuda
def fig_valores_con_rejilla():
    """Úsala cuando el lector necesita leer valores aproximados en muchos puntos.
    Este es el ÚNICO caso con cuadrícula: muy suave, solo horizontal, con números en el eje y sin
    repetir valores sobre los datos."""
    x = np.arange(12)
    a = np.array([12400, 11800, 13900, 15100, 16800, 17900, 18300, 17600, 15900, 14800, 13600, 14200])
    b = np.array([12600, 12100, 12800, 13700, 14900, 15200, 15800, 15400, 14600, 13900, 12900, 13500])
    fig, ax = plt.subplots(figsize=tamano(0.9, 2.8))
    ax.plot(x, b, color=GRIS, ls="--")
    ax.plot(x, a, color=AZUL)
    rotulo_final(ax, x, a, "este año", AZUL, dy=4)
    rotulo_final(ax, x, b, "año anterior", TXT2, dy=-4)
    ax.set_title("Las visitas superan al año anterior desde marzo")
    ax.set_xticks(x, MESES)
    ax.tick_params(axis="x", length=0)
    ax.set_xlim(-0.4, 13.0)
    ax.set_ylim(10000, 19500)
    ax.set_yticks([10000, 13000, 16000, 19000])
    ax.set_ylabel("visitas por mes")
    formato_numeros(ax, "y")
    rejilla(ax, "y")
    guardar(fig, "valores_con_rejilla")


# ------------------------------------------------------------------ 9. diagrama de un proceso
def fig_diagrama_proceso():
    """Úsala para un proceso o las partes de un sistema. Claves: de izquierda a derecha, cajas del
    mismo tamaño y alineadas, flechas de borde a borde, un color por tipo de paso y una línea de texto
    corta bajo cada caja."""
    pasos = [("Solicitud", "llega el pedido", AZUL, "#eef3fb"), ("Revisión", "se validan datos", AZUL, "#eef3fb"),
             ("Decisión", "se aprueba o no", NARANJO, "#fff3e8"), ("Entrega", "se informa", AZUL, "#eef3fb")]
    fig, ax = plt.subplots(figsize=tamano(0.95, 1.35))
    ax.axis("off")
    for i, (nombre, detalle, color, fondo) in enumerate(pasos):
        x = i * 2.2
        caja(ax, x, 0, 1.5, 0.66, nombre, color=color, fondo=fondo, tam=9.5)
        ax.text(x, -0.62, detalle, ha="center", va="center", fontsize=8.5, color=TXT2)
        if i:
            flecha(ax, (x - 2.2 + 0.78, 0), (x - 0.78, 0))
    ax.set_xlim(-0.85, 7.45)
    ax.set_ylim(-0.85, 0.75)
    ax.set_title("Cada solicitud pasa por cuatro etapas")
    guardar(fig, "diagrama_proceso")


# ------------------------------------------------------------------ 10. grupos de puntos
def fig_dispersion_grupos():
    """Úsala para mostrar grupos o la relación entre dos medidas. Claves: el nombre de cada grupo
    escrito junto a él, en su color y fuera de la nube, sin leyenda, y sin números si no se leen."""
    rng = np.random.default_rng(3)
    grupos = [((-2.0, 1.0), AZUL, "grupo A", (-4.4, 2.3)), ((2.0, 1.4), NARANJO, "grupo B", (3.0, 2.85)),
              ((0.2, -2.0), AGUA, "grupo C", (2.2, -2.9))]
    puntos = [rng.normal(c, 0.6, (55, 2)) for c, *_ in grupos]
    fig, axs = plt.subplots(1, 2, figsize=tamano(0.98, 2.6))
    for p, (_, color, nombre, donde) in zip(puntos, grupos):
        axs[0].scatter(*p.T, s=11, color=color, linewidth=0)
        axs[0].text(*donde, nombre, color=color, fontsize=9, fontweight="bold")
    axs[1].scatter(*np.vstack(puntos).T, s=11, color=GRIS, linewidth=0)
    for ax, t in zip(axs, ["Con la respuesta conocida", "Solo las medidas"]):
        ax.set_title(t, fontsize=10)
        ax.set_xlim(-4.6, 4.6)
        ax.set_ylim(-3.6, 3.4)
        ax.set_xlabel("variable 1")
        ax.set_ylabel("variable 2")
        ax.set_xticks([])
        ax.set_yticks([])
    fig.tight_layout(w_pad=2)
    guardar(fig, "dispersion_grupos")


def main():
    for f in [fig_curvas_comparadas, fig_paneles_regiones, fig_tres_pasos, fig_umbral, fig_pasos_algoritmo,
              fig_barras_ordenadas, fig_serie_destacada, fig_valores_con_rejilla, fig_diagrama_proceso,
              fig_dispersion_grupos]:
        f()


if __name__ == "__main__":
    main()
