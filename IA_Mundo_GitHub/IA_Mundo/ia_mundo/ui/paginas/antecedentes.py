"""Sección: Antecedentes."""

import tkinter as tk

from ia_mundo.config import C
from ia_mundo.ui.estilos import ancho
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, Tarjeta


class PaginaAntecedentes(Pagina):
    def construir(self):
        self.encabezado("Antecedentes de la IA",
                        "La Inteligencia Artificial es un campo interdisciplinario dedicado al diseño de sistemas capaces de "
                        "realizar tareas asociadas con la inteligencia humana: aprender, razonar, reconocer patrones, comprender "
                        "lenguaje, resolver problemas y tomar decisiones.")
        L(self.inner, "HABILIDADES ASOCIADAS A LA INTELIGENCIA", 9, True, C["muted"]).pack(anchor="w", pady=(6, 6))
        rej = tk.Frame(self.inner, bg=C["bg"])
        rej.pack(fill="x")
        for c in range(3):
            rej.columnconfigure(c, weight=1, uniform="h")
        habil = ["Razonar", "Resolver problemas", "Comprender ideas", "Aprender de la experiencia",
                 "Adquirir y aplicar conocimiento", "Percibir y manipular objetos"]
        cols = [C["cyan"], C["pink"], C["amber"], C["green"], C["purple"], C["cyan"]]
        for k, (h, col) in enumerate(zip(habil, cols)):
            f = tk.Frame(rej, bg=C["card"], highlightthickness=1, highlightbackground=C["border"])
            f.grid(row=k // 3, column=k % 3, padx=4, pady=4, sticky="nsew")
            tk.Frame(f, bg=col, height=3).pack(fill="x")
            L(f, h, 11, True, C["text"], wrap=ancho(56, 3)).pack(padx=12, pady=12, anchor="w")
        L(self.inner, "RAÍCES INTERDISCIPLINARIAS", 9, True, C["muted"]).pack(anchor="w", pady=(20, 6))
        raices = [
            ("Filosofía — Aristóteles (300 a. C.)", "Describe de forma estructurada cómo el ser humano produce conclusiones racionales a partir de un grupo de premisas (silogismos).", C["amber"]),
            ("Matemáticas", "Aporta el razonamiento con algoritmos; el cálculo brindó las herramientas que permiten modelar distintos tipos de fenómenos.", C["cyan"]),
            ("Psicología", "Refuerza la idea de que humanos y animales pueden entenderse como máquinas para el procesamiento de información. Piaget y Craik definieron teorías como el conductismo y la psicología cognitiva.", C["pink"]),
            ("Computación", "Las teorías de la IA encuentran un medio para su implementación y modelado cognitivo a través de las computadoras.", C["purple"]),
            ("Lingüística", "Aporta un área híbrida conocida como lingüística computacional o procesamiento del lenguaje natural.", C["green"]),
            ("Economía", "Área experta en la toma de decisiones, ya que estas implican pérdida o ganancia de rendimiento: teoría de la decisión (probabilidad + utilidad), teoría de juegos y procesos de decisión de Markov, entre otras.", C["amber"]),
            ("Neurociencia", "Contribuye con los conocimientos recabados hasta la fecha sobre la forma en que el cerebro procesa la información.", C["pink"]),
        ]
        for titulo, texto, col in raices:
            t = Tarjeta(self.inner, acento=col)
            t.pack(fill="x", pady=4)
            L(t.cuerpo, titulo, 12, True).pack(anchor="w")
            L(t.cuerpo, texto, 10, False, C["muted"], wrap=ancho(90)).pack(anchor="w", pady=(3, 0))
        tk.Frame(self.inner, bg=C["bg"], height=24).pack()
