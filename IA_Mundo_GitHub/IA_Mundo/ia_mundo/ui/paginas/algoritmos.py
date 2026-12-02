"""Sección: Algoritmos de búsqueda."""

import tkinter as tk

from ia_mundo.config import C
from ia_mundo.servicios.simulador import pasos_binaria
from ia_mundo.ui.celdas import fila_celdas
from ia_mundo.ui.estilos import ESTADO_COLOR, ancho, fuente, mezclar
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, Tarjeta


class PaginaAlgoritmos(Pagina):
    def bloque(self, letra, titulo, color):
        b = Tarjeta(self.inner, pad=18)
        b.pack(fill="x", pady=7)
        cab = tk.Frame(b.cuerpo, bg=C["card"])
        cab.pack(fill="x", pady=(0, 8))
        tk.Label(cab, text=letra, font=fuente(11, True), fg="#0a0c18", bg=color, width=3, pady=3).pack(side="left")
        L(cab, titulo, 14, True, C["text"], bg=C["card"]).pack(side="left", padx=10)
        return b.cuerpo

    def construir(self):
        self.encabezado("Algoritmos de búsqueda", "Cómo encontrar un dato dentro de una colección de datos.")
        a = self.bloque("A", "¿Qué es un algoritmo de búsqueda?", C["purple"])
        L(a, "Es un conjunto de pasos para buscar un valor o elemento dentro de una estructura de datos (arreglo, lista, árbol "
             "o grafo), comprobar si existe y recuperarlo o indicar su posición.", 11, False, C["text"], wrap=ancho(100)).pack(anchor="w")

        b = self.bloque("B", "Elementos que intervienen", C["cyan"])
        rej = tk.Frame(b, bg=C["card"])
        rej.pack(fill="x")
        rej.columnconfigure(0, weight=1, uniform="e")
        rej.columnconfigure(1, weight=1, uniform="e")
        elems = [("Colección de datos", "Donde se busca"), ("Elemento buscado (clave)", "El valor a encontrar"),
                 ("Condición de los datos", "Ordenados o no"), ("Comparación", "Clave contra elementos"),
                 ("Estrategia de recorrido", "Uno por uno, mitad, saltos"), ("Condición de término", "Lo encuentra o no hay más datos"),
                 ("Resultado", "La posición del elemento o un aviso de que no existe (−1)")]
        for k, (t, s) in enumerate(elems):
            f = tk.Frame(rej, bg=C["card2"], highlightthickness=1, highlightbackground=C["soft"])
            f.grid(row=k // 2, column=k % 2, padx=4, pady=4, sticky="nsew", columnspan=2 if k == 6 else 1)
            tk.Label(f, text=str(k + 1), font=fuente(10, True), fg="#0a0c18", bg=C["cyan"], width=2, pady=2).pack(side="left", padx=10, pady=10)
            col = tk.Frame(f, bg=C["card2"])
            col.pack(side="left", pady=8)
            L(col, t, 11, True, C["text"], bg=C["card2"]).pack(anchor="w")
            L(col, s, 9, False, C["muted"], bg=C["card2"], wrap=ancho(100, 2)).pack(anchor="w")

        c = self.bloque("C", "Ejemplo: búsqueda binaria", C["amber"])
        L(c, "Buscar la clave x = 71 en un arreglo ordenado (posiciones 0 a 7).", 11, False, C["text"]).pack(anchor="w")
        leyenda = tk.Frame(c, bg=C["card"])
        leyenda.pack(anchor="w", pady=8)
        for nombre, est in (("Zona activa", "activo"), ("Medio", "medio"), ("Descartado", "descartado"), ("Encontrado", "encontrado")):
            tk.Label(leyenda, text="  ", bg=ESTADO_COLOR[est][0]).pack(side="left")
            L(leyenda, nombre, 9, False, C["muted"], bg=C["card"]).pack(side="left", padx=(4, 14))
        arr = [3, 8, 15, 23, 42, 56, 71, 89]
        for i, p in enumerate(pasos_binaria(arr, 71), 1):
            L(c, "Paso %d" % i, 9, True, C["muted"]).pack(anchor="w", pady=(8, 2))
            fila_celdas(c, arr, p["estados"], C["card"]).pack(fill="x")
            L(c, p["caption"], 10, False, C["text"]).pack(anchor="w", pady=(3, 0))
        cal = tk.Frame(c, bg=mezclar(C["card"], C["amber"], 0.12))
        cal.pack(fill="x", pady=(12, 0))
        L(cal, "Elementos identificados: colección = A · clave = 71 · datos ordenados · comparación = A[medio] con x · "
               "estrategia = dividir a la mitad · término = A[medio] = x o bajo > alto · resultado = 6", 10, False, C["text"],
          wrap=ancho(120), bg=cal["bg"]).pack(anchor="w", padx=12, pady=10)

        d = self.bloque("D", "Clasificación de algoritmos de búsqueda", C["pink"])
        self.grupo(d, "1", "Según cómo recorren los datos", C["pink"], [
            ("Secuencial", "Recorre la lista elemento por elemento. No requiere datos ordenados.", ["Lineal · O(n)", "Lineal con centinela · O(n)"], None, C["pink"]),
            ("Por intervalos", "Requiere datos ordenados; divide el espacio de búsqueda en cada paso.",
             ["Binaria · O(log n)", "Ternaria · O(log n)", "Por saltos · O(√n)", "Interpolación", "Exponencial · O(log n)", "Fibonacci · O(log n)"], None, C["green"]),
        ], "En IA: estos algoritmos clásicos se usan sobre todo como apoyo para localizar datos dentro de los sistemas; la búsqueda propia de la IA está en los grupos 2 y 3.")
        self.grupo(d, "2", "Según la información que usan", C["cyan"], [
            ("No informados (ciega)", "No usan información extra del problema; exploran de forma sistemática.",
             ["Amplitud (BFS)", "Profundidad (DFS)", "Costo uniforme"], "Uso en IA: Resolver puzzles y laberintos; planear una secuencia de acciones.", C["cyan"]),
            ("Informados", "Usan información del problema, mediante una heurística, para guiar la búsqueda hacia la meta.",
             ["Voraz (primero el mejor)", "A*"], "Uso en IA: Rutas en mapas y GPS; personajes de videojuegos que esquivan obstáculos; robots que se desplazan.", C["amber"]),
            ("Heurística", "Función que estima qué tan cerca está un estado de la meta; es la base de la búsqueda informada.",
             [], "Ejemplo en IA: En un mapa, la distancia en línea recta hasta la meta sirve para decidir hacia dónde seguir.", C["purple"]),
        ])
        self.grupo(d, "3", "Según la forma de mejorar la solución", C["amber"], [
            ("Local", "Parte de una solución y se mueve a una vecina mejor, sin guardar el camino recorrido.",
             ["Ascenso de colina", "Temple simulado"], "Uso en IA: Armar horarios y acomodar recursos (problemas de optimización).", C["pink"]),
            ("Evolutivos", "Inspirados en la evolución natural: una población de soluciones mejora con selección, cruce y mutación.",
             ["Algoritmos genéticos"], "Uso en IA: Optimizar y «evolucionar» soluciones, por ejemplo al diseñar o ajustar sistemas.", C["green"]),
        ])
        L(self.inner, "Fuentes: Black, P. E. (s. f.). Binary search; Interpolation search. Black, P. E. (2016). Search. Dictionary of "
                      "Algorithms and Data Structures, NIST. · GeeksforGeeks (2023). Searching algorithms. · Russell, S. y Norvig, P. "
                      "(2021). Artificial intelligence: A modern approach (4.ª ed.). Pearson.", 9, False, C["dim"],
          wrap=ancho(20)).pack(anchor="w", pady=(8, 24))

    def grupo(self, padre, num, titulo, color, tarjetas, nota=None):
        cab = tk.Frame(padre, bg=C["card"])
        cab.pack(fill="x", pady=(14, 6))
        tk.Label(cab, text=num, font=fuente(10, True), fg="#0a0c18", bg=color, width=2, pady=2).pack(side="left")
        L(cab, titulo, 12, True, C["text"], bg=C["card"]).pack(side="left", padx=8)
        for nombre, desc, chips_, uso, col in tarjetas:
            t = Tarjeta(padre, acento=col, bg=C["card2"], pad=12)
            t.pack(fill="x", pady=4)
            L(t.cuerpo, nombre, 12, True, C["text"], bg=C["card2"]).pack(anchor="w")
            L(t.cuerpo, desc, 10, False, C["muted"], wrap=ancho(130), bg=C["card2"]).pack(anchor="w", pady=(2, 6))
            if chips_:
                f = tk.Frame(t.cuerpo, bg=C["card2"])
                f.pack(anchor="w", pady=(0, 4))
                for ch in chips_:
                    tk.Label(f, text=ch, font=fuente(9, True), fg=col, bg=mezclar(C["card2"], col, 0.18), padx=8, pady=3).pack(side="left", padx=(0, 6), pady=2)
            if uso:
                L(t.cuerpo, uso, 10, False, C["text"], wrap=ancho(130), bg=C["card2"]).pack(anchor="w", pady=(4, 0))
        if nota:
            L(padre, nota, 10, False, C["muted"], wrap=ancho(100)).pack(anchor="w", pady=(4, 0))
