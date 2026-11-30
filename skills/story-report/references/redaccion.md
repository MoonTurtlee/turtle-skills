# Reglas de redacción

Se aplican a todo el texto del informe, incluidos los títulos, los pies de figura y los rótulos de los gráficos. Leer completo antes de escribir la primera sección.

## Contenido

1. Escribir solo lo que viene del material entregado o se puede verificar. No inventar datos, citas, fechas, nombres ni planes del usuario. Si falta un dato, se pregunta o se deja fuera.
2. Las opiniones son del usuario. No agregar críticas, matices ni comparaciones que no haya pedido.
3. No hay relleno. Una oración, una nota o una aclaración que no le sirve al lector se elimina, y no se escriben obviedades.
4. Cada decisión o método se presenta junto con su motivo, de modo que el texto explique por qué y no solo qué.
5. La fuerza de una afirmación corresponde a lo que la respalda. «Siempre», «nunca» o «no logra» se usan solo cuando están demostrados, y en los demás casos se usa algo acotado como «tiene dificultades para».

## Estructura de los párrafos

6. Cada párrafo tiene un solo hilo. Cada oración se apoya en la anterior y la relación se dice con conectores, como «por lo que», «por eso», «ya que», «puesto que», «para eso», «además» y «sin embargo».
7. Si dos oraciones seguidas están relacionadas, se unen con un conector. Una seguidilla de oraciones cortas se lee como una lista.

## Palabras

8. Palabras literales y de uso común. Sin expresiones figuradas, coloquiales ni de tono periodístico. Ante la duda, la más simple.
9. Formular en positivo, diciendo lo que se hace. Evitar los contrastes «X en vez de Y», «no X sino Y» y «X y no Y».
10. Referencias específicas. «La estructura de la presentación» es mejor que «la estructura».
11. Un mismo concepto se nombra siempre con el mismo término.
12. Las siglas poco conocidas se definen la primera vez. Las de uso común no.
13. Los términos en otro idioma van en cursiva, con una macro en `informe.tex` para escribirlos siempre igual.
14. Registro formal y natural. La persona gramatical es la que pide el documento (impersonal en apuntes, primera persona en un informe que firma el usuario) y no cambia.

## Puntuación

15. Los dos puntos solo introducen una enumeración o siguen a una etiqueta, como «Donde:» o «Fuente:». Nunca introducen una explicación ni anuncian una idea o una fórmula.
16. No se usa punto y coma.
17. No se usan rayas para incisos. Van entre comas.
18. Los paréntesis se reservan para aclaraciones breves.

## Ejemplos

No copiar estas frases, solo el criterio.

| No | Sí |
|---|---|
| El modelo tiene una limitación: es demasiado lento. | El modelo tiene una limitación, ya que es demasiado lento. |
| Los datos están desbalanceados; por eso se usa F1. | Los datos están desbalanceados, por lo que se usa F1. |
| Son tres conjuntos de datos. Son públicos. Permiten comparar. | Se usaron tres conjuntos de datos públicos, puesto que permiten comparar con trabajos previos. |
| El sistema —que es local— no envía datos. | El sistema, que es local, no envía datos. |
| El método es la piedra angular del proyecto. | El método es la base del proyecto. |
| Se eligió un modelo pequeño en vez de uno grande. | Se eligió un modelo pequeño, ya que cuesta menos ejecutarlo. |
| La fórmula es la siguiente: | El factor se calcula como el cociente entre ambas probabilidades. |
| ¿Por qué? Porque los grupos son distintos. | ¿Por qué? La razón es que los grupos son distintos. |

## Baja carga cognitiva

Carga cognitiva es el esfuerzo que le cuesta al lector entender. Se baja quitando lo que no ayuda y mostrando las cosas en orden. **No se baja cortando las oraciones ni reemplazando términos precisos por rodeos largos.** Los ejemplos que siguen vienen de un documento de estadística, pero el criterio vale para cualquier tema.

### Lo que sí confunde y hay que corregir

| Problema | Antes | Después |
|---|---|---|
| Jerga sin traducir a la situación | El modelo le da al hospital A un coeficiente positivo. | Su coeficiente dice que en A se fallece más. |
| Nombres abstractos | El grupo A tiene más síes a igual x. | En el hospital A fallecen menos pacientes de igual gravedad. |
| Tres ideas en una oración | La diferencia refleja la gravedad y oculta que A atiende mejor, lo que se llama confusión. | Primero la causa, después la consecuencia y al final el nombre, cada una en su oración. |
| Término nuevo antes de la idea | La gravedad es una variable de confusión, ya que… (sin haber mostrado el problema) | Mostrar el problema, explicarlo y recién entonces darle el nombre. |

### Simplificar mal

Reescribir para «simplificar», cortando oraciones y agregando preguntas, empeora el texto. Un lector rechazó una reescritura así y prefirió la versión anterior.

**Aprobado**

> El modelo sobreajustado tiene el menor error en los datos de entrenamiento, ya que casi los toca a todos. Sin embargo, sus oscilaciones dependen de cómo cayó el ruido en esa muestra particular, por lo que con datos nuevos se equivoca mucho.

**Rechazado**

> El modelo sobreajustado tiene el menor error en los datos de entrenamiento, porque pasa por casi todos los puntos. Pero sus curvas siguen el ruido de esa muestra en particular, y los datos nuevos tendrán otro ruido. Por eso se equivoca mucho con ellos.

**Aprobado**

> Para un punto cualquiera, el valor de f(x) dice de qué lado de la recta cae. Si f(x) es positivo cae de un lado, si es negativo cae del otro, y si es 0 está justo sobre la recta.

**Rechazado**

> ¿Cómo se sabe de qué lado cae un punto? Para eso se usa una expresión que vale cero justo sobre la recta. Al reemplazar las coordenadas de un punto se obtiene un número. Si el número es mayor que cero, el punto está de un lado de la recta. Si es menor que cero, está del otro lado.

La versión aprobada es directa, conserva las oraciones unidas y usa los términos precisos. Simplificar solo lo que de verdad confunde.
