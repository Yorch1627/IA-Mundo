"""Sección: Problemática y objetivo."""

import tkinter as tk

from ia_mundo.config import C
from ia_mundo.ui.estilos import ancho
from ia_mundo.ui.paginas.base import Pagina
from ia_mundo.ui.widgets import L, Tarjeta


class PaginaProblematica(Pagina):
    def construir(self):
        self.encabezado("Problemática y objetivo", "Por qué existe IA Mundo y qué problema busca resolver.")

        def seccion(titulo, color, textos, lista=False):
            t = Tarjeta(self.inner, acento=color, pad=18)
            t.pack(fill="x", pady=6)
            L(t.cuerpo, titulo.upper(), 9, True, color).pack(anchor="w", pady=(0, 4))
            for x in textos:
                L(t.cuerpo, ("•  " if lista else "") + x, 11, False, C["text"], wrap=ancho(100)).pack(anchor="w", pady=(0, 5))

        seccion("Contexto", C["cyan"], [
            "La inteligencia artificial ya forma parte de la vida diaria: recomienda contenido, traduce textos, responde preguntas, "
            "filtra mensajes no deseados y genera imágenes y texto. Su uso crece más rápido que la comprensión de cómo funciona."])
        seccion("Problemática", C["amber"], [
            "Muchas personas usan herramientas de IA sin saber qué es la IA, cómo aprende, qué tipos existen ni cuáles son sus límites y riesgos.",
            "La información disponible en español está dispersa en muchas fuentes, usa términos técnicos en inglés y a menudo ofrece "
            "definiciones distintas para el mismo concepto. Esto genera confusión, por ejemplo creer que los asistentes actuales ya son "
            "una inteligencia general, o no distinguir entre IA, Machine Learning y Deep Learning.",
            "Además, quien quiere aprender no encuentra en un solo lugar la teoría, la historia, los tipos de IA, los algoritmos y una forma "
            "de practicar y comprobar lo aprendido."])
        seccion("Pregunta guía", C["pink"], [
            "¿Cómo ayudar a una persona sin conocimientos técnicos a comprender, de forma ordenada y práctica, los principios de la "
            "inteligencia artificial?"])
        seccion("Objetivo general", C["purple"], [
            "Ofrecer una aplicación de escritorio, en español, que reúna en un solo lugar los principios básicos de la inteligencia "
            "artificial para personas que quieren aprender sobre el tema."])
        seccion("Objetivos específicos", C["green"], [
            "Explicar qué es la IA, sus antecedentes y sus tipos (débil, fuerte y superinteligente).",
            "Reunir un glosario y un diccionario de algoritmos con definiciones claras y fuentes consultables.",
            "Enseñar cómo buscan los algoritmos (ciega, heurística, local y evolutiva) con ejemplos y un simulador.",
            "Mostrar el Machine Learning en acción con un modelo de texto entrenado en Machine Learning for Kids.",
            "Mostrar el Deep Learning en acción con una red neuronal convolucional (CNN) que reconoce dígitos dibujados y deja ver qué detecta cada filtro.",
            "Evaluar lo aprendido con un examen calificado por el modelo y un quiz de opción múltiple.",
            "Invitar a reflexionar sobre la ética y los aspectos sociales de la IA."], lista=True)
        seccion("Solución propuesta", C["cyan"], [
            "IA Mundo es una aplicación de escritorio hecha en Python, en un solo archivo y sin instalar bibliotecas adicionales. "
            "Combina consulta (glosario, antecedentes, línea del tiempo, tipos de IA, algoritmos, diccionario y ensayo), práctica "
            "(clasificador y simulador) y evaluación (examen y quiz)."])
        seccion("Público objetivo", C["amber"], [
            "Personas que quieren iniciarse en los principios de la inteligencia artificial, como estudiantes y público en general, "
            "sin necesidad de conocimientos técnicos previos."])
        seccion("Uso de Machine Learning", C["pink"], [
            "El clasificador y el examen consultan, por medio de la API de Machine Learning for Kids, un modelo de texto con cuatro "
            "etiquetas (no informada, informada, evolutiva y ninguna) entrenado con ejemplos de frases sobre algoritmos de búsqueda. "
            "El modelo clasifica lo que escribe la persona y el diccionario explica el resultado. Además, el Laboratorio CNN incluye una red neuronal "
            "convolucional entrenada con dígitos manuscritos: ayuda a distinguir entre Machine Learning clásico y Deep Learning, una de las confusiones "
            "más comunes que motivan esta aplicación."])
        seccion("Alcance y limitaciones", C["purple"], [
            "El contenido es introductorio y se apoya en las fuentes citadas en cada sección.",
            "El clasificador y el examen con Machine Learning for Kids requieren internet y la API key del proyecto; el resto, incluido el Laboratorio CNN, funciona sin conexión.",
            "Los modelos son pequeños: sus respuestas reflejan los ejemplos con los que fueron entrenados y pueden fallar con frases o dibujos muy distintos."], lista=True)
        tk.Frame(self.inner, bg=C["bg"], height=24).pack()
