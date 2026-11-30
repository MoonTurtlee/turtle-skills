#!/usr/bin/env python3
"""Crea la carpeta de un informe nuevo a partir de la plantilla.

Uso:
  python3 crear.py DESTINO --codigo "ACME" --titulo-corto "Informe de ventas" --anio 2026 \\
      --titulo "..." --subtitulo "..." --linea "..." --fecha "3 de marzo de 2026" \\
      --pie-izq "Informe" "Ventas 2025" --pie-der "Nombre de la organización," "Ciudad"

Lo que no se indique queda como @@MARCA@@ y construir.py lo reporta como error.
"""
import argparse
import os
import shutil
import sys

PLANTILLA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "plantilla")


def escapar(t):
    for c in "&%#_$":
        t = t.replace("\\" + c, c).replace(c, "\\" + c)
    return t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("destino")
    for nombre in ["codigo", "titulo-corto", "anio", "titulo", "subtitulo", "linea", "fecha"]:
        p.add_argument("--" + nombre)
    p.add_argument("--pie-izq", nargs=2, metavar=("LINEA1", "LINEA2"))
    p.add_argument("--pie-der", nargs=2, metavar=("LINEA1", "LINEA2"))
    a = p.parse_args()

    if os.path.isdir(a.destino) and os.listdir(a.destino):
        sys.exit(f"La carpeta {a.destino} ya tiene archivos. Elige otra para no sobrescribir nada.")
    shutil.copytree(PLANTILLA, a.destino, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))

    valores = {
        "CODIGO": a.codigo, "TITULO-CORTO": a.titulo_corto, "ANIO": a.anio, "TITULO": a.titulo,
        "SUBTITULO": a.subtitulo, "LINEA": a.linea, "FECHA": a.fecha,
        "PIE-IZQ1": a.pie_izq and a.pie_izq[0], "PIE-IZQ2": a.pie_izq and a.pie_izq[1],
        "PIE-DER1": a.pie_der and a.pie_der[0], "PIE-DER2": a.pie_der and a.pie_der[1],
    }
    ruta = os.path.join(a.destino, "informe.tex")
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    for marca, valor in valores.items():
        if valor:
            texto = texto.replace(f"@@{marca}@@", escapar(valor))
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto)
    print(f"Informe creado en {os.path.abspath(a.destino)}")
    skill = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    print("ANTES DE ESCRIBIR, leer completos estos archivos y abrir las imágenes:")
    for r in ["references/redaccion.md", "references/narracion.md", "references/figuras.md",
              "references/formato.md", "assets/ejemplo/seccion_completa.tex", "assets/ejemplo/paginas_modelo.png",
              "assets/galeria/galeria_1.png", "assets/galeria/galeria_2.png", "assets/galeria/antes_despues.png",
              "assets/galeria/galeria.py"]:
        print("  ", os.path.join(skill, r))
    print("Después, escribir las secciones con sus figuras y el @@RESUMEN@@ de informe.tex.")


if __name__ == "__main__":
    main()
