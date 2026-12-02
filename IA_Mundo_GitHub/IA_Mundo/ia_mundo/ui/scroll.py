"""Marco con barra de desplazamiento y columna de contenido centrada."""

import tkinter as tk
from tkinter import ttk

from ia_mundo.config import ANCHO_CONTENIDO, C, MARGEN_CONTENIDO
from ia_mundo.ui.estilos import ancho_actual, fijar_ancho, reajustar_textos


class ScrollFrame(tk.Frame):
    """Marco con barra de desplazamiento; el contenido va en .inner (columna centrada)."""

    def __init__(self, padre, bg=None):
        super().__init__(padre, bg=bg or C["bg"])
        self.canvas = tk.Canvas(self, bg=bg or C["bg"], highlightthickness=0, yscrollincrement=20)
        self.vsb = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.vsb.set)
        self.vsb.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.inner = tk.Frame(self.canvas, bg=bg or C["bg"])
        self.win = self.canvas.create_window((0, 0), window=self.inner, anchor="n", width=ancho_actual())
        self.inner.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", self._centrar)
        self._ancho_inner = None
        self._pendiente = None

    def _centrar(self, e):
        self.canvas.coords(self.win, e.width // 2, 0)
        nuevo = min(ANCHO_CONTENIDO, max(400, e.width - 2 * MARGEN_CONTENIDO))
        self.canvas.itemconfigure(self.win, width=nuevo)
        if nuevo != self._ancho_inner:
            self._ancho_inner = nuevo
            fijar_ancho(nuevo)
            if self._pendiente is not None:
                self.after_cancel(self._pendiente)
            self._pendiente = self.after(60, self._reflujo)

    def _reflujo(self):
        """Reajusta el salto de línea de los textos al nuevo ancho de la ventana."""
        self._pendiente = None
        reajustar_textos(self.inner, self._ancho_inner)

    def scroll_a(self, widget):
        self.update_idletasks()
        total = max(1, self.inner.winfo_height())
        self.canvas.yview_moveto(max(0.0, (widget.winfo_y() - 8) / total))

    def arriba(self):
        self.canvas.yview_moveto(0)
