# Figuras

Las figuras son lo más importante del informe. Deben verse limpias, entenderse en pocos segundos y no tener ni un detalle descuidado. Esta guía resume *Storytelling with Data* (C. Nussbaumer Knaflic, 2015) en reglas que se pueden aplicar, así que no hace falta volver al libro.

**Antes de dibujar, abrir `../assets/galeria/galeria_1.png`, `galeria_2.png` y `antes_despues.png`.** La forma más segura de hacer una buena figura es copiar de `../assets/galeria/galeria.py` la más parecida y adaptarla.

## Cómo se diseña una figura

1. **Escribir el mensaje** en una oración, como «El alza se concentra entre mayo y agosto». Esa oración es el título. Si no se puede escribir, la figura sobra o son dos.
2. **Elegir la forma** con la tabla siguiente.
3. **Dibujar solo los datos**, sin adornos (la plantilla ya parte sin cuadrícula ni líneas superior y derecha).
4. **Quitar** todo lo que se pueda quitar sin perder información. Preguntarse de cada elemento «¿cambia algo si lo borro?».
5. **Dirigir la mirada** con un solo color fuerte o una anotación en lo que importa.
6. **Poner los textos en zonas vacías**, cerca de lo que nombran.
7. **Construir, abrir el PNG** de `qa/figuras/` y mirarlo en grande. Corregir y repetir hasta que no moleste nada.

## Qué forma usar

| Se quiere mostrar | Forma | Modelo |
|---|---|---|
| Uno o dos números | Decirlos en la oración, sin gráfico | |
| Comparar categorías | Barras horizontales ordenadas | `fig_barras_ordenadas` |
| Un cambio en el tiempo | Líneas | `fig_valores_con_rejilla` |
| Muchas series y una importa | Una en color, el resto en gris | `fig_serie_destacada` |
| Pocas curvas que se comparan | Líneas con color y estilo distintos | `fig_curvas_comparadas` |
| El efecto de un parámetro o escenario | 2 a 4 paneles iguales | `fig_paneles_regiones` |
| Un razonamiento en orden | Paneles numerados, uno por paso | `fig_tres_pasos` |
| Etapas de un procedimiento | Secuencia de paneles | `fig_pasos_algoritmo` |
| Dos grupos que se traslapan | Curvas de distribución | `fig_umbral` |
| Grupos o relación entre dos medidas | Puntos | `fig_dispersion_grupos` |
| Un proceso o un sistema | Cajas y flechas | `fig_diagrama_proceso` |
| Valores exactos para consultar | Tabla de LaTeX | |

Nunca tortas ni anillos, nada en 3D y nunca dos ejes verticales en un mismo gráfico. Para dos medidas se usan dos paneles.

## Cuadrícula

**Por defecto no hay cuadrícula.** Es la regla que más se incumple. Una línea que no ayuda a leer un valor solo compite con los datos.

| Situación | Cuadrícula |
|---|---|
| El eje no tiene números (figura conceptual, «leve» y «grave») | No |
| Lo importante es la forma o la comparación (qué curva cae antes, quién es mayor) | No |
| Los valores ya están escritos sobre los datos | No, y además se quita el eje |
| Barras, dispersión, regiones, diagramas o paneles chicos | No |
| El lector necesita leer valores aproximados en muchos puntos y el eje tiene números | Sí, `rejilla(ax, "y")`, muy suave y en un solo sentido |

Una línea con significado, como un umbral, una meta o el cero, no es cuadrícula. Se dibuja aparte, con `ax.axhline` o `ax.plot`, y se nombra.

## Ejes

- **Toda cantidad dibujada dice qué es y en qué unidad**, aunque el eje no se dibuje. Una barra con «69 %» o una curva de distribución sin nombre de eje no se entienden. Se usa `set_ylabel` o `set_xlabel`, o una línea en gris arriba a la izquierda. Solo se exceptúan los ejes con categorías, meses o años y los paneles de puntos cuyas posiciones no tienen unidad.
- **Si los valores importan uno por uno**, escribirlos sobre los datos y quitar el eje, sin quitar su nombre.
- **Si importa la tendencia**, dejar el eje en gris con pocas marcas (3 o 4), sin decimales que no aporten (`0`, `0,5`, `1`, no `0,00`).
- **Si los números no significan nada**, `sin_numeros(ax)`. En paneles de puntos o regiones, `limpio(ax)`.
- Las barras parten siempre en cero. Las líneas pueden partir en otro valor si se dice y no exagera un cambio pequeño.

## Rótulos y texto

- **Rotular directo**, junto a cada línea o grupo, en su mismo color. Así el lector no va y vuelve a una leyenda. `rotulo_final` lo hace para líneas.
- Leyenda solo cuando no hay lugar al lado de los datos, y en una zona completamente vacía.
- **Ningún texto toca una línea, un punto ni otro texto.** Una curva que pasa por un texto lo hace ver cortado. Dónde ponerlos:
  - Arriba del punto más alto de una curva, dejando margen con `set_ylim`.
  - Debajo de la línea base, ampliando el límite inferior (`fig_umbral`).
  - A la derecha del final de las líneas, ampliando `set_xlim`.
  - Lejos del dato, unido con una línea fina (`anotar`). La línea no cruza otro texto.
- Texto siempre horizontal. Si los nombres no caben, barras horizontales.
- Una anotación explica el porqué de algo que se ve («en mayo abrió la segunda tienda»), no repite el título.
- Pocos números escritos. Todos los puntos rotulados es ruido, así que se rotula el último, el mayor o el que cuenta la historia.

## Color

- Gris para el contexto y color solo para lo que se debe mirar.
- Categorías en este orden, `AZUL`, `NARANJO`, `AGUA` y, si hace falta una cuarta, `VINO`. La paleta se distingue con daltonismo.
- **El mismo color significa lo mismo en todo el documento.**
- No depender solo del color. En líneas se agrega un estilo distinto (`-`, `--`, `-.`) o el rótulo directo.
- Fondos de áreas muy suaves (transparencia 0,2 o tonos casi blancos).

## Orden y espacio

- Paneles del mismo tamaño y con los mismos límites, para que se puedan comparar.
- Títulos de panel cortos, numerados si hay un orden, en una o dos líneas.
- Categorías ordenadas por valor, salvo que tengan un orden propio (meses, tamaños).
- Elementos alineados y con la misma separación, en especial en diagramas.
- Dejar aire. No llenar los espacios vacíos ni estirar la figura.

## Reglas del formato

- Una función `fig_nombre()` por figura en `figuras.py`, que termina en `guardar(fig, "nombre")`.
- `figsize=tamano(fraccion, alto)` con la misma fracción que `\fig`. Alto habitual entre 1,9 (paneles chicos) y 3,0 pulgadas, de modo que figura y texto quepan en un bloque.
- Letra de 7,5 puntos como mínimo. Números en español (`formato_numeros`, `numero`) y textos en español.
- Con datos reales, `figuras.py` los lee del archivo (`leer_csv`) y nunca se copian cifras a mano. Los datos simulados solo ilustran una idea, con semilla fija, y no se presentan como resultados.
- Todo lo que el texto dice de una figura se tiene que ver en ella.

## El revisor de figuras

`construir.py` genera las figuras pasando por `revisar_figuras.py`, que mide cada una y reporta errores. En `qa/figuras/` queda un PNG por figura **con cada problema enmarcado en rojo**. Ningún error se deja sin corregir.

| Mensaje | Arreglo |
|---|---|
| Texto cruzado por una línea, contorno o flecha | Mover el texto a una zona vacía o ampliar los límites para crearla |
| Texto encima de puntos | Ponerlo fuera de la nube |
| Textos que se enciman | Separarlos, partir en dos líneas o usar menos marcas |
| Texto que corta una barra o caja | Dejarlo entero dentro o fuera, o agrandar la caja |
| La leyenda tapa datos | Rotular directo o mover la leyenda a una zona vacía |
| No se dice qué mide un eje | `set_ylabel` o `set_xlabel` con la cantidad y su unidad |
| Cuadrícula sin valores o sobre categorías | Quitarla |
| Barras que no parten en cero | `set_ylim(0, …)` o `set_xlim(0, …)` |
| Torta, 3D o doble eje | Cambiar de forma |
| Puntos cortados en el borde | Ampliar los límites |
| Se muestra a otro tamaño | Usar `tamano()` con la fracción de `\fig` y dejar que `guardar` ajuste |

**El revisor no lo ve todo.** Después de llevarlo a cero, mirar cada PNG y preguntarse:

- ¿Se entiende el mensaje en cinco segundos sin leer el texto?
- ¿La mirada va primero a lo importante?
- ¿Sobra algo, como un borde, una marca, un decimal, una leyenda o un color?
- ¿Algún texto quedó lejos de lo que nombra o demasiado pegado a algo?
- ¿Todos los paneles se leen de izquierda a derecha y con la misma escala?
- ¿Se ve tan cuidada como las de la galería?
