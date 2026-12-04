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

## 3. Justificación de la exclusión del CUOC

Durante la etapa exploratoria se planteó una comparación entre las 
representaciones vectoriales de las ofertas laborales con y sin 
enriquecimiento ocupacional mediante el CUOC, utilizando el modelo 
paraphrase-multilingual-mpnet-base-v2.

Sin embargo, durante la revisión de la implementación se identificaron 
inconsistencias en el procedimiento de construcción de los documentos 
utilizados para generar los embeddings, debido a que no se garantizó 
la incorporación efectiva del nombre de la ocupación CUOC.

En consecuencia, los resultados de dicha comparación no se consideran 
evidencia válida para determinar el efecto del enriquecimiento 
ocupacional sobre las representaciones semánticas.

La decisión de excluir el CUOC de la arquitectura definitiva se 
fundamenta en las siguientes consideraciones:

- Cobertura parcial de asignación ocupacional, correspondiente al 
  57.15 % de las ofertas laborales en la configuración V3.2.
- Dificultades asociadas con la heterogeneidad de las denominaciones 
  laborales, los títulos genéricos y la ambigüedad ocupacional.
- Ausencia de una validación sistemática de la exactitud de las 
  correspondencias ocupacionales establecidas.
- Posibilidad de introducir información ocupacional incorrecta en 
  los documentos como consecuencia de asignaciones inadecuadas.
- Necesidad de incorporar una etapa adicional de clasificación y 
  validación que excedía el alcance experimental de la investigación.

Considerando estas condiciones, se decidió priorizar una arquitectura 
basada en la representación semántica directa de los documentos, 
concentrando la evaluación experimental en el comportamiento de los 
modelos de representación semántica y evitando introducir variables 
adicionales asociadas con la clasificación ocupacional.

Esta decisión corresponde a una delimitación metodológica y 
arquitectónica de la investigación, y no constituye evidencia de que 
la incorporación de información ocupacional estructurada carezca de 
utilidad para los sistemas de recomendación laboral.

La evaluación formal de la contribución del CUOC a la calidad de las 
recomendaciones se mantiene como una posible línea de trabajo futuro.

## 4. Evidencias y restricciones de reproducibilidad

Los materiales correspondientes a esta exploración se encuentran 
disponibles en los siguientes archivos:

- [Primera exploración del CUOC](../notebooks/exploracion_cuoc.ipynb): 
  estrategias iniciales de normalización y asignación ocupacional.
- [Segunda exploración del CUOC](../notebooks/exploracion_cuoc_II.ipynb): 
  refinamiento de los procedimientos y evaluación de diferentes 
  configuraciones.
- [Prueba de representación semántica](../notebooks/Prueba_representacion_semantica.ipynb): 
  registro histórico de la comparación preliminar de embeddings.
- [Evaluación manual del CUOC](../notebooks/evaluacion_manual_cuoc.csv): 
  registros correspondientes a la revisión manual de asignaciones 
  ocupacionales.
- [Perfiles ocupacionales CUOC 2025](../datos/PerfilesOcupacionales-Excel-CUOC-2025.xlsx): 
  fuente de información ocupacional utilizada durante las exploraciones.

Los notebooks conservan sus resultados originales de ejecución, 
permitiendo consultar las diferentes etapas del proceso exploratorio.

El notebook Prueba_representacion_semantica.ipynb se conserva 
exclusivamente como evidencia histórica del proceso de desarrollo. 
Los resultados correspondientes a la comparación de embeddings con 
y sin enriquecimiento ocupacional no se utilizan como evidencia 
experimental, debido a las inconsistencias identificadas en el 
procedimiento de construcción documental.

Aunque se recuperó una versión del módulo de construcción de 
documentos que incorpora el nombre de la ocupación CUOC, no se 
conserva el código fuente del módulo histórico preprocesamiento.cuoc, 
encargado del procedimiento de enriquecimiento ocupacional.

Asimismo, no es posible verificar de manera concluyente qué versión 
del módulo de construcción documental fue utilizada durante la 
ejecución original de la comparación de embeddings.

Por tanto, los materiales permiten examinar los procedimientos y 
resultados históricos disponibles, aunque no garantizan la 
reproducción íntegra de todas las exploraciones.

Estas restricciones corresponden exclusivamente a la exploración 
preliminar del CUOC. Dicho componente no forma parte de la 
arquitectura definitiva ni interviene en el experimento de selección 
del modelo o en la evaluación humana.

El desarrollo de estas exploraciones, las dificultades identificadas 
y la justificación de la exclusión del CUOC se presentan en las 
secciones correspondientes del documento de investigación.