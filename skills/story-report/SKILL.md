---
name: story-report
description: >-
  Escribe un informe en PDF con LaTeX que se lee como un relato claro, sobre cualquier tema, como análisis de
  datos, informe técnico o de resultados, propuesta, guía, apuntes o libro para aprender. Formato carta en
  Times con encabezado y pie, portada con resumen e índice, secciones numeradas, gráficos limpios y cuidados al
  estilo de «Storytelling with Data», ideas que no se parten entre páginas y baja carga cognitiva. Usar siempre que se pida un informe, reporte, apuntes o
  documento explicativo en PDF, aunque no se nombre la skill, y para corregir o ampliar un documento hecho con
  ella. Trabaja de principio a fin sin pedir confirmaciones.
compatibility: XeLaTeX, latexmk, poppler-utils, fuentes Liberation, TeX Gyre Termes Math y Python con matplotlib y numpy.
---

# Story report

Produce un PDF que se lee como un relato. Cada sección parte de una pregunta o un problema, avanza con figuras, llega a una respuesta y nunca deja una idea repartida en dos páginas. Sirve para cualquier tema. El formato ya está programado, así que el trabajo está en entender el material, escribir con claridad y revisar las páginas una por una.

En esta guía, `SKILL` es la carpeta donde está este archivo.

**Antes de empezar, abrir estas imágenes.** El tema que muestran no importa, sí la calidad.

- `SKILL/assets/ejemplo/paginas_modelo.png`, el formato de página al que hay que llegar.
- `SKILL/assets/galeria/galeria_1.png` y `galeria_2.png`, figuras modelo con su código en `galeria.py`.
- `SKILL/assets/galeria/antes_despues.png`, dos errores frecuentes y cómo se corrigen.

## Las figuras son lo más importante

Un informe con buen texto y figuras descuidadas está mal hecho. Cada figura se ve limpia, se entiende en segundos y no tiene detalles sin cuidar.

- **Copiar antes que inventar.** Tomar la figura más parecida de la galería y adaptarla.
- **Sin cuadrícula** por defecto. Solo cuando el lector necesita leer valores de un eje con números.
- **Ningún texto toca una línea, un punto ni otro texto.**
- **Toda cantidad dice qué es y en qué unidad**, aunque el eje no se dibuje.
- **Color con intención.** Gris para el contexto y un color fuerte para lo que importa.
- **Cero errores del revisor de figuras y cada PNG de `qa/figuras/` mirado en grande.**

## Trabajar sin intervención hasta terminar

El documento se entrega terminado. No se pide aprobación del esquema, de una muestra ni de decisiones de redacción o formato.

**El trabajo termina solo cuando existe el PDF, `construir.py` da 0 errores y las páginas se revisaron.** Leer el material o comprobar las herramientas es apenas el comienzo, así que no se entrega una respuesta final antes. Si un comando falla, se lee el mensaje, se corrige y se sigue. Las rutas se copian tal cual, sin reescribirlas.

- Lo que no venga en el pedido se deduce del material, con los valores de la tabla siguiente.
- Nunca se inventa una persona, una institución, una cifra ni una fuente. Si el material no alcanza para afirmar algo, se omite o se dice que el material no lo informa.
- Las decisiones que el usuario podría querer cambiar se listan al entregar.
- Solo hay dos motivos para detenerse, que son no tener ni tema ni material, o que falte una herramienta que exige permisos de administrador.

| Dato | Si no se indica |
|---|---|
| Código del encabezado | Sigla o nombre corto del proyecto u organización del material |
| Título corto | De 2 a 5 palabras del título |
| Año y fecha | Los de hoy |
| Subtítulo | La pregunta que responde el documento, dicha como frase |
| Línea de autores | Los autores si se conocen. Si no, el propósito, como «Informe para …» |
| Pie izquierdo | Tipo de documento y tema |
| Pie derecho | Institución y lugar si el material los da. Si no, nombre del proyecto y año |

## Reglas que no se negocian

1. **Formato.** Se parte de la plantilla y no se cambia el preámbulo.
2. **Páginas.** Una idea completa queda en una sola página. El espacio en blanco es preferible a un párrafo suelto. Nunca se achica nada para que quepa.
3. **Forma pareja.** Todas las secciones se narran igual, en prosa. Sin subtítulos improvisados, recuadros ni listas o tablas para explicar un razonamiento.
4. **Redacción.** Las reglas de `references/redaccion.md`. Las que más se incumplen son los dos puntos para explicar, el punto y coma, las rayas y los contrastes «en vez de».
5. **Claridad.** Baja carga cognitiva sin infantilizar. Oraciones unidas con conectores, términos precisos y explicados para quien va a leer.
6. **Verdad.** Toda cifra sale del material o se calcula a partir de él. Toda cita está verificada.
7. **Figuras.** Cada idea o hallazgo principal se muestra con una figura impecable, presentada antes y leída después. Un informe solo de texto no cumple el formato.
8. **Revisión.** No se declara terminado sin `construir.py` con 0 errores y sin haber mirado todas las páginas.

## Flujo de trabajo

### 1. Leer las guías, el pedido y el material

Leer completos `references/redaccion.md`, `references/narracion.md`, `references/figuras.md` y `assets/ejemplo/seccion_completa.tex`, y abrir las imágenes de la galería. Sin ellos el documento sale como un texto corriente, sin el estilo de este formato.

Leer **todo** el material antes de escribir. Decidir quién va a leer, qué pregunta responde el documento y de qué tipo es (explicar o analizar, ver `references/narracion.md`). Comprobar en el material qué temas entran, sin suponer.

### 2. Comprobar herramientas y crear la carpeta

```bash
python3 SKILL/scripts/construir.py --comprobar            # agregar --python RUTA si matplotlib está en un entorno
python3 SKILL/scripts/crear.py CARPETA --codigo "…" --titulo-corto "…" --anio 2026 \
    --titulo "…" --subtitulo "…" --linea "…" --fecha "…" \
    --pie-izq "…" "…" --pie-der "…" "…"
```

Si solo faltan `matplotlib` o `numpy`, crear un entorno dentro de la carpeta del informe (`python3 -m venv CARPETA/.venv && CARPETA/.venv/bin/pip install matplotlib numpy`) y pasarlo con `--python`. Si `CARPETA` queda dentro de un repositorio Git ajeno, agregarla a `.git/info/exclude` y no hacer commit.

### 3. Calcular y armar el esquema

Si hay datos, escribir `CARPETA/calculos.py`, que lee los archivos e imprime **todas** las cifras que usará el texto (totales, promedios, variaciones, máximos). Ninguna cifra se calcula de cabeza. Antes de atribuir un cambio a una causa, comprobar en los datos las otras explicaciones posibles, como la época del año, un cambio de precio o de método de medición.

Para cada sección anotar la pregunta o el problema del que parte, los apartados en orden de dependencia y la figura que muestra cada idea.

### 4. Escribir la primera sección como patrón

Escribir una sección de tema con sus figuras, construirla, mirar sus páginas, revisarla con la lista de `narracion.md` y corregirla hasta que pase. Esa sección es el patrón de las demás.

### 5. Escribir el resto, sección por sección

- Archivos en `secciones/` con nombres que fijan el orden (`s02_…`, `s03_…`). Introducción `s01`, conclusión `s90`, anexo `s91`, referencias `s92`. Borrar los archivos de la plantilla que no se usen, como el anexo sin contenido o las referencias sin fuentes.
- Cada figura es una función `fig_…` en `figuras.py`, adaptada desde la más parecida de `assets/galeria/galeria.py`. Borrar las funciones de ejemplo.
- Después de construir, abrir el PNG de cada figura en `qa/figuras/`. Los problemas que mide el revisor aparecen enmarcados en rojo. Corregir y volver a construir hasta que quede impecable.
- Construir y corregir después de cada sección, sin acumular errores.
- Escribir al final la introducción, el resumen de la portada, la conclusión y el anexo, cuando ya se sabe qué contienen.

```bash
python3 SKILL/scripts/construir.py CARPETA --salida nombre_del_documento.pdf
```

El PDF de `--salida` queda dentro de `CARPETA`. Mientras falten secciones, el script las reporta como errores. Es la lista de lo pendiente, así que se sigue escribiendo.

Leer `references/formato.md` para las tablas, las trampas de LaTeX y cómo arreglar cada mensaje.

### 6. Revisar las páginas

Con el texto ya completo:

1. Llevar los errores a 0.
2. Revisar cada aviso. Se corrige o se puede explicar por qué está bien.
3. **Abrir y mirar todas las imágenes** que lista el script (`qa/hoja-*.png`), y en grande las páginas dudosas (`qa/pagina-NN.png`). Buscar párrafos sueltos, títulos al final de una página, rótulos superpuestos en las figuras, texto cortado y letra ilegible.
4. Ajustar los `\newpage` de adelante hacia atrás en el orden de las páginas, construyendo después de cada cambio.

Si no se pueden ver imágenes, decirlo al entregar y no afirmar que las páginas se revisaron.

### 7. Leer el texto como el lector

Releer cada sección completa como alguien que no sabe del tema y reescribir lo que obligue a releer. Después comparar cada cifra del texto y de las figuras con la salida de `calculos.py`, y cada afirmación con el material.

### 8. Entregar

Dar la ruta del PDF, el número de páginas, qué secciones tiene, las decisiones tomadas sin consultar y lo que quede sin verificar. Sin repetir el contenido del documento.

## Cuando el usuario pide una corrección

1. Respaldar antes las secciones y el PDF (`mkdir -p CARPETA/respaldos && cp -r CARPETA/secciones CARPETA/respaldos/secciones_FECHA`). Los respaldos van dentro de la carpeta del informe, no en carpetas temporales.
2. Cambiar **solo lo que pidió**. «No entiendo esta parte» significa reescribir esa parte, con la misma forma que el resto.
3. Si dice que algo «está de más», se elimina. No se reemplaza por otro adorno.
4. Si pide arreglar otras partes con el mismo problema, cambiar solo los pasajes que lo tienen y conservar las oraciones que funcionan. Una reescritura amplia que cambia el estilo empeora el documento.
5. Si pide volver a una versión anterior, restaurar desde el respaldo y comparar el PDF para confirmar qué versión quedó.
6. Volver a construir, revisar que las páginas siguientes no se hayan desordenado y mostrar en la respuesta el antes y el después de lo que cambió.

## Lista final

- [ ] `construir.py` con 0 errores y cada aviso revisado.
- [ ] Portada, resumen e índice en la página 1.
- [ ] Ninguna idea partida ni párrafo suelto que se pueda evitar.
- [ ] Cada figura presentada y leída en el texto.
- [ ] Cada figura sin errores del revisor y mirada en grande. Sin cuadrículas inútiles, textos cruzados ni leyendas sobre datos.
- [ ] Cada figura se entiende en cinco segundos y su título dice la conclusión.
- [ ] Cada cifra coincide con los datos y cada término está explicado.
- [ ] Toda cita verificada y en las referencias. Sin fuentes, no hay sección de referencias.
- [ ] Todas las secciones con la misma forma.
- [ ] El documento responde la pregunta del pedido.

## Archivos de la skill

| Ruta | Para qué |
|---|---|
| `references/redaccion.md` | Reglas de redacción y ejemplos |
| `references/narracion.md` | Estructura del documento y de cada sección |
| `references/formato.md` | Formato, saltos de página, tablas, LaTeX y mensajes del revisor |
| `references/figuras.md` | Cómo diseñar figuras limpias, con reglas para cuadrícula, ejes, rótulos y color |
| `assets/galeria/` | Figuras modelo, su código y la comparación antes y después |
| `assets/plantilla/` | Plantilla que copia `crear.py` |
| `assets/ejemplo/` | Sección de ejemplo e imagen de páginas modelo |
| `scripts/crear.py`, `scripts/construir.py` | Crear la carpeta, construir y revisar |
| `scripts/revisar_figuras.py` | Mide los problemas de cada figura (lo usa `construir.py`) |
