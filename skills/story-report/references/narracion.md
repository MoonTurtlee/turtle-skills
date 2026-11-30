# Cómo se narra

El informe se lee como un relato. Cada sección parte de una pregunta o un problema, avanza en prosa continua apoyada en figuras y llega a una respuesta. Un ejemplo completo está en `../assets/ejemplo/seccion_completa.tex`, con datos inventados. Lo que se imita es la forma.

## Dos tipos de documento

| Tipo | Para qué | Cómo se ordenan las secciones |
|---|---|---|
| **Explicar** | Apuntes, guía, manual, informe sobre cómo funciona algo | Una sección por tema, en el orden en que las ideas se necesitan |
| **Analizar** | Resultados, diagnóstico, estudio de datos, propuesta | Una sección por pregunta, en el orden en que se razona, desde el panorama general hacia el detalle y la proyección o recomendación |

Un documento puede combinar ambos, por ejemplo explicando primero cómo se mide algo y analizando después los datos.

## Partes del documento

| Archivo | Contenido |
|---|---|
| `informe.tex` | Portada con título, subtítulo entre «», línea de autores o propósito, fecha, resumen en cursiva e índice. Todo en la página 1. |
| `s01_introduccion` | De dónde nace la pregunta, por qué importa, con qué material se responde y el recorrido sección por sección. |
| `s02_…` a `s89_…` | Las secciones de tema o de análisis. |
| `s90_conclusion` | La respuesta a la pregunta, una tabla que reúna lo comparado si ayuda, lo que no se pudo determinar y qué se recomienda o sigue. |
| `s91_anexo` | Solo lo que sirva, como tablas completas, el método de cálculo, un formulario, un glosario o preguntas de repaso. |
| `s92_referencias` | Sección «Referencias», con las fuentes citadas, verificadas, en orden alfabético. Si no hay fuentes, el archivo se borra. |

El resumen ocupa un solo párrafo de 100 a 170 palabras. Dice qué pregunta se responde, con qué material y cómo se recorre. En un documento de análisis adelanta además el resultado principal.

## Anatomía de una sección

1. `\section{Tema o pregunta dicha en palabras simples}`.
2. Un primer apartado que sitúa el problema con hechos concretos. En un documento que explica suele ser «Por qué surge …», y en uno que analiza dice qué se quiere saber y con qué datos.
3. Una `\subsection` por idea o hallazgo, en orden de dependencia. Ninguna usa algo que todavía no se explicó.
4. Qué implica lo visto, como una decisión que hay que tomar o lo que se hará en la sección siguiente.
5. Los límites, es decir, qué no se puede concluir o cuándo no aplica.

Una sección se divide en dos o más apartados, o en ninguno. Un apartado único no ordena nada.

Los títulos son descriptivos y sin dos puntos, como «Cómo se cobra el servicio» o «El alza viene del precio». **Todas las secciones siguen la misma forma.** No se agregan subtítulos sin número, recuadros, ni listas o tablas improvisadas para explicar un razonamiento.

## El patrón pregunta, figura y respuesta

Es la unidad básica del texto y va completa dentro de un `bloque`.

```latex
\begin{bloque}
¿En qué meses se usa más la biblioteca? La figura \ref{fig:prestamos} muestra los préstamos de cada mes
durante dos años.

\fig{prestamos}{0.88}{Préstamos por mes en los dos años analizados}

En los dos años los préstamos suben en marzo y caen en enero… La diferencia entre ambos años es pequeña,
por lo que el patrón depende sobre todo del calendario académico.
\end{bloque}
```

1. **Antes de la figura**, la pregunta o la situación y la frase que presenta la figura.
2. **La figura**, con su título.
3. **Después**, qué se observa, en orden (izquierda a derecha o paso a paso), y la conclusión.

## Fórmulas

- Solo cuando ayudan a entender.
- Primero la idea en palabras, después la fórmula y después qué significa cada símbolo, en una lista que parte con `Donde:` o en una o dos oraciones.
- La introducción, la fórmula y la explicación van en el mismo `bloque`.
- La oración anterior a la fórmula termina en punto, nunca en dos puntos.

## Énfasis y listas

- La **negrita** marca la idea clave o un término la primera vez que aparece. Una o dos por apartado, ya que si todo resalta nada resalta.
- Las listas son solo para pasos de un procedimiento o elementos realmente paralelos. Se introducen con una oración que termina en dos puntos. El razonamiento se escribe en prosa.
- Las preguntas («¿Por qué…?») abren una explicación de vez en cuando. No en cada párrafo.
- Se conecta con otras partes del documento («como en la sección 3», «la misma pérdida de la sección 2»).

## Ejemplos dentro del texto

Usar situaciones concretas con nombres de cosas reconocibles, nunca «el grupo A» y «la variable x» para explicar un razonamiento difícil. Elegir ejemplos que el lector conozca y que ayuden a entender, y dejar fuera los que exijan seguir muchas cuentas.

## Datos, historia y citas

- Toda cifra sale del material o de `calculos.py`. Las cifras importantes llevan su unidad y su periodo.
- Expresar cada hallazgo en la unidad que le importa al lector, aunque los datos vengan en otra, y decir qué parte queda sin explicar.
- Distinguir lo que los datos muestran de lo que se supone sobre su causa. Una causa se afirma cuando el material la respalda.
- Las figuras de un documento de análisis usan los datos reales y dicen su fuente. Las figuras que solo ilustran una idea pueden usar datos simulados, y el texto lo dice.
- Las notas históricas y las citas `(Autor, año)` se incluyen solo si la referencia viene en el material o se comprobó con una búsqueda. Una cita inventada es peor que no citar. Toda cita del texto aparece en las referencias y viceversa.

## Cómo se aclara un pasaje difícil

Un pasaje sobre variables de confusión necesitó cuatro versiones. Lo que falló en cada una es lo que hay que evitar en cualquier tema.

1. **Ejemplo abstracto y apretado** («el grupo A tiene más síes a igual x», con la explicación en una oración). No se entendía.
2. **Demasiada estructura.** Tres subtítulos sin número, una lista numerada y una tabla. Sobraba y rompía la forma del documento.
3. **Prosa, pero con jerga y dos párrafos densos** («le da al hospital A un coeficiente positivo… pasa a ser negativo»).
4. **Aprobada.** Tres párrafos cortos con una pregunta, la explicación paso a paso, después el nombre del concepto y al final su consecuencia dicha en palabras.

> ¿Por qué las dos respuestas se contradicen? La razón es que los dos hospitales reciben pacientes distintos. El hospital A recibe sobre todo pacientes graves (panel 1), y un paciente grave tiene más probabilidad de fallecer en cualquier hospital (panel 2). Por eso, al comparar los totales, en realidad se compara un grupo de pacientes graves con un grupo de pacientes leves. El hospital A tiene más fallecidos porque recibe pacientes más graves, aunque atiende mejor a cada uno de ellos.
>
> En este ejemplo, la gravedad es una **variable de confusión**. Se llama así porque cambia de un grupo a otro y además influye en la respuesta, por lo que confunde la comparación entre los grupos.

## Revisión de cada sección

- ¿Empieza por la pregunta o el problema y no por la definición o la cifra?
- ¿Cada figura tiene antes su presentación y después su lectura?
- ¿Cada término y cada símbolo está explicado antes o justo cuando aparece?
- ¿Se entiende sin saber nada que no esté en las secciones anteriores?
- ¿Tiene la misma forma que las demás secciones?
- Leerla como alguien que no sabe del tema. Donde haya que releer una oración, reescribir esa oración.
