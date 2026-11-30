# Exploración preliminar de la normalización ocupacional mediante el CUOC

## 1. Objetivo

Durante el desarrollo del sistema de recomendación se exploró la incorporación de la Clasificación Única de Ocupaciones para Colombia (CUOC) como mecanismo de normalización de las denominaciones de los cargos presentes en las ofertas laborales.

El propósito fue determinar si la incorporación de información ocupacional estandarizada podía contribuir a la representación semántica de las ofertas y, posteriormente, a la pertinencia de las recomendaciones.

## 2. Exploración y asignación ocupacional

Inicialmente, se realizó una comparación exacta entre las denominaciones de los cargos de las 3001 ofertas laborales y las denominaciones ocupacionales registradas en el CUOC. Este procedimiento alcanzó una cobertura del 4.87 %.

A partir de este resultado, se desarrollaron sucesivas estrategias de asignación ocupacional que incorporaron:

- Limpieza y normalización de las denominaciones de los cargos.
- Normalización morfológica de los términos.
- Expansión de abreviaturas y traducción de denominaciones en inglés.
- Representación textual mediante TF-IDF y similitud del coseno.
- Criterios de afinidad léxica.
- Umbrales de similitud y criterios de control de ambigüedad.
- Revisión manual de correspondencias ocupacionales.

Las diferentes iteraciones permitieron ampliar la cobertura de asignación. La configuración V3.2 alcanzó una cobertura del 57.15 %, correspondiente a 1715 de las 3001 ofertas laborales.

Sin embargo, el incremento de la cobertura no implica necesariamente una mejora en la exactitud de las asignaciones. Durante las exploraciones se identificaron dificultades relacionadas con denominaciones genéricas, ambigüedad ocupacional y correspondencias léxicas que no necesariamente reflejaban las funciones reales de los cargos.

## 3. Evaluación preliminar de la representación semántica

Posteriormente, se realizó una comparación entre las representaciones vectoriales de las ofertas laborales con y sin enriquecimiento ocupacional mediante el CUOC, utilizando el modelo paraphrase-multilingual-mpnet-base-v2.

En ambas configuraciones se obtuvieron matrices de embeddings de dimensiones 3001 × 768.

La comparación mediante distancia euclidiana presentó los siguientes resultados:

| Indicador | Resultado |
|---|---:|
| Distancia euclidiana promedio | 3.9517 × 10⁻⁸ |
| Distancia euclidiana máxima | 2.2411 × 10⁻⁶ |
| Ofertas con distancia superior a 10⁻⁶ | 84 |

Las diferencias observadas entre las representaciones vectoriales fueron reducidas. No obstante, no se dispone de una comparación mediante NDCG@10 que permita establecer el efecto del enriquecimiento ocupacional sobre la pertinencia de las recomendaciones.

Considerando las dificultades de asignación ocupacional y la ausencia de evidencia concluyente sobre su contribución al sistema, se decidió no incorporar el CUOC en la arquitectura definitiva, priorizando la representación semántica directa de los documentos.

Esta decisión no implica descartar la utilidad de las clasificaciones ocupacionales en sistemas de recomendación, sino delimitar su incorporación dentro del alcance de la investigación.

## 4. Evidencias y restricciones de reproducibilidad

Los materiales correspondientes a esta exploración se encuentran disponibles en los siguientes archivos:

- [Primera exploración del CUOC](../notebooks/exploracion_cuoc.ipynb): estrategias iniciales de normalización y asignación ocupacional.
- [Segunda exploración del CUOC](../notebooks/exploracion_cuoc_II.ipynb): refinamiento de los procedimientos y evaluación de diferentes configuraciones.
- [Prueba de representación semántica](../notebooks/Prueba_representacion_semantica.ipynb): comparación preliminar de embeddings con y sin enriquecimiento ocupacional.
- [Evaluación manual del CUOC](../notebooks/evaluacion_manual_cuoc.csv): registros correspondientes a la revisión manual de asignaciones ocupacionales.
- [Perfiles ocupacionales CUOC 2025](../datos/PerfilesOcupacionales-Excel-CUOC-2025.xlsx): fuente de información ocupacional utilizada durante las exploraciones.

Los notebooks conservan sus resultados originales de ejecución, permitiendo consultar las diferentes etapas del proceso exploratorio.

Debido al carácter preliminar de estas pruebas y a las modificaciones realizadas durante el desarrollo del sistema, no se conserva el código fuente del módulo histórico preprocesamiento.cuoc ni la implementación exacta del procedimiento de construcción de los documentos enriquecidos.

Por tanto, los materiales permiten examinar los procedimientos y resultados históricos disponibles, aunque no garantizan la reproducción íntegra de todas las exploraciones.

El desarrollo de estas pruebas y sus implicaciones se presentan en la sección de exploración preliminar del CUOC, la discusión de resultados y las conclusiones del documento de investigación.

