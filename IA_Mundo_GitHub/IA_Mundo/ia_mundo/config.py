"""Configuración general: valores que puedes cambiar, tamaños de escritorio y colores."""

import os


# =====================================================================
#  CONFIGURACIÓN (puedes cambiar estos valores)
# =====================================================================
APP_NOMBRE = "IA Mundo"
API_KEY_POR_DEFECTO = ""        # opcional: puedes pegar aquí tu API key (o hacerlo desde la app)
TOTAL_PREGUNTAS = 5             # preguntas del examen con Machine Learning
PREGUNTAS_QUIZ = 8              # preguntas del quiz rápido
CONFIANZA_MIN_CARACTERISTICA = 40   # % mínimo del modelo para dar por buena una característica
CONFIANZA_MIN_EJEMPLO = 60          # % mínimo del modelo para dar por bueno un ejemplo desconocido
CONFIANZA_OTRO_TIPO = 70            # si el modelo está muy seguro de OTRO tipo, se rechaza
ANCHO_CONTENIDO = 1200              # ancho máximo de la columna de contenido (escritorio)

MARGEN_CONTENIDO = 40               # espacio libre a cada lado de la columna de contenido
ANCHO_LATERAL = 250                 # ancho del menú lateral
VENTANA_ANCHO_MAX = 1600            # tamaño inicial máximo de la ventana
VENTANA_ALTO_MAX = 960
VENTANA_MINIMA = (1160, 600)

# Carpeta del proyecto (aquí se guarda ia_mundo_datos.json, junto a main.py)
CARPETA_PROYECTO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Colores (mismo estilo oscuro de la versión web)
C = {
    "bg": "#0a0c18", "bg2": "#0f1226", "card": "#141833", "card2": "#171b3a",
    "border": "#262b52", "soft": "#1d2142", "text": "#eef0ff", "muted": "#8b90b8",
    "dim": "#5c6190", "cyan": "#29e0e8", "pink": "#f14fd6", "purple": "#8b6bf2",
    "amber": "#ffb648", "green": "#3ee6a8", "red": "#ff6b7d",
}
TIPO_COLOR = {"no_informada": C["cyan"], "informada": C["amber"], "evolutiva": C["green"],
              "local": C["purple"], "clasica": C["pink"], "general": "#aab0dc", "ninguna": "#8b90b8"}
TIPO_NOMBRE = {"no_informada": "No informada", "informada": "Informada", "evolutiva": "Evolutiva",
               "local": "Búsqueda local", "clasica": "Clásica", "general": "General", "ninguna": "Ninguna"}
