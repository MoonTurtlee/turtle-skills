<div align="center">

# story-report

*Informes en PDF que se leen como un relato*

<img src="assets/ejemplo/vista_previa.png" width="100%" alt="Páginas de un informe de ejemplo">

[Qué incluye](#qué-incluye) • [Galería](#galería) • [Instalación](#instalación) • [Uso](#uso) • [Contenido](#contenido)

</div>

Escribe un informe en PDF con LaTeX sobre cualquier tema, como un análisis de datos, un informe técnico, una guía o unos apuntes para estudiar. Cada sección parte de una pregunta, avanza con una figura que se presenta y se lee en el texto, y llega a una respuesta.

## Qué incluye

<table>
<tr>
<td width="22%"><b>📄 Formato</b></td>
<td>Hoja carta en Times, con encabezado y pie, portada con resumen e índice, secciones numeradas que empiezan en página nueva y figuras y tablas numeradas. Ninguna idea queda partida entre dos páginas.</td>
</tr>
<tr>
<td><b>📊 Gráficos</b></td>
<td>Siguen los principios de <i>Storytelling with Data</i> (Cole Nussbaumer Knaflic, 2015). Gris para el contexto y un solo color para lo importante, rótulos junto a los datos, cuadrícula solo cuando hace falta leer valores y ningún texto cruzado por las curvas.</td>
</tr>
<tr>
<td><b>🔍 Revisión automática</b></td>
<td>Un script compila el documento y revisa lo que se puede medir, como el texto cruzado por líneas, las leyendas sobre los datos, las cuadrículas sin valores, los ejes sin nombre, los párrafos sueltos y la puntuación. Cada figura queda guardada con sus problemas enmarcados en rojo.</td>
</tr>
</table>

## Galería

<table>
<tr>
<th>Figuras modelo</th>
<th>Antes y después de la revisión</th>
</tr>
<tr>
<td valign="top"><img src="assets/galeria/galeria_1.png" alt="Figuras modelo de la galería"></td>
<td valign="top"><img src="assets/galeria/antes_despues.png" alt="Una figura antes y después de la revisión"></td>
</tr>
</table>

<details>
<summary><kbd> 🖼️ Más figuras modelo </kbd></summary>
<br>

<img src="assets/galeria/galeria_2.png" width="50%" alt="Más figuras modelo de la galería">

</details>

## Instalación

<details>
<summary><kbd> ✨ Prompt de instalación </kbd></summary>
<br>

```text
Instala desde https://github.com/MoonTurtlee/turtle-skills la skill story-report,
siguiendo el README del repositorio y el de la skill.
```

</details>

<details>
<summary><kbd> 📦 Requisitos </kbd></summary>
<br>

- XeLaTeX, latexmk y las utilidades de poppler (`pdftoppm`, `pdftotext`).
- Las fuentes Liberation y TeX Gyre Termes Math.
- Python 3 con matplotlib y numpy. Pillow es opcional.

**Fedora**

```bash
sudo dnf install texlive-xetex latexmk texlive-babel-spanish texlive-unicode-math \
    texlive-titlesec texlive-needspace texlive-enumitem texlive-tex-gyre-math \
    liberation-serif-fonts liberation-sans-fonts poppler-utils python3-matplotlib python3-numpy
```

**Comprobación**

```bash
python3 scripts/construir.py --comprobar
```

</details>

La instalación manual está en el [README del repositorio](../../README.md#instalación).

## Uso

```text
/story-report Hazme un informe para el comité con los datos de ventas.csv y las notas de notas.md
```

El agente crea una carpeta para el informe, escribe las secciones y las figuras, compila, revisa las páginas y entrega el PDF junto con las decisiones que tomó sin consultar.

## Contenido

```text
story-report/
├── SKILL.md              Instrucciones principales
├── references/           Guías de redacción, narración, formato y figuras
├── assets/plantilla/     Plantilla del informe que copia crear.py
├── assets/galeria/       Figuras modelo con su código
├── assets/ejemplo/       Sección y páginas de un informe de ejemplo
└── scripts/              crear.py, construir.py y revisar_figuras.py
```
