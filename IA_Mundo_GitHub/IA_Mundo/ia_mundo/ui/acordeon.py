"""Lista de tarjetas que se abren y cierran (glosario y diccionario) y tarjeta de término."""

import tkinter as tk
import webbrowser

from ia_mundo.config import C, TIPO_COLOR, TIPO_NOMBRE
from ia_mundo.servicios.texto import limpiar
from ia_mundo.ui.estilos import FUENTE, ancho, con_ancho, fuente, mezclar
from ia_mundo.ui.widgets import L, Tarjeta, chip


class Acordeon(tk.Frame):
    """Lista de tarjetas que se abren/cierran. Se usa en el glosario y en el diccionario."""

    def __init__(self, padre, items, mostrar_tag=False):
        super().__init__(padre, bg=padre["bg"])
        self.filas = []
        self.mostrar_tag = mostrar_tag
        for it in items:
            self.filas.append(self._crear(it))

    def _crear(self, it):
        color = TIPO_COLOR.get(it.get("cat", ""), C["purple"])
        marco = tk.Frame(self, bg=C["card"], highlightthickness=1, highlightbackground=C["border"])
        cab = tk.Frame(marco, bg=C["card"], cursor="hand2")
        cab.pack(fill="x", padx=12, pady=10)
        num = tk.Label(cab, text=str(it["n"]), font=fuente(9, True), fg=C["text"], bg=C["soft"], width=3, pady=2)
        num.pack(side="left")
        nombre = tk.Label(cab, text=it["term"], font=fuente(11, True), fg=C["text"], bg=C["card"], anchor="w")
        nombre.pack(side="left", padx=10)
        simbolo = tk.Label(cab, text="+", font=fuente(14, True), fg=C["muted"], bg=C["card"])
        simbolo.pack(side="right")
        widgets = [cab, num, nombre, simbolo]
        if self.mostrar_tag:
            if it.get("etiqueta"):
                t1 = chip(cab, "ETIQUETA DEL MODELO", C["pink"], 8)
                t1.pack(side="right", padx=(0, 8))
                widgets.append(t1)
            t2 = chip(cab, TIPO_NOMBRE.get(it["cat"], "").upper(), color, 8)
            t2.pack(side="right", padx=(0, 8))
            widgets.append(t2)
        cuerpo = tk.Frame(marco, bg=C["card"])
        estado = {"abierto": False, "construido": False}

        def alternar(e=None):
            if estado["abierto"]:
                cuerpo.pack_forget()
                simbolo.config(text="+")
            else:
                if not estado["construido"]:
                    self._llenar(cuerpo, it, color)
                    estado["construido"] = True
                cuerpo.pack(fill="x", padx=14, pady=(0, 14))
                simbolo.config(text="−")
            estado["abierto"] = not estado["abierto"]

        for w in widgets:
            w.bind("<Button-1>", alternar)
        texto = limpiar(" ".join([it["term"], it["def"], it.get("ejemplo", ""), it.get("uso", "")] +
                                 [s["name"] + " " + s.get("text", "") for s in it["sources"]]))
        return {"item": it, "marco": marco, "texto": texto}

    def _llenar(self, cuerpo, it, color):
        caja = tk.Frame(cuerpo, bg=mezclar(C["card"], color, 0.12), highlightthickness=0)
        caja.pack(fill="x")
        L(caja, "DEFINICIÓN CONJUNTA", 8, True, color, bg=caja["bg"]).pack(anchor="w", padx=12, pady=(10, 2))
        L(caja, it["def"], 11, False, C["text"], wrap=ancho(90), bg=caja["bg"]).pack(anchor="w", padx=12, pady=(0, 10))
        for etiqueta, clave in (("EJEMPLO", "ejemplo"), ("DÓNDE SE USA", "uso")):
            if it.get(clave):
                L(cuerpo, etiqueta, 8, True, C["muted"]).pack(anchor="w", pady=(10, 1))
                L(cuerpo, it[clave], 10, False, C["text"], wrap=ancho(90)).pack(anchor="w")
        L(cuerpo, "FUENTES CONSULTADAS", 8, True, C["muted"]).pack(anchor="w", pady=(12, 2))
        for s in it["sources"]:
            f = tk.Frame(cuerpo, bg=C["card2"], highlightthickness=1, highlightbackground=C["soft"])
            f.pack(fill="x", pady=3)
            L(f, s["name"], 10, True, C["cyan"], wrap=ancho(100), bg=C["card2"]).pack(anchor="w", padx=10, pady=(7, 0))
            if s.get("text"):
                L(f, "“" + s["text"] + "”", 10, False, C["muted"], wrap=ancho(100), bg=C["card2"]).pack(anchor="w", padx=10, pady=2)
            enlace = tk.Label(f, text=s["url"], font=(FUENTE, 9, "underline"), fg=C["purple"], bg=C["card2"],
                              cursor="hand2", anchor="w", justify="left")
            con_ancho(enlace, 100)
            enlace.pack(anchor="w", padx=10, pady=(0, 7))
            enlace.bind("<Button-1>", lambda e, u=s["url"]: webbrowser.open(u))

    def filtrar(self, texto="", cat=None):
        q = limpiar(texto)
        for f in self.filas:
            f["marco"].pack_forget()
        n = 0
        for f in self.filas:
            it = f["item"]
            if cat == "etiqueta" and not it.get("etiqueta"):
                continue
            if cat not in (None, "todos", "etiqueta") and it["cat"] != cat:
                continue
            if q and q not in f["texto"]:
                continue
            f["marco"].pack(fill="x", pady=4)
            n += 1
        return n


def mostrar_entrada(padre, it, bg=None, destacar=None):
    """Muestra una entrada del diccionario como tarjeta (se usa en el clasificador)."""
    color = TIPO_COLOR.get(it["cat"], C["purple"])
    t = Tarjeta(padre, acento=color, pad=14)
    t.pack(fill="x", pady=5)
    cab = tk.Frame(t.cuerpo, bg=C["card"])
    cab.pack(fill="x")
    L(cab, it["term"], 13, True, C["text"], bg=C["card"]).pack(side="left")
    chip(cab, TIPO_NOMBRE.get(it["cat"], "").upper(), color, 8).pack(side="left", padx=8)
    if destacar:
        chip(cab, destacar.upper(), C["pink"], 8).pack(side="left")
    L(t.cuerpo, it["def"], 11, False, C["text"], wrap=ancho(110)).pack(anchor="w", pady=(6, 0))
    if it.get("ejemplo"):
        L(t.cuerpo, "Ejemplo: " + it["ejemplo"], 10, False, C["muted"], wrap=ancho(110)).pack(anchor="w", pady=(4, 0))
    if it.get("uso"):
        L(t.cuerpo, "Dónde se usa: " + it["uso"], 10, False, C["muted"], wrap=ancho(110)).pack(anchor="w", pady=(2, 0))
    return t
