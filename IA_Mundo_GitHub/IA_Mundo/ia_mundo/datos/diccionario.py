"""Datos: diccionario de algoritmos (se arma a partir de los algoritmos base)."""

from ia_mundo.datos.algoritmos import ALGORITMOS_BASE


#  Los términos 21-36 vienen de tu glosario web (con sus fuentes). Aquí se
#  les agregan categoría, ejemplo, uso y alias, y se suman términos nuevos
#  (incluidas las 4 etiquetas que devuelve el modelo de Machine Learning).
# ---------------------------------------------------------------------
_RN = {"name": "Russell, S. y Norvig, P. (2021). Artificial intelligence: A modern approach (4.ª ed.). Pearson.",
       "text": "", "url": "https://www.pearson.com/en-us/subject-catalog/p/artificial-intelligence-a-modern-approach/P200000003500"}
_GFG = {"name": "GeeksforGeeks (2023). Searching algorithms.", "text": "",
        "url": "https://www.geeksforgeeks.org/searching-algorithms/"}

_META = {
    21: ("general", "Buscar el nombre «Ana» en una lista de contactos.", "Bases de datos, buscadores y sistemas de IA.",
         ["algoritmo de busqueda", "algoritmos de busqueda"]),
    22: ("clasica", "Buscar el nombre «Ana» en una lista de contactos revisando uno por uno.", "Listas pequeñas o sin orden.",
         ["busqueda lineal", "lineal", "secuencial", "busqueda secuencial", "linear search"]),
    23: ("clasica", "Buscar el 71 en [3, 8, 15, 23, 42, 56, 71, 89]: se encuentra en 3 comparaciones.", "Bases de datos y listas ordenadas.",
         ["busqueda binaria", "binaria", "binary search"]),
    24: ("clasica", "En 100 números ordenados, saltar de 10 en 10 y luego revisar solo ese bloque.", "Listas ordenadas.",
         ["busqueda por saltos", "por saltos", "jump search"]),
    25: ("clasica", "Buscar el 90 en una lista de 1 a 100: se empieza cerca del final.", "Datos ordenados y distribuidos de forma uniforme.",
         ["busqueda por interpolacion", "interpolacion"]),
    26: ("clasica", "Buscar un valor en una lista muy larga o de tamaño desconocido.", "Listas ordenadas muy grandes.",
         ["busqueda exponencial", "exponencial"]),
    27: ("clasica", "Buscar un valor en una lista ordenada con cortes marcados por 1, 2, 3, 5, 8, 13…", "Datos donde acceder es costoso.",
         ["busqueda de fibonacci", "fibonacci"]),
    28: ("no_informada", "Encontrar el camino más corto, en número de pasos, entre dos habitaciones de un mapa.",
         "Rastreo de páginas web, redes sociales (a cuántos pasos está una persona de otra) y laberintos.",
         ["bfs", "busqueda en amplitud", "amplitud", "breadth first search"]),
    29: ("no_informada", "Recorrer un laberinto siguiendo un pasillo hasta la pared y regresar para probar otro.",
         "Resolver sudokus y laberintos probando una opción y regresando cuando falla.",
         ["dfs", "busqueda en profundidad", "profundidad", "depth first search"]),
    30: ("no_informada", "Encontrar la ruta más barata entre ciudades cuando cada carretera tiene un costo distinto.",
         "Rutas con costos distintos.", ["costo uniforme", "busqueda de costo uniforme", "uniform cost search"]),
    31: ("informada", "En un mapa, la distancia en línea recta hasta la ciudad destino.",
         "GPS, videojuegos, robots y el rompecabezas de 8 fichas.", ["heuristica", "funcion heuristica", "heuristicas"]),
    32: ("informada", "Ir siempre a la ciudad que esté más cerca, en línea recta, del destino.",
         "Cuando se necesita una respuesta rápida aunque no sea la mejor.",
         ["voraz", "busqueda voraz", "primero el mejor", "greedy", "greedy best first search"]),
    33: ("informada", "Una app de mapas que calcula la ruta más corta.",
         "Mapas y GPS, enemigos de videojuegos que persiguen al jugador y robots.",
         ["a*", "a estrella", "a star", "algoritmo a*", "busqueda a*"]),
    34: ("local", "Acomodar horarios de clases mejorando un cambio a la vez.", "Problemas de optimización.",
         ["ascenso de colina", "hill climbing"]),
    35: ("local", "Planear rutas de reparto.", "Problemas de optimización.", ["temple simulado", "simulated annealing"]),
    36: ("evolutiva", "Evolucionar una cadena de 8 bits hasta obtener todos unos.",
         "Organizar horarios, diseñar piezas y antenas, y ajustar parámetros de modelos.",
         ["algoritmo genetico", "algoritmos geneticos", "genetico", "geneticos", "genetic algorithm"]),
}

# Términos nuevos: (id, término, categoría, definición, ejemplo, uso, alias, fuentes, etiqueta_del_modelo)
_EXTRA = [
    ("no_informada", "Búsqueda no informada (ciega)", "no_informada",
     "Algoritmos que no tienen información adicional sobre el problema, aparte de su definición: no saben qué tan cerca están de la meta. Exploran el espacio de búsqueda de forma sistemática, en un orden fijo.",
     "BFS, DFS y costo uniforme.", "Laberintos, rompecabezas de 8 fichas y planeación sencilla.",
     ["busqueda no informada", "no informada", "no informadas", "busqueda ciega", "ciega"], [_RN], True),
    ("informada", "Búsqueda informada (heurística)", "informada",
     "Algoritmos que usan información específica del problema, mediante una heurística, para decidir qué explorar primero. Suelen encontrar soluciones explorando menos nodos que los no informados.",
     "Búsqueda voraz y A*.", "Mapas y GPS, videojuegos y robots.",
     ["busqueda informada", "informada", "informadas", "busqueda heuristica"], [_RN], True),
    ("evolutiva", "Algoritmos evolutivos", "evolutiva",
     "Métodos de búsqueda y optimización inspirados en la evolución natural. Trabajan con una población de soluciones que mejora a lo largo de generaciones usando selección, cruce y mutación.",
     "Algoritmos genéticos, estrategias evolutivas y programación genética.",
     "Problemas de optimización con demasiadas combinaciones para probarlas todas.",
     ["algoritmo evolutivo", "algoritmos evolutivos", "evolutivo", "evolutivos", "evolutiva"], [_RN], True),
    ("ninguna", "Ninguna de las tres", "general",
     "Etiqueta que devuelve el modelo cuando el texto no corresponde a búsqueda no informada, informada ni evolutiva; por ejemplo, búsquedas clásicas como la binaria, o temas ajenos.",
     "«La búsqueda binaria divide una lista ordenada a la mitad» o «Compré una pizza para la cena».",
     "Evita que el modelo fuerce una respuesta cuando el texto no pertenece a ninguna categoría.",
     ["ninguna de las tres"], [], True),
    ("b_limitada", "Búsqueda limitada en profundidad", "no_informada",
     "Es un DFS al que se le pone un límite de profundidad para que no se pierda en caminos infinitos. Si el límite es menor que la profundidad de la meta, no la encuentra.",
     "Explorar un laberinto sin avanzar más de 10 pasos por camino.", "Problemas con caminos muy largos o infinitos.",
     ["limitada en profundidad", "busqueda limitada en profundidad"], [_RN], False),
    ("b_iterativa", "Profundización iterativa", "no_informada",
     "Repite la búsqueda limitada en profundidad aumentando el límite (0, 1, 2, 3…). Combina lo mejor de BFS y DFS: es completa, encuentra el camino más corto cuando los pasos cuestan igual y gasta poca memoria.",
     "Buscar con límite 1, luego 2, luego 3… hasta encontrar la meta.", "Cuando no se sabe qué tan profunda está la meta.",
     ["profundizacion iterativa", "iterative deepening"], [_RN], False),
    ("b_bidir", "Búsqueda bidireccional", "no_informada",
     "Busca al mismo tiempo desde el inicio y desde la meta, y se detiene cuando las dos búsquedas se encuentran. Reduce mucho el trabajo cuando se puede aplicar.",
     "Buscar una ruta entre dos ciudades empezando en ambas a la vez.", "Rutas entre un origen y un destino conocidos.",
     ["bidireccional", "busqueda bidireccional"], [_RN], False),
    ("ida", "IDA*", "informada",
     "Es A* con profundización iterativa: repite la búsqueda con un límite que crece, para ahorrar memoria.",
     "Resolver el rompecabezas de 8 fichas gastando poca memoria.", "Problemas donde A* consume demasiada memoria.",
     ["ida*", "ida estrella"], [_RN], False),
    ("a_pond", "A* ponderado", "informada",
     "Variante de A* que da más peso a la heurística para encontrar soluciones más rápido, aunque no siempre sean las óptimas.",
     "Calcular una ruta aceptable muy rápido en un mapa enorme.", "Planeación rápida en robots y videojuegos.",
     ["a* ponderado", "a estrella ponderado", "weighted a*"], [_RN], False),
    ("local", "Búsqueda local", "local",
     "Parte de una solución y se mueve a una vecina mejor, sin guardar el camino recorrido. Se usa en problemas de optimización.",
     "Ascenso de colina y temple simulado.", "Armar horarios y acomodar recursos.",
     ["busqueda local"], [_RN], False),
    ("est_evol", "Estrategias evolutivas", "evolutiva",
     "Trabajan con soluciones representadas como vectores de números reales y dependen sobre todo de la mutación, ajustando también el tamaño de los cambios. Se usan en optimización numérica.",
     "Ajustar los parámetros numéricos de un modelo.", "Optimización numérica.",
     ["estrategias evolutivas", "estrategia evolutiva", "evolution strategies"], [_RN], False),
    ("prog_gen", "Programación genética", "evolutiva",
     "Hace evolucionar programas o expresiones (representados como árboles) en lugar de cadenas de datos. Sirve para que el sistema descubra fórmulas o programas por sí mismo.",
     "Descubrir una fórmula que se ajuste a unos datos.", "Búsqueda automática de fórmulas y programas.",
     ["programacion genetica", "genetic programming"], [_RN], False),
    ("seleccion", "Selección", "evolutiva",
     "Paso en el que se escogen los individuos más aptos (los mejores según la función de aptitud) para reproducirse.",
     "Elegir las 2 mejores soluciones de una población de 10.", "Algoritmos genéticos.", ["seleccion"], [_RN], False),
    ("cruce", "Cruce (crossover)", "evolutiva",
     "Paso en el que se mezclan partes de dos soluciones para formar una nueva.",
     "1101 + 0001 puede dar 11010001.", "Algoritmos genéticos.", ["cruce", "crossover"], [_RN], False),
    ("mutacion", "Mutación", "evolutiva",
     "Cambio pequeño y aleatorio en una solución. Mantiene la variedad en la población.",
     "Cambiar un bit al azar: 11010001 pasa a 11010011.", "Algoritmos genéticos.", ["mutacion"], [_RN], False),
    ("aptitud", "Función de aptitud (fitness)", "evolutiva",
     "Función que mide qué tan buena es una solución. Sirve para decidir cuáles se seleccionan.",
     "Contar cuántos unos tiene una cadena de bits.", "Algoritmos genéticos.",
     ["funcion de aptitud", "aptitud", "fitness"], [_RN], False),
    ("poblacion", "Población", "evolutiva",
     "Conjunto de soluciones candidatas (individuos) con las que trabaja un algoritmo evolutivo.",
     "10 cadenas de bits creadas al azar.", "Algoritmos evolutivos.", ["poblacion"], [_RN], False),
    ("generacion", "Generación", "evolutiva",
     "Un ciclo completo de selección, cruce y mutación que produce una nueva población.",
     "Pasar de la población 1 a la población 2.", "Algoritmos evolutivos.", ["generacion", "generaciones"], [_RN], False),
    ("b_ternaria", "Búsqueda ternaria", "clasica",
     "En una lista ordenada divide el intervalo en tres partes (en lugar de dos) y descarta dos tercios en cada paso. Complejidad O(log n).",
     "Buscar una palabra en un diccionario dividiéndolo en tres partes.", "Listas ordenadas.",
     ["busqueda ternaria", "ternaria"], [_GFG], False),
    ("b_centinela", "Búsqueda lineal con centinela", "clasica",
     "Es una búsqueda lineal en la que se coloca el valor buscado al final de la lista, como «centinela», para no comprobar en cada paso si ya se llegó al final. Complejidad O(n).",
     "Buscar un número en una lista agregando ese mismo número al final antes de empezar.", "Listas sin orden.",
     ["lineal con centinela", "centinela"], [_GFG], False),
]


def _construir_diccionario(base):
    lista = []
    for t in base:
        cat, ejemplo, uso, alias = _META[t["n"]]
        lista.append({"id": "t%d" % t["n"], "term": t["term"], "cat": cat, "def": t["def"], "ejemplo": ejemplo,
                      "uso": uso, "aliases": alias, "sources": t["sources"], "etiqueta": False})
    for (i, term, cat, d, ej, uso, alias, fuentes, etq) in _EXTRA:
        lista.append({"id": i, "term": term, "cat": cat, "def": d, "ejemplo": ej, "uso": uso,
                      "aliases": alias, "sources": fuentes, "etiqueta": etq})
    # las etiquetas del modelo aparecen primero
    lista.sort(key=lambda e: (not e["etiqueta"]))
    for k, e in enumerate(lista, 1):
        e["n"] = k
    return lista


DICCIONARIO = _construir_diccionario(ALGORITMOS_BASE)


DIC_POR_ID = {e["id"]: e for e in DICCIONARIO}
