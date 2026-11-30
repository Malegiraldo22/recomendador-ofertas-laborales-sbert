"""
Módulo de generación de rankings de ofertas laborales.

Este módulo contiene las funciones encargadas de transformar las
puntuaciones de similitud semántica obtenidas por el módulo de
representación en un ranking de ofertas laborales.

El ranking permite ordenar las ofertas de acuerdo con su grado de
similitud respecto al perfil profesional de un candidato.

El módulo recibe como entrada:
    - El conjunto de ofertas laborales
    - Las puntuaciones de similitud correspondientes a cada oferta

Como salida genera un DataFrame ordenado de mayor a menor similitud

Responsabilidades
-----------------
- Asociar cada puntuación de similitud con su oferta correspondiente.
- Ordenar las ofertas de acuerdo con la similitud.
- Permitir obtener un subconjunto de las ofertas mejor posicionadas.

El módulo no es responsable de:
- realizar limpieza de datos
- construir documentos
- generar embeddings
- calcular similitud semántica
- realizar anonimización
- calcular métricas de evaluación
"""

from re import M

import numpy as np
import pandas as pd

def generar_ranking(
        df_ofertas: pd.DataFrame,
        similitudes: np.ndarray,
        top_n: int | None = None,
) -> pd.DataFrame:
    """
    Genera un ranking de ofertas laborales a partir de sus
    puntuaciones de similitud semántica.

    Cada posición del vector de similitudes corresponde a la oferta
    ubicada en la misma posición del DataFrame recibido. Las
    puntuaciones se incorporan al DataFrame y posteriormente las ofertas
    son ordenadas de mayor a menor similitud.

    Parameters
    ----------
    df_ofertas : pandas.DataFrame
        DataFrame que contiene las ofertas laborales previamente
        procesadas.
    
    similitudes : numpy.ndarray
        Vector que contiene la puntuación de similitud correspondiente
        a cada oferta.

    top_n : int or None, optional
        Número máximo de ofertas que serán devueltas. Si se establece
        como None, se devuelve el ranking completo.

    Returns
    -------
    pandas.DataFrame
        DataFrame con las ofertas ordenadas de mayor a menor
        similitud.

    Raises
    ------
    ValueError
        Si el número de ofertas no coincide con el número de
        puntuaciones de similitud.
    """

    # Convertir las similitudes a un arrego de NumPy para
    # garantizar un formato consistente independientemente del
    # objeto recibido

    similitudes = np.asarray(similitudes)

    # verificar que exista una puntuación para cada oferta
    if len(df_ofertas) != len(similitudes):
        raise ValueError(
            "El numero de ofertas debe coincidir con el número "
            "de puntuaciones de similitud"
        )

    # Crear una copia para evitar modificar el DataFrame original
    ranking = df_ofertas.copy()

    # Conservar el índice original de cada oferta. Este identificador
    # permite relacionar posteriormente una oferta con su posición
    # original en el conjunto de datos
    ranking["indice_oferta"] = ranking.index

    # Incorporar la puntuación semántica correspondiente a cada oferta.
    ranking["similitud"] = similitudes

    # Incorporar las ofertas de mayor a menor puntuación de similitud
    ranking = ranking.sort_values(
        by="similitud",
        ascending=False
    )

    # Reiniciar el índice para que el ranking tenga una posición
    # consecutiva desde cero
    ranking = ranking.reset_index(drop=True)

    # Si se especificó un número máximo de resultados, conservar
    # únicamente las primeras posiciones del ranking
    if top_n is not None:
        if top_n <= 0:
            raise ValueError(
                "El parámetro top_n debe ser mayor que cero"
            )

        ranking = ranking.head(top_n)

    return ranking