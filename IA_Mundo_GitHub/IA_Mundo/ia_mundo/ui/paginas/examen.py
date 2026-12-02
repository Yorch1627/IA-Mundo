"""Sección: Examen con Machine Learning."""

import random
import time
import tkinter as tk
from tkinter import ttk

from ia_mundo.config import C, TOTAL_PREGUNTAS
from ia_mundo.datos.examen import RESPUESTAS_MODELO, TIPOS_EXAMEN
from ia_mundo.servicios.almacenamiento import CFG, guardar_config
from ia_mundo.servicios.examen import calificar
from ia_mundo.servicios.ml_kids import hay_api
from ia_mundo.servicios.tareas import en_segundo_plano
from ia_mundo.ui.estilos import ancho, fuente, mezclar
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, Tarjeta, boton, entrada


class PaginaExamen(Pagina):
    def construir(self):
        self.encabezado("Examen con Machine Learning",
                        "Te pediré una característica o un ejemplo de la búsqueda no informada, informada o de los algoritmos "
                        "evolutivos. Tu respuesta se califica con tu modelo de Machine Learning y una biblioteca de palabras clave: "
                        "no tiene que ser idéntica, solo acercarse a lo correcto.")
        self.ex = {"preguntas": [], "idx": 0, "aciertos": 0, "fallos": 0, "respondida": False}
        self.zona = tk.Frame(self.inner, bg=C["bg"])
        self.zona.pack(fill="x", pady=(0, 24))
        # --- pantalla de inicio / resultado
        self.panel_info = Tarjeta(self.zona, acento=C["pink"], pad=22)
        self.info_titulo = L(self.panel_info.cuerpo, "", 20, True)
        self.info_titulo.pack(anchor="w")
        self.info_texto = L(self.panel_info.cuerpo, "", 11, False, C["muted"], wrap=ancho(100))
        self.info_texto.pack(anchor="w", pady=(8, 10))
        self.info_hist = L(self.panel_info.cuerpo, "", 10, False, C["muted"], wrap=ancho(100))
        self.info_hist.pack(anchor="w", pady=(0, 12))
        self.boton_inicio = boton(self.panel_info.cuerpo, "Comenzar examen", self.iniciar, C["pink"], "#0a0c18", 12, 22, 9)
        self.boton_inicio.pack(anchor="w")
        # --- pantalla de pregunta
        self.panel_preg = tk.Frame(self.zona, bg=C["bg"])
        fila = tk.Frame(self.panel_preg, bg=C["bg"])
        fila.pack(anchor="w")
        self.chip_preg = tk.Label(fila, font=fuente(10, True), fg=C["text"], bg=C["soft"], padx=12, pady=6)
        self.chip_ok = tk.Label(fila, font=fuente(10, True), fg=C["green"], bg=mezclar(C["bg"], C["green"], 0.2), padx=12, pady=6)
        self.chip_mal = tk.Label(fila, font=fuente(10, True), fg=C["red"], bg=mezclar(C["bg"], C["red"], 0.2), padx=12, pady=6)
        for w in (self.chip_preg, self.chip_ok, self.chip_mal):
            w.pack(side="left", padx=(0, 8))
        self.barra = ttk.Progressbar(self.panel_preg, maximum=TOTAL_PREGUNTAS, style="Barra.Horizontal.TProgressbar")
        self.barra.pack(fill="x", pady=(10, 12))
        self.tq = Tarjeta(self.panel_preg, acento=C["cyan"], pad=18)
        self.tq.pack(fill="x")
        L(self.tq.cuerpo, "PREGUNTA", 9, True, C["muted"]).pack(anchor="w")
        self.q_texto = L(self.tq.cuerpo, "", 15, True, C["text"], wrap=ancho(110))
        self.q_texto.pack(anchor="w", pady=(4, 10))
        fila_q = tk.Frame(self.tq.cuerpo, bg=C["card"])
        fila_q.pack(fill="x")
        self.e_resp = entrada(fila_q)
        self.e_resp.pack(side="left", fill="x", expand=True, ipady=9)
        self.e_resp.bind("<Return>", lambda ev: self.responder())
        self.b_resp = boton(fila_q, "Responder", self.responder, C["purple"], "white", 11, 18, 8)
        self.b_resp.pack(side="left", padx=(8, 0))
        self.q_aviso = L(self.tq.cuerpo, "", 10, False, C["amber"])
        self.q_aviso.pack(anchor="w", pady=(6, 0))
        self.tf = Tarjeta(self.panel_preg, acento=C["green"], pad=18)
        self.f_titulo = L(self.tf.cuerpo, "", 18, True)
        self.f_titulo.pack(anchor="w")
        self.f_detalle = L(self.tf.cuerpo, "", 10, False, C["muted"], wrap=ancho(110))
        self.f_detalle.pack(anchor="w", pady=(4, 0))
        self.f_ayuda = L(self.tf.cuerpo, "", 10, False, C["amber"], wrap=ancho(110))
        self.f_ayuda.pack(anchor="w", pady=(6, 0))
        self.b_sig = boton(self.tf.cuerpo, "Siguiente", self.siguiente, C["purple"], "white", 11, 20, 7)
        self.b_sig.pack(anchor="e", pady=(10, 0))
        self.pantalla_info(inicio=True)

    def al_mostrar(self):
        if not self.panel_preg.winfo_ismapped():
            self.pantalla_info(inicio=True)

    # ---------- pantallas ----------
    def pantalla_info(self, inicio=True, a=0):
        self.panel_preg.pack_forget()
        self.panel_info.pack(fill="x")
        hist = CFG.get("examen", [])[-5:]
        self.info_hist.config(text=("Tus últimos intentos: " + " · ".join("%d/%d" % (h["aciertos"], h["total"]) for h in hist)) if hist else "Aún no tienes intentos guardados.")
        if inicio:
            self.info_titulo.config(text="Examen de algoritmos de búsqueda")
            self.info_texto.config(text="Son %d preguntas. %s" % (TOTAL_PREGUNTAS, "" if hay_api() else
                                   "Aviso: no hay API key guardada, así que se calificará solo con la biblioteca de palabras. "
                                   "Para usar el modelo, pégala en «Clasificador ML»."))
            self.boton_inicio.config(text="Comenzar examen")

    def iniciar(self):
        combos = [(t, m) for t in TIPOS_EXAMEN for m in ("caracteristica", "ejemplo")]
        preguntas = combos[:]
        random.shuffle(preguntas)
        while len(preguntas) < TOTAL_PREGUNTAS:
            preguntas.append(random.choice(combos))
        preguntas = preguntas[:TOTAL_PREGUNTAS]
        random.shuffle(preguntas)
        self.ex.update({"preguntas": preguntas, "idx": 0, "aciertos": 0, "fallos": 0, "respondida": False})
        self.panel_info.pack_forget()
        self.panel_preg.pack(fill="x")
        self.mostrar_pregunta()

    def contadores(self):
        self.chip_preg.config(text="Pregunta %d / %d" % (min(self.ex["idx"] + 1, TOTAL_PREGUNTAS), TOTAL_PREGUNTAS))
        self.chip_ok.config(text="✓ Aciertos: %d" % self.ex["aciertos"])
        self.chip_mal.config(text="✗ Fallos: %d" % self.ex["fallos"])
        self.barra["value"] = self.ex["idx"] + (1 if self.ex["respondida"] else 0)

    def mostrar_pregunta(self):
        tipo, modo = self.ex["preguntas"][self.ex["idx"]]
        nombre, color = TIPOS_EXAMEN[tipo]
        art = "los" if tipo == "evolutiva" else "la"
        self.tq.franja.config(bg=color)
        if modo == "caracteristica":
            self.q_texto.config(text="Escribe una CARACTERÍSTICA de %s %s." % (art, nombre))
        else:
            self.q_texto.config(text="Escribe un EJEMPLO (nombre de un algoritmo) de %s %s." % (art, nombre))
        self.e_resp.config(state="normal")
        self.e_resp.delete(0, tk.END)
        self.e_resp.focus_set()
        self.b_resp.config(state="normal")
        self.q_aviso.config(text="")
        self.tf.pack_forget()
        self.ex["respondida"] = False
        self.contadores()

    def responder(self):
        if self.ex["respondida"] or str(self.b_resp["state"]) == "disabled":
            return
        texto = self.e_resp.get().strip()
        tipo, modo = self.ex["preguntas"][self.ex["idx"]]
        minimo = 3 if modo == "caracteristica" else 1
        if len(texto.split()) < minimo:
            self.q_aviso.config(text="Escribe una frase un poco más completa (al menos 3 palabras)." if modo == "caracteristica"
                                else "Escribe el nombre de un algoritmo.")
            return
        self.q_aviso.config(text="Calificando…")
        self.b_resp.config(state="disabled")
        en_segundo_plano(calificar, lambda r, err: self.resultado(tipo, modo, r, err), tipo, modo, texto)

    def resultado(self, tipo, modo, r, err):
        if err is not None or r is None:
            r = {"ok": False, "detalles": ["No se pudo calificar la respuesta."]}
        self.q_aviso.config(text="")
        self.ex["respondida"] = True
        self.e_resp.config(state="disabled")
        if r["ok"]:
            self.ex["aciertos"] += 1
            self.tf.franja.config(bg=C["green"])
            self.f_titulo.config(text="✓ ¡Correcto!", fg=C["green"])
            self.f_ayuda.config(text="")
        else:
            self.ex["fallos"] += 1
            self.tf.franja.config(bg=C["red"])
            self.f_titulo.config(text="✗ Incorrecto", fg=C["red"])
            self.f_ayuda.config(text="Una respuesta correcta sería: " + random.choice(RESPUESTAS_MODELO[tipo][modo]))
        self.f_detalle.config(text="\n".join(r["detalles"]))
        self.b_sig.config(text="Ver resultado" if self.ex["idx"] == TOTAL_PREGUNTAS - 1 else "Siguiente")
        self.tf.pack(fill="x", pady=(12, 0))
        self.contadores()

    def siguiente(self):
        if self.ex["idx"] >= TOTAL_PREGUNTAS - 1:
            self.terminar()
            return
        self.ex["idx"] += 1
        self.mostrar_pregunta()

    def terminar(self):
        a = self.ex["aciertos"]
        pct = a * 100.0 / TOTAL_PREGUNTAS
        msg = ("¡Excelente! Dominas los tipos de búsqueda." if pct >= 90 else "¡Muy bien! Solo repasa un poco." if pct >= 70
               else "Aprobado. Repasa el diccionario para mejorar." if pct >= 60 else "Repasa el diccionario e inténtalo de nuevo.")
        CFG.setdefault("examen", []).append({"fecha": time.strftime("%Y-%m-%d %H:%M"), "aciertos": a, "total": TOTAL_PREGUNTAS})
        guardar_config()
        self.pantalla_info(inicio=False)
        self.info_titulo.config(text="Resultado: %d / %d  (%d%%)" % (a, TOTAL_PREGUNTAS, pct))
        self.info_texto.config(text="Aciertos: %d   ·   Fallos: %d\n\n%s" % (a, self.ex["fallos"], msg))
        self.boton_inicio.config(text="Intentar de nuevo")
