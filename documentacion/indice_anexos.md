# Índice de anexos

Los siguientes anexos reúnen los materiales técnicos, metodológicos y experimentales que complementan el documento del trabajo de grado.

| Anexo | Nombre | Material |
|---|---|---|
| A | Repositorio y documentación técnica | [README.md](../README.md), [requirements.txt](../requirements.txt), [reproducibilidad.md](reproducibilidad.md). |
| B | Conjuntos de datos | [diccionario_datos.md](diccionario_datos.md), [ofertas.csv](../datos/ofertas.csv), [resumes.csv](../datos/resumes.csv), [Perfiles ocupacionales CUOC 2025](../datos/PerfilesOcupacionales-Excel-CUOC-2025.xlsx). |
| C | Exploración preliminar del CUOC | [exploracion_cuoc.md](exploracion_cuoc.md), [exploracion_cuoc.ipynb](../notebooks/exploracion_cuoc.ipynb), [exploracion_cuoc_II.ipynb](../notebooks/exploracion_cuoc_II.ipynb), [Prueba_representacion_semantica.ipynb](../notebooks/Prueba_representacion_semantica.ipynb), [evaluacion_manual_cuoc.csv](../notebooks/evaluacion_manual_cuoc.csv). |
| D | Implementación del sistema de recomendación | Módulos de [preprocesamiento](../preprocesamiento/), [recuperación](../recuperacion/), [representación semántica y cálculo de similitud](../representacion/), [ranking](../ranking/) y [evaluación](../evaluacion/). Notebook [prueba_proceso.ipynb](../notebooks/prueba_proceso.ipynb). |
| E | Evaluación experimental de los modelos | [Diseño experimental inicial](diseno_experimental_inicial.md), [diseño experimental definitivo](../Experimento.md), [Experimento.ipynb](../notebooks/Experimento.ipynb), [rankings experimentales](../resultados/experimento_modelos/). |
| F | Etiquetado de relevancia mediante LLM | [etiquetado_llm.md](etiquetado_llm.md) y los rankings etiquetados de [MiniLM](../resultados/ranking_MiniLM-L12-v2_etiquetado.csv), [MPNet](../resultados/ranking_MPNet-base-v2_etiquetado.csv), [DistilUSE](../resultados/ranking_DistilUSE_etiquetado.csv) y [LaBSE](../resultados/ranking_LaBSE_etiquetado.csv). |
| G | Evaluación humana del sistema | [evaluacion_humana.md](evaluacion_humana.md), [prueba_humana.ipynb](../notebooks/prueba_humana.ipynb), [hojas de vida](../datos/cv/), [cvs.csv](../notebooks/cvs.csv), [rankings originales](../resultados/prueba_humana/), [rankings etiquetados](../resultados/prueba_humana_clasificacion/) y [resultados_cv.csv](../notebooks/resultados_cv.csv). |
| H | Cálculo de métricas y visualización de resultados | Implementación de NDCG@10 en [Experimento.ipynb](../notebooks/Experimento.ipynb) y [prueba_humana.ipynb](../notebooks/prueba_humana.ipynb). Visualizaciones complementarias en [graficos.ipynb](../notebooks/graficos.ipynb). Análisis de sensibilidad en [prueba_humana.ipynb](../notebooks/prueba_humana.ipynb). Cuantificación del truncamiento en [Analisis_truncamiento.ipynb](../notebooks/Analisis_truncamiento.ipynb), [resultados](../resultados/truncamiento/) y [gráficas](../graficas/). |

## Conservación de los materiales

Los conjuntos de datos, rankings y etiquetas se conservan como evidencias de la investigación. Los notebooks y documentos incorporan las correcciones metodológicas posteriores, distinguiendo los resultados históricos de los corregidos. Las versiones destinadas a publicación deben proteger la información personal identificable. La exploración semántica preliminar del CUOC se conserva solo para trazabilidad y no constituye una comparación válida de enriquecimiento ocupacional.

Los materiales se presentan como evidencia complementaria del trabajo de grado y están destinados a la revisión académica de sus componentes técnicos, metodológicos y experimentales.

Las consideraciones relacionadas con la reproducción de los procedimientos y la verificación de los resultados se describen en el documento [Reproducibilidad y trazabilidad](reproducibilidad.md).
