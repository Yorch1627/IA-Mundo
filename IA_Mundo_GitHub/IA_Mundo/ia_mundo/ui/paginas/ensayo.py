"""Sección: Ensayo (ética y sociedad)."""

from ia_mundo.config import C
from ia_mundo.datos.ensayo import ENSAYO
from ia_mundo.ui.estilos import ancho
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, Tarjeta


class PaginaEnsayo(Pagina):
    def construir(self):
        L(self.inner, ENSAYO["titulo"], 20, True, wrap=ancho(20)).pack(anchor="w", pady=(26, 2))
        L(self.inner, "Ensayo", 11, False, C["purple"]).pack(anchor="w", pady=(0, 10))
        for titulo, texto in ENSAYO["secciones"]:
            L(self.inner, titulo, 14, True, C["cyan"]).pack(anchor="w", pady=(14, 4))
            L(self.inner, texto, 11, False, C["text"], wrap=ancho(30), justify="left").pack(anchor="w")
        t = Tarjeta(self.inner, acento=C["purple"])
        t.pack(fill="x", pady=(20, 24))
        L(t.cuerpo, "Referencias", 11, True).pack(anchor="w")
        for r in ENSAYO["referencias"]:
            L(t.cuerpo, r, 10, False, C["muted"], wrap=ancho(100)).pack(anchor="w", pady=(3, 0))
