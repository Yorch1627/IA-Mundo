"""Utilidades de texto."""

import re
import unicodedata


def limpiar(texto):
    t = unicodedata.normalize("NFD", texto.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9*]+", " ", t).strip()
