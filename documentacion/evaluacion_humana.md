# Evaluación humana del sistema de recomendación

## 1. Objetivo

La evaluación humana tuvo como propósito examinar la pertinencia de las recomendaciones generadas por el sistema desde la perspectiva de los candidatos, utilizando el modelo de representación semántica seleccionado durante la evaluación experimental.

Esta etapa permitió analizar el comportamiento del sistema ante diferentes perfiles profesionales y ofertas laborales disponibles en plataformas de empleo al momento de realizar la prueba.

## 2. Selección de los perfiles profesionales

Para la evaluación se contó con la participación voluntaria de cinco profesionales pertenecientes a diferentes áreas:

- Analista de datos.
- Coordinador de ventas.
- Desarrollo de negocio.
- Ingeniería química.
- Recursos humanos.

Las hojas de vida fueron suministradas voluntariamente por los participantes, previa eliminación de la información personal identificable, de manera que los documentos recibidos se concentraron en el contenido relacionado con sus trayectorias profesionales.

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

Cada participante evaluó las recomendaciones correspondientes a su propio perfil profesional.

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

El cálculo se realizó de manera independiente para cada uno de los cinco perfiles profesionales.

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

| Perfil profesional | NDCG@10 |
|---|---:|
| Analista de datos | 0.743926 |
| Coordinador de ventas | 0.909543 |
| Desarrollo de negocio | 0.391875 |
| Ingeniería química | 0.447682 |
| Recursos humanos | 0.655879 |

### 7.3. Estadísticas descriptivas

| Estadístico | NDCG@10 |
|---|---:|
| Promedio | 0.629781 |
| Mediana | 0.655879 |
| Desviación estándar | 0.213153 |
| Mínimo | 0.391875 |
| Máximo | 0.909543 |

Los resultados evidencian diferencias en el comportamiento del sistema entre los perfiles profesionales evaluados.

El análisis detallado de estos resultados, sus posibles explicaciones y sus implicaciones metodológicas se presenta en los capítulos de resultados, discusión y conclusiones del documento de investigación.

## 8. Archivos y evidencias de la evaluación

Los materiales correspondientes a la evaluación humana se encuentran organizados de la siguiente manera:

### 8.1. Implementación

- [Notebook de evaluación humana](../notebooks/prueba_humana.ipynb).
- [Módulo de recuperación de ofertas laborales](../recuperacion/scraper.py).
- [Módulo de preparación documental](../preprocesamiento/documentos.py).
- [Módulo de representación semántica](../representacion/sbert_scorer.py).
- [Módulo de generación de rankings](../ranking/ranker.py).

### 8.2. Documentos de entrada

- [Hojas de vida utilizadas](../datos/cv/).
- [Documentos consolidados de los perfiles profesionales](../notebooks/cvs.csv).

### 8.3. Rankings originales

Los rankings generados antes del procedimiento de valoración humana se encuentran disponibles en el directorio:

- [Rankings de la evaluación humana](../resultados/prueba_humana/).

### 8.4. Rankings etiquetados

Los archivos que contienen las valoraciones de relevancia suministradas por los participantes se encuentran disponibles en el directorio:

- [Resultados etiquetados de la evaluación humana](../resultados/prueba_humana_clasificacion/).

### 8.5. Resultados consolidados

- [Resultados consolidados de la evaluación humana](../notebooks/resultados_cv.csv).

Los archivos originales y los resultados de ejecución de los notebooks se conservaron sin modificaciones, con el propósito de mantener la trazabilidad de los procedimientos y resultados obtenidos durante la investigación.

## 9. Consideraciones sobre la reproducibilidad

Debido al carácter dinámico de las plataformas de publicación de ofertas laborales, la ejecución posterior del procedimiento de adquisición de vacantes puede generar conjuntos de resultados diferentes a los obtenidos durante la evaluación original.

No se dispone de un archivo independiente que contenga la totalidad del conjunto de ofertas recuperadas durante la ejecución original de la prueba humana.

Por esta razón, se conservaron los notebooks con sus resultados de ejecución, los archivos correspondientes a los rankings generados y las valoraciones de relevancia suministradas por los participantes.

Estos materiales permiten consultar las evidencias históricas disponibles y verificar el procedimiento de evaluación aplicado, sin requerir una nueva consulta a las plataformas de empleo.

La conservación de estos registros facilita la trazabilidad de los resultados reportados, aunque no garantiza la reconstrucción íntegra del conjunto original de vacantes recuperadas.

## 10. Consideraciones metodológicas y éticas

La evaluación humana se realizó sobre un conjunto de cinco perfiles profesionales seleccionados de manera no probabilística. Por tanto, los resultados permiten examinar el comportamiento del sistema en los casos evaluados, sin establecer conclusiones generalizables sobre la totalidad de los perfiles profesionales.

Las valoraciones corresponden a la perspectiva individual de los participantes respecto a las recomendaciones generadas para sus propias hojas de vida. No se realizó una evaluación de concordancia entre múltiples evaluadores sobre las mismas parejas de candidatos y ofertas laborales.

Asimismo, los resultados de la evaluación humana no constituyen una comparación directa con los obtenidos durante la evaluación experimental de los modelos, debido a las diferencias existentes entre los perfiles profesionales, los conjuntos de ofertas laborales y los procedimientos de asignación de relevancia utilizados en ambas etapas.

La participación fue voluntaria y los documentos fueron suministrados previa eliminación de información personal identificable. No se implementó un procedimiento formal de consentimiento informado.

Los documentos profesionales y las evidencias asociadas a la evaluación se conservan como materiales de investigación de acceso restringido. Su consulta y distribución deben considerar las condiciones de protección de datos personales y las autorizaciones correspondientes.

Las implicaciones de estas consideraciones se desarrollan en la discusión de resultados y en las limitaciones metodológicas del documento de investigación.

