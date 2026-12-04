import re
import spacy

nlp_es = spacy.load("es_core_news_sm")

def anonimizar_pii(texto, nlp_model=nlp_es):
    if not isinstance(texto, str):
        return ""

    # 1. Anonimizar correos electrónicos
    texto = re.sub(
        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
        '[EMAIL_REDACTED]',
        texto
    )

    # 2. Anonimizar números telefónicos
    texto = re.sub(
        r'\b(?:\+?\d[\d\s().-]{7,}\d)\b',
        '[TELEFONO_REDACTED]',
        texto
    )

    # 3. Anonimizar posibles documentos de identidad
    texto = re.sub(
        r'\b(?:SSN|CC|ID|DNI|Passport)\s*[:#-]?\s*[A-Z0-9-]+\b',
        '[DOCUMENTO_REDACTED]',
        texto,
        flags=re.IGNORECASE
    )

    # 4. Detectar nombres de personas mediante spaCy
    doc = nlp_model(texto)

    for entidad in reversed(doc.ents):
        if entidad.label_ in {"PER", "PERSON"}:
            texto = (
                texto[:entidad.start_char]
                + '[NOMBRE_REDACTED]'
                + texto[entidad.end_char:]
            )

    # 5. Normalizar espacios y saltos de línea
    texto = re.sub(r'\s+', ' ', texto).strip()

    return texto