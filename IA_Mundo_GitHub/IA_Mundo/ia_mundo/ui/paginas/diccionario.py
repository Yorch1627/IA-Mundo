"""Sección: Diccionario de algoritmos."""

import tkinter as tk

from ia_mundo.config import C
from ia_mundo.datos.diccionario import DICCIONARIO
from ia_mundo.ui.acordeon import Acordeon
from ia_mundo.ui.estilos import fuente, mezclar
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, entrada


class PaginaDiccionario(Pagina):
    def construir(self):
        self.encabezado("Diccionario de algoritmos",
                        "Definiciones de los algoritmos de búsqueda y de las etiquetas que devuelve el modelo de Machine Learning "
                        "(no informada, informada, evolutiva y ninguna), con ejemplos y fuentes.")
        self.var = tk.StringVar()
        entrada(self.inner, textvariable=self.var).pack(fill="x", ipady=8)
        fila = tk.Frame(self.inner, bg=C["bg"])
        fila.pack(fill="x", pady=(10, 2))
        self.cat = "todos"
        self.botones = {}
        for clave, texto, col in (("todos", "Todos", C["text"]), ("etiqueta", "Etiquetas del modelo", C["pink"]),
                                  ("clasica", "Clásica", C["pink"]), ("no_informada", "No informada", C["cyan"]),
                                  ("informada", "Informada", C["amber"]), ("local", "Local", C["purple"]),
                                  ("evolutiva", "Evolutiva", C["green"])):
            b = tk.Label(fila, text=texto, font=fuente(9, True), fg=col, bg=C["card"], padx=10, pady=5, cursor="hand2",
                         highlightthickness=1, highlightbackground=C["border"])
            b.pack(side="left", padx=(0, 6), pady=2)
            b.bind("<Button-1>", lambda e, k=clave: self.elegir(k))
            self.botones[clave] = (b, col)
        self.cuenta = L(self.inner, "", 10, False, C["muted"])
        self.cuenta.pack(anchor="w", pady=(8, 4))
        self.lista = Acordeon(self.inner, DICCIONARIO, mostrar_tag=True)
        self.lista.pack(fill="x", pady=(0, 24))
        self.var.trace_add("write", lambda *a: self.actualizar())
        self.elegir("todos")

    def elegir(self, clave):
        self.cat = clave
        for k, (b, col) in self.botones.items():
            b.config(bg=mezclar(C["card"], col, 0.3) if k == clave else C["card"])
        self.actualizar()

    def actualizar(self):
        n = self.lista.filtrar(self.var.get(), self.cat)
        self.cuenta.config(text="%d %s" % (n, "término" if n == 1 else "términos"))
