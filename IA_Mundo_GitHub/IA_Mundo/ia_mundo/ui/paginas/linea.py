"""Sección: Línea del tiempo."""

import tkinter as tk

from ia_mundo.config import C
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L


class PaginaLinea(Pagina):
    def construir(self):
        self.encabezado("Línea del tiempo", "Hitos importantes y cronología de la Inteligencia Artificial (de 1943 a 2022).")
        img = self.app.imagen("linea")
        if img:
            tk.Label(self.inner, image=img, bg=C["bg"]).pack(pady=(4, 24))
        else:
            L(self.inner, "No se encontró la imagen de la línea del tiempo.", 11, False, C["muted"]).pack()
