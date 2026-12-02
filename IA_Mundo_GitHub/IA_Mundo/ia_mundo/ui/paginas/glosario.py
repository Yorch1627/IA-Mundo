"""Sección: Glosario de IA."""

import tkinter as tk

from ia_mundo.config import C
from ia_mundo.datos.glosario import GLOSARIO
from ia_mundo.ui.acordeon import Acordeon
from ia_mundo.ui.estilos import ancho
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, entrada


class PaginaGlosario(Pagina):
    def construir(self):
        self.encabezado("Glosario de IA", "20 términos esenciales, con una definición conjunta y las fuentes originales.")
        self.var = tk.StringVar()
        e = entrada(self.inner, textvariable=self.var)
        e.pack(fill="x", ipady=8)
        self.cuenta = L(self.inner, "", 10, False, C["muted"])
        self.cuenta.pack(anchor="w", pady=(8, 4))
        self.lista = Acordeon(self.inner, GLOSARIO)
        self.lista.pack(fill="x")
        self.vacio = L(self.inner, "No se encontró ningún término con ese texto.", 11, False, C["muted"])
        L(self.inner, "Fuentes: IBM Think, Wikipedia, Databricks, Alteryx, HubSpot, Google Cloud, BBVA, KPMG, CORDIS, Bismart, "
                      "Flowhunt, Akamai, UNIR, Universidad Europea, Solex, USEO, Inesdi, Ultralytics, IONOS",
          9, False, C["dim"], wrap=ancho(20)).pack(anchor="w", pady=(14, 24))
        self.var.trace_add("write", lambda *a: self.actualizar())
        self.actualizar()

    def actualizar(self):
        n = self.lista.filtrar(self.var.get())
        self.cuenta.config(text="%d %s" % (n, "término" if n == 1 else "términos"))
        if n == 0:
            self.vacio.pack(before=self.lista, pady=10)
        else:
            self.vacio.pack_forget()
