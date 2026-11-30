"""
Módulo de búsqueda y recopilación de ofertas laborales.

Consulta LinkedIn e Indeed mediante python-jobspy a partir de palabras
clave proporcionadas por el usuario. Devuelve las ofertas en un DataFrame
con los campos necesarios para el preprocesamiento y la construcción de
documentos semánticos.

Este módulo no procesa el CV, no calcula relevancia semántica y no genera
embeddings. La comparación entre candidatos y ofertas corresponde a SBERT.
"""

from __future__ import annotations

import hashlib
import logging
import time
from typing import Sequence

import pandas as pd


logger = logging.getLogger(__name__)

PORTALES_DISPONIBLES = ("linkedin", "indeed")

COLUMNAS_SALIDA = [
    "nombre_vacante",
    "descripcion",
    "requisitos_consolidados",
    "empresa",
    "ubicacion",
    "modalidad",
    "url",
    "portal",
    "fecha_publicacion",
    "salario",
    "id_oferta",
]


def buscar_ofertas(
    palabras_clave: str | Sequence[str],
    ubicacion: str = "Colombia",
    resultados_por_portal: int = 15,
    portales: Sequence[str] = PORTALES_DISPONIBLES,
    horas_max_publicacion: int | None = None,
    solo_remoto: bool = False,
    country_indeed: str = "Colombia",
    pausa_entre_consultas: float = 2.0,
    max_reintentos: int = 2,
) -> pd.DataFrame:
    """
    Busca ofertas laborales en LinkedIn e Indeed.

    Parameters
    ----------
    palabras_clave : str | Sequence[str]
        Una consulta o una secuencia de consultas de búsqueda.
    ubicacion : str, default="Colombia"
        Ubicación usada para buscar ofertas.
    resultados_por_portal : int, default=15
        Número objetivo de resultados solicitado por portal y consulta.
    portales : Sequence[str], default=("linkedin", "indeed")
        Portales que se consultarán. Se aceptan "linkedin" e "indeed".
    horas_max_publicacion : int | None, default=None
        Si se indica, limita los resultados a ofertas publicadas dentro
        de las últimas horas indicadas.
    solo_remoto : bool, default=False
        Si es True, solicita ofertas remotas.
    country_indeed : str, default="Colombia"
        País para la consulta de Indeed.
    pausa_entre_consultas : float, default=2.0
        Pausa en segundos entre consultas para reducir la frecuencia
        de solicitudes.
    max_reintentos : int, default=2
        Número de reintentos adicionales cuando una consulta falla.

    Returns
    -------
    pandas.DataFrame
        Ofertas normalizadas. Incluye nombre_vacante, descripcion y
        requisitos_consolidados para que el resultado pueda integrarse
        con el preprocesamiento existente. Los campos no disponibles
        se conservan como cadenas vacías o valores nulos.
    """
    try:
        from jobspy import scrape_jobs
    except ImportError as exc:
        raise ImportError(
            "No se encontró python-jobspy. Instálalo con "
            "'pip install -U python-jobspy'."
        ) from exc

    consultas = _normalizar_consultas(palabras_clave)
    if not consultas:
        raise ValueError("Debes proporcionar al menos una palabra clave.")

    portales_validos = _validar_portales(portales)
    if not portales_validos:
        raise ValueError(
            "Selecciona al menos un portal válido: LinkedIn o Indeed."
        )

    if resultados_por_portal < 1:
        raise ValueError("resultados_por_portal debe ser mayor que cero.")

    if max_reintentos < 0:
        raise ValueError("max_reintentos no puede ser negativo.")

    resultados: list[pd.DataFrame] = []

    for indice, consulta in enumerate(consultas):
        parametros = {
            "site_name": list(portales_validos),
            "search_term": consulta,
            "location": ubicacion,
            "results_wanted": resultados_por_portal,
            "country_indeed": country_indeed,
            "is_remote": solo_remoto,
            "description_format": "markdown",
            "fetch_description": True,
        }

        if horas_max_publicacion is not None:
            if horas_max_publicacion < 1:
                raise ValueError("horas_max_publicacion debe ser mayor que cero.")
            parametros["hours_old"] = horas_max_publicacion

        for intento in range(max_reintentos + 1):
            try:
                datos = scrape_jobs(**parametros)
                if datos is not None and not datos.empty:
                    resultados.append(datos.copy())
                else:
                    logger.info(
                        "La consulta '%s' no devolvió ofertas.", consulta
                    )
                break
            except Exception as exc:
                if intento == max_reintentos:
                    logger.warning(
                        "Falló la consulta '%s' después de %s intento(s): %s",
                        consulta,
                        intento + 1,
                        exc,
                    )
                else:
                    espera = pausa_entre_consultas * (intento + 1)
                    logger.warning(
                        "Error en la consulta '%s'. Reintento en %.1f s: %s",
                        consulta,
                        espera,
                        exc,
                    )
                    time.sleep(espera)

        if indice < len(consultas) - 1 and pausa_entre_consultas > 0:
            time.sleep(pausa_entre_consultas)

    if not resultados:
        return pd.DataFrame(columns=COLUMNAS_SALIDA)

    df = pd.concat(resultados, ignore_index=True)
    df = _normalizar_resultados(df)
    df = _eliminar_duplicados(df)

    # Mantiene primero las columnas de integración; conserva además
    # cualquier metadato adicional que proporcione JobSpy.
    columnas_iniciales = [
        columna for columna in COLUMNAS_SALIDA if columna in df.columns
    ]
    columnas_adicionales = [
        columna for columna in df.columns if columna not in columnas_iniciales
    ]
    return df[columnas_iniciales + columnas_adicionales].reset_index(drop=True)


def _normalizar_consultas(
    palabras_clave: str | Sequence[str],
) -> list[str]:
    """Convierte la entrada en consultas no vacías y sin duplicados."""
    if isinstance(palabras_clave, str):
        entradas = [palabras_clave]
    else:
        entradas = list(palabras_clave)

    consultas = []
    vistas = set()

    for entrada in entradas:
        consulta = " ".join(str(entrada).split())
        clave = consulta.casefold()
        if consulta and clave not in vistas:
            consultas.append(consulta)
            vistas.add(clave)

    return consultas


def _validar_portales(portales: Sequence[str]) -> tuple[str, ...]:
    """Valida los portales solicitados y conserva su orden."""
    portales_validos = []
    for portal in portales:
        nombre = str(portal).strip().lower()
        if nombre not in PORTALES_DISPONIBLES:
            raise ValueError(
                f"Portal no admitido: {portal!r}. "
                "Los portales disponibles son LinkedIn e Indeed."
            )
        if nombre not in portales_validos:
            portales_validos.append(nombre)

    return tuple(portales_validos)


def _normalizar_resultados(df: pd.DataFrame) -> pd.DataFrame:
    """Adapta los nombres de columnas de JobSpy al formato del proyecto."""
    df = df.copy()

    # JobSpy devuelve habitualmente nombres de columna en minúsculas.
    mapa_columnas = {
        "title": "nombre_vacante",
        "description": "descripcion",
        "job_url": "url",
        "site": "portal",
        "date_posted": "fecha_publicacion",
        "company": "empresa",
        "location": "ubicacion",
        "is_remote": "es_remoto",
        "min_amount": "salario_minimo",
        "max_amount": "salario_maximo",
        "currency": "moneda",
        "interval": "intervalo_salario",
    }

    for origen, destino in mapa_columnas.items():
        if origen in df.columns and destino not in df.columns:
            df.rename(columns={origen: destino}, inplace=True)

    campos_texto = [
        "nombre_vacante",
        "descripcion",
        "empresa",
        "ubicacion",
        "url",
        "portal",
        "fecha_publicacion",
    ]

    for columna in campos_texto:
        if columna not in df.columns:
            df[columna] = ""
        df[columna] = df[columna].fillna("").astype(str).str.strip()

    if "requisitos_consolidados" not in df.columns:
        # No se infieren requisitos por separado: se deja vacío y la
        # descripción completa queda disponible para construir el documento.
        df["requisitos_consolidados"] = ""

    if "es_remoto" not in df.columns:
        df["es_remoto"] = False

    if "modalidad" not in df.columns:
        df["modalidad"] = df.apply(_obtener_modalidad, axis=1)

    if "salario" not in df.columns:
        df["salario"] = df.apply(_obtener_salario, axis=1)

    if "id_oferta" not in df.columns:
        df["id_oferta"] = df.apply(_generar_id, axis=1)

    return df


def _obtener_modalidad(fila: pd.Series) -> str:
    """Determina una modalidad básica usando el indicador y el texto."""
    remoto = fila.get("es_remoto", False)
    if isinstance(remoto, str):
        remoto = remoto.strip().lower() in {"true", "1", "yes", "sí", "si"}

    if remoto:
        return "remoto"

    texto = (
        f"{fila.get('nombre_vacante', '')} "
        f"{fila.get('descripcion', '')}"
    ).lower()

    if any(palabra in texto for palabra in ("híbrido", "hibrido", "hybrid")):
        return "híbrido"
    if any(
        palabra in texto
        for palabra in ("remoto", "remote", "teletrabajo", "work from home")
    ):
        return "remoto"

    return "no especificada"


def _obtener_salario(fila: pd.Series) -> str:
    """Construye una etiqueta de salario cuando el portal aporta datos."""
    minimo = fila.get("salario_minimo")
    maximo = fila.get("salario_maximo")
    moneda = str(fila.get("moneda", "") or "").strip()
    intervalo = str(fila.get("intervalo_salario", "") or "").strip()

    minimo_valido = pd.notna(minimo)
    maximo_valido = pd.notna(maximo)

    if not minimo_valido and not maximo_valido:
        return ""

    def formato(valor) -> str:
        return f"{float(valor):,.0f}"

    if minimo_valido and maximo_valido:
        valor = f"{formato(minimo)}–{formato(maximo)}"
    elif minimo_valido:
        valor = f"Desde {formato(minimo)}"
    else:
        valor = f"Hasta {formato(maximo)}"

    partes = [parte for parte in (moneda, valor, intervalo) if parte]
    return " ".join(partes)


def _generar_id(fila: pd.Series) -> str:
    """Genera un identificador reproducible a partir de la URL o sus datos."""
    url = str(fila.get("url", "") or "").strip()
    if url:
        origen = url.casefold()
    else:
        origen = "|".join(
            str(fila.get(campo, "") or "").strip().casefold()
            for campo in ("nombre_vacante", "empresa", "ubicacion", "portal")
        )

    identificador = hashlib.sha256(origen.encode("utf-8")).hexdigest()[:12]
    portal = str(fila.get("portal", "oferta") or "oferta").strip().lower()
    return f"{portal}_{identificador}"


def _eliminar_duplicados(df: pd.DataFrame) -> pd.DataFrame:
    """Elimina duplicados por URL y, si falta, por título, empresa y ubicación."""
    df = df.copy()
    tiene_url = df["url"].ne("")

    con_url = df[tiene_url].drop_duplicates(subset=["url"], keep="first")
    sin_url = df[~tiene_url].drop_duplicates(
        subset=["nombre_vacante", "empresa", "ubicacion"],
        keep="first",
    )

    return pd.concat([con_url, sin_url], ignore_index=True)