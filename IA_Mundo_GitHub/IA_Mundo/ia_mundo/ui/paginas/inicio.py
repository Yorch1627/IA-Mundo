"""Sección: Inicio."""

import tkinter as tk

from ia_mundo.config import C, PREGUNTAS_QUIZ, TOTAL_PREGUNTAS
from ia_mundo.servicios.almacenamiento import CFG
from ia_mundo.ui.estilos import ancho, fuente
from ia_mundo.ui.navegacion import NAV, NAV_SUB
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, Tarjeta, boton


class PaginaInicio(Pagina):
    def construir(self):
        h = Tarjeta(self.inner, acento=C["purple"], pad=22)
        h.pack(fill="x", pady=(26, 14))
        L(h.cuerpo, "Explora el mundo de la IA", 24, True).pack(anchor="w")
        L(h.cuerpo, "Una aplicación para quienes quieren aprender los principios de la inteligencia artificial: "
                    "términos clave, cómo llegamos hasta aquí, los tipos de IA, cómo buscan los algoritmos y "
                    "práctica con un modelo de Machine Learning.", 11, False, C["muted"], wrap=ancho(90)).pack(anchor="w", pady=(6, 0))
        p = Tarjeta(self.inner, acento=C["amber"])
        p.pack(fill="x", pady=(0, 14))
        L(p.cuerpo, "¿POR QUÉ EXISTE IA MUNDO?", 9, True, C["amber"]).pack(anchor="w")
        L(p.cuerpo, "Todos usamos IA a diario, pero pocos saben qué es, cómo aprende o qué límites tiene. La información "
                    "está dispersa y llena de términos técnicos. Esta app la reúne en un solo lugar, en español.",
          11, False, C["text"], wrap=ancho(90)).pack(anchor="w", pady=(4, 8))
        boton(p.cuerpo, "Leer la problemática completa", lambda: self.app.ir("problematica"), C["amber"], "#0a0c18", 10, 14, 6).pack(anchor="w")

        rejilla = tk.Frame(self.inner, bg=C["bg"])
        rejilla.pack(fill="x")
        for c in range(3):
            rejilla.columnconfigure(c, weight=1, uniform="n")
        for k, (clave, titulo, color) in enumerate([n for n in NAV if n[0] != "inicio"]):
            t = tk.Frame(rejilla, bg=C["card"], highlightthickness=1, highlightbackground=C["border"], cursor="hand2")
            t.grid(row=k // 3, column=k % 3, padx=5, pady=5, sticky="nsew")
            ins = tk.Frame(t, bg=C["card"])
            ins.pack(fill="both", expand=True, padx=12, pady=12)
            ins_widgets = [t, ins]
            insignia = tk.Label(ins, text=titulo[:2].upper(), font=fuente(10, True), fg="#0a0c18", bg=color, width=3, pady=3)
            insignia.pack(anchor="w")
            a = L(ins, titulo, 11, True, C["text"], wrap=ancho(56, 3))
            a.pack(anchor="w", pady=(8, 2))
            b = L(ins, NAV_SUB[clave], 9, False, C["muted"], wrap=ancho(56, 3))
            b.pack(anchor="w")
            for w in ins_widgets + [insignia, a, b]:
                w.bind("<Button-1>", lambda e, c=clave: self.app.ir(c))
                w.bind("<Enter>", lambda e, t=t, col=color: t.config(highlightbackground=col))
                w.bind("<Leave>", lambda e, t=t: t.config(highlightbackground=C["border"]))
        self.progreso = Tarjeta(self.inner)
        self.progreso.pack(fill="x", pady=(14, 20))
        self.lbl_prog = L(self.progreso.cuerpo, "", 11, False, C["text"], wrap=ancho(90), justify="left")
        self.lbl_prog.pack(anchor="w")

    def al_mostrar(self):
        def resumen(clave, total):
            h = CFG.get(clave, [])
            if not h:
                return "sin intentos todavía"
            mejor = max(x["aciertos"] for x in h)
            return "mejor resultado %d/%d · %d intento(s)" % (mejor, total, len(h))
        self.lbl_prog.config(text="TU PROGRESO\n\nExamen con Machine Learning: %s\nQuiz rápido: %s"
                             % (resumen("examen", TOTAL_PREGUNTAS), resumen("quiz", PREGUNTAS_QUIZ)))
