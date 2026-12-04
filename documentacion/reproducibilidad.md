# Reproducibilidad y trazabilidad de la investigación

## 1. Conservación de los materiales

El repositorio reúne el código fuente, los conjuntos de datos, los notebooks, los resultados experimentales y la documentación complementaria correspondientes al desarrollo del sistema de recomendación.

Se conservan las evidencias históricas disponibles. Los notebooks y la documentación incorporan las correcciones realizadas durante la revisión académica. Se distinguen las métricas originales de las corregidas y las versiones públicas de los textos pueden diferir de las entradas históricas por razones de protección de datos.

Los notebooks constituyen los principales puntos de entrada para la consulta y ejecución de los procedimientos experimentales.

## 2. Trazabilidad de los procedimientos experimentales

La siguiente tabla presenta la correspondencia entre los procedimientos desarrollados y los notebooks que contienen sus respectivas implementaciones y resultados.

| Notebook | Procedimiento documentado |
|---|---|
| exploracion_cuoc.ipynb | Exploración inicial de estrategias de asignación ocupacional. |
| exploracion_cuoc_II.ipynb | Refinamiento de los procedimientos de normalización ocupacional. |
| Prueba_representacion_semantica.ipynb | Exploración histórica de embeddings; la comparación con y sin CUOC no fue válida y no se utiliza como evidencia cuantitativa. |
| prueba_proceso.ipynb | Pruebas de integración de los componentes del sistema. |
| Experimento.ipynb | Comparación de modelos de representación semántica y cálculo de NDCG@10. |
| prueba_humana.ipynb | Adquisición de ofertas, generación de recomendaciones y evaluación humana. |
| graficos.ipynb | Visualizaciones complementarias de las evaluaciones experimental y humana a partir de los CSV etiquetados. |
| Analisis_truncamiento.ipynb | Cuantificación retrospectiva de tokens excluidos y localización de puntos de corte. |

## 3. Verificación de los resultados experimentales

Los rankings originales y etiquetados conservan sus identificadores, posiciones, puntuaciones de similitud y etiquetas de relevancia; los textos destinados a publicación pueden requerir redacción.

Durante la organización de los materiales se verificó la correspondencia entre los identificadores de candidatos, los índices de las ofertas laborales y las puntuaciones de similitud de los cuatro rankings utilizados en la comparación de modelos y sus respectivas versiones etiquetadas.

La implementación del cálculo de NDCG@10 puede consultarse en las siguientes ubicaciones:

| Notebook | Encabezado o bloque de referencia | Procedimiento |
|---|---|---|
| Experimento.ipynb | Calculo métricas → Validación de datos → Verificación de parejas unicas → Calculo IDCG Común | Cargar rankings, verificar 400 registros y 315 parejas únicas, calcular IDCG común por candidato y NDCG@10 corregido. |
| Experimento.ipynb | Visualizaciones del NDCG@10 corregido | Estadísticas, gráficas y comparación con el procedimiento histórico. |
| prueba_humana.ipynb | Calculo métricas | Cargar rankings humanos etiquetados y calcular NDCG@10 con el ideal individual de cada participante. |
| prueba_humana.ipynb | Análisis de sensibilidad | Comparar cinco perfiles (incluido el investigador) con cuatro externos. |
| graficos.ipynb | Evaluación humana / Experimento comparativo | Gráficas complementarias a partir de los CSV, sin regenerar embeddings. |
| Analisis_truncamiento.ipynb | Medición de longitud efectiva / Localización del punto de truncamiento de los CV | Tokenización y cuantificación retrospectiva. |

Ejecutar desde `notebooks/`. Para reproducir las métricas del experimento y de la prueba humana, ejecutar las importaciones y configuraciones necesarias y continuar directamente desde los encabezados de cálculo de métricas, sin ejecutar las etapas de scraping, preparación de nuevos documentos o generación de embeddings. El IDCG experimental definitivo es común por candidato, construido sobre las parejas únicas recuperadas por los cuatro modelos; el histórico independiente se conserva solo para comparación. En la prueba humana el ideal se obtiene de las veinte ofertas valoradas por cada participante, puesto que se utiliza un único modelo.

La conservación de los rankings, las puntuaciones de similitud y las etiquetas de relevancia permite verificar el cálculo de las métricas reportadas sin necesidad de generar nuevamente los embeddings ni recuperar nuevas ofertas laborales.

Adicionalmente, se conservaron cinco rankings correspondientes a pruebas intermedias en el directorio resultados/experimento_modelos/. Estos archivos forman parte de las evidencias del desarrollo, aunque no se ha establecido su correspondencia con una etapa experimental específica.

## 4. Reproducibilidad de la evaluación humana

La adquisición de ofertas laborales mediante JobSpy depende de la disponibilidad de vacantes en las plataformas consultadas al momento de realizar las búsquedas.

Por tanto, una nueva ejecución del procedimiento de adquisición puede producir un conjunto de ofertas diferente al utilizado durante la evaluación original.

Aunque no se dispone de un archivo independiente que contenga la totalidad de las vacantes recuperadas durante dicha evaluación, se conservaron los rankings originales, las etiquetas de relevancia y los resultados de ejecución de los notebooks.

Para verificar los resultados históricos de la evaluación humana, utilizar los archivos existentes y las celdas correspondientes al cálculo de las métricas, sin ejecutar nuevamente la adquisición de ofertas. El análisis de sensibilidad conserva las métricas individuales y excluye únicamente el perfil del investigador al agregar los cuatro participantes externos. Los CSV consolidados están en `notebooks/cvs.csv` y `notebooks/resultados_cv.csv`; los rankings etiquetados están en `resultados/prueba_humana_clasificacion/`.

### Cuantificación retrospectiva del truncamiento

El notebook [Analisis_truncamiento.ipynb](../notebooks/Analisis_truncamiento.ipynb) utiliza los tokenizadores y las ventanas efectivas de los modelos disponibles. Analiza cinco CV experimentales, 3.001 ofertas experimentales reconstruidas, cinco CV humanos y las cien recomendaciones humanas valoradas. No representa las 615 ofertas recuperadas originalmente durante la prueba humana.

Los archivos de configuración, detalle, resumen y puntos de corte se encuentran en [resultados/truncamiento/](../resultados/truncamiento/). Para consultar las mediciones históricas no es necesario ejecutar el notebook. Para repetirlas se requieren los modelos y tokenizadores correspondientes; las revisiones originales exactas no se registraron. Los resultados pueden variar si cambian los textos por redacción de identificadores o las configuraciones de los modelos. No publicar salidas HTML con CV completos ni fragmentos identificables.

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
- No se dispone de un registro completo de las versiones históricas de todas las dependencias ni de las revisiones exactas de los modelos originales.
- El etiquetado LLM no fue ciego respecto al modelo, el orden y las similitudes; no se evaluó formalmente la concordancia con evaluadores independientes ni el posible sesgo.
- El conjunto ideal común se limita a las parejas recuperadas y etiquetadas.
- La comparación semántica preliminar del CUOC no fue válida; se conserva solo como evidencia histórica.
- La cuantificación del truncamiento no determina su efecto causal sobre NDCG@10.

Estas restricciones pueden limitar la reproducción integral de determinadas etapas de la investigación, particularmente aquellas correspondientes a las exploraciones preliminares y a la adquisición dinámica de ofertas laborales.

Sin embargo, la conservación de los conjuntos de datos procesados, el código fuente, los notebooks ejecutados, los rankings y las etiquetas de relevancia permite examinar los procedimientos implementados y verificar los resultados experimentales a partir de las evidencias disponibles.

## 7. Protección y disponibilidad de los datos

Los materiales están destinados a fines académicos y de evaluación. Su consulta y publicación deben respetar las autorizaciones correspondientes y la protección de los datos personales.

La evaluación humana incluyó cuatro participantes externos y al investigador. La participación fue voluntaria; no se implementó un procedimiento formal de consentimiento informado. Los documentos fueron sometidos a procedimientos orientados a reducir identificadores personales, sin que ello garantice una anonimización completa. Durante la revisión se identificó un error de la etiqueta NER en español (`PERSON` frente a `PER`) y la presencia de enlaces identificables. La implementación del anonimizador se corrigió posteriormente; los rankings y métricas corresponden al procesamiento histórico.

Antes de publicar, revisar PDF, CSV, salidas de notebooks y el historial de Git para detectar identificadores residuales. Las copias públicas redactadas pueden no coincidir exactamente con los textos históricos; conservar los resultados numéricos originales y documentar esta diferencia sin divulgar los datos identificables. No se afirma que la depuración de todos los materiales o del historial haya concluido.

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

