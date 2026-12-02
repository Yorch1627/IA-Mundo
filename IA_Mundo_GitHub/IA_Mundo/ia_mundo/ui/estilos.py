"""Estilos: fuente, mezcla de colores, colores de estado y ancho del contenido."""

import tkinter as tk

from ia_mundo.config import ANCHO_CONTENIDO, C


FUENTE = "Segoe UI"


def fuente(tam=11, negrita=False):
    return (FUENTE, tam, "bold" if negrita else "normal")


def mezclar(c1, c2, t):
    """Mezcla dos colores hex (t=0 → c1, t=1 → c2)."""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


ESTADO_COLOR = {"activo": ("#1d2a5e", "#8fb4ff"), "medio": (C["amber"], "#0a0c18"),
                "descartado": ("#171a33", "#4a4f7a"), "encontrado": (C["green"], "#0a0c18")}

# ---------------------------------------------------------------------
#  ANCHO DEL CONTENIDO (se adapta al tamaño de la ventana)
#  Los textos que usan ancho(...) se reajustan solos cuando cambia la ventana.
# ---------------------------------------------------------------------
_ancho_actual = ANCHO_CONTENIDO


class _Ancho(int):
    """Ancho de texto relativo a la columna de contenido (recuerda cómo se calculó)."""
    menos = 0
    columnas = 1


def fijar_ancho(px):
    global _ancho_actual
    _ancho_actual = int(px)


def ancho_actual():
    return _ancho_actual


def calcular_ancho(menos=0, columnas=1, total=None):
    return max(120, int((total or _ancho_actual) / columnas) - menos)


def ancho(menos=0, columnas=1):
    """Ancho para wraplength: columna de contenido (dividida en columnas) menos un margen."""
    valor = _Ancho(calcular_ancho(menos, columnas))
    valor.menos, valor.columnas = menos, columnas
    return valor


def con_ancho(widget, menos=0, columnas=1):
    """Aplica ancho(...) a un widget que no se crea con L()."""
    valor = ancho(menos, columnas)
    widget.config(wraplength=int(valor))
    widget._ancho = valor
    return widget


def reajustar_textos(raiz, total):
    """Recorre los widgets y reajusta el wraplength de los que usan ancho(...)."""
    for hijo in raiz.winfo_children():
        valor = getattr(hijo, "_ancho", None)
        if valor is not None:
            try:
                hijo.config(wraplength=calcular_ancho(valor.menos, valor.columnas, total))
            except tk.TclError:
                pass
        reajustar_textos(hijo, total)
