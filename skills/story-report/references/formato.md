# Formato, espacios y páginas

El formato ya está programado en `assets/plantilla/informe.tex`. **No se cambia el preámbulo.** Esta guía sirve para usarlo bien y para arreglar lo que reporte `construir.py`.

## Cómo se ve

| Elemento | Valor |
|---|---|
| Página | Carta, márgenes laterales de 1 pulgada |
| Letra | Liberation Serif 12 pt (equivalente a Times), matemática TeX Gyre Termes |
| Encabezado | Código, título corto y año, con una línea debajo |
| Pie | Dos líneas a la izquierda, número de página al centro, dos líneas a la derecha, con una línea encima |
| Portada | Título 26 pt, subtítulo en cursiva entre «», autores o propósito, fecha, «Resumen» en cursiva e índice con puntos. Todo en la página 1 |
| Sección | Número y título en negrita de 17 pt, con sangría. Siempre en página nueva |
| Subsección | Número y título en negrita de 13 pt |
| Párrafos | Sin sangría, separados por un espacio, justificados |
| Figuras y tablas | Centradas, con «Figura N:» o «Tabla N:» debajo en letra pequeña |
| Listas | Viñetas con guion |

## Las dos piezas propias

```latex
\begin{bloque}            % nada de lo que está dentro se separa en dos páginas
...
\end{bloque}

\fig{archivo}{0.9}{Título de la figura}   % fig/archivo.pdf al 90 % del ancho
... la figura \ref{fig:archivo} ...       % el número lo pone LaTeX
```

## Regla de oro de las páginas

**Una misma idea nunca queda repartida en dos páginas, y el espacio en blanco es bienvenido.**

- Los párrafos y las fórmulas ya no se parten, porque el preámbulo lo impide.
- La presentación de una figura, la figura y su lectura van en un mismo `bloque`. Lo mismo una fórmula con su introducción y su «Donde:», y una tabla con la oración que la presenta.
- Si al final de una página empieza un apartado y una parte queda suelta en la siguiente, se pone `\newpage` antes de ese apartado. La página anterior queda con un espacio en blanco y eso es lo correcto, ya que el usuario lo prefiere así.
- Nunca se achica la letra, la figura ni los márgenes para que algo quepa. Nunca se agrega relleno para ocupar un blanco.
- Un `bloque` debe caber en una página. Si es más alto, se divide en dos bloques en un punto donde la idea cambie. Las listas largas (glosario, preguntas) van sin `bloque`.
- Cada sección empieza en página nueva. `construir.py` ya lo hace, así que no se agrega `\newpage` al comienzo de un archivo.

Los saltos se ajustan **al final**, cuando el texto ya no cambia, porque cualquier edición anterior mueve todo lo que sigue.

## Tablas

```latex
\begin{bloque}
La tabla siguiente reúne los métodos en una sola vista.

\vspace{2pt}
{\small
\renewcommand{\arraystretch}{1.35}
\begin{tabular}{>{\bfseries}R{2.5cm} R{4.0cm} R{4.0cm}}
\toprule
Método & Qué entrega & Qué hay que elegir\\
\midrule
… & … & …\\
\bottomrule
\end{tabular}
\captionof{table}{Comparación de los métodos}
}
\end{bloque}
```

`R{ancho}` deja el texto alineado a la izquierda y evita cortes de palabras raros. La suma de los anchos no debe pasar de unos 14,5 cm. Sin líneas verticales. Si la tabla usa datos de terceros, debajo va «Fuente: Elaboración propia, información extraída de [Autor, año]».

## Trampas de LaTeX

| Situación | Cómo escribirlo |
|---|---|
| `%`, `&`, `#`, `_` en el texto | `\%`, `\&`, `\#`, `\_` (por ejemplo `random\_state`) |
| Comillas | «así» |
| Decimal dentro de una fórmula | `0{,}5`, para que no quede un espacio tras la coma |
| Símbolo matemático en el texto | `$x_1$`, `$\lambda$` |
| Número de una figura o tabla | Siempre `\ref{fig:nombre}`, nunca a mano |
| Término en otro idioma repetido | Macro en `informe.tex` y en el texto `\clus\ ` con la barra final para conservar el espacio |
| Fórmula más ancha que la página | Dividirla en dos líneas `\[ … \]` |
| Enlace o URL | `\url{…}` |

## Mensajes de construir.py y su arreglo

| Mensaje | Arreglo |
|---|---|
| Quedan marcas de la plantilla | Completar o borrar cada `@@…@@`. |
| LaTeX no compiló | Ir al archivo y la línea que muestra. Casi siempre es un carácter especial sin barra o una llave sin cerrar. |
| Contenido que se sale de la página | Un `bloque` muy alto. Dividirlo. |
| Algo se sale del margen derecho | Dividir la fórmula o usar columnas `R{}`. |
| Referencias sin definir | El nombre en `\ref{fig:…}` no coincide con el de `\fig{…}`. |
| Caracteres que la fuente no tiene | Escribir el símbolo en modo matemático, como `$\to$`. |
| Termina con un título sin su texto | `\newpage` antes de ese título. |
| Poco contenido que viene de la página anterior | Mirar la imagen. Párrafo suelto, `\newpage` antes del apartado que lo produce. Varios párrafos que cierran un apartado con blanco intencional, está bien. |
| La figura está fuera de un bloque o sin lectura | Ponerla en un `bloque` con su presentación y su lectura. |
| La portada no cabe | Acortar el resumen. |

Después de cada `\newpage` se vuelve a construir, ya que el salto mueve las páginas siguientes y puede crear un caso nuevo.
