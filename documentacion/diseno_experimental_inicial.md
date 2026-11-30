# Experimento 1 - Selección del modelo

## Pregunta

¿Qué modelo de embeddings produce el mejor ranking de ofertas laborales para un mismo conjunto de hojas de vida, bajo condiciones experimentales controladas?

## Objetivo

Comparar diferentes modelos de embeddings multilingues basados en transformers para determinar cuál permite generar rankings de ofertas laborales con mayor pertinencia y consistencia para diferentes perfiles profesionales

## Variables controladas

Para garantizar una comparación justa entre los modelos, todos los experimentos se ejecutarán bajo las mismas condiciones:

* mismos 5 CV de evaluación, seleccionados de categorías profesionales diferentes, por ejemplo: tecnologías de la información, administración, ingeniería, recursos humanos y área comercial
* mismo conjunto de 3001 ofertas laborales
* mismo procesamiento de los textos
* misma metodología de anonimización de los cv
* mismo procedimiento de generación de embeddings
* mismo cálculo de similitud del coseno
* mismo número de resultados considerados en el ranking
* mismo criterio de relevancia
* misma metodología de evaluación humana
* mismo conjunto de evaluación

La única variable experimental será el modelo utilizado para generar las representaciones vectoriales.

## Modelos a comparar

Se evaluarán los siguientes modelos de embeddings

* paraphrase-multilingual-MinLM-L12-v2
* paraphrase-multilingual-mpnet-base-v2
* distiluse-base-multilingual-cased-v2
* LaBSE

Los modelos serán evaluados sin realizar entrenamiento o ajuste adicional sobre el conjunto de datos de la investigación. De esta manera, la comparación se concentra en el comportamiento de sus representaciones semánticas preentrenadas bajo las mismas condiciones de recuperación.

## Generación del ranking

Para cada CV y modelo se generará un ranking completo de las 3001 ofertas laborales.

El procedimiento será:

CV - Modelo de embeddings - representación vectorial del CV - comparación con las representaciones vectoriales de las 3001 ofertas - similitud del coseno - ordenamiento descendente - ranking

La similitud del coseno se utilizará como medida de correspondencia entre el embedding del CV y el embedding de cada oferta. Esta elección es coherente con el funcionamiento de Sentence-BERT, cuyo trabajo original plantea la comparación de embeddings mediante similitud del coseno, y con las implementaciones de Sentence Transformers para búsqueda semántica, donde la similitud del coseno se utiliza para recuperar y ordenar los resultados más similares.

Para cada CV se conservarán los primeros 10 resultados de cada modelo (Top-10). Adicionalmente, se podrá analizar el Top-20 como análisis complementario de sensibilidad al tamaño del conjunto de recomendaciones.

## Análisis de similitud

Además de utilizar la similitud del coseno para generar el ranking, se calculará el promedio de las puntuaciones de similitud de los resultados recuperados en el Top-10 y Top-20.

Por ejemplo:

Promedio Coseno Top-10 = promedio de las similitudes de las 10 ofertas mejor posicionadas

Este análisis permitirá observar el nivel de similitud semántica alcanzado por cada modelo en sus resultados principales.

Sin embargo, el promedio de similitud del coseno no se utilizará de manera aislada como criterio definitivo de calidad, debido a que una puntuación de similitud elevada no garantiza necesariamente que una oferta sea laboralmente relevante para el candidato. Por esta razón, el análisis de similitud se complementará con una evaluación de relevancia realizada sobre los resultados recuperados.

## Revisión humana

Para reducir el trabajo de evaluación y evitar revisar repetidamente una misma oferta, para cada CV se construirá la unión de los resultados Top-10 producidos por los cuatro modelos.

Las ofertas que aparezcan en más de un ranking serán evaluadas una sola vez. La misma valoración de relevancia podrá reutilizarse para calcular las métricas de cada modelo según la posición que dicha oferta ocupe en su respectivo ranking.

Para cada oferta se responderá

¿Qué tan relevante es esta oferta laboral para este CV?

Se utilizará una escala ordinal de relevancia:

* 0 = irrelevante
* 1 = parcialmente relevante
* 2 = altamente relevante

Esta escala permite representar diferentes grados de pertinencia y no únicamente una clasificación binaria.

## Métrica principal

La métrica principal para seleccionar el modelo será NDCG@10 (Normalized Discounted Cumulative Gain). Esta resulta apropiada porque la salida del sistema es un ranking y la métrica considera simultáneamente:

1. la relevancia de cada resultado
2. el grado de relevancia, mediante relevancia graduada
3. la posición en la que aparece cada resultado

Por lo tanto, una oferta altamente relevante ubicada en las primeras posiciones contribuye más al resultado que una oferta igualmente relevante ubicada en posiciones inferiores.

El uso de NDCG@10 es consistente con el objetivo del sistema de priorizar las ofertas más pertinentes en las primeras posiciones del ranking y con la definición de las métricas de recuperación de información presentada en el marco teorico.

## Criterio de selección del modelo

El modelo ganador será aquel que obtenga el mayor promedio de NDCG@10 considerando los cinco CV evaluados.
Adicionalmente, se analizará la estabilidad de los resultados entre los diferentes perfiles mediante:

* promedio de NDCG@10
* mediana
* desviación estándar
* mínimo
* máximo
* Número de CV en los que el modelo obtiene el mejor resultado

El análisis permitirá determinar si un modelo presenta un buen desempeño de manera consistente o si su resultado está condicionado por el comportamiento excepcional de un único CV.

También se reportará el promedio de similitud del coseno de los Top-10 y Top-20 como análisis complementario del comportamiento de los embeddings.

## Justificación de no usar validación cruzada mediante folds

No se utilizará validación cruzada tradicional basada en folds para seleccionar el modelo debido a la naturaleza del problema experimental.

Los modelos comparados son modelos de embeddings preentrenados y, en esta investigación, no serán entrenados ni ajustados utilizando los CV o las ofertas laborales del conjunto de evaluación. El procedimiento consiste en utilizar cada modelo como un codificador determinista para transformar los textos en embeddings y posteriormente recuperar las ofertas con mayor similitud.

Por esta razón, no existe una etapa de entrenamiento que deba separarse en conjuntos de entrenamiento y validación mediante k-fold cross-validation. Aplicar una validación cruzada tradicional tendría como finalidad estimar el desempeño de un modelo que aprende a partir de los datos, mientras que en este experimento los modelos se mantienen fijos y únicamente se evalúa su capacidad de representación y recuperación.

En lugar de utilizar folds para entrenar y validar, la variabilidad entre los cinco CV se utilizará como mecanismo de evaluación de consistencia. Cada CV constituye una consulta independiente sobre el mismo corpus de ofertas y permite observar si el comportamiento de un modelo se mantiene en diferentes categorías profesionales.

Por tanto, la estabilidad se analizará a partir de la variación de las métricas obtenidas entre los cinco perfiles, sin interpretar estos perfiles como folds de entrenamiento y validación.

