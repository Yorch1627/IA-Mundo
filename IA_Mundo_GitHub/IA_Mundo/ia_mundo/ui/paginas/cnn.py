"""Sección: Laboratorio de Deep Learning (red neuronal convolucional)."""

import random
import tkinter as tk

from ia_mundo.config import C
from ia_mundo.servicios import cnn
from ia_mundo.ui.estilos import ancho, fuente, mezclar
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, Tarjeta, boton

CELDA = 38          # tamaño de cada celda del lienzo (px)
MAPA = 11           # tamaño de cada píxel en los mapas de características
COLOR_DIGITO = [C["cyan"], C["pink"], C["amber"], C["green"], C["purple"],
                C["cyan"], C["pink"], C["amber"], C["green"], C["purple"]]


class PaginaCNN(Pagina):
    def construir(self):
        self.encabezado("Laboratorio de Deep Learning (CNN)",
                        "Dibuja un número del 0 al 9 y mira cómo una red neuronal convolucional lo «ve» y decide qué dígito es.")
        self.pix = [[0] * 8 for _ in range(8)]
        self.rect = {}
        self._intensidad = 16
        self._explicacion()
        self._laboratorio()
        self._resultados()
        self._interpretacion()
        tk.Frame(self.inner, bg=C["bg"], height=24).pack()
        self.clasificar()

    # ------------------------------------------------------------------ explicación
    def _explicacion(self):
        t = Tarjeta(self.inner, acento=C["cyan"], pad=18)
        t.pack(fill="x", pady=(0, 12))
        L(t.cuerpo, "¿QUÉ ES UNA RED NEURONAL CONVOLUCIONAL?", 9, True, C["cyan"]).pack(anchor="w")
        L(t.cuerpo, "Es un tipo de Deep Learning (aprendizaje profundo) pensado para imágenes. En lugar de mirar todos los "
                    "píxeles a la vez, usa pequeños filtros de 3×3 que se deslizan por la imagen y detectan bordes, esquinas y "
                    "trazos. Después resume lo que encontró y una última capa decide a qué clase pertenece.",
          11, False, C["text"], wrap=ancho(90)).pack(anchor="w", pady=(4, 8))
        pasos = tk.Frame(t.cuerpo, bg=C["card"])
        pasos.pack(fill="x")
        for k, (titulo, texto, col) in enumerate([
                ("1. Convolución", "12 filtros 3×3 recorren el dibujo y marcan dónde hay trazos.", C["cyan"]),
                ("2. ReLU + Pooling", "Se quedan solo las respuestas positivas y se resume cada bloque de 2×2.", C["amber"]),
                ("3. Capa densa", "108 valores se combinan para dar 10 probabilidades, una por dígito.", C["pink"])]):
            pasos.columnconfigure(k, weight=1, uniform="p")
            f = tk.Frame(pasos, bg=C["card2"], highlightthickness=1, highlightbackground=C["border"])
            f.grid(row=0, column=k, padx=4, pady=2, sticky="nsew")
            L(f, titulo, 10, True, col, bg=C["card2"]).pack(anchor="w", padx=10, pady=(8, 2))
            L(f, texto, 9, False, C["muted"], wrap=ancho(70, 3), bg=C["card2"]).pack(anchor="w", padx=10, pady=(0, 8))

    # ------------------------------------------------------------------ laboratorio
    def _laboratorio(self):
        t = Tarjeta(self.inner, acento=C["purple"], pad=18)
        t.pack(fill="x", pady=(0, 12))
        L(t.cuerpo, "PRUÉBALA TÚ", 9, True, C["purple"]).pack(anchor="w")
        L(t.cuerpo, "Clic izquierdo (o arrastrar) para pintar · clic derecho para borrar. La respuesta se actualiza sola.",
          10, False, C["muted"], wrap=ancho(90)).pack(anchor="w", pady=(2, 10))
        cols = tk.Frame(t.cuerpo, bg=C["card"])
        cols.pack(fill="x")

        # --- columna 1: lienzo
        c1 = tk.Frame(cols, bg=C["card"])
        c1.pack(side="left", anchor="n", padx=(0, 22))
        L(c1, "Tu dibujo (8×8)", 10, True, C["text"]).pack(anchor="w", pady=(0, 4))
        self.lienzo = tk.Canvas(c1, width=8 * CELDA, height=8 * CELDA, bg=C["bg"], highlightthickness=1,
                                highlightbackground=C["border"], cursor="pencil")
        self.lienzo.pack()
        for i in range(8):
            for j in range(8):
                self.rect[(i, j)] = self.lienzo.create_rectangle(j * CELDA, i * CELDA, (j + 1) * CELDA, (i + 1) * CELDA,
                                                                 fill=C["bg"], outline=C["soft"])
        self.lienzo.bind("<Button-1>", lambda e: self._pintar(e, 16))
        self.lienzo.bind("<B1-Motion>", lambda e: self._pintar(e, 16))
        self.lienzo.bind("<Button-3>", lambda e: self._pintar(e, 0))
        self.lienzo.bind("<B3-Motion>", lambda e: self._pintar(e, 0))
        self.lienzo.bind("<Button-2>", lambda e: self._pintar(e, 0))
        fila = tk.Frame(c1, bg=C["card"])
        fila.pack(fill="x", pady=(8, 0))
        boton(fila, "Borrar", self.borrar, C["soft"], C["text"], 10, 12, 5).pack(side="left", padx=(0, 6))
        boton(fila, "Ejemplo al azar", self.azar, C["purple"], "white", 10, 12, 5).pack(side="left")
        L(c1, "Cargar un ejemplo del conjunto de prueba:", 9, False, C["muted"]).pack(anchor="w", pady=(10, 3))
        chips = tk.Frame(c1, bg=C["card"])
        chips.pack(anchor="w")
        for d in range(10):
            b = tk.Label(chips, text=str(d), font=fuente(10, True), fg=COLOR_DIGITO[d], bg=C["card2"], width=3, pady=3,
                         cursor="hand2", highlightthickness=1, highlightbackground=C["border"])
            b.grid(row=0, column=d, padx=1)
            b.bind("<Button-1>", lambda e, dd=d: self.cargar_digito(dd))
        L(c1, "Mover el dibujo 1 celda:", 9, False, C["muted"]).pack(anchor="w", pady=(10, 3))
        mov = tk.Frame(c1, bg=C["card"])
        mov.pack(anchor="w")
        for texto, df, dc in (("←", 0, -1), ("→", 0, 1), ("↑", -1, 0), ("↓", 1, 0)):
            boton(mov, texto, lambda a=df, b=dc: self.mover(a, b), C["soft"], C["text"], 11, 12, 2).pack(side="left", padx=(0, 4))

        # --- columna 2: mapas de características
        c2 = tk.Frame(cols, bg=C["card"])
        c2.pack(side="left", anchor="n", padx=(0, 22))
        L(c2, "Lo que detectan los 12 filtros", 10, True, C["text"]).pack(anchor="w", pady=(0, 4))
        self.mapas = []
        rejilla = tk.Frame(c2, bg=C["card"])
        rejilla.pack()
        for f in range(cnn.N_FILTROS):
            cel = tk.Frame(rejilla, bg=C["card"])
            cel.grid(row=f // 4, column=f % 4, padx=4, pady=4)
            cv = tk.Canvas(cel, width=6 * MAPA, height=6 * MAPA, bg=C["bg"], highlightthickness=1, highlightbackground=C["border"])
            cv.pack()
            L(cel, "filtro %d" % (f + 1), 8, False, C["dim"]).pack()
            self.mapas.append(cv)
        L(c2, "Más brillante = el filtro encontró el trazo\nque busca en esa zona.", 9, False, C["dim"], justify="left").pack(anchor="w", pady=(6, 0))

        # --- columna 3: resultado
        c3 = tk.Frame(cols, bg=C["card"])
        c3.pack(side="left", anchor="n", fill="x", expand=True)
        L(c3, "Respuesta de la CNN", 10, True, C["text"]).pack(anchor="w", pady=(0, 2))
        self.lbl_digito = L(c3, "?", 54, True, C["muted"])
        self.lbl_digito.pack(anchor="w")
        self.lbl_conf = L(c3, "", 11, False, C["muted"], wrap=300)
        self.lbl_conf.pack(anchor="w", pady=(0, 8))
        self.barras = []
        for d in range(10):
            fila = tk.Frame(c3, bg=C["card"])
            fila.pack(fill="x", pady=1)
            L(fila, str(d), 10, True, C["text"], width=2).pack(side="left")
            cv = tk.Canvas(fila, width=220, height=12, bg=C["card"], highlightthickness=0)
            cv.pack(side="left", padx=6)
            pct = L(fila, "0%", 9, True, C["muted"], width=5, anchor="e")
            pct.pack(side="left")
            self.barras.append((cv, pct))

    def _pintar(self, e, valor):
        j, i = int(e.x // CELDA), int(e.y // CELDA)
        if 0 <= i < 8 and 0 <= j < 8 and self.pix[i][j] != valor:
            self.pix[i][j] = valor
            self._dibujar_celda(i, j)
            self.clasificar()

    def _dibujar_celda(self, i, j):
        self.lienzo.itemconfig(self.rect[(i, j)], fill=mezclar(C["bg"], "#ffffff", self.pix[i][j] / 16.0))

    def _redibujar(self):
        for i in range(8):
            for j in range(8):
                self._dibujar_celda(i, j)
        self.clasificar()

    def borrar(self):
        self.pix = [[0] * 8 for _ in range(8)]
        self._redibujar()

    def cargar_digito(self, d):
        opciones = [e for e in cnn.EJEMPLOS if e["etiqueta"] == d]
        self.pix = [list(f) for f in random.choice(opciones)["img"]]
        self._redibujar()

    def azar(self):
        self.pix = [list(f) for f in random.choice(cnn.EJEMPLOS)["img"]]
        self._redibujar()

    def mover(self, df, dc):
        self.pix = cnn.desplazar(self.pix, df, dc)
        self._redibujar()

    # ------------------------------------------------------------------ clasificación
    def clasificar(self):
        if not cnn.hay_tinta(self.pix):
            self.lbl_digito.config(text="?", fg=C["muted"])
            self.lbl_conf.config(text="Dibuja un número para empezar.", fg=C["muted"])
            for cv, pct in self.barras:
                self._barra(cv, 0, C["soft"])
                pct.config(text="0%")
            for cv in self.mapas:
                cv.delete("all")
            return
        r = cnn.clasificar(self.pix)
        d = r["digito"]
        self.lbl_digito.config(text=str(d), fg=COLOR_DIGITO[d])
        seguro = r["confianza"] >= 60
        self.lbl_conf.config(text=("Confianza: %d%%" % r["confianza"]) + ("" if seguro else " · ojo: no está muy seguro"),
                             fg=C["muted"] if seguro else C["amber"])
        for k, (cv, pct) in enumerate(self.barras):
            p = r["prob"][k] * 100
            self._barra(cv, p, COLOR_DIGITO[k] if k == d else C["dim"])
            pct.config(text="%d%%" % round(p), fg=C["text"] if k == d else C["muted"])
        for f, cv in enumerate(self.mapas):
            m = r["activaciones"][f]
            top = max(max(fila) for fila in m) or 1.0
            cv.delete("all")
            for i in range(6):
                for j in range(6):
                    cv.create_rectangle(j * MAPA, i * MAPA, (j + 1) * MAPA, (i + 1) * MAPA, outline="",
                                        fill=mezclar(C["bg"], C["cyan"], min(1.0, m[i][j] / top)))

    def _barra(self, cv, valor, color):
        cv.delete("all")
        cv.create_rectangle(0, 0, 220, 12, fill=C["soft"], outline="")
        if valor > 0:
            cv.create_rectangle(0, 0, max(3, 220 * min(valor, 100) / 100.0), 12, fill=color, outline="")

    # ------------------------------------------------------------------ resultados del entrenamiento
    def _resultados(self):
        m = cnn.METRICAS
        t = Tarjeta(self.inner, acento=C["green"], pad=18)
        t.pack(fill="x", pady=(0, 12))
        L(t.cuerpo, "RESULTADOS DEL ENTRENAMIENTO", 9, True, C["green"]).pack(anchor="w")
        L(t.cuerpo, "La CNN se entrenó con %d imágenes de dígitos escritos a mano (validación: %d; prueba: %d imágenes que nunca vio) "
                    "durante %d épocas. Esta es la comparación con tres métodos de Machine Learning clásico:"
          % (m["n_train"], m["n_val"], m["n_test"], m["epochs"]), 11, False, C["text"], wrap=ancho(90)).pack(anchor="w", pady=(4, 10))

        tabla = tk.Frame(t.cuerpo, bg=C["card"])
        tabla.pack(anchor="w", pady=(0, 10))
        enc = ["Método", "Tipo", "Precisión (prueba)", "Con dibujo movido 1 celda"]
        filas = [("CNN (esta app)", "Deep Learning", m["acc_cnn"], m["acc_cnn_shift"])]
        for nombre, tipo in (("Regresión logística", "ML clásico"), ("k-NN (k=3)", "ML clásico"), ("SVM (RBF)", "ML clásico")):
            filas.append((nombre, tipo, m["base"][nombre]["acc"], m["base"][nombre]["acc_shift"]))
        for j, h in enumerate(enc):
            tk.Label(tabla, text=h, font=fuente(9, True), fg=C["muted"], bg=C["card"], anchor="w", padx=10, pady=4).grid(row=0, column=j, sticky="w")
        for i, (n, tp, a, a2) in enumerate(filas, start=1):
            resalta = i == 1
            for j, v in enumerate((n, tp, "%.1f%%" % (a * 100), "%.1f%%" % (a2 * 100))):
                col = C["green"] if resalta else C["text"]
                tk.Label(tabla, text=v, font=fuente(10, resalta), fg=col if j in (0, 2, 3) else C["muted"], bg=C["card2"] if resalta else C["card"],
                         anchor="w", padx=10, pady=5).grid(row=i, column=j, sticky="ew")

        graf = tk.Frame(t.cuerpo, bg=C["card"])
        graf.pack(fill="x", pady=(4, 0))
        izq = tk.Frame(graf, bg=C["card"])
        izq.pack(side="left", anchor="n", padx=(0, 26))
        L(izq, "Curva de aprendizaje", 10, True, C["text"]).pack(anchor="w", pady=(0, 4))
        cv = tk.Canvas(izq, width=420, height=230, bg=C["bg"], highlightthickness=1, highlightbackground=C["border"])
        cv.pack()
        self._curvas(cv, m)
        L(izq, "Celeste: precisión con datos de entrenamiento · Rosa: precisión con datos de validación.\nSi las dos suben y se parecen, "
               "la red aprendió sin memorizar.", 9, False, C["dim"], wrap=420, justify="left").pack(anchor="w", pady=(4, 0))
        der = tk.Frame(graf, bg=C["card"])
        der.pack(side="left", anchor="n")
        L(der, "Matriz de confusión (conjunto de prueba)", 10, True, C["text"]).pack(anchor="w", pady=(0, 4))
        cm = tk.Canvas(der, width=360, height=335, bg=C["card"], highlightthickness=0)
        cm.pack()
        self._matriz(cm, m["cm"])
        L(der, "Filas: dígito real · Columnas: lo que dijo la CNN. Lo ideal es una diagonal brillante.", 9, False, C["dim"],
          wrap=360).pack(anchor="w", pady=(4, 0))

    def _curvas(self, cv, m):
        x0, y0, x1, y1 = 44, 14, 410, 196
        n = len(m["acc_train"])
        ymin, ymax = 0.7, 1.0
        for k in range(4):
            y = y1 - (y1 - y0) * k / 3.0
            cv.create_line(x0, y, x1, y, fill=C["soft"])
            cv.create_text(x0 - 6, y, text="%d%%" % round((ymin + (ymax - ymin) * k / 3.0) * 100), fill=C["muted"], font=fuente(8), anchor="e")
        for serie, col in ((m["acc_train"], C["cyan"]), (m["acc_val"], C["pink"])):
            pts = []
            for i, v in enumerate(serie):
                pts += [x0 + (x1 - x0) * i / (n - 1.0), y1 - (y1 - y0) * (min(max(v, ymin), ymax) - ymin) / (ymax - ymin)]
            cv.create_line(*pts, fill=col, width=2, smooth=True)
        cv.create_text((x0 + x1) / 2, y1 + 22, text="Épocas (1 a %d)" % n, fill=C["muted"], font=fuente(9))
        cv.create_text(x0, y1 + 8, text="1", fill=C["muted"], font=fuente(8))
        cv.create_text(x1, y1 + 8, text=str(n), fill=C["muted"], font=fuente(8))

    def _matriz(self, cv, cm):
        x0, y0, ce = 40, 36, 28
        cv.create_text(x0 + 5 * ce, 8, text="Predicho (lo que dijo la CNN)", fill=C["muted"], font=fuente(8))
        cv.create_text(10, y0 + 5 * ce, text="Real", fill=C["muted"], font=fuente(8), angle=90)
        for k in range(10):
            cv.create_text(x0 + k * ce + ce / 2, y0 - 10, text=str(k), fill=C["muted"], font=fuente(8))
            cv.create_text(x0 - 10, y0 + k * ce + ce / 2, text=str(k), fill=C["muted"], font=fuente(8))
        for i in range(10):
            total = sum(cm[i]) or 1
            for j in range(10):
                v = cm[i][j]
                ok = i == j
                col = mezclar(C["card"], C["green"] if ok else C["red"], min(1.0, v / total * (1.0 if ok else 3.0))) if v else C["card2"]
                cv.create_rectangle(x0 + j * ce, y0 + i * ce, x0 + (j + 1) * ce, y0 + (i + 1) * ce, fill=col, outline=C["bg"])
                if v:
                    cv.create_text(x0 + j * ce + ce / 2, y0 + i * ce + ce / 2, text=str(v), fill="#ffffff", font=fuente(8, True))

    # ------------------------------------------------------------------ interpretación
    @staticmethod
    def _texto_errores(cm):
        pares = sorted(((cm[i][j], i, j) for i in range(10) for j in range(10) if i != j and cm[i][j]), reverse=True)
        total = sum(v for v, _, _ in pares)
        if not pares:
            return "En el conjunto de prueba no hubo errores."
        top = ", ".join("%d→%d (%d)" % (i, j, v) for v, i, j in pares[:3])
        return ("Se equivocó en %d imágenes de prueba. Las confusiones más frecuentes fueron %s (dígito real → respuesta de la CNN): "
                "trazos parecidos en una imagen de solo 8×8 píxeles. Si dibujas algo ambiguo, la confianza baja y la app te avisa." % (total, top))

    def _interpretacion(self):
        m = cnn.METRICAS
        t = Tarjeta(self.inner, acento=C["amber"], pad=18)
        t.pack(fill="x", pady=(0, 12))
        L(t.cuerpo, "CÓMO INTERPRETAR LOS RESULTADOS", 9, True, C["amber"]).pack(anchor="w", pady=(0, 4))
        mejor_clasico = max(m["base"].values(), key=lambda b: b["acc"])
        for texto in (
                "Con dígitos centrados, la CNN (%.1f%%) queda al nivel de los métodos clásicos (%.1f%% el mejor). Para un problema tan "
                "pequeño no gana por precisión, y eso es normal." % (m["acc_cnn"] * 100, mejor_clasico["acc"] * 100),
                "La diferencia aparece cuando el dibujo se mueve una celda: la CNN conserva %.1f%%, mientras que los métodos clásicos "
                "caen a entre %.0f%% y %.0f%%. Los filtros buscan trazos sin importar en qué lugar estén; los otros métodos memorizan "
                "posiciones exactas de píxeles." % (m["acc_cnn_shift"] * 100,
                                                  min(b["acc_shift"] for b in m["base"].values()) * 100,
                                                  max(b["acc_shift"] for b in m["base"].values()) * 100),
                "La CNN usa solo %d parámetros (números que aprendió). Es pequeña a propósito para que corra en cualquier computadora "
                "y se pueda explicar paso a paso." % m["params_cnn"],
                self._texto_errores(m["cm"]),
                "Límites: el modelo solo conoce dígitos del 0 al 9 escritos en una cuadrícula de 8×8; un dibujo muy distinto a los "
                "del entrenamiento puede dar una respuesta equivocada con mucha seguridad."):
            L(t.cuerpo, "•  " + texto, 11, False, C["text"], wrap=ancho(100)).pack(anchor="w", pady=(0, 5))
