# Sistema de recomendación semántica de ofertas laborales mediante representaciones vectoriales de perfiles profesionales

Repositorio complementario del trabajo de grado de la Maestría en Analítica de Datos de la Universidad Central.

El proyecto tiene como objetivo desarrollar un sistema de recomendación de ofertas laborales basado en técnicas de procesamiento de lenguaje natural (NLP), orientado a la priorización de vacantes relevantes desde la perspectiva del candidato.

El sistema utiliza modelos preentrenados de representación semántica multilingüe, embeddings y similitud del coseno para generar rankings de ofertas laborales a partir del contenido de las hojas de vida.

## Características principales

- Recuperación de ofertas laborales mediante JobSpy.
- Extracción, anonimización y preparación de documentos.
- Representación semántica mediante Sentence Transformers.
- Generación de rankings mediante similitud del coseno.
- Comparación experimental de cuatro modelos de embeddings.
- Evaluación de la pertinencia de las recomendaciones mediante NDCG@10.
- Evaluación humana con cinco perfiles profesionales.

## Estructura del repositorio

| Directorio | Contenido |
|---|---|
| datos/ | Conjuntos de datos y documentos utilizados. |
| documentacion/ | Documentación técnica, metodológica y experimental. |
| notebooks/ | Exploraciones, pruebas, experimentos y visualizaciones. |
| preprocesamiento/ | Extracción, anonimización y preparación documental. |
| recuperacion/ | Recuperación de ofertas laborales. |
| representacion/ | Generación de embeddings. |
| scoring/ | Cálculo de similitud semántica. |
| ranking/ | Generación y ordenamiento de recomendaciones. |
| evaluacion/ | Procedimientos de evaluación. |
| resultados/ | Rankings originales y resultados etiquetados. |

## Instalación

El proyecto fue desarrollado utilizando Python 3.12. Se recomienda crear un entorno virtual independiente e instalar las dependencias mediante:

    python -m pip install -r requirements.txt

Para instalar los modelos lingüísticos utilizados durante el preprocesamiento:

    python -m spacy download es_core_news_sm
    python -m spacy download en_core_web_sm

Los modelos de Sentence Transformers se descargan automáticamente al cargarlos por primera vez.

Las exploraciones preliminares del CUOC también utilizaron el modelo de traducción Helsinki-NLP/opus-mt-en-es.

El archivo requirements.txt proporciona una configuración orientativa del entorno de ejecución. No constituye un registro exacto de todas las versiones históricas de las dependencias y su instalación en un entorno independiente no ha sido verificada.

## Uso del repositorio

Los notebooks constituyen los principales puntos de entrada para consultar y ejecutar los procedimientos desarrollados durante la investigación.

Se recomienda abrirlos desde el directorio notebooks/ para mantener la correspondencia con las rutas relativas utilizadas.

| Notebook | Descripción |
|---|---|
| prueba_proceso.ipynb | Integración y funcionamiento de los componentes del sistema. |
| Experimento.ipynb | Comparación y selección del modelo de representación semántica. |
| prueba_humana.ipynb | Evaluación humana de las recomendaciones generadas mediante LaBSE. |
| graficos.ipynb | Generación de visualizaciones de los resultados. |
| exploracion_cuoc.ipynb | Exploración inicial de la normalización ocupacional. |
| exploracion_cuoc_II.ipynb | Refinamiento de las estrategias de asignación ocupacional. |
| Prueba_representacion_semantica.ipynb | Evaluación preliminar del enriquecimiento documental mediante el CUOC. |

Antes de ejecutar los notebooks, se recomienda revisar las celdas correspondientes a la adquisición de datos y exportación de resultados, dado que algunas pueden realizar nuevas consultas a plataformas de empleo o sobrescribir archivos existentes.

## Reproducibilidad y trazabilidad

El repositorio conserva los conjuntos de datos, las hojas de vida, los rankings, las etiquetas de relevancia y los notebooks con sus resultados originales de ejecución.

Estos materiales permiten consultar las evidencias del desarrollo y verificar los procedimientos experimentales sin necesidad de repetir íntegramente los experimentos.

Debido al carácter dinámico de las plataformas de empleo, una nueva consulta puede generar resultados diferentes a los obtenidos durante la investigación. Para la verificación de los resultados históricos se recomienda utilizar los rankings y las etiquetas de relevancia conservados.

## Documentación complementaria

- [Índice de anexos](documentacion/indice_anexos.md).
- [Diccionario de datos](documentacion/diccionario_datos.md).
- [Diseño experimental definitivo](Experimento.md).
- [Diseño experimental inicial](documentacion/diseno_experimental_inicial.md).
- [Exploración preliminar del CUOC](documentacion/exploracion_cuoc.md).
- [Etiquetado de relevancia mediante LLM](documentacion/etiquetado_llm.md).
- [Evaluación humana](documentacion/evaluacion_humana.md).
- [Reproducibilidad y trazabilidad](documentacion/reproducibilidad.md).

## Finalidad académica

Este repositorio se presenta como material complementario del trabajo de grado y tiene como finalidad facilitar la revisión académica, la consulta de las evidencias experimentales y la comprensión de los procedimientos técnicos y metodológicos desarrollados durante la investigación.
