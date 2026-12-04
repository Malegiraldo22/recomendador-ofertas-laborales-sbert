# Experimento 1 — Selección del modelo

## Evolución del diseño experimental

El presente documento constituye una evolución del [diseño experimental inicial](documentacion/diseno_experimental_inicial.md), elaborado durante la etapa de planificación de la evaluación de los modelos de representación semántica.

Durante el desarrollo de la investigación se realizaron ajustes al procedimiento inicialmente planteado, particularmente en la cantidad de recomendaciones recuperadas, el mecanismo de asignación de etiquetas de relevancia y los criterios de análisis de los resultados.

Se mantuvieron la pregunta de investigación experimental, el objetivo de comparación de los modelos y NDCG@10 como métrica principal de evaluación.

Este documento describe el procedimiento experimental original y las correcciones metodológicas realizadas durante la revisión académica. La selección original de LaBSE se mantuvo tras recalcular NDCG@10 con un IDCG común por candidato.

## Pregunta

¿Qué modelo de embeddings produce el mejor ranking de ofertas laborales para un mismo conjunto de hojas de vida, bajo las condiciones experimentales establecidas?

## Objetivo

Comparar diferentes modelos de embeddings multilingües basados en transformers para identificar cuál presenta un mejor desempeño en la priorización de ofertas laborales relevantes para los perfiles profesionales evaluados.

## Variables controladas

Con el propósito de mantener condiciones comparables entre los modelos, la evaluación experimental se realizó considerando los siguientes elementos:

- Mismos cinco CV de evaluación, pertenecientes a diferentes categorías profesionales.
- Mismo conjunto de 3.001 ofertas laborales.
- Mismo procedimiento de preparación de los documentos.
- Mismo procedimiento de anonimización de las hojas de vida.
- Mismo procedimiento general de generación de embeddings.
- Mismo cálculo de similitud del coseno.
- Mismo número de recomendaciones recuperadas por candidato.
- Misma escala ordinal de relevancia.
- Mismo procedimiento de etiquetado de relevancia.
- Misma implementación de NDCG@10.

La variable independiente correspondió al modelo de representación semántica utilizado, considerando cada modelo como una configuración completa que incluye su arquitectura, dimensionalidad, tokenizador, estrategia de agregación y longitud máxima de entrada.

Por tanto, la comparación no estuvo orientada a aislar el efecto individual de cada una de estas características, sino a evaluar el comportamiento de las configuraciones preentrenadas bajo un mismo procedimiento general de recuperación y ordenamiento.

## Modelos evaluados

Se evaluaron los siguientes modelos de representación semántica:

| Modelo | Dimensionalidad | Longitud máxima de entrada (tokens) |
|---|---:|---:|
| paraphrase-multilingual-MiniLM-L12-v2 | 384 | 128 |
| paraphrase-multilingual-mpnet-base-v2 | 768 | 128 |
| distiluse-base-multilingual-cased-v2 | 512 | 128 |
| LaBSE | 768 | 256 |

Los modelos fueron utilizados en sus configuraciones preentrenadas, sin realizar procedimientos adicionales de entrenamiento o ajuste sobre los conjuntos de datos de la investigación.

Se mantuvieron los límites de entrada propios de cada configuración, sin implementar procedimientos adicionales de segmentación documental, selección de fragmentos o agregación de representaciones.

En consecuencia, los documentos que excedían la longitud máxima admitida por cada modelo estuvieron sujetos al truncamiento correspondiente.

Las diferencias entre estas configuraciones forman parte de las condiciones bajo las cuales se realizó la comparación experimental.

## Conjunto de evaluación

La evaluación experimental se realizó utilizando cinco hojas de vida pertenecientes a diferentes categorías profesionales del conjunto de datos de candidatos.

| ID del candidato | Categoría profesional |
|---|---|
| 16852973 | HR |
| 36856210 | Information-technology |
| 65708020 | Business-development |
| 87118391 | Sales |
| 14206561 | Engineering |

Los perfiles fueron seleccionados de manera no probabilística, tomando el primer registro disponible de cada una de las categorías seleccionadas.

Las cinco hojas de vida se encontraban en inglés, mientras que el conjunto de ofertas laborales estaba compuesto principalmente por documentos en español.

Esta característica permitió evaluar los modelos en un escenario de recuperación multilingüe, aunque no se realizó una comparación controlada que permitiera aislar el efecto del idioma sobre los resultados.

## Generación del ranking

Para cada combinación de candidato y modelo de representación semántica se calcularon las puntuaciones de similitud entre la hoja de vida y las 3.001 ofertas laborales.

El procedimiento implementado comprendió las siguientes etapas:

1. Preparación del documento correspondiente a la hoja de vida.
2. Preparación de los documentos correspondientes a las ofertas laborales.
3. Generación de embeddings mediante el modelo evaluado.
4. Cálculo de la similitud del coseno entre la representación del candidato y las representaciones de las ofertas laborales.
5. Ordenamiento descendente de las ofertas según su puntuación de similitud.
6. Selección de las veinte ofertas laborales mejor posicionadas.

La similitud del coseno se utilizó como medida de proximidad entre las representaciones vectoriales de las hojas de vida y las ofertas laborales.

A diferencia del diseño experimental inicial, en el cual se planteaba conservar principalmente las diez primeras recomendaciones, el procedimiento definitivo conservó veinte recomendaciones por candidato y modelo.

Esto permitió disponer de un conjunto más amplio de ofertas etiquetadas para la construcción del ordenamiento ideal utilizado durante el cálculo de NDCG@10.

Como resultado, se generaron veinte rankings correspondientes a las combinaciones de los cinco candidatos y los cuatro modelos evaluados.

| Elemento | Cantidad |
|---|---:|
| Candidatos | 5 |
| Modelos evaluados | 4 |
| Ofertas comparadas por candidato y modelo | 3.001 |
| Recomendaciones conservadas por ranking | 20 |
| Rankings generados | 20 |
| Registros conservados por modelo | 100 |
| Total de registros | 400 |

## Análisis de similitud

La similitud del coseno se utilizó como criterio de ordenamiento de las ofertas laborales recuperadas por cada modelo.

Las puntuaciones obtenidas se conservaron en los archivos correspondientes a los rankings originales, permitiendo identificar el orden de las recomendaciones y relacionarlo posteriormente con las etiquetas de relevancia.

En el diseño experimental inicial se contemplaba calcular el promedio de las puntuaciones de similitud correspondientes al Top-10 y Top-20 como análisis complementario del comportamiento de los modelos.

Sin embargo, este análisis no fue incorporado en el procedimiento definitivo.

La evaluación comparativa se concentró en la pertinencia del ordenamiento de las recomendaciones mediante NDCG@10, considerando que una puntuación elevada de similitud semántica no implica necesariamente una mayor pertinencia laboral.

Asimismo, las puntuaciones de similitud generadas por diferentes modelos no se interpretaron directamente como medidas equivalentes de calidad de las recomendaciones.

## Etiquetado de relevancia mediante LLM

El diseño experimental inicial contemplaba la revisión humana de las recomendaciones recuperadas por los cuatro modelos.

Durante la implementación, este procedimiento fue sustituido por un mecanismo de etiquetado mediante el modelo de lenguaje Claude Opus 5.5, desarrollado por Anthropic.

El modelo de lenguaje se utilizó exclusivamente como instrumento de evaluación experimental y no como componente del sistema de recomendación.

Para realizar el etiquetado se suministraron conjuntamente los cuatro archivos CSV correspondientes a los rankings generados por los modelos evaluados. El etiquetado no fue ciego respecto al modelo, el orden de las recomendaciones ni las puntuaciones de similitud, información que permanecía disponible en los archivos. No se cuantificó el posible sesgo asociado.

Cada archivo contenía cien registros, correspondientes a veinte recomendaciones por cada uno de los cinco candidatos.

La asignación de relevancia se realizó mediante una escala ordinal de tres niveles:

- 0 = irrelevante.
- 1 = parcialmente relevante.
- 2 = altamente relevante.

Esta escala permitió representar diferentes grados de pertinencia, en lugar de utilizar una clasificación exclusivamente binaria.

De acuerdo con la información reportada por el modelo de lenguaje durante el procedimiento, los 400 registros correspondían a 315 parejas únicas de candidatos y ofertas laborales.

Las valoraciones asignadas a las parejas repetidas fueron reutilizadas en los respectivos rankings.

Posteriormente, se realizó una comprobación manual puntual de veinte parejas repetidas, según el registro documental unificado en la tesis y en `etiquetado_llm.md`. Durante la revisión académica se verificó computacionalmente la totalidad de los 400 registros: 315 parejas únicas, 65 parejas presentes en más de un ranking y 85 registros repetidos adicionales. No se encontraron etiquetas contradictorias para una misma pareja.

Esta comprobación no constituyó una evaluación independiente de la pertinencia de las etiquetas ni un análisis de concordancia entre evaluadores humanos y el modelo de lenguaje.

El prompt original, los criterios de clasificación reportados por el modelo de lenguaje y la descripción detallada del procedimiento se encuentran disponibles en el documento [Etiquetado de relevancia mediante LLM](documentacion/etiquetado_llm.md).

## Métrica principal

La métrica principal utilizada para la evaluación y selección del modelo fue NDCG@10 (Normalized Discounted Cumulative Gain).

Esta métrica resulta apropiada para evaluar sistemas de recomendación cuya salida corresponde a un ranking, debido a que considera simultáneamente:

1. La relevancia de cada resultado.
2. Los diferentes grados de relevancia.
3. La posición ocupada por cada resultado dentro del ranking.

Por tanto, una oferta altamente relevante ubicada en las primeras posiciones contribuye en mayor medida al resultado que una oferta igualmente relevante ubicada en posiciones inferiores.

El cálculo de DCG@10 se realizó utilizando una función de ganancia exponencial de la forma 2^r - 1 y un descuento logarítmico de la forma log2(i + 1), donde r representa la relevancia de la oferta e i su posición dentro del ranking.

Durante la revisión académica se corrigió la construcción de la referencia ideal para que los cuatro modelos compartieran el mismo IDCG@10 por candidato.

1. Consolidar los 400 registros etiquetados y comprobar la consistencia de sus etiquetas.
2. Identificar las 315 parejas únicas mediante `id_candidato` e `indice_oferta`.
3. Construir, para cada candidato, el conjunto común de ofertas recuperadas por los cuatro modelos. Ordenar sus etiquetas de mayor a menor y calcular IDCG@10 con las diez primeras.
4. Para cada combinación de modelo y candidato, ordenar las veinte recomendaciones por similitud descendente, preservando el orden original en los empates, y calcular DCG@10 con las diez primeras posiciones.
5. Calcular NDCG@10 como DCG@10 dividido por el IDCG@10 común del candidato. Si el denominador es cero, retornar NaN.

El conjunto común incluye únicamente ofertas recuperadas y etiquetadas, no todas las ofertas potencialmente relevantes del corpus. Por ello, la métrica no evalúa exhaustivamente la recuperación de vacantes relevantes.

El procedimiento histórico calculaba el IDCG independientemente sobre las veinte recomendaciones de cada modelo y candidato. Se conserva únicamente como referencia para la comparación metodológica. La corrección no modificó los embeddings, las similitudes, los rankings ni las etiquetas originales.

## Criterio de selección del modelo

El criterio principal de selección correspondió al mayor promedio observado de NDCG@10 considerando los cinco perfiles profesionales evaluados.

Adicionalmente, se analizaron los siguientes estadísticos descriptivos:

- Promedio de NDCG@10.
- Mediana.
- Desviación estándar.
- Valor mínimo.
- Valor máximo.

También se examinó el comportamiento individual de los modelos para cada candidato, con el propósito de identificar diferencias de desempeño entre las categorías profesionales evaluadas.

### Resultados generales (IDCG común por candidato)

| Modelo | Promedio | Mediana | Desviación estándar muestral | Mínimo | Máximo |
|---|---:|---:|---:|---:|---:|
| MiniLM | 0.608112 | 0.545546 | 0.258374 | 0.279334 | 0.926636 |
| MPNet | 0.575545 | 0.605994 | 0.148305 | 0.350811 | 0.750902 |
| DistilUSE | 0.518600 | 0.465957 | 0.318666 | 0.162006 | 1.000000 |
| LaBSE | 0.617195 | 0.636563 | 0.256365 | 0.344892 | 0.955831 |

| Perfil | DistilUSE | LaBSE | MPNet | MiniLM |
|---|---:|---:|---:|---:|
| HR | 0.627280 | 0.636563 | 0.637998 | 0.545546 |
| Information-technology | 0.162006 | 0.344892 | 0.350811 | 0.484975 |
| Business-development | 1.000000 | 0.955831 | 0.750902 | 0.804068 |
| Sales | 0.465957 | 0.761458 | 0.605994 | 0.926636 |
| Engineering | 0.337757 | 0.387234 | 0.532018 | 0.279334 |

LaBSE obtuvo el mayor promedio y la mayor mediana. La diferencia respecto a MiniLM fue de 0.009083 puntos de NDCG@10. MPNet presentó la menor desviación estándar y el mayor mínimo observado. Ningún modelo obtuvo el mejor resultado en todos los perfiles.

La selección original de LaBSE para la arquitectura definitiva y la evaluación humana se realizó con el procedimiento histórico. El recálculo posterior mantuvo la selección según el criterio principal establecido, aunque redujo la diferencia respecto a MiniLM. Los resultados son descriptivos y no establecen una superioridad estadística ni generalizable.

### Resultados históricos con IDCG independiente

| Modelo | Promedio | Mediana | Desviación estándar muestral | Mínimo | Máximo |
|---|---:|---:|---:|---:|---:|
| MiniLM | 0.695218 | 0.683841 | 0.186392 | 0.432406 | 0.926636 |
| MPNet | 0.645995 | 0.605994 | 0.093955 | 0.532018 | 0.750902 |
| DistilUSE | 0.644848 | 0.537356 | 0.255206 | 0.391673 | 1.000000 |
| LaBSE | 0.758383 | 0.761458 | 0.151913 | 0.533888 | 0.955831 |

Estos valores se conservan exclusivamente para documentar la evolución metodológica. No son los resultados definitivos del experimento.

## Cuantificación retrospectiva del truncamiento

El notebook [Analisis_truncamiento.ipynb](notebooks/Analisis_truncamiento.ipynb) mide los tokens originales y los admitidos por cada modelo, excluyendo los dos tokens especiales de la comparación. Se analizaron los cinco CV históricos y el corpus reconstruido de 3.001 ofertas. Los cuatro modelos truncaron los cinco CV. La revisión de `SBERTScorer` y de los notebooks originales no encontró modificaciones explícitas de la ventana de entrada. Las revisiones exactas de los modelos originales no quedaron registradas, por lo que no se garantiza una equivalencia histórica absoluta.

| Modelo | Tokens útiles | Promedio de tokens excluidos por CV | Ofertas truncadas | Promedio de tokens excluidos por oferta |
|---|---:|---:|---:|---:|
| DistilUSE | 126 | 86.56 % | 56.51 % | 24.82 % |
| LaBSE | 254 | 68.94 % | 19.19 % | 5.96 % |
| MPNet | 126 | 86.87 % | 52.48 % | 22.56 % |
| MiniLM | 126 | 86.87 % | 52.48 % | 22.56 % |

Los porcentajes de ofertas incluyen los documentos no truncados en el promedio de exclusión. El análisis no mide la pérdida de significado ni el efecto causal del truncamiento sobre NDCG@10. No se regeneraron embeddings ni rankings. Los resultados completos se encuentran en [resultados/truncamiento](resultados/truncamiento/).

## Consideraciones metodológicas

La evaluación experimental se concentró en la comparación de cuatro configuraciones preentrenadas de representación semántica.

No se incorporó un modelo de referencia basado en recuperación léxica, como TF-IDF o BM25, dentro del experimento de selección del modelo.

Por tanto, los resultados permiten comparar las configuraciones semánticas evaluadas, pero no establecer su superioridad frente a métodos de recuperación léxica.

Asimismo, deben considerarse las siguientes características del procedimiento:

- Tamaño y selección no probabilística del conjunto de candidatos.
- Diferencias en las configuraciones y longitudes máximas de entrada de los modelos.
- Ausencia de una evaluación controlada del efecto del idioma.
- Utilización de un modelo de lenguaje como instrumento de etiquetado.
- Ausencia de una evaluación formal de concordancia entre las etiquetas generadas mediante LLM y evaluadores humanos independientes.
- Etiquetado no ciego respecto al modelo, el orden y las puntuaciones de similitud.
- Referencia ideal común limitada a las ofertas recuperadas y etiquetadas por los cuatro modelos.
- Truncamiento cuantificado retrospectivamente, sin aislar su efecto sobre el desempeño.

Estas consideraciones delimitan la interpretación de los resultados obtenidos y se desarrollan en la discusión y las limitaciones metodológicas del documento de investigación.

## Evolución respecto al diseño experimental inicial

La siguiente tabla sintetiza los principales ajustes realizados entre la planificación inicial y el procedimiento experimental definitivo.

| Elemento | Diseño inicial | Procedimiento definitivo |
|---|---|---|
| Modelos evaluados | Cuatro modelos multilingües preentrenados. | Se mantuvieron los cuatro modelos. |
| Conjunto de evaluación | Cinco CV y 3.001 ofertas. | Se mantuvieron las cantidades y se establecieron los perfiles definitivos. |
| Variable independiente | Modelo de embeddings. | Configuración completa del modelo de representación semántica. |
| Generación del ranking | Top-10, con Top-20 como análisis complementario. | Conservación del Top-20 por candidato y modelo. |
| Análisis de similitud | Promedio de similitud del coseno para Top-10 y Top-20. | Similitud utilizada como criterio de ordenamiento, sin calcular dichos promedios. |
| Etiquetado | Revisión humana de las recomendaciones. | Etiquetado mediante Claude Opus 5.5. |
| Escala de relevancia | Escala ordinal 0, 1 y 2. | Se mantuvo la escala ordinal. |
| Métrica principal | NDCG@10. | Se mantuvo NDCG@10; durante la revisión se sustituyó el IDCG independiente por un IDCG común por candidato. |
| Truncamiento | Sin cuantificación específica. | Análisis retrospectivo de tokens excluidos y puntos de corte. |
| Criterio de selección | Mayor promedio de NDCG@10. | Se mantuvo el criterio principal. |
| Análisis complementario | Estadísticas descriptivas y desempeño individual. | Se conservaron las estadísticas descriptivas y el análisis por candidato. |
| Validación cruzada | No contemplada. | No implementada, debido a la ausencia de entrenamiento o ajuste de los modelos. |

Los ajustes realizados durante el desarrollo permitieron consolidar el procedimiento experimental definitivo, manteniendo el propósito central de comparar los modelos de representación semántica y seleccionar una configuración para su incorporación en el sistema de recomendación.

El diseño inicial se conserva como evidencia de la planificación y evolución metodológica de la investigación.

## Archivos y evidencias experimentales

Los materiales correspondientes a este experimento se encuentran disponibles en las siguientes ubicaciones:

- [Diseño experimental inicial](documentacion/diseno_experimental_inicial.md).
- [Notebook de evaluación experimental](notebooks/Experimento.ipynb).
- [Rankings originales de los modelos](resultados/experimento_modelos/).
- [Ranking etiquetado de MiniLM](resultados/ranking_MiniLM-L12-v2_etiquetado.csv).
- [Ranking etiquetado de MPNet](resultados/ranking_MPNet-base-v2_etiquetado.csv).
- [Ranking etiquetado de DistilUSE](resultados/ranking_DistilUSE_etiquetado.csv).
- [Ranking etiquetado de LaBSE](resultados/ranking_LaBSE_etiquetado.csv).
- [Notebook de visualizaciones complementarias](notebooks/graficos.ipynb).
- [Notebook de truncamiento](notebooks/Analisis_truncamiento.ipynb).
- [Resultados de truncamiento](resultados/truncamiento/).
- [Documentación del procedimiento de etiquetado](documentacion/etiquetado_llm.md).
- [Documentación de reproducibilidad y trazabilidad](documentacion/reproducibilidad.md).

Se conservan los rankings, similitudes y etiquetas como evidencia histórica. Los notebooks y la documentación incorporan las correcciones posteriores; las versiones públicas de los textos pueden requerir redacción de identificadores personales.

