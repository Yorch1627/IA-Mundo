"""Búsqueda de términos del diccionario a partir de un texto."""

from ia_mundo.datos.diccionario import DICCIONARIO
from ia_mundo.servicios.texto import limpiar
from ia_mundo.ui.widgets import entrada


# Alias de los términos del diccionario (para reconocer "DFS", "a estrella", etc.)
_ALIAS = sorted(((" " + limpiar(a) + " ", e) for e in DICCIONARIO for a in e["aliases"]),
                key=lambda p: len(p[0]), reverse=True)


def buscar_termino(texto):
    """Regresa la entrada del diccionario que menciona el texto (o None)."""
    n = " " + limpiar(texto) + " "
    for alias, entrada in _ALIAS:
        if alias in n:
            return entrada
    return None
