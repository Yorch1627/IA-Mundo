"""Sección: Tipos de IA."""

import tkinter as tk

from ia_mundo.config import C
from ia_mundo.ui.estilos import ancho
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, Tarjeta, boton, chip


class PaginaTipos(Pagina):
    def construir(self):
        self.encabezado("Tipos de IA", "Clasificación clásica: agrupa la inteligencia artificial por su nivel cognitivo y su autonomía.")
        t = Tarjeta(self.inner, acento=C["purple"])
        t.pack(fill="x", pady=(0, 12))
        L(t.cuerpo, "Los tipos de inteligencia artificial son grupos que clasifican a los sistemas inteligentes según su nivel "
                    "cognitivo, funcionamiento interno, capacidad de aprendizaje, el tipo de información que procesan y las tareas "
                    "que pueden realizar.", 11, False, C["text"], wrap=ancho(90)).pack(anchor="w")
        barra = tk.Frame(self.inner, bg=C["bg"])
        barra.pack(fill="x", pady=(0, 10))
        tarjetas = {}
        datos = [
            ("debil", "IA débil o estrecha (Narrow AI)", C["cyan"], "imagen_debil",
             "Está diseñada para resolver tareas específicas: traducción, recomendación, reconocimiento de imágenes, "
             "reconocimiento de voz, generación de texto. Impulsa la mayor parte de la IA que nos rodea hoy — no tiene nada "
             "de «débil», solo es especializada.",
             ["Asistente virtual", "Motores de recomendación", "Traductores automáticos", "Sistemas antifraude",
              "Chatbots de atención básica", "Vehículos autónomos"]),
            ("agi", "IA fuerte o general (AGI)", C["pink"], "imagen_agi",
             "Busca crear máquinas con inteligencia humana completa, capaces de realizar cualquier tarea intelectual que un humano "
             "pueda hacer. Es teórica y no existe de manera práctica: es una categoría hipotética — algo que se plantea como "
             "posibilidad para analizar qué podría ocurrir, sin afirmar que sea real. Ejemplo ficticio: Sonny, de «Yo, robot».", []),
            ("super", "IA superinteligente", C["amber"], "imagen_super",
             "Hace referencia a un sistema que superaría a los humanos en absolutamente todas las áreas cognitivas, sería "
             "autoconsciente y podría resolver problemas, aprender y planificar para el futuro. Es una categoría especulativa: "
             "no existe evidencia de que se haya logrado.", []),
        ]
        for clave, titulo, col, img, texto, etiquetas in datos:
            c = Tarjeta(self.inner, acento=col, pad=18)
            c.pack(fill="x", pady=8)
            tarjetas[clave] = c
            L(c.cuerpo, titulo, 15, True, col).pack(anchor="w")
            L(c.cuerpo, texto, 11, False, C["text"], wrap=ancho(100)).pack(anchor="w", pady=(6, 8))
            if etiquetas:
                fila = tk.Frame(c.cuerpo, bg=C["card"])
                fila.pack(anchor="w", pady=(0, 10))
                for e in etiquetas:
                    chip(fila, e, col, 9).pack(side="left", padx=(0, 6), pady=2)
            im = self.app.imagen(img)
            if im:
                tk.Label(c.cuerpo, image=im, bg=C["card"]).pack(pady=(4, 4))
            boton(barra, titulo.split(" (")[0], lambda k=clave: self.scroll_a(tarjetas[k]), col, "#0a0c18", 10, 12, 5).pack(side="left", padx=(0, 8))
        L(self.inner, "Fuentes de las infografías: Safe Superintelligence Inc., Nick Bostrom (Superintelligence: Paths, Dangers, "
                      "Strategies), OpenAI, Milenio.", 9, False, C["dim"], wrap=ancho(20)).pack(anchor="w", pady=(8, 24))
