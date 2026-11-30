# Experimento 1 — Selección del modelo

## Evolución del diseño experimental

El presente documento constituye una evolución del [diseño experimental inicial](documentacion/diseno_experimental_inicial.md), elaborado durante la etapa de planificación de la evaluación de los modelos de representación semántica.

Durante el desarrollo de la investigación se realizaron ajustes al procedimiento inicialmente planteado, particularmente en la cantidad de recomendaciones recuperadas, el mecanismo de asignación de etiquetas de relevancia y los criterios de análisis de los resultados.

Se mantuvieron la pregunta de investigación experimental, el objetivo de comparación de los modelos y NDCG@10 como métrica principal de evaluación.

Este documento describe el procedimiento definitivo implementado y utilizado para la selección del modelo de representación semántica del sistema de recomendación.

## Pregunta

¿Qué modelo de embeddings produce el mejor ranking de ofertas laborales para un mismo conjunto de hojas de vida, bajo las condiciones experimentales establecidas?

## Objetivo

Comparar diferentes modelos de embeddings multilingües basados en transformers para identificar cuál presenta un mejor desempeño en la priorización de ofertas laborales relevantes para los perfiles profesionales evaluados.

## Variables controladas

Con el propósito de mantener condiciones comparables entre los modelos, la evaluación experimental se realizó considerando los siguientes elementos:

- Mismos cinco CV de evaluación, pertenecientes a diferentes categorías profesionales.
- Mismo conjunto de 3001 ofertas laborales.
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

Para cada combinación de candidato y modelo de representación semántica se calcularon las puntuaciones de similitud entre la hoja de vida y las 3001 ofertas laborales.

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
| Ofertas comparadas por candidato y modelo | 3001 |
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

Para realizar el etiquetado se suministraron conjuntamente los cuatro archivos CSV correspondientes a los rankings generados por los modelos evaluados.

Cada archivo contenía cien registros, correspondientes a veinte recomendaciones por cada uno de los cinco candidatos.

La asignación de relevancia se realizó mediante una escala ordinal de tres niveles:

- 0 = irrelevante.
- 1 = parcialmente relevante.
- 2 = altamente relevante.

Esta escala permitió representar diferentes grados de pertinencia, en lugar de utilizar una clasificación exclusivamente binaria.

De acuerdo con la información reportada por el modelo de lenguaje durante el procedimiento, los 400 registros correspondían a 315 parejas únicas de candidatos y ofertas laborales.

Las valoraciones asignadas a las parejas repetidas fueron reutilizadas en los respectivos rankings.

Posteriormente, se realizó una comprobación manual puntual de diez parejas repetidas, con el propósito de verificar la consistencia de las etiquetas asignadas entre los diferentes rankings.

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

Para cada combinación de modelo y candidato se realizó el siguiente procedimiento:

1. Ordenamiento descendente de las veinte ofertas recuperadas según su puntuación de similitud.
2. Selección de las diez primeras posiciones para el cálculo de DCG@10.
3. Ordenamiento descendente de las veinte etiquetas de relevancia.
4. Selección de las diez primeras posiciones del ordenamiento ideal para el cálculo de IDCG@10.
5. Cálculo de NDCG@10 mediante la división de DCG@10 entre IDCG@10.

En los casos en los que IDCG@10 fuera igual a cero, la implementación retorna un valor NaN.

El IDCG se calculó de manera independiente para cada combinación de modelo y candidato, utilizando las veinte ofertas recuperadas por el modelo correspondiente.

En consecuencia, los modelos no compartieron un mismo ordenamiento ideal de referencia para cada candidato. Los resultados deben interpretarse como una medida de la calidad relativa del ordenamiento dentro de los conjuntos recuperados por cada modelo.

Esta característica constituye una consideración metodológica relevante para la interpretación de los resultados y se desarrolla en la discusión y las limitaciones de la investigación.

## Criterio de selección del modelo

El criterio principal de selección correspondió al mayor promedio observado de NDCG@10 considerando los cinco perfiles profesionales evaluados.

Adicionalmente, se analizaron los siguientes estadísticos descriptivos:

- Promedio de NDCG@10.
- Mediana.
- Desviación estándar.
- Valor mínimo.
- Valor máximo.

También se examinó el comportamiento individual de los modelos para cada candidato, con el propósito de identificar diferencias de desempeño entre las categorías profesionales evaluadas.

### Resultados generales

| Modelo | Promedio | Mediana | Desviación estándar | Mínimo | Máximo |
|---|---:|---:|---:|---:|---:|
| MiniLM | 0.695218 | 0.683841 | 0.186392 | 0.432406 | 0.926636 |
| MPNet | 0.645995 | 0.605994 | 0.093955 | 0.532018 | 0.750902 |
| DistilUSE | 0.644848 | 0.537356 | 0.255206 | 0.391673 | 1.000000 |
| LaBSE | 0.758383 | 0.761458 | 0.151913 | 0.533888 | 0.955831 |

LaBSE obtuvo el mayor promedio y la mayor mediana de NDCG@10 entre los cuatro modelos evaluados.

Asimismo, presentó el mayor valor mínimo observado, aunque no obtuvo el mejor resultado individual para todos los candidatos ni la menor desviación estándar.

De acuerdo con el criterio principal de selección establecido, LaBSE fue seleccionado como modelo de representación semántica para la arquitectura definitiva del sistema de recomendación y la posterior evaluación humana.

Esta selección se encuentra delimitada por los perfiles profesionales, los conjuntos de datos y las condiciones metodológicas utilizadas durante la evaluación experimental.

No implica establecer una superioridad generalizable de LaBSE frente a los demás modelos de representación semántica.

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
- Construcción independiente del IDCG para cada combinación de modelo y candidato.

Estas consideraciones delimitan la interpretación de los resultados obtenidos y se desarrollan en la discusión y las limitaciones metodológicas del documento de investigación.

## Evolución respecto al diseño experimental inicial

La siguiente tabla sintetiza los principales ajustes realizados entre la planificación inicial y el procedimiento experimental definitivo.

| Elemento | Diseño inicial | Procedimiento definitivo |
|---|---|---|
| Modelos evaluados | Cuatro modelos multilingües preentrenados. | Se mantuvieron los cuatro modelos. |
| Conjunto de evaluación | Cinco CV y 3001 ofertas. | Se mantuvieron las cantidades y se establecieron los perfiles definitivos. |
| Variable independiente | Modelo de embeddings. | Configuración completa del modelo de representación semántica. |
| Generación del ranking | Top-10, con Top-20 como análisis complementario. | Conservación del Top-20 por candidato y modelo. |
| Análisis de similitud | Promedio de similitud del coseno para Top-10 y Top-20. | Similitud utilizada como criterio de ordenamiento, sin calcular dichos promedios. |
| Etiquetado | Revisión humana de las recomendaciones. | Etiquetado mediante Claude Opus 5.5. |
| Escala de relevancia | Escala ordinal 0, 1 y 2. | Se mantuvo la escala ordinal. |
| Métrica principal | NDCG@10. | Se mantuvo NDCG@10 y se documentó su implementación. |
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
- [Notebook de visualización de resultados](notebooks/graficos.ipynb).
- [Documentación del procedimiento de etiquetado](documentacion/etiquetado_llm.md).
- [Documentación de reproducibilidad y trazabilidad](documentacion/reproducibilidad.md).

Los archivos originales y los resultados de ejecución de los notebooks se conservaron con el propósito de facilitar la consulta y verificación de los procedimientos experimentales realizados durante la investigación.

