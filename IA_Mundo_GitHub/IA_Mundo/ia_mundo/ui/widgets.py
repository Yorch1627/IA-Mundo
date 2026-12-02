"""Componentes visuales básicos: etiqueta, botón, chip, campo de texto, tarjeta y barra de progreso."""

import tkinter as tk

from ia_mundo.config import C
from ia_mundo.ui.estilos import _Ancho, ancho, fuente, mezclar


def L(padre, texto="", tam=11, negrita=False, color=None, wrap=0, bg=None, justify="left", anchor="w", **kw):
    """Etiqueta de texto."""
    etiqueta = tk.Label(padre, text=texto, font=fuente(tam, negrita), fg=color or C["text"],
                        bg=bg or padre["bg"], wraplength=int(wrap), justify=justify, anchor=anchor, **kw)
    if isinstance(wrap, _Ancho):  # texto que se reajusta al cambiar el tamaño de la ventana
        etiqueta._ancho = wrap
    return etiqueta


def boton(padre, texto, comando, color=None, fg="white", tam=11, padx=16, pady=8):
    color = color or C["purple"]
    b = tk.Button(padre, text=texto, command=comando, bg=color, fg=fg, activebackground=mezclar(color, "#ffffff", 0.2),
                  activeforeground=fg, relief="flat", bd=0, font=fuente(tam, True), cursor="hand2", padx=padx, pady=pady)
    b.bind("<Enter>", lambda e: b.config(bg=mezclar(color, "#ffffff", 0.2)) if str(b["state"]) == "normal" else None)
    b.bind("<Leave>", lambda e: b.config(bg=color))
    b._color = color
    return b


def chip(padre, texto, color, tam=9):
    return tk.Label(padre, text=texto, font=fuente(tam, True), fg=color, bg=mezclar(C["card"], color, 0.18),
                    padx=9, pady=3)


def entrada(padre, **kw):
    return tk.Entry(padre, font=fuente(12), bg=C["card2"], fg=C["text"], insertbackground=C["text"], relief="flat",
                    highlightthickness=1, highlightbackground=C["border"], highlightcolor=C["purple"], **kw)


class Tarjeta(tk.Frame):
    """Tarjeta con borde y franja de color opcional. El contenido va en .cuerpo"""

    def __init__(self, padre, acento=None, bg=None, pad=16):
        super().__init__(padre, bg=bg or C["card"], highlightthickness=1, highlightbackground=C["border"])
        self.franja = tk.Frame(self, bg=acento or (bg or C["card"]), width=4)
        self.franja.pack(side="left", fill="y")
        self.cuerpo = tk.Frame(self, bg=bg or C["card"])
        self.cuerpo.pack(side="left", fill="both", expand=True, padx=pad, pady=pad - 3)


def barra_progreso(padre, valor, color, ancho=300, alto=12):
    c = tk.Canvas(padre, width=ancho, height=alto, bg=padre["bg"], highlightthickness=0)
    c.create_rectangle(0, 0, ancho, alto, fill=C["soft"], outline="")
    if valor > 0:
        c.create_rectangle(0, 0, max(3, ancho * min(valor, 100) / 100.0), alto, fill=color, outline="")
    return c
