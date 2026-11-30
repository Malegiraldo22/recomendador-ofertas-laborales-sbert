"""
Módulo de construcción de documentos para representación semántica.

Transforma los registros de ofertas laborales y candidatos en
documentos textuales que posteriormente serán representados mediante
modelos de embeddings SBERT.

Para las ofertas laborales, el documento se construye a partir de:
- nombre_vacante
- descripcion
- requisitos_consolidados

Para los candidatos, se utiliza el contenido del currículo
previamente procesado y anonimizado (cv_anonimizado).

Los documentos generados se utilizan como entrada para la
representación semántica y la comparación de similitud entre
candidatos y ofertas laborales.

Este módulo no realiza la limpieza inicial de los conjuntos
de datos ni el proceso de anonimización de los currículos.
Estas etapas se realizan previamente.
"""

import pandas as pd


def _normalizar_texto(valor) -> str:
    """
    Convierte un valor en texto y normaliza los espacios.

    Los valores nulos se convierten en cadenas vacías.
    """
    if pd.isna(valor):
        return ""

    return " ".join(str(valor).split())


def construir_documento_oferta(oferta: pd.Series) -> str:
    """
    Construye el documento textual correspondiente a una oferta.

    El documento se conforma a partir del nombre de la vacante,
    su descripción y los requisitos consolidados.

    Parameters
    ----------
    oferta : pandas.Series
        Registro individual de una oferta laboral.

    Returns
    -------
    str
        Documento textual normalizado de la oferta.
    """

    nombre = _normalizar_texto(
        oferta.get("nombre_vacante", "")
    )

    descripcion = _normalizar_texto(
        oferta.get("descripcion", "")
    )

    requisitos = _normalizar_texto(
        oferta.get("requisitos_consolidados", "")
    )

    documento = " ".join(
        [
            nombre,
            descripcion,
            requisitos
        ]
    )

    return _normalizar_texto(documento)


def construir_documento_candidato(
    candidato: pd.Series
) -> str:
    """
    Construye el documento textual correspondiente a un candidato.

    Se utiliza directamente el currículo previamente procesado
    y anonimizado, sin extraer un perfil inicial independiente.

    Parameters
    ----------
    candidato : pandas.Series
        Registro individual de un candidato.

    Returns
    -------
    str
        Documento textual normalizado del candidato.
    """

    documento_cv = _normalizar_texto(
        candidato.get("cv_anonimizado", "")
    )

    return documento_cv


def preparar_documentos_ofertas(
    df_ofertas: pd.DataFrame
) -> pd.DataFrame:
    """
    Construye los documentos textuales de todas las ofertas.

    Parameters
    ----------
    df_ofertas : pandas.DataFrame
        DataFrame con las ofertas laborales previamente procesadas.

    Returns
    -------
    pandas.DataFrame
        Copia del DataFrame original con la columna documento.
    """

    df = df_ofertas.copy()

    df["documento"] = df.apply(
        construir_documento_oferta,
        axis=1
    )

    return df


def preparar_documentos_candidatos(
    df_candidatos: pd.DataFrame
) -> pd.DataFrame:
    """
    Construye los documentos textuales de todos los candidatos.

    Utiliza directamente la columna cv_anonimizado.

    Parameters
    ----------
    df_candidatos : pandas.DataFrame
        DataFrame con los currículos previamente procesados
        y anonimizados.

    Returns
    -------
    pandas.DataFrame
        Copia del DataFrame original con la columna documento.
    """

    df = df_candidatos.copy()

    df["documento"] = df.apply(
        construir_documento_candidato,
        axis=1
    )

    return df