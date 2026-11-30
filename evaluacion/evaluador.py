"""
Módulo de evaluación del sistema de recomendación.

Este módulo contiene funciones auxiliares para inspeccionar
los resultados generados por el sistema de recomendación y
facilitar la construcción del conjunto de referencia utilizado
para la evaluación.

El proceso de evaluación parte de un candidato específico,
calcula la similitud entre su representación semántica y las
ofertas laborales disponibles, genera el ranking correspondiente
y presenta la información necesaria para realizar la revisión
manual de relevancia.

La evaluación manual es independiente de CUOC. La relevancia
de cada oferta será determinada a partir de la comparación entre
el perfil profesional del candidato y las características de
la oferta.
"""

from ranking.ranker import generar_ranking


def obtener_ranking_candidato(
    df_resumes,
    df_ofertas,
    embeddings_candidatos,
    embeddings_ofertas,
    scorer,
    indice_cv,
    top_n=10
):
    """
    Genera y muestra el ranking de ofertas para un candidato.

    Parameters
    ----------
    df_resumes : pandas.DataFrame
        DataFrame con los candidatos previamente procesados.

    df_ofertas : pandas.DataFrame
        DataFrame con las ofertas laborales previamente procesadas.

    embeddings_candidatos : numpy.ndarray
        Representaciones vectoriales de los candidatos generadas
        mediante SBERT.

    embeddings_ofertas : numpy.ndarray
        Representaciones vectoriales de las ofertas generadas
        mediante SBERT.

    scorer : SBERTScorer
        Instancia del módulo encargado de calcular la similitud
        semántica.

    indice_cv : int
        Índice del candidato dentro de df_resumes.

    top_n : int, optional
        Número de ofertas que se desean visualizar.

    Returns
    -------
    pandas.DataFrame
        Ranking de las ofertas correspondientes al candidato.
    """

    # Obtener información del candidato.
    candidato = df_resumes.iloc[indice_cv]

    # Calcular similitud entre el candidato seleccionado
    # y todas las ofertas disponibles.
    similitudes = scorer.calcular_similitud(
        embeddings_candidatos[indice_cv],
        embeddings_ofertas
    )

    # Generar el ranking de ofertas.
    ranking = generar_ranking(
        df_ofertas,
        similitudes,
        top_n=top_n
    )

    print("=" * 80)
    print("CANDIDATO EVALUADO")
    print("=" * 80)

    print(f"Índice: {indice_cv}")
    print(f"ID: {candidato['ID']}")
    print(f"Categoría: {candidato['Category']}")

    print("\n" + "=" * 80)
    print("CV ANONIMIZADO")
    print("=" * 80)

    print(candidato["cv_anonimizado"])

    print("\n" + "=" * 80)
    print(f"TOP {top_n} OFERTAS")
    print("=" * 80)

    columnas = [
        "indice_oferta",
        "nombre_vacante",
        "nombre_empresa",
        "ciudad_vacante",
        "requisitos_consolidados",
        "similitud"
    ]

    print(
        ranking[columnas].to_string(index=False)
    )

    return ranking