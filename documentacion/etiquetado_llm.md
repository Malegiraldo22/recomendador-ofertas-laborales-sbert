# Etiquetado de relevancia mediante un modelo de lenguaje (LLM)

## 1. Objetivo

El procedimiento de etiquetado tuvo como propósito establecer valoraciones de relevancia para las parejas de hojas de vida y ofertas laborales obtenidas durante el experimento de comparación de los cuatro modelos de representación semántica.

Estas valoraciones constituyeron la referencia utilizada para el cálculo de NDCG@10 y la posterior selección del modelo de embeddings.

## 2. Modelo de lenguaje utilizado

Para la asignación de las etiquetas de relevancia se utilizó Claude Opus 5.5, desarrollado por Anthropic.

El modelo de lenguaje se empleó exclusivamente como instrumento de evaluación experimental. Su utilización no forma parte de la arquitectura ni del funcionamiento del sistema de recomendación desarrollado.

## 3. Prompt utilizado

A continuación, se presenta el prompt original utilizado durante el procedimiento de etiquetado:

> Eres un experto de recursos humanos, tu trabajo consiste en evaluar un CV y una oferta laboral y clasificar la oferta de la siguiente manera
> 0 = irrelevante
> 1 = parcialmente relevante
> 2 = altamente relevante
> Te voy a dar 4 csv que contiene 5 CVs, y 20 ofertas para cada CV, por lo que serían 100 parejas a revisar, agrega la columna relevancia, haz la clasificación correspondiente y devuélveme cada csv aparte

## 4. Procedimiento de etiquetado

Se suministraron conjuntamente cuatro archivos CSV correspondientes a los rankings generados por los siguientes modelos:

- paraphrase-multilingual-MiniLM-L12-v2
- paraphrase-multilingual-mpnet-base-v2
- distiluse-base-multilingual-cased-v2
- LaBSE

Cada archivo contenía las veinte ofertas laborales mejor posicionadas para cada uno de los cinco perfiles profesionales seleccionados, conformando un total de 100 registros por modelo y 400 registros para el conjunto del experimento.

Debido a que una misma oferta podía aparecer en los rankings generados por diferentes modelos para un mismo candidato, el procedimiento de etiquetado se realizó conjuntamente.

De acuerdo con la información reportada por el modelo de lenguaje durante el procedimiento, los 400 registros correspondían a 315 parejas únicas de candidatos y ofertas laborales. Las valoraciones asignadas a las parejas repetidas fueron reutilizadas en los respectivos rankings.

## 5. Criterios de relevancia

Se utilizó una escala ordinal de tres niveles de relevancia. A partir de las instrucciones suministradas, el modelo de lenguaje reportó los siguientes criterios de clasificación:

| Valor | Nivel de relevancia | Criterio de clasificación |
|---|---|---|
| 0 | Irrelevante | Ofertas pertenecientes a áreas funcionales diferentes o sin una correspondencia significativa con el perfil profesional. |
| 1 | Parcialmente relevante | Ofertas pertenecientes a áreas relacionadas, pero con diferencias en el nivel de experiencia, responsabilidades o cumplimiento de requisitos específicos. |
| 2 | Altamente relevante | Ofertas con una correspondencia significativa entre el área funcional, la experiencia profesional y el nivel de responsabilidad del candidato. |

Estos criterios corresponden a la interpretación reportada por el modelo de lenguaje durante el procedimiento de clasificación y no a instrucciones adicionales incorporadas explícitamente en el prompt original.

## 6. Verificación de consistencia

Una vez obtenidos los archivos etiquetados, se realizó una comprobación manual puntual de 20 parejas de candidatos y ofertas laborales que aparecían en más de un ranking.

El propósito de esta comprobación fue verificar que una misma pareja conservara la misma etiqueta de relevancia independientemente del modelo de representación semántica que hubiera recuperado la oferta.

En las parejas revisadas se observó consistencia entre las etiquetas asignadas.

Esta comprobación no constituyó una evaluación independiente de la pertinencia de las etiquetas ni un análisis de concordancia entre evaluadores humanos y el modelo de lenguaje.

Adicionalmente, durante la organización de los materiales de la investigación, se verificó la correspondencia entre los identificadores de candidatos, los índices de las ofertas y las puntuaciones de similitud de los rankings originales y sus respectivas versiones etiquetadas.

### 6.1 Verificación computacional de consistencia

Durante la revisión posterior del experimento y la
implementación del IDCG común por candidato, se realizó
una verificación computacional de la totalidad de los
registros etiquetados.

| Indicador | Cantidad |
|---|---:|
| Registros etiquetados | 400 |
| Parejas CV-oferta únicas | 315 |
| Registros repetidos adicionales | 85 |
| Parejas con etiquetas contradictorias | 0 |

La identificación de las parejas se realizó mediante la
combinación del identificador del candidato y el índice
original de la oferta laboral.

Los resultados permitieron verificar la consistencia
interna de las etiquetas de relevancia asignadas a las
parejas recuperadas por diferentes modelos.

Esta comprobación no constituye una validación de la
pertinencia de las etiquetas ni una evaluación de
concordancia entre evaluadores independientes.

## 7. Archivos resultantes

Los resultados originales del procedimiento de etiquetado se encuentran disponibles en los siguientes archivos:

- [ranking_DistilUSE_etiquetado.csv](../resultados/ranking_DistilUSE_etiquetado.csv)
- [ranking_LaBSE_etiquetado.csv](../resultados/ranking_LaBSE_etiquetado.csv)
- [ranking_MiniLM-L12-v2_etiquetado.csv](../resultados/ranking_MiniLM-L12-v2_etiquetado.csv)
- [ranking_MPNet-base-v2_etiquetado.csv](../resultados/ranking_MPNet-base-v2_etiquetado.csv)

Cada archivo conserva los 100 registros correspondientes al modelo evaluado, junto con la columna de relevancia incorporada durante el procedimiento de etiquetado.

Las etiquetas originales se conservaron sin modificaciones.

## 8. Utilización de las etiquetas

Las valoraciones de relevancia fueron utilizadas para calcular NDCG@10 de manera independiente para cada combinación de modelo y candidato.

El DCG se calculó considerando las diez primeras posiciones del ranking, mientras que el IDCG se obtuvo mediante el ordenamiento descendente de las etiquetas de relevancia de las veinte ofertas recuperadas para cada combinación de modelo y candidato, considerando posteriormente sus diez primeras posiciones.

La implementación del procedimiento de evaluación se encuentra disponible en el notebook [Experimento.ipynb](../notebooks/Experimento.ipynb).

## 9. Consideraciones metodológicas

La utilización de un modelo de lenguaje permitió establecer una referencia de relevancia común para las parejas evaluadas durante el experimento de comparación de modelos.

No obstante, las valoraciones generadas mediante este procedimiento se encuentran condicionadas por la capacidad de interpretación del modelo de lenguaje y por las instrucciones suministradas.

No se realizó una evaluación formal de concordancia entre las etiquetas generadas por el modelo de lenguaje y las valoraciones de evaluadores humanos independientes. Tampoco se implementó un procedimiento de evaluación ciega respecto al modelo de embeddings, las posiciones del ranking o las puntuaciones de similitud.

Por tanto, los resultados obtenidos deben interpretarse considerando las características y restricciones del procedimiento de etiquetado utilizado.

Estas consideraciones se abordan en la discusión de resultados y en las limitaciones metodológicas de la investigación.
