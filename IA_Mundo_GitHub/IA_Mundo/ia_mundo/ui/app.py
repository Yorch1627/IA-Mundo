"""Ventana principal: menú lateral, cambio de sección e imágenes."""

import queue
import sys
import tkinter as tk
from tkinter import ttk

from ia_mundo.config import (ANCHO_CONTENIDO,
    ANCHO_LATERAL,
    APP_NOMBRE,
    C,
    MARGEN_CONTENIDO,
    VENTANA_ALTO_MAX,
    VENTANA_ANCHO_MAX,
    VENTANA_MINIMA)
from ia_mundo.datos.imagenes import IMAGENES
from ia_mundo.servicios.tareas import COLA
from ia_mundo.ui.estilos import fijar_ancho, fuente, mezclar
from ia_mundo.ui.navegacion import NAV
from ia_mundo.ui.paginas import PAGINAS
from ia_mundo.ui.widgets import L


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_NOMBRE + " · Aprende los principios de la inteligencia artificial")
        # Tamaño de escritorio: la ventana se adapta a la pantalla (y se maximiza en Windows)
        pantalla_w, pantalla_h = self.winfo_screenwidth(), self.winfo_screenheight()
        w = min(VENTANA_ANCHO_MAX, int(pantalla_w * 0.92))
        h = min(VENTANA_ALTO_MAX, int(pantalla_h * 0.90))
        self.geometry("%dx%d+%d+%d" % (w, h, (pantalla_w - w) // 2, max(0, (pantalla_h - h) // 2 - 20)))
        self.minsize(*VENTANA_MINIMA)
        if sys.platform.startswith("win"):
            try:
                self.state("zoomed")
                w = pantalla_w
            except tk.TclError:
                pass
        fijar_ancho(min(ANCHO_CONTENIDO, w - ANCHO_LATERAL - 2 * MARGEN_CONTENIDO))
        self.configure(bg=C["bg"])
        self._imagenes = {}
        est = ttk.Style(self)
        est.theme_use("clam")
        est.configure("Vertical.TScrollbar", background=C["border"], troughcolor=C["bg"], bordercolor=C["bg"],
                      arrowcolor=C["muted"], lightcolor=C["border"], darkcolor=C["border"])
        est.configure("Barra.Horizontal.TProgressbar", background=C["purple"], troughcolor=C["soft"], bordercolor=C["soft"],
                      lightcolor=C["purple"], darkcolor=C["purple"], thickness=10)
        self.lateral = tk.Frame(self, bg=C["bg2"], width=ANCHO_LATERAL)
        self.lateral.pack(side="left", fill="y")
        self.lateral.pack_propagate(False)
        self.contenido = tk.Frame(self, bg=C["bg"])
        self.contenido.pack(side="left", fill="both", expand=True)
        logo = tk.Frame(self.lateral, bg=C["bg2"])
        logo.pack(fill="x", padx=16, pady=(20, 14))
        marca = tk.Canvas(logo, width=34, height=34, bg=C["bg2"], highlightthickness=0)
        marca.pack(side="left")
        for i in range(34):
            marca.create_line(0, i, 34, i, fill=mezclar(C["purple"], C["cyan"], i / 33.0))
        marca.create_text(17, 17, text="IA", fill="white", font=fuente(11, True))
        L(logo, APP_NOMBRE, 16, True, C["text"], bg=C["bg2"]).pack(side="left", padx=10)
        self.items = {}
        for clave, texto, color in NAV:
            fila = tk.Frame(self.lateral, bg=C["bg2"], cursor="hand2")
            fila.pack(fill="x", padx=8, pady=1)
            franja = tk.Frame(fila, bg=C["bg2"], width=3)
            franja.pack(side="left", fill="y")
            lbl = tk.Label(fila, text=texto, font=fuente(10, True), fg=C["muted"], bg=C["bg2"], anchor="w", padx=12, pady=7)
            lbl.pack(side="left", fill="x", expand=True)
            for w in (fila, lbl, franja):
                w.bind("<Button-1>", lambda e, c=clave: self.ir(c))
                w.bind("<Enter>", lambda e, c=clave: self._hover(c, True))
                w.bind("<Leave>", lambda e, c=clave: self._hover(c, False))
            self.items[clave] = (fila, franja, lbl, color)
        self.paginas = {}
        self.actual = None
        self.clave_actual = None
        self.bind_all("<MouseWheel>", self._rueda)
        self.bind_all("<Button-4>", self._rueda)
        self.bind_all("<Button-5>", self._rueda)
        self.after(100, self._revisar_cola)
        self.ir("inicio")

    def imagen(self, clave):
        clave = clave.replace("imagen_", "")
        if clave in self._imagenes:
            return self._imagenes[clave]
        datos = IMAGENES.get(clave)
        if not datos:
            return None
        try:
            img = tk.PhotoImage(data="".join(datos.split()))
        except Exception:
            img = None
        self._imagenes[clave] = img
        return img

    def _hover(self, clave, dentro):
        if clave == self.clave_actual:
            return
        fila, franja, lbl, color = self.items[clave]
        fondo = C["card"] if dentro else C["bg2"]
        for w in (fila, franja, lbl):
            w.config(bg=fondo)
        lbl.config(fg=C["text"] if dentro else C["muted"])

    def ir(self, clave):
        if self.actual is not None:
            self.actual.pack_forget()
        if clave not in self.paginas:
            self.paginas[clave] = PAGINAS[clave](self)
        self.actual = self.paginas[clave]
        self.clave_actual = clave
        self.actual.pack(fill="both", expand=True)
        self.actual.arriba()
        self.actual.al_mostrar()
        for k, (fila, franja, lbl, color) in self.items.items():
            activo = k == clave
            for w in (fila, lbl):
                w.config(bg=C["card"] if activo else C["bg2"])
            franja.config(bg=color if activo else C["bg2"])
            lbl.config(fg=C["text"] if activo else C["muted"])

    def _rueda(self, e):
        if self.actual is None:
            return
        if getattr(e, "num", 0) == 4:
            d = -1
        elif getattr(e, "num", 0) == 5:
            d = 1
        else:
            d = -1 if e.delta > 0 else 1
        self.actual.canvas.yview_scroll(d * 3, "units")

    def _revisar_cola(self):
        try:
            while True:
                callback, resultado, error = COLA.get_nowait()
                try:
                    callback(resultado, error)
                except tk.TclError:
                    pass
        except queue.Empty:
            pass
        self.after(100, self._revisar_cola)


def main():
    App().mainloop()
