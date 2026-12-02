"""Datos: tipos, palabras clave, ejemplos válidos y respuestas modelo del examen con Machine Learning."""

from ia_mundo.config import C


TIPOS_EXAMEN = {
    "no_informada": ("búsqueda no informada", C["cyan"]),
    "informada": ("búsqueda informada", C["amber"]),
    "evolutiva": ("algoritmos evolutivos", C["green"]),
}

PALABRAS_CLAVE = {
    "no_informada": [
        "ciega", "a ciegas", "sistemátic", "nivel por nivel", "por niveles", "cola", "pila",
        "no usa heurística", "sin heurística", "no tiene heurística", "no conoce",
        "no sabe qué tan cerca", "no sabe qué tan lejos", "sin información", "no usa información",
        "no tiene información", "no hay información", "sin pista", "todos los caminos",
        "todas las opciones", "explora todo", "exhaustiv", "orden fijo", "hasta el fondo",
        "amplitud", "profundidad", "costo uniforme", "bfs", "dfs", "no sabe dónde está la meta",
    ],
    "informada": [
        "heurística", "estimación", "estima", "estimad", "cercano a la meta", "cerca de la meta",
        "más prometedor", "más prometedora", "información del problema", "información específica",
        "información adicional", "guía", "guiad", "función de evaluación", "función heurística",
        "distancia estimada", "costo estimado", "menos nodos", "admisible", "a*", "voraz",
        "primero el mejor", "conoce la meta", "sabe qué tan cerca", "sabe hacia dónde",
    ],
    "evolutiva": [
        "población", "generación", "mutación", "mutar", "cruce", "cruzar", "selección",
        "aptitud", "fitness", "evoluci", "evolutiv", "genetic", "cromosoma", "individuo",
        "supervivencia", "azar", "aleatori", "reproduc", "hijos", "padres", "mejor adaptad",
        "los mejores", "naturaleza", "natural", "biolog", "optimización",
    ],
}

EJEMPLOS_VALIDOS = {
    "no_informada": [
        ("Búsqueda en amplitud (BFS)", ["bfs", "amplitud", "busqueda en amplitud", "breadth first"]),
        ("Búsqueda en profundidad (DFS)", ["dfs", "profundidad", "busqueda en profundidad", "depth first"]),
        ("Costo uniforme", ["costo uniforme", "busqueda de costo uniforme", "uniform cost"]),
        ("Profundización iterativa", ["profundizacion iterativa", "iterative deepening"]),
        ("Búsqueda limitada en profundidad", ["limitada en profundidad", "depth limited"]),
        ("Búsqueda bidireccional", ["bidireccional"]),
    ],
    "informada": [
        ("Búsqueda voraz (primero el mejor)", ["voraz", "primero el mejor", "greedy", "best first"]),
        ("A* (A estrella)", ["a*", "a estrella", "a star", "busqueda a*"]),
        ("IDA*", ["ida*", "ida estrella"]),
        ("A* ponderado", ["a* ponderado", "a estrella ponderado", "weighted a*"]),
    ],
    "evolutiva": [
        ("Algoritmos genéticos", ["genetico", "geneticos", "algoritmo genetico", "algoritmos geneticos", "genetic algorithm"]),
        ("Estrategias evolutivas", ["estrategia evolutiva", "estrategias evolutivas", "evolution strategies"]),
        ("Programación genética", ["programacion genetica", "genetic programming"]),
    ],
}

RESPUESTAS_MODELO = {
    "no_informada": {
        "caracteristica": ["No usa información extra del problema; explora de forma sistemática.",
                           "No sabe qué tan cerca está de la meta, por eso se llama búsqueda ciega.",
                           "Recorre los nodos en un orden fijo, por ejemplo con una cola (BFS) o una pila (DFS)."],
        "ejemplo": ["BFS (búsqueda en amplitud)", "DFS (búsqueda en profundidad)", "Costo uniforme"]},
    "informada": {
        "caracteristica": ["Usa una heurística para estimar qué tan cerca está de la meta.",
                           "Explora primero lo más prometedor y suele revisar menos nodos.",
                           "Usa información específica del problema para guiar la búsqueda."],
        "ejemplo": ["A* (A estrella)", "Búsqueda voraz (primero el mejor)", "IDA*"]},
    "evolutiva": {
        "caracteristica": ["Trabaja con una población de soluciones que mejora por generaciones.",
                           "Usa selección, cruce y mutación, igual que la evolución natural.",
                           "Usa azar y una función de aptitud para medir qué tan buena es cada solución."],
        "ejemplo": ["Algoritmos genéticos", "Estrategias evolutivas", "Programación genética"]},
}
