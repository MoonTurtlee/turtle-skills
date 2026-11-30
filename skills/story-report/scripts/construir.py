#!/usr/bin/env python3
"""Genera las figuras, compila el informe y revisa el resultado.

Uso:
  python3 construir.py CARPETA [--salida informe.pdf] [--python RUTA_PYTHON]
  python3 construir.py CARPETA --solo-verificar     # revisa sin generar ni compilar
  python3 construir.py --comprobar                  # revisa que estén las herramientas

ERRORES: hay que corregirlos antes de entregar.
AVISOS:  hay que revisar cada uno; se corrige o se explica por qué está bien.
Las páginas quedan como imágenes en CARPETA/qa/ para revisarlas a ojo.
Solo usa la biblioteca estándar (Pillow es opcional, para las hojas de contacto).
"""
import argparse
import glob
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

errores, avisos = [], []


def correr(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace", **kw)


def leer(ruta):
    with open(ruta, encoding="utf-8", errors="replace") as f:
        return f.read()


# ------------------------------------------------------------------ herramientas
def comprobar(python):
    faltan = []
    for b in ["xelatex", "latexmk", "pdftoppm", "pdftotext", "fc-list", "kpsewhich"]:
        if not shutil.which(b):
            faltan.append(f"programa {b}")
    if shutil.which("fc-list"):
        fuentes = correr(["fc-list", ":", "family"]).stdout
        for f in ["Liberation Serif", "Liberation Sans"]:
            if f not in fuentes:
                faltan.append(f"fuente {f}")
    if shutil.which("kpsewhich"):
        for a in ["spanish.ldf", "fontspec.sty", "unicode-math.sty", "titlesec.sty", "needspace.sty",
                  "fancyhdr.sty", "enumitem.sty", "booktabs.sty", "caption.sty", "colortbl.sty",
                  "hyperref.sty", "geometry.sty", "texgyretermes-math.otf"]:
            if correr(["kpsewhich", a]).returncode != 0:
                faltan.append(f"archivo de TeX {a}")
    if correr([python, "-c", "import matplotlib, numpy"]).returncode != 0:
        faltan.append(f"matplotlib y numpy en {python} (probar --python con un entorno que los tenga)")
    if faltan:
        print("Faltan estas herramientas:")
        for f in faltan:
            print("  -", f)
        print("En Fedora: sudo dnf install texlive-xetex latexmk texlive-babel-spanish "
              "texlive-unicode-math texlive-titlesec texlive-needspace texlive-enumitem "
              "texlive-tex-gyre-math liberation-serif-fonts liberation-sans-fonts poppler-utils")
        print("En otras distribuciones, instalar los paquetes equivalentes.")
        return False
    print("Todas las herramientas están disponibles.")
    return True


# ------------------------------------------------------------------ construcción
def generar_lista_de_secciones(carpeta, principal):
    if "\\input{secciones_auto}" not in leer(os.path.join(carpeta, principal)):
        return
    nombres = sorted(glob.glob(os.path.join(carpeta, "secciones", "*.tex")))
    with open(os.path.join(carpeta, "secciones_auto.tex"), "w", encoding="utf-8") as f:
        f.write("% Generado por construir.py. No editar.\n")
        for n in nombres:
            f.write("\\newpage\n\\input{secciones/%s}\n" % os.path.splitext(os.path.basename(n))[0])


def construir(carpeta, principal, python):
    generar_lista_de_secciones(carpeta, principal)
    if os.path.exists(os.path.join(carpeta, "figuras.py")):
        # Las figuras se generan a través del revisor, que mide los problemas de cada una antes de guardarla.
        revisor = os.path.join(os.path.dirname(os.path.abspath(__file__)), "revisar_figuras.py")
        os.makedirs(os.path.join(carpeta, "qa"), exist_ok=True)
        r = correr([python, revisor, "figuras.py", "--json", os.path.join(carpeta, "qa", "figuras.json"),
                    "--previas", os.path.join(carpeta, "qa", "figuras")], cwd=carpeta)
        if r.returncode != 0:
            errores.append("figuras.py falló:\n" + r.stderr[-2000:])
            return False
    r = correr(["latexmk", "-xelatex", "-interaction=nonstopmode", "-halt-on-error",
                "-file-line-error", "-g", principal], cwd=carpeta)
    if r.returncode != 0:
        log = os.path.join(carpeta, os.path.splitext(principal)[0] + ".log")
        lineas = leer(log).splitlines() if os.path.exists(log) else r.stdout.splitlines()
        marcas = [i for i, l in enumerate(lineas) if l.startswith("!") or re.match(r"^\S+\.tex:\d+:", l)]
        detalle = "\n".join(lineas[marcas[0]:marcas[0] + 8]) if marcas else "\n".join(lineas[-30:])
        errores.append("LaTeX no compiló:\n" + detalle)
        return False
    return True


# ------------------------------------------------------------------ revisión del log
def revisar_log(carpeta, principal):
    ruta = os.path.join(carpeta, os.path.splitext(principal)[0] + ".log")
    if not os.path.exists(ruta):
        avisos.append("No hay archivo .log; no se revisaron desbordes.")
        return
    log = leer(ruta)
    for m in re.finditer(r"Overfull \\vbox \(([\d.]+)pt too high\)", log):
        errores.append(f"Contenido que se sale de la página ({float(m.group(1)):.0f} pt). Un bloque es más "
                       "alto que una página: dividirlo en dos bloques o quitar bloque en las listas largas.")
    for m in re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\)[^\n]*?(lines? [\d-]+)?", log):
        if float(m.group(1)) > 1:
            avisos.append(f"Algo se sale del margen derecho ({float(m.group(1)):.0f} pt, {m.group(2) or 'ver log'}). "
                          "Dividir la fórmula o usar columnas R{} en la tabla.")
    if re.search(r"There were undefined references|Reference `[^']+' on page \d+ undefined", log):
        errores.append("Hay referencias sin definir (\\ref a una figura que no existe o mal escrita).")
    faltan = sorted(set(re.findall(r"Missing character: There is no (.) ", log)))
    if faltan:
        errores.append("Caracteres que la fuente no tiene: " + " ".join(faltan))


# ------------------------------------------------------------------ revisión de las figuras
def revisar_resultados_figuras(carpeta, principal):
    ruta = os.path.join(carpeta, "qa", "figuras.json")
    if not os.path.exists(ruta):
        return
    datos = json.loads(leer(ruta))
    usadas = {}
    for tex in glob.glob(os.path.join(carpeta, "secciones", "*.tex")) + [os.path.join(carpeta, principal)]:
        for nombre, fraccion in re.findall(r"\\fig\{([^}#]+)\}\{([\d.]+)\}", re.sub(r"(?<!\\)%.*", "", leer(tex))):
            usadas[nombre] = float(fraccion)
    for nombre, res in datos.items():
        if usadas and nombre not in usadas:
            continue
        ver = f" (ver qa/figuras/{nombre}.png)"
        errores.extend(f"Figura «{nombre}»: {m}{ver}" for m in res["errores"])
        avisos.extend(f"Figura «{nombre}»: {m}{ver}" for m in res["avisos"])
        ancho = res.get("ancho_pulgadas")
        if ancho and nombre in usadas:
            escala = 6.5 * usadas[nombre] / ancho
            if escala < 0.85 or escala > 1.25:
                avisos.append(f"Figura «{nombre}»: se muestra al {escala:.0%} de su tamaño, así que la letra cambia. "
                              f"Usar figsize=tamano({usadas[nombre]:g}, alto) en figuras.py.")


# ------------------------------------------------------------------ revisión del texto
def limpiar(tex):
    """Deja solo la prosa: sin comentarios ni matemática. Conserva el número de línea."""
    tex = re.sub(r"(?<!\\)%.*", "", tex)
    salto = lambda m, marca: marca + "\n" * m.group(0).count("\n")
    tex = re.sub(r"\\\[.*?\\\]", lambda m: salto(m, "⟨FORMULA⟩"), tex, flags=re.S)
    tex = re.sub(r"\\begin\{(equation|align|gather)\*?\}.*?\\end\{\1\*?\}",
                 lambda m: salto(m, "⟨FORMULA⟩"), tex, flags=re.S)
    tex = re.sub(r"(?<!\\)\$.*?(?<!\\)\$", lambda m: salto(m, "X"), tex, flags=re.S)
    tex = re.sub(r"\\(begin|end)\{bloque\}", "", tex)
    tex = re.sub(r"\b(\w)\(([^()\n]{0,15});([^()\n]{0,15})\)", r"\1(\2,\3)", tex)  # notación f(x; b)
    tex = re.sub(r"\\begin\{(itemize|enumerate|tabular)\}(\{[^\n]*\})?", "⟨LISTA⟩", tex)
    tex = re.sub(r"\\(label|ref|includegraphics|url|input)(\[[^\]]*\])?\{[^}]*\}", "REF", tex)
    return tex


def linea_de(texto, pos):
    return texto.count("\n", 0, pos) + 1


def revisar_texto(carpeta, principal):
    principal_tex = leer(os.path.join(carpeta, principal))
    archivos = sorted(glob.glob(os.path.join(carpeta, "secciones", "*.tex"))) or [os.path.join(carpeta, principal)]
    todo = principal_tex + "".join(leer(a) for a in archivos)

    for ruta in sorted(set(archivos + [os.path.join(carpeta, principal)])):
        nombre = os.path.relpath(ruta, carpeta)
        crudo = leer(ruta)
        sin_com = re.sub(r"(?<!\\)%.*", "", crudo)
        marcas = sorted(set(re.findall(r"@@[^@\n]{0,60}@@", sin_com)))
        if marcas:
            errores.append(f"{nombre}: quedan {len(marcas)} marcas de la plantilla sin completar, "
                           f"por ejemplo {marcas[0]}")
        if os.path.basename(ruta) == principal:
            continue
        for m in re.finditer(r"\b([Ff]igura|[Tt]abla)s?[ ~]+\d", sin_com):
            errores.append(f"{nombre}:{linea_de(sin_com, m.start())}: número escrito a mano "
                           f"(«{m.group(0)}»). Usar \\ref{{fig:nombre}}.")
        if re.search(r"biblio|referencias", os.path.basename(ruta).lower()):
            continue
        t = limpiar(crudo)
        for m in re.finditer(r"(?<!\\);", t):
            errores.append(f"{nombre}:{linea_de(t, m.start())}: punto y coma. Usar punto o un conector.")
        for m in re.finditer(r"—|---|\s–\s", t):
            errores.append(f"{nombre}:{linea_de(t, m.start())}: raya para un inciso. Usar comas.")
        for m in re.finditer(r":", t):
            antes = t[max(0, m.start() - 70):m.start()]
            despues = t[m.end():m.end() + 80].lstrip()
            if despues.startswith("⟨LISTA⟩") or re.search(r"\b(Donde|Fuente)\s*$", antes):
                continue
            if re.search(r"\\item[^\n]*\\textbf\{[^}]*\}\s*$", antes) or re.search(r"\{(fig|tab|sec)$", antes):
                continue
            if t[m.end():m.end() + 2].startswith("//"):
                continue
            avisos.append(f"{nombre}:{linea_de(t, m.start())}: dos puntos fuera de una enumeración "
                          f"(«…{antes[-35:].strip()}:»). Usar un conector o una oración nueva.")
        for patron, motivo in [(r"\ben (vez|lugar) de\b", "contraste «en vez de»"),
                               (r"\bsino\b", "contraste con «sino»"),
                               (r",\s+y no\s", "contraste con «y no»")]:
            for m in re.finditer(patron, t, flags=re.I):
                avisos.append(f"{nombre}:{linea_de(t, m.start())}: {motivo}. Formular en positivo.")
        posicion = 0
        for parrafo in re.split(r"(\n\s*\n)", t):
            palabras = len(re.sub(r"\\[a-zA-Z]+\*?|[{}⟨⟩]", " ", parrafo).split())
            if palabras > 130 and "\\item" not in parrafo:
                avisos.append(f"{nombre}:{linea_de(t, posicion)}: párrafo de {palabras} palabras. "
                              "Dividirlo en dos ideas.")
            posicion += len(parrafo)
        if len(re.findall(r"\\subsection\{", re.sub(r"(?<!\\)%.*", "", crudo))) == 1:
            avisos.append(f"{nombre}: la sección tiene un solo apartado. Escribir el texto directo bajo la sección "
                          "o separarlo en dos o más apartados.")
        for m in re.finditer(r"\\subsubsection\*", crudo):
            if "anexo" not in os.path.basename(ruta).lower():
                avisos.append(f"{nombre}:{linea_de(crudo, m.start())}: subtítulo sin número. Las secciones "
                              "se narran solo con \\section y \\subsection.")

    for ruta in archivos:
        nombre = os.path.relpath(ruta, carpeta)
        tex = re.sub(r"(?<!\\)%.*", "", leer(ruta))
        bloques = list(re.finditer(r"\\begin\{bloque\}.*?\\end\{bloque\}", tex, flags=re.S))
        for f in re.finditer(r"\\fig\{([^}#]+)\}\{[^}]*\}\{[^\n]*\}", tex):
            dentro = [b for b in bloques if b.start() < f.start() < b.end()]
            if not dentro:
                avisos.append(f"{nombre}: la figura «{f.group(1)}» está fuera de un bloque, así que el texto que "
                              "la presenta o la lee puede quedar en otra página.")
                continue
            resto = dentro[0].group(0).replace(f.group(0), " ")
            if len(re.findall(r"[a-záéíóúñ]{2,}", re.sub(r"\\\w+(\{[^}]*\})?", " ", resto))) < 15:
                avisos.append(f"{nombre}: la figura «{f.group(1)}» no tiene texto que la lea en su bloque. "
                              "Después de la figura va qué se observa en ella.")


def revisar_contenido(carpeta, principal):
    """Lo que define al formato: figuras que cuentan la historia y un resumen suficiente."""
    sin_com = lambda r: re.sub(r"(?<!\\)%.*", "", leer(r))
    archivos = sorted(glob.glob(os.path.join(carpeta, "secciones", "*.tex")))
    if not archivos:
        return
    if not any("\\fig{" in sin_com(a) for a in archivos):
        errores.append("El documento no tiene ninguna figura. Este formato se narra con figuras: cada idea o "
                       "hallazgo principal se muestra con \\fig y se lee en el texto (ver references/figuras.md).")
    for ruta in archivos:
        nombre = os.path.basename(ruta)
        texto = sin_com(ruta)
        de_cierre = re.match(r"s(01|9\d)_", nombre) or re.search(
            r"\\section\{(Introducción|Conclusión|Anexo|Referencias|Bibliografía)", texto)
        if not de_cierre and "\\fig{" not in texto and "\\begin{tabular}" not in texto:
            avisos.append(f"secciones/{nombre}: sección sin figura ni tabla. Mostrar su idea principal con una figura, "
                          "o explicar al entregar por qué no la necesita.")
    m = re.search(r"\{\\small\\itshape\s(.*?)\\par\}", sin_com(os.path.join(carpeta, principal)), flags=re.S)
    if m and "@@" not in m.group(1):
        palabras = len(m.group(1).split())
        if not 100 <= palabras <= 170:
            avisos.append(f"El resumen tiene {palabras} palabras y debe tener de 100 a 170. Decir la pregunta, el "
                          "material, el recorrido y, en un análisis, el resultado principal con su cifra.")


# ------------------------------------------------------------------ revisión de las páginas
def es_titulo(linea):
    """Título de sección (17 pt) o de subsección (13 pt, pegado al margen). Distingue listas numeradas."""
    texto, x0, alto = linea
    if re.match(r"^\d{1,2}\.\d{1,2}(\.\d{1,2})?\s+\S", texto):
        return x0 < 74 and alto > 11.2
    return bool(re.match(r"^\d{1,2}\.\s+\S", texto)) and alto > 14


def lineas_por_pagina(pdf):
    """Líneas del cuerpo (sin encabezado ni pie) de cada página, de arriba hacia abajo."""
    salida = correr(["pdftotext", "-bbox", pdf, "-"]).stdout
    paginas = []
    for pagina in re.findall(r"<page [^>]*>(.*?)</page>", salida, flags=re.S):
        palabras = [(float(y0), float(x0), float(y1) - float(y0), html.unescape(w)) for x0, y0, y1, w in
                    re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)">([^<]*)</word>',
                               pagina)]
        cuerpo = sorted(p for p in palabras if 70 < p[0] < 712)
        lineas = []
        for y, x, alto, w in cuerpo:
            if lineas and abs(y - lineas[-1][0]) < 4:
                lineas[-1][1].append((x, alto, w))
            else:
                lineas.append((y, [(x, alto, w)]))
        salida_pagina = []
        for _, ws in lineas:
            ws.sort()
            salida_pagina.append((" ".join(w for _, _, w in ws), ws[0][0], ws[0][1]))
        paginas.append(salida_pagina)
    return paginas


def llenado_por_pagina(pdf):
    """Fracción de la altura útil ocupada en cada página, medida sobre la imagen."""
    res = []
    with tempfile.TemporaryDirectory() as d:
        correr(["pdftoppm", "-gray", "-r", "40", pdf, os.path.join(d, "p")])
        for ruta in sorted(glob.glob(os.path.join(d, "p*.pgm"))):
            with open(ruta, "rb") as f:
                datos = f.read()
            m = re.match(rb"P5\s+(\d+)\s+(\d+)\s+(\d+)\s", datos)
            ancho, alto = int(m.group(1)), int(m.group(2))
            px = datos[m.end():]
            arriba, abajo = int(1.03 * 40), alto - int(1.17 * 40)
            ultima = arriba
            for y in range(arriba, abajo):
                if min(px[y * ancho:(y + 1) * ancho]) < 200:
                    ultima = y
            res.append((ultima - arriba) / (abajo - arriba))
    return res


def revisar_paginas(pdf):
    lineas = lineas_por_pagina(pdf)
    llenado = llenado_por_pagina(pdf)
    for i, (ls, ll) in enumerate(zip(lineas, llenado), start=1):
        if i == 1:
            if len(lineas) > 1 and lineas[1] and not es_titulo(lineas[1][0]):
                errores.append("La portada (resumen e índice) no cabe en la página 1. Acortar el resumen.")
            continue
        if not ls:
            avisos.append(f"Página {i}: está vacía o solo tiene dibujos sin texto. Revisar a ojo.")
            continue
        if es_titulo(ls[-1]):
            errores.append(f"Página {i}: termina con un título sin su texto («{ls[-1][0][:50]}»). "
                           "Poner \\newpage antes de ese título.")
        if ll < 0.33 and not es_titulo(ls[0]):
            avisos.append(f"Página {i}: poco contenido ({ll:.0%}) que viene de la página anterior (empieza con "
                          f"«{ls[0][0][:45]}»). Mirar la imagen. Si es un párrafo o un bloque suelto, poner "
                          "\\newpage antes del apartado que lo produce, para que se lea completo en la página "
                          "siguiente. Si son varios párrafos que cierran un apartado y el blanco es "
                          "intencional, está bien.")
    return len(lineas)


def imagenes(pdf, qa):
    os.makedirs(qa, exist_ok=True)
    for v in glob.glob(os.path.join(qa, "pagina-*.png")) + glob.glob(os.path.join(qa, "hoja-*.png")):
        os.remove(v)
    correr(["pdftoppm", "-r", "50", "-png", pdf, os.path.join(qa, "pagina")])
    for ruta in glob.glob(os.path.join(qa, "pagina-*.png")):  # pagina-4.png pasa a pagina-04.png
        n = int(re.search(r"pagina-(\d+)\.png$", ruta).group(1))
        os.replace(ruta, os.path.join(qa, f"pagina-{n:02d}.png"))
    paginas = sorted(glob.glob(os.path.join(qa, "pagina-*.png")), key=lambda r: int(r[:-4].rsplit("-", 1)[1]))
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return paginas
    hojas = []
    for h in range(0, len(paginas), 8):
        grupo = [Image.open(p).convert("RGB") for p in paginas[h:h + 8]]
        w, alto = grupo[0].size
        hoja = Image.new("RGB", (4 * w + 30, 2 * alto + 10), (90, 90, 90))
        dib = ImageDraw.Draw(hoja)
        for k, im in enumerate(grupo):
            x, y = (k % 4) * (w + 10), (k // 4) * (alto + 10)
            hoja.paste(im, (x, y))
            dib.rectangle([x, y, x + 34, y + 14], fill=(200, 40, 40))
            dib.text((x + 4, y + 2), str(h + k + 1), fill="white")
        ruta = os.path.join(qa, f"hoja-{h // 8 + 1:02d}.png")
        hoja.save(ruta)
        hojas.append(ruta)
    return hojas


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("carpeta", nargs="?")
    p.add_argument("--principal", default="informe.tex", help="archivo .tex principal")
    p.add_argument("--salida", help="copiar aquí el PDF final (nombre relativo a CARPETA)")
    p.add_argument("--python", default=sys.executable, help="python con matplotlib para figuras.py")
    p.add_argument("--qa", help="carpeta para las imágenes de revisión (relativa a CARPETA, por defecto qa)")
    p.add_argument("--solo-verificar", action="store_true")
    p.add_argument("--pdf", help="con --solo-verificar, revisar las páginas de este PDF")
    p.add_argument("--comprobar", action="store_true")
    a = p.parse_args()

    python = shutil.which(a.python) or a.python
    if os.path.exists(python):
        python = os.path.abspath(python)  # figuras.py se ejecuta desde la carpeta del informe
    if a.comprobar:
        sys.exit(0 if comprobar(python) else 1)
    if not a.carpeta:
        p.error("falta la carpeta del informe")
    carpeta = os.path.abspath(a.carpeta)
    if not os.path.exists(os.path.join(carpeta, a.principal)):
        sys.exit(f"No existe {a.principal} en {carpeta} (usar --principal)")
    # Las rutas de salida son relativas al informe, para no escribir en la carpeta desde donde se ejecuta.
    if a.salida:
        a.salida = os.path.join(carpeta, a.salida)
    if a.qa:
        a.qa = os.path.join(carpeta, a.qa)

    ok = True if a.solo_verificar else construir(carpeta, a.principal, python)
    pdf = os.path.abspath(a.pdf) if a.pdf else os.path.join(carpeta, os.path.splitext(a.principal)[0] + ".pdf")
    if ok:
        revisar_log(carpeta, a.principal)
    revisar_resultados_figuras(carpeta, a.principal)
    revisar_texto(carpeta, a.principal)
    revisar_contenido(carpeta, a.principal)
    vistas, paginas = [], 0
    if ok and os.path.exists(pdf):
        paginas = revisar_paginas(pdf)
        vistas = imagenes(pdf, os.path.abspath(a.qa) if a.qa else os.path.join(carpeta, "qa"))
        if a.salida and not a.solo_verificar and os.path.abspath(a.salida) != pdf:
            shutil.copy(pdf, a.salida)

    if paginas:
        print(f"PDF: {pdf} ({paginas} páginas)")
        if a.salida and not a.solo_verificar:
            print(f"Copiado a: {os.path.abspath(a.salida)}")
    for titulo, lista in [("ERRORES", errores), ("AVISOS", avisos)]:
        print(f"\n{titulo}: {len(lista)}")
        for x in lista:
            print("  -", x)
    if any("marcas de la plantilla" in e for e in errores):
        print("\nQuedan secciones por escribir. Es normal mientras se trabaja y NO es motivo para detenerse.")
        print("Siguiente paso: completar cada archivo con marcas (o borrar los que no se usen) y volver a construir.")
    if any(e.startswith("Figura «") for e in errores):
        print("\nAbrir las imágenes qa/figuras/NOMBRE.png, que enmarcan en rojo cada problema, y corregir figuras.py.")
    if vistas:
        print("\nMirar cada una de estas imágenes antes de entregar:")
        for v in vistas:
            print("  ", v)
    sys.exit(1 if errores else 0)


if __name__ == "__main__":
    main()
