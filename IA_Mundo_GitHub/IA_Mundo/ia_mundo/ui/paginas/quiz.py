"""Sección: Quiz rápido."""

import random
import time
import tkinter as tk

from ia_mundo.config import C, PREGUNTAS_QUIZ
from ia_mundo.datos.quiz import QUIZ
from ia_mundo.servicios.almacenamiento import CFG, guardar_config
from ia_mundo.ui.estilos import ancho, con_ancho, fuente, mezclar
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, Tarjeta, boton


class PaginaQuiz(Pagina):
    def construir(self):
        self.encabezado("Quiz rápido", "Preguntas de opción múltiple sobre los principios de la IA. No necesita internet ni API key.")
        self.zona = tk.Frame(self.inner, bg=C["bg"])
        self.zona.pack(fill="x", pady=(0, 24))
        self.estado = {"preguntas": [], "idx": 0, "aciertos": 0, "bloqueado": False}
        self.pantalla_inicio()

    def limpiar(self):
        for w in self.zona.winfo_children():
            w.destroy()

    def pantalla_inicio(self, resultado=None):
        self.limpiar()
        t = Tarjeta(self.zona, acento=C["green"], pad=22)
        t.pack(fill="x")
        if resultado is None:
            L(t.cuerpo, "Quiz de principios de IA", 20, True).pack(anchor="w")
            L(t.cuerpo, "%d preguntas al azar sobre tipos de IA, Machine Learning, glosario y algoritmos de búsqueda." % PREGUNTAS_QUIZ,
              11, False, C["muted"], wrap=ancho(100)).pack(anchor="w", pady=(8, 10))
        else:
            a, total = resultado
            pct = a * 100.0 / total
            L(t.cuerpo, "Resultado: %d / %d  (%d%%)" % (a, total, pct), 20, True).pack(anchor="w")
            msg = ("¡Excelente!" if pct >= 90 else "¡Muy bien!" if pct >= 70 else "Aprobado. Repasa el glosario." if pct >= 60
                   else "Repasa el glosario e inténtalo de nuevo.")
            L(t.cuerpo, msg, 12, False, C["muted"]).pack(anchor="w", pady=(8, 10))
        hist = CFG.get("quiz", [])[-5:]
        L(t.cuerpo, ("Tus últimos intentos: " + " · ".join("%d/%d" % (h["aciertos"], h["total"]) for h in hist)) if hist
          else "Aún no tienes intentos guardados.", 10, False, C["muted"]).pack(anchor="w", pady=(0, 12))
        boton(t.cuerpo, "Comenzar" if resultado is None else "Intentar de nuevo", self.iniciar, C["green"], "#0a0c18", 12, 22, 9).pack(anchor="w")

    def iniciar(self):
        pool = QUIZ[:]
        random.shuffle(pool)
        self.estado.update({"preguntas": pool[:PREGUNTAS_QUIZ], "idx": 0, "aciertos": 0, "bloqueado": False})
        self.mostrar()

    def mostrar(self):
        self.limpiar()
        e = self.estado
        q, opciones, explicacion = e["preguntas"][e["idx"]]
        total = len(e["preguntas"])
        fila = tk.Frame(self.zona, bg=C["bg"])
        fila.pack(anchor="w")
        tk.Label(fila, text="Pregunta %d / %d" % (e["idx"] + 1, total), font=fuente(10, True), fg=C["text"], bg=C["soft"], padx=12, pady=6).pack(side="left", padx=(0, 8))
        tk.Label(fila, text="✓ Aciertos: %d" % e["aciertos"], font=fuente(10, True), fg=C["green"], bg=mezclar(C["bg"], C["green"], 0.2), padx=12, pady=6).pack(side="left")
        t = Tarjeta(self.zona, acento=C["green"], pad=18)
        t.pack(fill="x", pady=(12, 8))
        L(t.cuerpo, q, 15, True, C["text"], wrap=ancho(110)).pack(anchor="w")
        correcta = opciones[0]
        orden = opciones[:]
        random.shuffle(orden)
        self.botones = []
        for op in orden:
            b = tk.Button(self.zona, text=op, anchor="w", justify="left", font=fuente(11), fg=C["text"],
                          bg=C["card"], activebackground=C["card2"], activeforeground=C["text"], relief="flat", bd=0,
                          highlightthickness=1, highlightbackground=C["border"], padx=14, pady=10, cursor="hand2",
                          command=lambda o=op: self.elegir(o, correcta, explicacion))
            con_ancho(b, 60)
            b.pack(fill="x", pady=3)
            self.botones.append(b)
        self.pie = tk.Frame(self.zona, bg=C["bg"])
        self.pie.pack(fill="x", pady=(8, 0))
        e["bloqueado"] = False

    def elegir(self, opcion, correcta, explicacion):
        e = self.estado
        if e["bloqueado"]:
            return
        e["bloqueado"] = True
        if opcion == correcta:
            e["aciertos"] += 1
        for b in self.botones:
            txt = b["text"]
            if txt == correcta:
                b.config(bg=mezclar(C["card"], C["green"], 0.35), highlightbackground=C["green"])
            elif txt == opcion:
                b.config(bg=mezclar(C["card"], C["red"], 0.35), highlightbackground=C["red"])
        L(self.pie, ("✓ ¡Correcto! " if opcion == correcta else "✗ Incorrecto. ") + explicacion, 11, True,
          C["green"] if opcion == correcta else C["red"], wrap=ancho(40)).pack(anchor="w", pady=(0, 8))
        ultimo = e["idx"] == len(e["preguntas"]) - 1
        boton(self.pie, "Ver resultado" if ultimo else "Siguiente", self.siguiente, C["purple"], "white", 11, 20, 7).pack(anchor="e")

    def siguiente(self):
        e = self.estado
        if e["idx"] >= len(e["preguntas"]) - 1:
            CFG.setdefault("quiz", []).append({"fecha": time.strftime("%Y-%m-%d %H:%M"), "aciertos": e["aciertos"], "total": len(e["preguntas"])})
            guardar_config()
            self.pantalla_inicio((e["aciertos"], len(e["preguntas"])))
            return
        e["idx"] += 1
        self.mostrar()
