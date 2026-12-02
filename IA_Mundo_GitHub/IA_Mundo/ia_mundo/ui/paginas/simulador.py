"""Sección: Simulador de búsqueda."""

import random
import tkinter as tk

from ia_mundo.config import C
from ia_mundo.servicios.simulador import pasos_binaria, pasos_lineal
from ia_mundo.ui.celdas import fila_celdas
from ia_mundo.ui.estilos import ESTADO_COLOR, ancho, fuente, mezclar
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, Tarjeta, boton, entrada


class PaginaSimulador(Pagina):
    def construir(self):
        self.encabezado("Simulador de búsqueda",
                        "Mira paso a paso cómo busca un número la búsqueda lineal y la binaria, y compara cuántas comparaciones necesita cada una.")
        self.alg = "binaria"
        self.resultados = {}
        self.auto = None
        t = Tarjeta(self.inner, acento=C["cyan"], pad=18)
        t.pack(fill="x")
        c = t.cuerpo
        fila = tk.Frame(c, bg=C["card"])
        fila.pack(fill="x")
        L(fila, "Algoritmo:", 10, True, C["muted"], bg=C["card"]).pack(side="left", padx=(0, 8))
        self.b_alg = {}
        for clave, texto in (("lineal", "Búsqueda lineal"), ("binaria", "Búsqueda binaria")):
            b = tk.Label(fila, text=texto, font=fuente(10, True), padx=12, pady=5, cursor="hand2", highlightthickness=1, highlightbackground=C["border"])
            b.pack(side="left", padx=(0, 6))
            b.bind("<Button-1>", lambda e, k=clave: self.elegir_alg(k))
            self.b_alg[clave] = b
        L(fila, "Buscar el número:", 10, True, C["muted"], bg=C["card"]).pack(side="left", padx=(16, 6))
        self.var_x = tk.StringVar()
        entrada(fila, textvariable=self.var_x, width=6).pack(side="left", ipady=4)
        fila2 = tk.Frame(c, bg=C["card"])
        fila2.pack(fill="x", pady=(12, 0))
        boton(fila2, "Nuevo arreglo", self.nuevo, C["soft"], C["text"], 10, 12, 6).pack(side="left", padx=(0, 8))
        boton(fila2, "Reiniciar", self.reiniciar, C["soft"], C["text"], 10, 12, 6).pack(side="left", padx=(0, 8))
        boton(fila2, "Siguiente paso", self.paso, C["cyan"], "#0a0c18", 10, 14, 6).pack(side="left", padx=(0, 8))
        boton(fila2, "Ejecutar todo", self.ejecutar_todo, C["purple"], "white", 10, 14, 6).pack(side="left")
        leyenda = tk.Frame(self.inner, bg=C["bg"])
        leyenda.pack(anchor="w", pady=(12, 4))
        for nombre, est in (("Zona activa", "activo"), ("Medio / revisando", "medio"), ("Descartado", "descartado"), ("Encontrado", "encontrado")):
            tk.Label(leyenda, text="  ", bg=ESTADO_COLOR[est][0]).pack(side="left")
            L(leyenda, nombre, 9, False, C["muted"], bg=C["bg"]).pack(side="left", padx=(4, 14))
        self.zona = tk.Frame(self.inner, bg=C["bg"])
        self.zona.pack(fill="x")
        self.lbl_cap = L(self.inner, "", 12, True, C["text"], wrap=ancho(20))
        self.lbl_cap.pack(anchor="w", pady=(10, 2))
        self.lbl_comp = L(self.inner, "", 11, False, C["muted"])
        self.lbl_comp.pack(anchor="w")
        self.res = Tarjeta(self.inner, acento=C["amber"])
        self.lbl_res = L(self.res.cuerpo, "", 11, False, C["text"], wrap=ancho(100))
        self.lbl_res.pack(anchor="w")
        L(self.inner, "Tip: prueba el mismo arreglo y el mismo número con las dos búsquedas. La binaria necesita muchas menos "
                      "comparaciones, pero solo funciona con datos ordenados.", 10, False, C["dim"], wrap=ancho(20)).pack(anchor="w", pady=(14, 24))
        self.nuevo()

    def elegir_alg(self, clave):
        self.alg = clave
        self.reiniciar()

    def marcar_botones(self):
        for k, b in self.b_alg.items():
            b.config(bg=mezclar(C["card"], C["cyan"], 0.35) if k == self.alg else C["card2"], fg=C["text"])

    def nuevo(self):
        self.arr = sorted(random.sample(range(1, 100), 12))
        self.var_x.set(str(random.choice(self.arr) if random.random() < 0.8 else random.choice([n for n in range(1, 100) if n not in self.arr])))
        self.resultados = {}
        self.res.pack_forget()
        self.reiniciar()

    def reiniciar(self):
        if self.auto:
            self.after_cancel(self.auto)
            self.auto = None
        self.marcar_botones()
        try:
            x = int(self.var_x.get())
        except ValueError:
            self.lbl_cap.config(text="Escribe un número entero para buscar.", fg=C["red"])
            return
        self.x = x
        self.pasos = (pasos_lineal if self.alg == "lineal" else pasos_binaria)(self.arr, x)
        self.i = -1
        self.dibujar(["activo"] * len(self.arr))
        self.lbl_cap.config(text="Buscando x = %d con la búsqueda %s. Presiona «Siguiente paso» o «Ejecutar todo»." % (x, self.alg), fg=C["muted"])
        self.lbl_comp.config(text="Comparaciones: 0")

    def dibujar(self, estados):
        for w in self.zona.winfo_children():
            w.destroy()
        fila_celdas(self.zona, self.arr, estados, C["bg"]).pack(fill="x")

    def paso(self):
        if not hasattr(self, "pasos") or self.i >= len(self.pasos) - 1:
            return False
        self.i += 1
        p = self.pasos[self.i]
        self.dibujar(p["estados"])
        self.lbl_cap.config(text=p["caption"], fg=C["green"] if p["fin"] and "encontrado en" in p["caption"] else C["text"])
        self.lbl_comp.config(text="Comparaciones: %d" % p["comps"])
        if p["fin"]:
            self.resultados[(self.alg)] = (p["comps"], tuple(self.arr), self.x)
            self.mostrar_resumen()
        return not p["fin"]

    def ejecutar_todo(self):
        if self.auto:
            return
        if self.i >= len(self.pasos) - 1:
            self.reiniciar()

        def tick():
            self.auto = None
            if self.paso():
                self.auto = self.after(650, tick)
        tick()

    def mostrar_resumen(self):
        partes = []
        for k, nombre in (("lineal", "Lineal"), ("binaria", "Binaria")):
            if k in self.resultados:
                partes.append("%s: %d comparaciones" % (nombre, self.resultados[k][0]))
        if len(partes) == 2:
            self.lbl_res.config(text="Comparación con este arreglo y este número →  " + "   ·   ".join(partes))
            self.res.pack(fill="x", pady=(10, 0))
        else:
            self.res.pack_forget()
