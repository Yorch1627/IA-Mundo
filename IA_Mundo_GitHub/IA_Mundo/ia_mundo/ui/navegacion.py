"""Menú de navegación: secciones y su descripción."""

from ia_mundo.config import C


NAV = [
    ("inicio", "Inicio", C["purple"]), ("glosario", "Glosario de IA", C["cyan"]),
    ("antecedentes", "Antecedentes", C["amber"]), ("linea", "Línea del tiempo", C["green"]),
    ("tipos", "Tipos de IA", C["pink"]), ("algoritmos", "Algoritmos de búsqueda", C["purple"]),
    ("diccionario", "Diccionario de algoritmos", C["cyan"]), ("clasificador", "Clasificador ML", C["amber"]),
    ("cnn", "Laboratorio CNN", C["cyan"]),
    ("examen", "Examen ML", C["pink"]), ("quiz", "Quiz rápido", C["green"]),
    ("simulador", "Simulador de búsqueda", C["cyan"]), ("ensayo", "Ensayo: ética y sociedad", C["purple"]),
    ("problematica", "Problemática", C["amber"]),
]
NAV_SUB = {
    "glosario": "20 términos esenciales con fuentes", "antecedentes": "Orígenes, disciplinas y raíces",
    "linea": "Hitos de 1943 a 2022", "tipos": "IA débil, fuerte y superinteligente",
    "algoritmos": "Definición, elementos, ejemplo y clasificación", "diccionario": "Definiciones de algoritmos y etiquetas del modelo",
    "clasificador": "Tu modelo de Machine Learning en acción",
    "cnn": "Deep Learning: una CNN que reconoce dígitos", "examen": "5 preguntas calificadas con el modelo",
    "quiz": "Opción múltiple, sin internet", "simulador": "Mira cómo busca cada algoritmo",
    "ensayo": "Ética y aspectos sociales de la IA", "problematica": "Por qué existe esta app",
}
