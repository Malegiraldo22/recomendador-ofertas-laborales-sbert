"""
Módulo de representación semántica y cálculo de similitud.

Este  módulo contiene la implementación encargada de transformar
los documentos textuales correspondientes a candidatos y ofertas
laborales en representaciones vectoriales mediante un modelo
Sentence-BERT (SBERT).

Las representaciones vectoriales permiten comparar los documentos
de acuerdo con su contenido semántico, reduciendo la dependencia
de coincidencias exactas entre palabras.

Flujo general
-------------
Documentos textuales
        |
        v
Modelo SBERT
        |
        v
Embeddings
        |
        v
Similitud coseno
        |
        v
Puntuación de similitud

Responsabilidades
-----------------
- Cargar el modelo SBERT.
- Generar embeddings para conjuntos de documentos.
- Calcular la similitud semántica entre un candidato y las ofertas.
- Mantener separada la representación semántica de las etapas de
  preprocesamiento y ranking.

El módulo no es responsable de:
- Cargar archivos CSV
- Realizar limpieza de datos
- Anonimizar información personal
- Ordenar las ofertas
- Calcular métricas de evaluación

"""

from typing import Iterable
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

class SBERTScorer:
    """
    Generador de representaciones semánticas y puntuaciones
    de similitud mediante Sentence-BERT.

    Parameters
    ----------
    model_name : str, optional
        Identificador del modelo Sentence-BERT que se utilizará.
        Por defecto, "paraphrase-multilingual-mpnet-base-v2".

    Attributes
    ----------
    model : SentenceTransformer
        Modelo SBERT cargado.
    model_name : str
        Nombre del modelo utilizado.
    """

    def __init__(
            self,
            model_name: str = "paraphrase-multilingual-mpnet-base-v2"
    ):
        """
        Inicializa el componente de representación semántica.

        El modelo se carga una sola vez al crear la instancia,
        permitiendo reutilizarlo posteriormente para generar
        embeddings de candidatos y ofertas.

        Parameters
        ----------
        model_name : str, optional
            Modelo Sentence-BERT que será utilizado.
        """

        self.model_name = model_name

        # Cargar el modelo preentrenado que será utilizado para
        # Transformar los documentos en representaciones vectoriales
        self.model = SentenceTransformer(model_name)

    def generar_embeddings(
            self,
            documentos: Iterable[str]
    ) -> np.ndarray:
        """
        Genera representaciones vectoriales para un conjunto
        de documentos.

        La dimensionalidad de los embeddings depende del
        modelo seleccionado.

        Parameters
        ----------
        documentos : Iterable[str]
            Colección de documentos textuales que serán transformados
            en representaciones vectoriales.

        Returns
        -------
        numpy.ndarray
            Matriz de embeddings donde cada fila representa un
            documento.
        """

        # Transformar los documentos textuales en representaciones
        # vectoriales mediante el modelo SBERT.
        embeddings = self.model.encode(
            list(documentos),
            show_progress_bar=True,
            convert_to_numpy=True
        )

        return embeddings

    def calcular_similitud(
            self,
            embedding_candidato: np.ndarray,
            embeddings_ofertas: np.ndarray
    ) -> np.ndarray:
        """
        Calcula la similitud del coseno entre un candidato y un conjunto
        de ofertas laborales.

        Parameters
        ----------
        embedding_candidato : numpy.ndarray
            Embedding correspondiente al candidato.
        embeddings_ofertas : numpy.ndarray
            Matríz que contiene los embeddings de las ofertas

        Returns
        -------
        numpy.ndarray
            Vector con una puntuación de similitud para cada oferta
        """

        # Asegurar que el embedding del candidato tenga forma
        # compatible con la función de similitud del coseno.
        embedding_candidato = np.asarray(
            embedding_candidato
        ).reshape(1, -1)

        # Calcular la similitud del coseno entre el candidato y
        # cada una de las ofertas laborales
        similitudes = cosine_similarity(
            embedding_candidato,
            embeddings_ofertas
        )[0]

        return similitudes