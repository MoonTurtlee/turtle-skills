# turtle-skills

Skills que escribí para agentes de IA, como Claude Code, Codex y Antigravity. Una skill es una carpeta con instrucciones, plantillas y scripts que el agente lee cuando el pedido lo requiere, de modo que aprende a hacer una tarea completa con un resultado parejo.

Las skills están escritas en español.

| Skill | Qué hace |
|---|---|
| [`story-report`](skills/story-report) | Escribe un informe en PDF que se lee como un relato, con gráficos limpios y baja carga cognitiva |

## story-report

Produce un informe en PDF con LaTeX sobre cualquier tema, como un análisis de datos, un informe técnico, una guía o unos apuntes para estudiar. Cada sección parte de una pregunta, avanza con una figura que se presenta y se lee en el texto, y llega a una respuesta. El agente trabaja de principio a fin sin pedir confirmaciones.

![Páginas de un informe de ejemplo](skills/story-report/assets/ejemplo/paginas_modelo.png)

**Formato.** Hoja carta en Times, con encabezado y pie, portada con resumen e índice, secciones numeradas que empiezan en página nueva y figuras y tablas numeradas. Ninguna idea queda partida entre dos páginas, ya que el formato prefiere dejar un espacio en blanco antes que un párrafo suelto.

**Gráficos.** Siguen los principios de *Storytelling with Data* (Cole Nussbaumer Knaflic, 2015). Usan gris para el contexto y un solo color para lo importante, rotulan junto a los datos, no tienen cuadrícula salvo cuando hace falta leer valores y no tienen texto cruzado por las curvas. La skill trae una galería de diez figuras modelo con su código.

![Galería de figuras modelo](skills/story-report/assets/galeria/galeria_1.png)

**Revisión automática.** Un script compila el documento y revisa lo que se puede medir, como el texto cruzado por líneas, las leyendas sobre los datos, las cuadrículas sin valores, los ejes sin nombre, los párrafos sueltos al pie de una página y la puntuación. Además, guarda cada figura con sus problemas enmarcados en rojo.

![Una figura antes y después de la revisión](skills/story-report/assets/galeria/antes_despues.png)

### Requisitos

- XeLaTeX, latexmk y las utilidades de poppler (`pdftoppm`, `pdftotext`).
- Las fuentes Liberation y TeX Gyre Termes Math.
- Python 3 con matplotlib y numpy. Pillow es opcional.

En Fedora:

```bash
sudo dnf install texlive-xetex latexmk texlive-babel-spanish texlive-unicode-math texlive-titlesec \
    texlive-needspace texlive-enumitem texlive-tex-gyre-math liberation-serif-fonts \
    liberation-sans-fonts poppler-utils python3-matplotlib python3-numpy
```

Para comprobar que esté todo, ejecutar `python3 skills/story-report/scripts/construir.py --comprobar`.

## Instalación

Clonar el repositorio y enlazar cada skill en la carpeta que lee el agente. Con un enlace, las actualizaciones del repositorio llegan solas.

```bash
git clone https://github.com/MoonTurtlee/turtle-skills.git ~/turtle-skills

# Claude Code
mkdir -p ~/.claude/skills && ln -s ~/turtle-skills/skills/story-report ~/.claude/skills/story-report

# Codex y otros agentes que leen ~/.agents/skills
mkdir -p ~/.agents/skills && ln -s ~/turtle-skills/skills/story-report ~/.agents/skills/story-report

# Antigravity (agy)
mkdir -p ~/.gemini/config/skills && ln -s ~/turtle-skills/skills/story-report ~/.gemini/config/skills/story-report
```

## Uso

Escribir `/story-report` seguido del pedido, o simplemente pedir un informe, ya que el agente reconoce cuándo usar la skill.

```text
/story-report Hazme un informe para el comité con los datos de ventas de ventas.csv y las notas de notas.md
```

El agente crea una carpeta para el informe, escribe las secciones y las figuras, compila, revisa las páginas y entrega el PDF junto con las decisiones que tomó sin consultar.

## Estructura

```text
skills/story-report/
├── SKILL.md              Instrucciones principales
├── references/           Guías de redacción, narración, formato y figuras
├── assets/plantilla/     Plantilla del informe que copia crear.py
├── assets/galeria/       Figuras modelo con su código
├── assets/ejemplo/       Sección y páginas de un informe de ejemplo
└── scripts/              crear.py, construir.py y revisar_figuras.py
```
