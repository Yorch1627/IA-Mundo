"""Página base de la que heredan todas las secciones."""

import tkinter as tk

from ia_mundo.config import ANCHO_CONTENIDO, C
from ia_mundo.ui.scroll import ScrollFrame
from ia_mundo.ui.widgets import L


class Pagina(ScrollFrame):
    def __init__(self, app):
        super().__init__(app.contenido)
        self.app = app
        self.construir()

    def encabezado(self, titulo, subtitulo=""):
        cab = tk.Frame(self.inner, bg=C["bg"])
        cab.pack(fill="x", pady=(24, 12))
        L(cab, titulo, 20, True, C["text"], bg=C["bg"]).pack(anchor="w")
        if subtitulo:
            L(cab, subtitulo, 11, False, C["muted"], wrap=ANCHO_CONTENIDO - 20, bg=C["bg"]).pack(anchor="w", pady=(4, 0))

    def construir(self):
        pass

    def al_mostrar(self):
        pass
