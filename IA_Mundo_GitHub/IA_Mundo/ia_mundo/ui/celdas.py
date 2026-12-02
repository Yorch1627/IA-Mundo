"""Fila de celdas coloreadas (búsqueda binaria y simulador)."""

import tkinter as tk

from ia_mundo.ui.estilos import ESTADO_COLOR, fuente


def fila_celdas(padre, valores, estados, bg=None):
    """Fila de celdas coloreadas (para la búsqueda binaria y el simulador)."""
    fila = tk.Frame(padre, bg=bg or padre["bg"])
    n = len(valores)
    for j, v in enumerate(valores):
        fondo, texto = ESTADO_COLOR[estados[j]]
        celda = tk.Frame(fila, bg=fondo)
        celda.grid(row=0, column=j, padx=3, sticky="nsew")
        fila.columnconfigure(j, weight=1, uniform="c")
        tk.Label(celda, text=str(v), font=fuente(13, True), fg=texto, bg=fondo, pady=6).pack(fill="x")
        tk.Label(celda, text=str(j), font=fuente(8), fg=texto, bg=fondo).pack(fill="x", pady=(0, 3))
    return fila
