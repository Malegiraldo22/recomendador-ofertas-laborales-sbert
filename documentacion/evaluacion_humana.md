# Evaluación humana del sistema de recomendación

## 1. Objetivo

La evaluación humana tuvo como propósito examinar la pertinencia de las recomendaciones generadas por el sistema desde la perspectiva de los candidatos, utilizando el modelo de representación semántica seleccionado durante la evaluación experimental.

Esta etapa permitió analizar el comportamiento del sistema ante diferentes perfiles profesionales y ofertas laborales disponibles en plataformas de empleo al momento de realizar la prueba.

## 2. Selección de los perfiles profesionales

Para la evaluación se contó con cinco perfiles profesionales seleccionados de manera no probabilística. Cuatro correspondieron a participantes externos a la investigación y uno al propio investigador, quien valoró las recomendaciones asociadas con su hoja de vida.

- Analista de datos (investigador).
- Coordinador de ventas.
- Desarrollo de negocio.
- Ingeniería química.
- Recursos humanos.

Las hojas de vida fueron suministradas voluntariamente y se sometieron a procedimientos destinados a reducir la presencia de información personal identificable y conservar el contenido relacionado con las trayectorias profesionales. Durante la revisión posterior se identificaron limitaciones en el módulo de anonimización y enlaces identificables en la hoja de vida del investigador. Estas circunstancias se describen en la sección 10.

Los documentos fueron utilizados con fines académicos durante el proceso de generación y evaluación de las recomendaciones.

## 3. Adquisición de ofertas laborales

La adquisición de ofertas laborales se realizó mediante el módulo de recuperación implementado utilizando la librería JobSpy, a partir de consultas realizadas en las plataformas LinkedIn e Indeed.

Para cada perfil profesional se establecieron seis términos de búsqueda relacionados con su área de desempeño, conocimientos, herramientas y experiencia profesional.

### 3.1. Parámetros de búsqueda

| Parámetro | Configuración |
|---|---|
| Plataformas | LinkedIn e Indeed |
| Ubicación | Colombia |
| Términos de búsqueda por perfil | 6 |
| Resultados solicitados por plataforma y consulta | 20 |
| Antigüedad máxima de publicación | 96 horas |
| Exclusividad de trabajo remoto | No |
| Pausa configurada | 5 segundos |
| Número máximo de reintentos | 2 |
| Formato de descripción | Markdown |

La cantidad de resultados solicitados constituye un parámetro de búsqueda y no garantiza que las plataformas devuelvan el número total de ofertas requerido.

La pausa configurada corresponde al parámetro del módulo de recuperación y no representa una medición del intervalo efectivo entre todas las consultas realizadas.

### 3.2. Términos de búsqueda

| Perfil profesional | Términos utilizados |
|---|---|
| Analista de datos | Data Scientist, Python, SQL, Machine Learning, Power BI, Streamlit |
| Coordinador de ventas | Coordinador de Ventas, Retail, Consumo Masivo, Hard Discount, Dark Store, KPIs |
| Desarrollo de negocio | Product Owner, Scrum, Jira, OKRs, Transformación Digital, Fintech |
| Ingeniería química | Ingeniera Química, Ingeniería de Procesos, SmartPlant, SPPID, Oil & Gas, P&ID |
| Recursos humanos | Recursos Humanos, Talento Humano, Selección, Contratación, Clima Organizacional, Auditorías |

Las ofertas recuperadas mediante las diferentes consultas fueron consolidadas por perfil profesional, realizando un procedimiento de eliminación de registros duplicados mediante la URL de publicación dentro de cada categoría.

### 3.3. Resultados de la adquisición

| Perfil profesional | Ofertas recuperadas |
|---|---:|
| Analista de datos | 116 |
| Coordinador de ventas | 119 |
| Desarrollo de negocio | 116 |
| Ingeniería química | 103 |
| Recursos humanos | 161 |
| Total | 615 |

El total corresponde a la suma de los registros consolidados por categoría profesional. No representa necesariamente 615 ofertas únicas entre todas las categorías, debido a que la eliminación de duplicados se realizó de manera independiente para cada perfil.

## 4. Generación de recomendaciones

Para la generación de las recomendaciones se utilizó LaBSE, seleccionado durante la evaluación experimental de los cuatro modelos de representación semántica.

El procedimiento comprendió las siguientes etapas:

1. Preparación del documento correspondiente a la hoja de vida.
2. Preparación de los documentos correspondientes a las ofertas laborales.
3. Generación de embeddings mediante LaBSE.
4. Cálculo de la similitud del coseno entre el perfil profesional y las ofertas recuperadas para su categoría.
5. Ordenamiento descendente de las ofertas según su puntuación de similitud.
6. Selección de las veinte ofertas laborales mejor posicionadas.

Cada perfil profesional fue comparado exclusivamente con el conjunto de ofertas recuperadas mediante los términos de búsqueda asociados a su categoría.

Como resultado, se generaron cinco rankings de veinte recomendaciones cada uno, conformando un total de cien parejas de candidatos y ofertas laborales para la evaluación humana.

## 5. Procedimiento de valoración

Las veinte recomendaciones correspondientes a cada perfil fueron presentadas al respectivo participante para que evaluara su pertinencia de acuerdo con su trayectoria profesional.

Con el propósito de reducir la influencia del ordenamiento generado por el sistema sobre las valoraciones, las ofertas laborales fueron presentadas en orden aleatorio, sin proporcionar información sobre su posición original en el ranking ni su puntuación de similitud semántica.

Cada participante evaluó las recomendaciones correspondientes a su propio perfil profesional. De las cien valoraciones obtenidas, ochenta correspondieron a los cuatro participantes externos y veinte a la autoevaluación del investigador. El conocimiento previo del investigador sobre el sistema constituye una posible fuente de sesgo, aun cuando el protocolo contempló la presentación aleatoria y el ocultamiento de las puntuaciones y posiciones originales.

Se utilizó una escala ordinal de tres niveles de relevancia, equivalente a la empleada durante la evaluación experimental de los modelos.

| Valor | Nivel de relevancia |
|---|---|
| 0 | Irrelevante |
| 1 | Parcialmente relevante |
| 2 | Altamente relevante |

Las valoraciones obtenidas fueron incorporadas a los archivos correspondientes a los rankings originales, permitiendo relacionar las etiquetas de relevancia con las posiciones y puntuaciones de similitud generadas por el sistema.

## 6. Evaluación de los rankings

La pertinencia del ordenamiento generado por el sistema fue evaluada mediante NDCG@10.

Para cada perfil profesional, el DCG se calculó considerando las etiquetas de relevancia de las diez primeras posiciones del ranking original.

El IDCG se obtuvo mediante el ordenamiento descendente de las veinte etiquetas de relevancia correspondientes al perfil evaluado, considerando posteriormente las diez primeras posiciones de dicho ordenamiento ideal.

El cálculo se realizó de manera independiente para cada uno de los cinco perfiles profesionales. A diferencia del experimento de selección de modelos, en esta etapa únicamente se evaluó LaBSE, por lo que la referencia ideal de cada participante se construyó con las veinte ofertas valoradas. El recálculo con IDCG común por candidato efectuado en el experimento comparativo no modifica este procedimiento ni los valores individuales de la evaluación humana.

La implementación del procedimiento de evaluación se encuentra disponible en el notebook [prueba_humana.ipynb](../notebooks/prueba_humana.ipynb).

## 7. Resultados de la evaluación humana

### 7.1. Distribución de las etiquetas de relevancia

| Perfil profesional | Irrelevante (0) | Parcialmente relevante (1) | Altamente relevante (2) | Total |
|---|---:|---:|---:|---:|
| Analista de datos | 3 | 11 | 6 | 20 |
| Coordinador de ventas | 4 | 5 | 11 | 20 |
| Desarrollo de negocio | 10 | 6 | 4 | 20 |
| Ingeniería química | 8 | 10 | 2 | 20 |
| Recursos humanos | 7 | 5 | 8 | 20 |
| Total | 32 | 37 | 31 | 100 |

### 7.2. Resultados individuales de NDCG@10

| Perfil profesional | Tipo de participación | NDCG@10 |
|---|---|---:|
| Analista de datos | Investigador | 0.743926 |
| Coordinador de ventas | Externa | 0.909543 |
| Desarrollo de negocio | Externa | 0.391875 |
| Ingeniería química | Externa | 0.447682 |
| Recursos humanos | Externa | 0.655879 |

### 7.3. Estadísticas descriptivas

| Estadístico | NDCG@10 |
|---|---:|
| Promedio | 0.629781 |
| Mediana | 0.655879 |
| Desviación estándar | 0.213153 |
| Mínimo | 0.391875 |
| Máximo | 0.909543 |

Los resultados evidencian diferencias en el comportamiento del sistema entre los perfiles profesionales evaluados.

### 7.4. Análisis de sensibilidad de la evaluación humana

Con el propósito de examinar la sensibilidad de los resultados agregados ante la inclusión del perfil del investigador, se compararon los estadísticos de los cinco perfiles originales con los correspondientes exclusivamente a los cuatro participantes externos. Se conservaron los rankings, las etiquetas de relevancia y los valores individuales de NDCG@10; únicamente se modificó el conjunto de perfiles utilizado para calcular los estadísticos descriptivos.

| Indicador | Evaluación completa | Participantes externos |
|---|---:|---:|
| Participantes | 5 | 4 |
| Valoraciones | 100 | 80 |
| Promedio NDCG@10 | 0.629781 | 0.601245 |
| Mediana | 0.655879 | 0.551781 |
| Desviación estándar muestral | 0.213153 | 0.234840 |
| Mínimo | 0.391875 | 0.391875 |
| Máximo | 0.909543 | 0.909543 |

Al excluir el perfil de analista de datos, el promedio disminuyó en 0.028536 puntos de NDCG@10, equivalente aproximadamente al 4.53 % del promedio original. La mediana disminuyó y la desviación estándar aumentó, mientras que los valores extremos permanecieron sin cambios.

Esta diferencia describe el efecto de excluir un caso sobre los estadísticos agregados y no constituye una estimación directa del sesgo asociado con la participación del investigador. No es posible distinguir el efecto de su conocimiento previo del sistema del efecto de las características particulares de su perfil y de las ofertas evaluadas.

Los resultados mantienen su carácter exploratorio. Una evaluación con una muestra más amplia y constituida exclusivamente por participantes externos al desarrollo del sistema se plantea como trabajo futuro.

El análisis detallado de estos resultados, sus posibles explicaciones y sus implicaciones metodológicas se presenta en los capítulos de resultados, discusión y conclusiones del documento de investigación.

## 8. Archivos y evidencias de la evaluación

Los materiales correspondientes a la evaluación humana se encuentran organizados de la siguiente manera:

### 8.1. Implementación

- [Notebook de evaluación humana](../notebooks/prueba_humana.ipynb).
- [Módulo de recuperación de ofertas laborales](../recuperacion/scraper.py).
- [Módulo de preparación documental](../preprocesamiento/documentos.py).
- [Módulo de anonimización](../preprocesamiento/anonimizador.py).
- [Módulo de representación semántica](../representacion/sbert_scorer.py).
- [Módulo de generación de rankings](../ranking/ranker.py).

### 8.2. Documentos de entrada

- [Hojas de vida para consulta](../datos/cv/), sujetas a revisión de privacidad y a las autorizaciones correspondientes.
- [Documentos consolidados de los perfiles profesionales](../notebooks/cvs.csv).

### 8.3. Rankings originales

Los rankings generados antes del procedimiento de valoración humana se encuentran disponibles en el directorio:

- [Rankings de la evaluación humana](../resultados/prueba_humana/).

### 8.4. Rankings etiquetados

Los archivos que contienen las valoraciones de relevancia suministradas por los participantes se encuentran disponibles en el directorio:

- [Resultados etiquetados de la evaluación humana](../resultados/prueba_humana_clasificacion/).

### 8.5. Resultados consolidados

- [Resultados consolidados de la evaluación humana](../notebooks/resultados_cv.csv).

### 8.6. Análisis de sensibilidad

Los siguientes archivos se generan mediante las celdas de análisis de sensibilidad del notebook de evaluación humana:

- `../resultados/prueba_humana/analisis_sensibilidad_humana.csv`: estadísticos comparativos.
- `../resultados/prueba_humana/ndcg10_evaluacion_humana.csv`: valores individuales y tipo de participación.
- `../graficas/sensibilidad_evaluacion_humana.png`: visualización comparativa del promedio.

Los rankings y las etiquetas originales se mantienen como referencia histórica del cálculo de las métricas. Las versiones públicas de los documentos deben distinguirse de los insumos originales cuando se realicen modificaciones para retirar información identificable.

## 9. Consideraciones sobre la reproducibilidad

Debido al carácter dinámico de las plataformas de publicación de ofertas laborales, la ejecución posterior del procedimiento de adquisición de vacantes puede generar conjuntos de resultados diferentes a los obtenidos durante la evaluación original.

No se dispone de un archivo independiente que contenga la totalidad del conjunto de ofertas recuperadas durante la ejecución original de la prueba humana.

Por esta razón, se conservaron los notebooks con sus resultados de ejecución, los archivos correspondientes a los rankings generados y las valoraciones de relevancia suministradas por los participantes.

Los rankings y las etiquetas conservadas permiten verificar los valores de NDCG@10 y reproducir el análisis de sensibilidad sin requerir una nueva consulta a las plataformas de empleo. La reproducción de la generación original de recomendaciones no está garantizada, debido a la falta del conjunto completo de ofertas y a las modificaciones posteriores del módulo de anonimización y de los documentos destinados a consulta pública.

La conservación de estos registros facilita la trazabilidad de los resultados reportados, aunque no garantiza la reconstrucción íntegra del conjunto original de vacantes recuperadas.

## 10. Consideraciones metodológicas y éticas

La evaluación humana se realizó sobre un conjunto de cinco perfiles profesionales seleccionados de manera no probabilística. Por tanto, los resultados permiten examinar el comportamiento del sistema en los casos evaluados, sin establecer conclusiones generalizables sobre la totalidad de los perfiles profesionales.

Las valoraciones corresponden a la perspectiva individual de los participantes respecto a las recomendaciones generadas para sus propias hojas de vida. No se realizó una evaluación de concordancia entre múltiples evaluadores sobre las mismas parejas de candidatos y ofertas laborales.

Asimismo, los resultados de la evaluación humana no constituyen una comparación directa con los obtenidos durante la evaluación experimental de los modelos, debido a las diferencias existentes entre los perfiles profesionales, los conjuntos de ofertas laborales y los procedimientos de asignación de relevancia utilizados en ambas etapas.

### 10.1. Participación del investigador

Uno de los cinco perfiles corresponde al propio investigador, quien participó en el desarrollo del sistema y en la valoración de las recomendaciones asociadas con su hoja de vida. Esta condición constituye una posible fuente de sesgo. El análisis de sensibilidad presentado en la sección 7.4 permite examinar el cambio descriptivo en los resultados al excluir este caso, pero no cuantifica de manera independiente dicho sesgo.

### 10.2. Anonimización y protección de datos personales

Durante la revisión de la implementación se identificó que el modelo `es_core_news_sm` utiliza la etiqueta `PER` para entidades personales, mientras que el módulo original `preprocesamiento/anonimizador.py` filtraba únicamente la etiqueta `PERSON`. Esta inconsistencia impidió que dicho filtro eliminara las entidades etiquetadas como `PER`. También se identificaron enlaces que permitían establecer la identidad del titular del CV de analista de datos.

La corrección del módulo consiste en reconocer la etiqueta `PER` y mantener la compatibilidad con `PERSON`. La revisión de los materiales destinados a consulta pública debe retirar los enlaces y demás identificadores personales residuales. Los resultados históricos corresponden a la implementación original; el análisis de sensibilidad no implica una nueva generación de embeddings ni permite determinar el efecto de la información residual sobre los rankings.

La participación fue voluntaria y los documentos se utilizaron con fines académicos. No se implementó un procedimiento formal de consentimiento informado. La consulta y distribución de las hojas de vida y de otros materiales que contengan información personal deben limitarse a lo autorizado por sus titulares. Los documentos que no cuenten con garantías suficientes de protección de datos o autorización de difusión no deben mantenerse disponibles públicamente.

Las implicaciones de estas consideraciones se desarrollan en la discusión de resultados y en las limitaciones metodológicas del documento de investigación.

