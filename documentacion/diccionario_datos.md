# Diccionario de datos

Este documento describe la estructura, el contenido y la función de los conjuntos de datos utilizados durante el desarrollo y la evaluación del sistema de recomendación de ofertas laborales.

## 1. Conjuntos de datos de entrada

### 1.1. Ofertas laborales

**Archivo:** [ofertas.csv](../datos/ofertas.csv)

**Número de registros:** 3001.

Contiene las ofertas laborales utilizadas durante la evaluación experimental de los modelos de representación semántica, después de los procedimientos de limpieza, transformación y consolidación de la información.

| Variable | Tipo de dato | Descripción |
|---|---|---|
| Unnamed: 0 | Entero | Índice conservado durante la exportación del conjunto de datos. |
| sitio_web | Texto | Plataforma de publicación de la oferta laboral. |
| nombre_vacante | Texto | Denominación del cargo ofrecido. |
| nombre_empresa | Texto | Nombre de la organización que publica la oferta. |
| tamano_empresa | Texto | Clasificación del tamaño de la organización. |
| idioma | Texto | Idioma asociado con la oferta laboral. |
| pais | Texto | País asociado con la ubicación de la oferta. |
| estado | Texto | División administrativa o territorial. |
| ciudad_vacante | Texto | Ciudad asociada con la ubicación de la oferta. |
| descripcion | Texto | Descripción de la oferta laboral. |
| beneficios | Texto | Beneficios ofrecidos por la organización. |
| vacante_diversidad | Categórico | Información asociada con criterios de diversidad de la vacante. |
| fecha_publicacion | Fecha | Fecha de publicación de la oferta laboral. |
| requisitos_consolidados | Texto | Requisitos laborales consolidados durante el preprocesamiento. |

Para la generación de las representaciones semánticas se construyó un documento textual mediante la concatenación de las siguientes variables:

- nombre_vacante
- descripcion
- requisitos_consolidados

Las demás variables se conservaron como información complementaria de las ofertas laborales, sin incorporarse explícitamente como criterios independientes de puntuación o filtrado dentro del mecanismo de ordenamiento.

### 1.2. Hojas de vida

**Archivo:** [resumes.csv](../datos/resumes.csv)

**Número de registros:** 2484.

Contiene los perfiles profesionales utilizados como fuente de selección de los candidatos correspondientes a la evaluación experimental de los modelos.

| Variable | Tipo de dato | Descripción |
|---|---|---|
| Unnamed: 0 | Entero | Índice conservado durante la exportación del conjunto de datos. |
| ID | Entero | Identificador original del registro. |
| Category | Texto | Categoría profesional asociada con la hoja de vida. |
| cv_limpio | Texto | Contenido textual de la hoja de vida después del procedimiento de limpieza. |
| cv_anonimizado | Texto | Contenido textual resultante del procedimiento de anonimización. |

La variable cv_anonimizado constituye la representación textual utilizada para la generación de embeddings de los candidatos.

### 1.3. Clasificación Única de Ocupaciones para Colombia (CUOC)

**Archivo:** [PerfilesOcupacionales-Excel-CUOC-2025.xlsx](../datos/PerfilesOcupacionales-Excel-CUOC-2025.xlsx)

Contiene la información ocupacional utilizada durante las exploraciones preliminares de normalización de las denominaciones de los cargos.

Entre sus hojas se encuentran:

| Hoja | Descripción |
|---|---|
| Ocupación | Información correspondiente a las ocupaciones de la clasificación. |
| Denominaciones | Denominaciones laborales asociadas con las ocupaciones. |
| Ocupaciones Afines | Relaciones entre ocupaciones afines. |
| Destrezas | Información relacionada con las destrezas ocupacionales. |

Este archivo se utilizó exclusivamente durante las exploraciones preliminares de asignación ocupacional y enriquecimiento documental. No constituye una dependencia del funcionamiento definitivo del sistema de recomendación.

## 2. Datos de la evaluación experimental de los modelos

### 2.1. Rankings originales

**Directorio:** [resultados/experimento_modelos/](../resultados/experimento_modelos/)

Los archivos correspondientes a los cuatro modelos evaluados contienen cien registros cada uno, distribuidos en cinco candidatos y veinte recomendaciones por candidato.

| Archivo | Modelo |
|---|---|
| ranking_MiniLM-L12-v2.csv | paraphrase-multilingual-MiniLM-L12-v2 |
| ranking_MPNet-base-v2.csv | paraphrase-multilingual-mpnet-base-v2 |
| ranking_DistilUSE.csv | distiluse-base-multilingual-cased-v2 |
| ranking_LaBSE.csv | LaBSE |

Además de las variables originales del conjunto de ofertas laborales, estos archivos contienen las siguientes variables generadas durante el procedimiento experimental:

| Variable | Tipo de dato | Descripción |
|---|---|---|
| modelo | Texto | Modelo de representación semántica utilizado. |
| indice_cv | Entero | Índice del candidato dentro del subconjunto experimental. |
| id_candidato | Identificador | Identificador del candidato evaluado. |
| categoria_candidato | Texto | Categoría profesional del candidato. |
| documento | Texto | Documento textual de la oferta utilizado para generar su embedding. |
| indice_oferta | Entero | Índice de la oferta dentro del conjunto de datos correspondiente. |
| similitud | Decimal | Puntuación de similitud del coseno entre la hoja de vida y la oferta laboral. |

La variable indice_oferta identifica la oferta dentro del conjunto de datos y no representa su posición en el ranking.

El ordenamiento de las recomendaciones se establece a partir de la puntuación de similitud en orden descendente.

### 2.2. Rankings etiquetados mediante LLM

**Directorio:** [resultados/](../resultados/)

Los archivos resultantes del procedimiento de etiquetado conservan las variables de los rankings originales e incorporan la siguiente variable:

| Variable | Tipo de dato | Descripción |
|---|---|---|
| relevancia | Entero ordinal | Valoración de pertinencia asignada por el modelo de lenguaje. |

Los valores posibles de relevancia son:

| Valor | Interpretación |
|---|---|
| 0 | Irrelevante. |
| 1 | Parcialmente relevante. |
| 2 | Altamente relevante. |

Los cuatro archivos contienen un total de 400 registros etiquetados, correspondientes a los rankings generados por los modelos evaluados.

Estos registros constituyen la entrada para el cálculo de NDCG@10 durante el procedimiento de selección del modelo de representación semántica.

## 3. Datos de la evaluación humana

### 3.1. Hojas de vida de los participantes

**Directorio:** [datos/cv/](../datos/cv/)

Contiene los cinco documentos en formato PDF suministrados voluntariamente por los participantes de la evaluación humana.

Los perfiles corresponden a las siguientes áreas profesionales:

- Analista de datos.
- Coordinador de ventas.
- Desarrollo de negocio.
- Ingeniería química.
- Recursos humanos.

### 3.2. Documentos consolidados de los participantes

**Archivo:** [cvs.csv](../notebooks/cvs.csv)

Contiene las representaciones textuales de los cinco perfiles profesionales utilizados durante la evaluación humana.

| Variable | Tipo de dato | Descripción |
|---|---|---|
| ID | Identificador | Identificador del perfil profesional. |
| Category | Texto | Categoría profesional del participante. |
| documento | Texto | Representación textual de la hoja de vida. |

### 3.3. Rankings originales de la evaluación humana

**Directorio:** [resultados/prueba_humana/](../resultados/prueba_humana/)

Contiene los cinco rankings generados mediante LaBSE, cada uno compuesto por las veinte ofertas laborales mejor posicionadas para el perfil profesional correspondiente.

Estos archivos conservan las variables generadas durante el procedimiento de adquisición de ofertas mediante JobSpy, además de las variables correspondientes a la representación documental y al ordenamiento.

Las variables principales se describen a continuación:

| Variable | Tipo de dato | Descripción |
|---|---|---|
| modelo | Texto | Modelo de representación semántica utilizado. |
| indice_cv | Entero | Índice del perfil evaluado. |
| id_candidato | Identificador | Identificador del candidato. |
| categoria_candidato | Texto | Categoría profesional del candidato. |
| cv_evaluado | Texto | Contenido textual de la hoja de vida evaluada. |
| nombre_vacante | Texto | Denominación del cargo ofrecido. |
| descripcion | Texto | Descripción de la oferta laboral. |
| requisitos_consolidados | Texto | Información correspondiente a los requisitos laborales. |
| nombre_empresa | Texto | Organización asociada con la oferta. |
| ciudad_vacante | Texto | Ubicación de la oferta laboral. |
| modalidad | Texto | Información sobre la modalidad de trabajo. |
| url | Texto | Dirección electrónica de la oferta laboral. |
| portal | Texto | Plataforma de publicación. |
| fecha_publicacion | Fecha | Fecha de publicación de la oferta. |
| salario | Texto | Información salarial disponible. |
| id_oferta | Identificador | Identificador asociado con la oferta laboral. |
| categoria | Texto | Categoría profesional para la cual se recuperó la oferta. |
| consulta_busqueda | Texto | Término de búsqueda asociado con la recuperación de la oferta. |
| documento | Texto | Documento textual utilizado para generar el embedding de la oferta. |
| indice_oferta | Entero | Índice de la oferta dentro del conjunto correspondiente a la categoría. |
| similitud | Decimal | Puntuación de similitud del coseno. |

Adicionalmente, los archivos conservan variables complementarias obtenidas mediante JobSpy:

| Grupo de información | Variables |
|---|---|
| Identificación y enlaces | id, job_url_direct |
| Características laborales | job_type, job_level, job_function, listing_type, vacancy_count |
| Información salarial | salary_source, intervalo_salario, salario_minimo, salario_maximo, moneda |
| Modalidad de trabajo | es_remoto, work_from_home_type |
| Información empresarial | company_industry, company_url, company_logo, company_url_direct, company_addresses, company_num_employees, company_revenue, company_description |
| Valoraciones empresariales | company_rating, company_reviews_count |
| Competencias y experiencia | skills, experience_range |
| Información de contacto | emails |

La disponibilidad de estas variables depende de la información suministrada por las plataformas de publicación. Por tanto, pueden existir registros con valores faltantes.

Su conservación no implica que hayan sido utilizadas como variables independientes dentro del mecanismo de recomendación.

### 3.4. Rankings etiquetados por los participantes

**Directorio:** [resultados/prueba_humana_clasificacion/](../resultados/prueba_humana_clasificacion/)

Los archivos conservan la estructura de los rankings originales e incorporan la variable relevancia, correspondiente a las valoraciones suministradas por los participantes.

Se utiliza la misma escala ordinal de tres niveles empleada durante la evaluación experimental de los modelos:

- 0: irrelevante.
- 1: parcialmente relevante.
- 2: altamente relevante.

En conjunto, estos archivos contienen cien registros etiquetados, correspondientes a veinte recomendaciones por cada uno de los cinco perfiles profesionales.

### 3.5. Resultados consolidados

**Archivo:** [resultados_cv.csv](../notebooks/resultados_cv.csv)

Contiene la información consolidada utilizada durante el análisis y la visualización de los resultados de la evaluación humana.

| Variable | Tipo de dato | Descripción |
|---|---|---|
| modelo | Texto | Modelo de representación semántica utilizado. |
| indice_cv | Entero | Índice del perfil profesional evaluado. |
| nombre_vacante | Texto | Denominación del cargo recomendado. |
| documento | Texto | Representación textual de la oferta laboral. |
| similitud | Decimal | Puntuación de similitud del coseno. |
| relevancia | Entero ordinal | Valoración asignada a la recomendación. |

## 4. Datos de las exploraciones preliminares del CUOC

**Archivo:** [evaluacion_manual_cuoc.csv](../notebooks/evaluacion_manual_cuoc.csv)

Contiene 62 registros correspondientes a la revisión manual de las asignaciones ocupacionales realizadas durante las exploraciones preliminares.

Las variables se agrupan según su función dentro del procedimiento:

| Grupo de información | Variables |
|---|---|
| Identificación del registro | id_evaluacion |
| Denominación original y normalizada | nombre_vacante, titulo_trabajo, titulo_lematizado |
| Asignación ocupacional | codigo_cuoc, ocupacion_cuoc, codigo_denominacion, denominacion_cuoc |
| Procedimiento de asignación | metodo_cuoc, motivo_cuoc |
| Puntuaciones y ambigüedad | score_cuoc, score_segunda, margen_cuoc |
| Puntuaciones ocupacionales | score_ocupacion_1, score_ocupacion_2, margen_ocupacion |
| Ocupaciones candidatas | ocupacion_candidata_1, ocupacion_candidata_2, ocupacion_candidata_3 |
| Puntuaciones de denominaciones | score_denominacion_1, score_denominacion_2, margen_denominacion |
| Denominaciones candidatas | denominacion_candidata_1, denominacion_candidata_2, denominacion_candidata_3 |
| Revisión manual | especificidad, evaluacion_manual, observacion_manual |

Este archivo constituye una evidencia del proceso exploratorio de asignación ocupacional y de la revisión de las correspondencias obtenidas.

No fue utilizado como conjunto de referencia para el cálculo de NDCG@10 ni para establecer una medida formal de exactitud de las asignaciones ocupacionales.

## 5. Archivos correspondientes a pruebas intermedias

En el directorio resultados/experimento_modelos/ también se conservan cinco archivos de rankings asociados con los perfiles profesionales utilizados durante el desarrollo del sistema.

Estos archivos contienen veinte registros por perfil y conservan información de las ofertas laborales, los documentos preparados y las puntuaciones de similitud.

Se mantienen como evidencias del proceso de desarrollo, aunque no se ha establecido su correspondencia con una etapa experimental específica.

Los resultados definitivos de la evaluación humana se encuentran identificados en los directorios prueba_humana y prueba_humana_clasificacion.

## 6. Consideraciones generales sobre los datos

- Los nombres originales de las variables se conservaron para mantener la correspondencia entre los archivos, los módulos y los notebooks.
- Los tipos de datos descritos en este documento corresponden a su naturaleza conceptual. Su representación efectiva durante la lectura de los archivos puede variar según el procedimiento de importación.
- Los índices de las ofertas laborales corresponden al conjunto de datos utilizado en cada procedimiento y no constituyen identificadores universales entre experimentos.
- La similitud del coseno representa una medida de proximidad entre las representaciones vectoriales y no una probabilidad de pertinencia laboral.
- Las etiquetas de relevancia representan valoraciones ordinales y se utilizan como referencia para el cálculo de NDCG@10.
- Los conjuntos de datos, rankings y etiquetas originales se conservaron sin modificaciones.
- Los materiales se encuentran disponibles para fines académicos y de evaluación, de acuerdo con las consideraciones de protección de datos personales de la investigación.

Las fuentes de información y los procedimientos de adquisición, limpieza, anonimización y preparación documental se describen en el documento de investigación.
