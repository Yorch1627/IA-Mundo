"""Sección: Clasificador de Machine Learning."""

import tkinter as tk

from ia_mundo.config import C, TIPO_COLOR
from ia_mundo.datos.diccionario import DIC_POR_ID
from ia_mundo.servicios.almacenamiento import CFG, guardar_config
from ia_mundo.servicios.diccionario import buscar_termino
from ia_mundo.servicios.ml_kids import bonito, clasificar, hay_api
from ia_mundo.servicios.tareas import en_segundo_plano
from ia_mundo.ui.acordeon import mostrar_entrada
from ia_mundo.ui.estilos import ancho, fuente
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, Tarjeta, barra_progreso, boton, entrada


class PaginaClasificador(Pagina):
    EJEMPLOS = ["DFS", "A*", "Algoritmo genético", "Explora el laberinto probando todos los pasillos",
                "Compré una pizza para la cena"]

    def construir(self):
        self.encabezado("Clasificador de Machine Learning",
                        "Escribe una frase o un término: tu modelo de Machine Learning for Kids dirá a qué tipo de búsqueda "
                        "corresponde y el diccionario te mostrará su definición.")
        t = Tarjeta(self.inner, acento=C["amber"])
        t.pack(fill="x", pady=(0, 12))
        L(t.cuerpo, "CONEXIÓN CON MACHINE LEARNING FOR KIDS", 9, True, C["amber"]).pack(anchor="w")
        self.estado_api = L(t.cuerpo, "", 10, False, C["muted"], wrap=ancho(90))
        self.estado_api.pack(anchor="w", pady=(4, 6))
        fila = tk.Frame(t.cuerpo, bg=C["card"])
        fila.pack(fill="x")
        self.var_key = tk.StringVar(value=CFG.get("api_key", ""))
        self.e_key = entrada(fila, textvariable=self.var_key, show="•")
        self.e_key.pack(side="left", fill="x", expand=True, ipady=6)
        self.ver = False
        boton(fila, "Ver", self.alternar_ver, C["soft"], C["text"], 10, 12, 6).pack(side="left", padx=(8, 0))
        boton(fila, "Guardar", self.guardar_clave, C["amber"], "#0a0c18", 10, 14, 6).pack(side="left", padx=(8, 0))
        L(t.cuerpo, "Tu API key está en Machine Learning for Kids: abre tu proyecto → «Hacer» → «Python». Abajo dice "
                    "«your API key for this project is». Se guarda solo en este equipo y es como una contraseña: no la compartas.",
          9, False, C["dim"], wrap=ancho(90)).pack(anchor="w", pady=(6, 0))

        L(self.inner, "Tu frase o término", 12, True).pack(anchor="w", pady=(6, 4))
        fila2 = tk.Frame(self.inner, bg=C["bg"])
        fila2.pack(fill="x")
        self.var = tk.StringVar()
        e = entrada(fila2, textvariable=self.var, font=None) if False else entrada(fila2, textvariable=self.var)
        e.pack(side="left", fill="x", expand=True, ipady=9)
        e.bind("<Return>", lambda ev: self.consultar())
        boton(fila2, "Clasificar", self.consultar, C["purple"], "white", 11, 20, 8).pack(side="left", padx=(8, 0))
        ej = tk.Frame(self.inner, bg=C["bg"])
        ej.pack(fill="x", pady=(8, 0))
        L(ej, "Prueba con:", 9, False, C["muted"], bg=C["bg"]).pack(side="left")
        for texto in self.EJEMPLOS[:4]:
            b = tk.Label(ej, text=texto if len(texto) < 24 else texto[:22] + "…", font=fuente(9, True), fg=C["cyan"], bg=C["card"],
                         padx=9, pady=4, cursor="hand2", highlightthickness=1, highlightbackground=C["border"])
            b.pack(side="left", padx=(8, 0))
            b.bind("<Button-1>", lambda ev, tx=texto: self.usar(tx))
        self.estado = L(self.inner, "", 10, False, C["muted"], wrap=ancho(20))
        self.estado.pack(anchor="w", pady=(10, 4))
        self.zona = tk.Frame(self.inner, bg=C["bg"])
        self.zona.pack(fill="x", pady=(0, 24))
        self.refrescar_api()

    def alternar_ver(self):
        self.ver = not self.ver
        self.e_key.config(show="" if self.ver else "•")

    def guardar_clave(self):
        CFG["api_key"] = self.var_key.get().strip()
        guardar_config()
        self.refrescar_api()

    def refrescar_api(self):
        if hay_api():
            self.estado_api.config(text="● Conectado: hay una API key guardada.", fg=C["green"])
        else:
            self.estado_api.config(text="● Sin conexión: pega tu API key y presiona «Guardar». El diccionario funciona aunque no la pongas.", fg=C["red"])

    def limpiar_zona(self):
        for w in self.zona.winfo_children():
            w.destroy()

    def usar(self, texto):
        self.var.set(texto)
        self.consultar()

    def consultar(self):
        texto = self.var.get().strip()
        if not texto:
            self.estado.config(text="Escribe una frase o un término primero.", fg=C["red"])
            return
        termino = buscar_termino(texto)
        if not hay_api():
            self.mostrar(texto, None, termino)
            self.estado.config(text="Falta la API key: mostré solo el diccionario. Pega tu clave arriba para usar el modelo.", fg=C["red"])
            return
        self.estado.config(text="Consultando al modelo…", fg=C["muted"])
        en_segundo_plano(clasificar, lambda r, err: self.recibir(texto, termino, r, err), texto)

    def recibir(self, texto, termino, resultados, err):
        if err is not None or not resultados:
            self.mostrar(texto, None, termino)
            self.estado.config(text="No se pudo consultar el modelo. Revisa tu internet, tu API key y que el modelo esté entrenado.", fg=C["red"])
            return
        self.mostrar(texto, resultados, termino)
        self.estado.config(text="Listo." if float(resultados[0]["confidence"]) >= 50 else
                           "Ojo: el modelo no está muy seguro de esta respuesta.",
                           fg=C["green"] if float(resultados[0]["confidence"]) >= 50 else C["amber"])

    def mostrar(self, texto, resultados, termino):
        self.limpiar_zona()
        etiqueta = None
        if resultados:
            etiqueta, conf = resultados[0]["class_name"], float(resultados[0]["confidence"])
            col = TIPO_COLOR.get(etiqueta, C["purple"])
            t = Tarjeta(self.zona, acento=col, pad=18)
            t.pack(fill="x", pady=5)
            L(t.cuerpo, "RESPUESTA DEL MODELO", 9, True, C["muted"]).pack(anchor="w")
            L(t.cuerpo, bonito(etiqueta), 24, True, col).pack(anchor="w")
            L(t.cuerpo, "Confianza: %d%%" % conf, 11, False, C["muted"]).pack(anchor="w", pady=(0, 8))
            for r in resultados:
                fila = tk.Frame(t.cuerpo, bg=C["card"])
                fila.pack(fill="x", pady=3)
                L(fila, bonito(r["class_name"]), 10, r["class_name"] == etiqueta, C["text"], bg=C["card"]).pack(side="left")
                L(fila, "%d%%" % float(r["confidence"]), 10, True, C["muted"], bg=C["card"], anchor="e", width=5).pack(side="right")
                barra_progreso(fila, float(r["confidence"]), TIPO_COLOR.get(r["class_name"], C["purple"]), 420, 10).pack(side="right", padx=8)
        if etiqueta or termino:
            L(self.zona, "DEL DICCIONARIO", 9, True, C["muted"]).pack(anchor="w", pady=(14, 2))
        if etiqueta and etiqueta in DIC_POR_ID:
            mostrar_entrada(self.zona, DIC_POR_ID[etiqueta], destacar="Etiqueta del modelo")
        if termino and not (etiqueta and termino["id"] == etiqueta):
            mostrar_entrada(self.zona, termino, destacar="Término encontrado")
        if not etiqueta and not termino:
            L(self.zona, "No encontré ese término en el diccionario. Prueba con DFS, BFS, A*, heurística, algoritmo genético, mutación…",
              10, False, C["muted"], wrap=ancho(20)).pack(anchor="w", pady=10)
