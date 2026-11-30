"""
Módulo de extracción de texto desde currículos en formato PDF.

Recibe un archivo PDF correspondiente a un currículo y extrae
su contenido textual para posteriormente ser procesado,
anonimizado y utilizado en la representación semántica.

Este módulo únicamente realiza la extracción del texto.
No realiza anonimización, limpieza semántica ni representación
mediante embeddings.
"""

import pymupdf


def extraer_texto_cv(ruta_pdf: str) -> str:
    """
    Extrae el texto de un currículo en formato PDF.

    Parameters
    ----------
    ruta_pdf : str
        Ruta del archivo PDF correspondiente al currículo.

    Returns
    -------
    str
        Texto completo extraído del currículo.
    """

    texto = []

    documento = pymupdf.open(ruta_pdf)

    for pagina in documento:
        texto.append(pagina.get_text())

    documento.close()

    return "\n".join(texto)