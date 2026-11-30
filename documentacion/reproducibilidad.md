# Reproducibilidad y trazabilidad de la investigación

## 1. Conservación de los materiales

El repositorio reúne el código fuente, los conjuntos de datos, los notebooks, los resultados experimentales y la documentación complementaria correspondientes al desarrollo del sistema de recomendación.

Los archivos originales se conservaron sin modificaciones, incluyendo los resultados de ejecución y los metadatos de los notebooks, con el propósito de mantener la trazabilidad de los procedimientos realizados durante la investigación.

Los notebooks constituyen los principales puntos de entrada para la consulta y ejecución de los procedimientos experimentales.

## 2. Trazabilidad de los procedimientos experimentales

La siguiente tabla presenta la correspondencia entre los procedimientos desarrollados y los notebooks que contienen sus respectivas implementaciones y resultados.

| Notebook | Procedimiento documentado |
|---|---|
| exploracion_cuoc.ipynb | Exploración inicial de estrategias de asignación ocupacional. |
| exploracion_cuoc_II.ipynb | Refinamiento de los procedimientos de normalización ocupacional. |
| Prueba_representacion_semantica.ipynb | Comparación preliminar de embeddings con y sin enriquecimiento ocupacional. |
| prueba_proceso.ipynb | Pruebas de integración de los componentes del sistema. |
| Experimento.ipynb | Comparación de modelos de representación semántica y cálculo de NDCG@10. |
| prueba_humana.ipynb | Adquisición de ofertas, generación de recomendaciones y evaluación humana. |
| graficos.ipynb | Generación de visualizaciones de los resultados experimentales. |

## 3. Verificación de los resultados experimentales

Los archivos correspondientes a los rankings originales y sus respectivas versiones etiquetadas se conservaron íntegramente.

Durante la organización de los materiales se verificó la correspondencia entre los identificadores de candidatos, los índices de las ofertas laborales y las puntuaciones de similitud de los cuatro rankings utilizados en la comparación de modelos y sus respectivas versiones etiquetadas.

La implementación del cálculo de NDCG@10 puede consultarse en las siguientes ubicaciones:

| Notebook | Índices de las celdas | Procedimiento |
|---|---|---|
| Experimento.ipynb | 23–26 | Cálculo de NDCG@10 y estadísticas descriptivas de la comparación de modelos. |
| prueba_humana.ipynb | 18–21 | Cálculo de NDCG@10 y estadísticas descriptivas de la evaluación humana. |

Los índices de las celdas comienzan desde cero y corresponden a su posición dentro de cada notebook, no a sus números de ejecución.

La conservación de los rankings, las puntuaciones de similitud y las etiquetas de relevancia permite verificar el cálculo de las métricas reportadas sin necesidad de generar nuevamente los embeddings ni recuperar nuevas ofertas laborales.

Adicionalmente, se conservaron cinco rankings correspondientes a pruebas intermedias en el directorio resultados/experimento_modelos/. Estos archivos forman parte de las evidencias del desarrollo, aunque no se ha establecido su correspondencia con una etapa experimental específica.

## 4. Reproducibilidad de la evaluación humana

La adquisición de ofertas laborales mediante JobSpy depende de la disponibilidad de vacantes en las plataformas consultadas al momento de realizar las búsquedas.

Por tanto, una nueva ejecución del procedimiento de adquisición puede producir un conjunto de ofertas diferente al utilizado durante la evaluación original.

Aunque no se dispone de un archivo independiente que contenga la totalidad de las vacantes recuperadas durante dicha evaluación, se conservaron los rankings originales, las etiquetas de relevancia y los resultados de ejecución de los notebooks.

Para verificar los resultados históricos de la evaluación humana, se recomienda utilizar los archivos existentes y las celdas correspondientes al cálculo de las métricas, sin ejecutar nuevamente el procedimiento de adquisición de ofertas laborales.

## 5. Entorno de ejecución

El sistema fue desarrollado utilizando Python y diferentes librerías de procesamiento de datos, procesamiento de lenguaje natural, representación semántica y recuperación de información.

El archivo [requirements.txt](../requirements.txt) contiene las dependencias identificadas a partir de los módulos y notebooks utilizados durante la investigación.

Se especificaron las versiones de las librerías cuando fue posible identificarlas a partir del inventario del entorno de desarrollo. Para las dependencias cuya versión exacta no pudo establecerse, se conservaron sus denominaciones correspondientes.

Este archivo facilita la configuración del entorno de ejecución, aunque no constituye un registro exacto del estado histórico de todas las dependencias utilizadas durante los experimentos.

La instalación conjunta de las dependencias en un entorno independiente no ha sido verificada.

## 6. Restricciones de reproducibilidad

Durante la consolidación de los materiales se identificaron las siguientes restricciones:

- No se conserva el código fuente del módulo histórico preprocesamiento.cuoc utilizado durante las exploraciones preliminares de asignación ocupacional.
- No se dispone de la implementación exacta del procedimiento histórico de construcción de los documentos enriquecidos mediante el CUOC.
- No se conservan los notebooks correspondientes a las etapas iniciales de limpieza de los conjuntos de datos.
- La disponibilidad de ofertas laborales en las plataformas consultadas puede variar con el tiempo.
- No se dispone de un registro completo de las versiones históricas de todas las dependencias.

Estas restricciones pueden limitar la reproducción integral de determinadas etapas de la investigación, particularmente aquellas correspondientes a las exploraciones preliminares y a la adquisición dinámica de ofertas laborales.

Sin embargo, la conservación de los conjuntos de datos procesados, el código fuente, los notebooks ejecutados, los rankings y las etiquetas de relevancia permite examinar los procedimientos implementados y verificar los resultados experimentales a partir de las evidencias disponibles.

## 7. Protección y disponibilidad de los datos

Los materiales de investigación se comparten con fines académicos y de evaluación, contando con la autorización correspondiente para su consulta.

Las hojas de vida utilizadas durante la evaluación humana fueron suministradas voluntariamente por los participantes, previa eliminación de la información personal identificable.

La disponibilidad de estos materiales tiene como propósito facilitar la revisión de los procedimientos y resultados de la investigación, manteniendo las consideraciones de protección de datos personales descritas en el documento de investigación.

## 8. Documentación complementaria

Para facilitar la consulta de los materiales y su correspondencia con las etapas metodológicas de la investigación, se dispone de los siguientes documentos:

- [Documentación general del proyecto](../README.md).
- [Índice de anexos](indice_anexos.md).
- [Diccionario de datos](diccionario_datos.md).
- [Diseño experimental definitivo](../Experimento.md).
- [Diseño experimental inicial](diseno_experimental_inicial.md).
- [Exploración preliminar del CUOC](exploracion_cuoc.md).
- [Etiquetado de relevancia mediante LLM](etiquetado_llm.md).
- [Evaluación humana del sistema](evaluacion_humana.md).

