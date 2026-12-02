"""Datos: algoritmos de búsqueda base (términos 21-36 con sus fuentes)."""


ALGORITMOS_BASE = [
 {
  "n": 21,
  "term": "Algoritmo de búsqueda",
  "def": "Un algoritmo de búsqueda es un conjunto de pasos para buscar un valor o elemento dentro de una estructura de datos (arreglo, lista, árbol o grafo), comprobar si existe y recuperarlo o indicar su posición.",
  "sources": [
   {
    "name": "NIST — Dictionary of Algorithms and Data Structures",
    "text": "Describe el proceso general de localizar un elemento dentro de una colección de datos, verificando su existencia y devolviendo su posición o un aviso de que no se encontró.",
    "url": "https://xlinux.nist.gov/dads/"
   }
  ]
 },
 {
  "n": 22,
  "term": "Búsqueda lineal (Linear Search)",
  "def": "Recorre la colección de datos elemento por elemento, comparando cada uno con la clave buscada, hasta encontrarla o llegar al final. No requiere que los datos estén ordenados; su complejidad es O(n).",
  "sources": [
   {
    "name": "GeeksforGeeks",
    "text": "Explica la búsqueda lineal como el método más simple de búsqueda, que revisa cada elemento de la lista en orden hasta hallar una coincidencia.",
    "url": "https://www.geeksforgeeks.org/searching-algorithms/"
   }
  ]
 },
 {
  "n": 23,
  "term": "Búsqueda binaria (Binary Search)",
  "def": "En un arreglo ordenado, compara la clave con el elemento del medio y descarta la mitad donde no puede estar, repitiendo el proceso hasta encontrarla. Su complejidad es O(log n).",
  "sources": [
   {
    "name": "Black, P. E. — NIST",
    "text": "Define la búsqueda binaria como un algoritmo que divide repetidamente a la mitad el espacio de búsqueda en una lista ordenada.",
    "url": "https://xlinux.nist.gov/dads/"
   }
  ]
 },
 {
  "n": 24,
  "term": "Búsqueda por saltos (Jump Search)",
  "def": "En un arreglo ordenado, avanza en bloques de tamaño fijo (saltos) hasta ubicar el bloque donde podría estar la clave, y después hace una búsqueda lineal dentro de ese bloque. Su complejidad es O(√n).",
  "sources": [
   {
    "name": "GeeksforGeeks",
    "text": "Describe el jump search como una técnica que combina saltos de tamaño fijo con una búsqueda lineal final dentro del bloque identificado.",
    "url": "https://www.geeksforgeeks.org/searching-algorithms/"
   }
  ]
 },
 {
  "n": 25,
  "term": "Búsqueda por interpolación",
  "def": "Variante de la búsqueda binaria pensada para datos ordenados y distribuidos de forma uniforme: en lugar de tomar siempre el punto medio, estima con una fórmula la posición más probable de la clave.",
  "sources": [
   {
    "name": "Black, P. E. — NIST",
    "text": "Define la interpolation search como una mejora de la búsqueda binaria que calcula una posición probable en vez de dividir siempre a la mitad.",
    "url": "https://xlinux.nist.gov/dads/"
   }
  ]
 },
 {
  "n": 26,
  "term": "Búsqueda exponencial",
  "def": "Localiza primero un rango donde podría estar la clave duplicando el índice (1, 2, 4, 8...) y después aplica búsqueda binaria dentro de ese rango. Su complejidad es O(log n).",
  "sources": [
   {
    "name": "GeeksforGeeks",
    "text": "Explica la búsqueda exponencial como un método que encuentra un rango creciente por duplicación y luego aplica búsqueda binaria dentro de él.",
    "url": "https://www.geeksforgeeks.org/searching-algorithms/"
   }
  ]
 },
 {
  "n": 27,
  "term": "Búsqueda de Fibonacci",
  "def": "Es similar a la búsqueda binaria, pero divide el arreglo usando números de Fibonacci en lugar de la mitad exacta; es útil cuando acceder a los datos es costoso. Su complejidad es O(log n).",
  "sources": [
   {
    "name": "Black, P. E. — NIST",
    "text": "Describe la Fibonacci search como una variante de búsqueda en arreglos ordenados que utiliza números de Fibonacci para dividir el espacio de búsqueda.",
    "url": "https://xlinux.nist.gov/dads/"
   }
  ]
 },
 {
  "n": 28,
  "term": "Búsqueda en amplitud (BFS)",
  "def": "Algoritmo de búsqueda no informado que explora un grafo o árbol nivel por nivel, visitando primero todos los vecinos de un nodo antes de avanzar al siguiente nivel. En IA se usa para resolver puzzles y laberintos.",
  "sources": [
   {
    "name": "Russell, S. y Norvig, P.",
    "text": "Describen la búsqueda en amplitud (breadth-first search) como una estrategia no informada que expande los nodos más superficiales del árbol de búsqueda primero.",
    "url": "https://www.pearson.com/en-us/subject-catalog/p/artificial-intelligence-a-modern-approach/P200000003500"
   }
  ]
 },
 {
  "n": 29,
  "term": "Búsqueda en profundidad (DFS)",
  "def": "Algoritmo de búsqueda no informado que explora un camino del grafo o árbol hasta el final antes de retroceder y probar otro. Se usa en IA para resolver puzzles y planear secuencias de acciones.",
  "sources": [
   {
    "name": "Russell, S. y Norvig, P.",
    "text": "Describen la búsqueda en profundidad (depth-first search) como una estrategia que siempre expande el nodo más profundo no visitado del árbol de búsqueda.",
    "url": "https://www.pearson.com/en-us/subject-catalog/p/artificial-intelligence-a-modern-approach/P200000003500"
   }
  ]
 },
 {
  "n": 30,
  "term": "Búsqueda de costo uniforme",
  "def": "Algoritmo de búsqueda no informado que expande siempre el nodo con menor costo acumulado desde el inicio, lo que garantiza encontrar el camino de menor costo total.",
  "sources": [
   {
    "name": "Russell, S. y Norvig, P.",
    "text": "Definen la búsqueda de costo uniforme como una generalización de la búsqueda en amplitud que expande el nodo de menor costo de camino acumulado.",
    "url": "https://www.pearson.com/en-us/subject-catalog/p/artificial-intelligence-a-modern-approach/P200000003500"
   }
  ]
 },
 {
  "n": 31,
  "term": "Heurística",
  "def": "Función que estima qué tan cerca está un estado de la meta; es la base de la búsqueda informada. Por ejemplo, en un mapa, la distancia en línea recta hasta la meta sirve para decidir hacia dónde seguir.",
  "sources": [
   {
    "name": "Russell, S. y Norvig, P.",
    "text": "Explican que una función heurística estima el costo del camino más barato desde un estado dado hasta el estado meta, guiando así la búsqueda informada.",
    "url": "https://www.pearson.com/en-us/subject-catalog/p/artificial-intelligence-a-modern-approach/P200000003500"
   }
  ]
 },
 {
  "n": 32,
  "term": "Búsqueda voraz (Greedy best-first search)",
  "def": "Algoritmo de búsqueda informado que, en cada paso, elige el camino que parece más cercano a la meta según la heurística, sin garantizar que el resultado sea el camino óptimo.",
  "sources": [
   {
    "name": "Russell, S. y Norvig, P.",
    "text": "Describen la búsqueda voraz como una estrategia que expande el nodo que parece estar más cerca de la meta según la función heurística.",
    "url": "https://www.pearson.com/en-us/subject-catalog/p/artificial-intelligence-a-modern-approach/P200000003500"
   }
  ]
 },
 {
  "n": 33,
  "term": "Algoritmo A*",
  "def": "Algoritmo de búsqueda informada que combina el costo ya recorrido hasta un nodo con una heurística que estima el costo restante hasta la meta, para encontrar rutas óptimas. Se usa en mapas, GPS y personajes de videojuegos que esquivan obstáculos.",
  "sources": [
   {
    "name": "Russell, S. y Norvig, P.",
    "text": "Presentan A* como un algoritmo de búsqueda informada que combina el costo del camino recorrido con una estimación heurística del costo restante para garantizar soluciones óptimas.",
    "url": "https://www.pearson.com/en-us/subject-catalog/p/artificial-intelligence-a-modern-approach/P200000003500"
   }
  ]
 },
 {
  "n": 34,
  "term": "Ascenso de colina (Hill climbing)",
  "def": "Algoritmo de búsqueda local que parte de una solución y se mueve siempre hacia una solución vecina mejor, sin guardar el camino recorrido. Puede quedar atrapado en óptimos locales. En IA se usa para armar horarios y acomodar recursos.",
  "sources": [
   {
    "name": "Russell, S. y Norvig, P.",
    "text": "Describen el ascenso de colina como una búsqueda local que se mueve continuamente en la dirección de valor creciente, deteniéndose al alcanzar un pico donde ningún vecino es mejor.",
    "url": "https://www.pearson.com/en-us/subject-catalog/p/artificial-intelligence-a-modern-approach/P200000003500"
   }
  ]
 },
 {
  "n": 35,
  "term": "Temple simulado (Simulated annealing)",
  "def": "Algoritmo de búsqueda local que, igual que el ascenso de colina, se mueve hacia mejores soluciones, pero a veces acepta soluciones peores (con una probabilidad que disminuye con el tiempo) para evitar quedarse atrapado en óptimos locales.",
  "sources": [
   {
    "name": "Russell, S. y Norvig, P.",
    "text": "Explican el temple simulado como una variante del ascenso de colina que permite movimientos \"cuesta abajo\" con una probabilidad decreciente, inspirada en el proceso físico de recocido de metales.",
    "url": "https://www.pearson.com/en-us/subject-catalog/p/artificial-intelligence-a-modern-approach/P200000003500"
   }
  ]
 },
 {
  "n": 36,
  "term": "Algoritmos genéticos",
  "def": "Algoritmos de búsqueda evolutivos, inspirados en la selección natural, en los que una población de soluciones mejora con el tiempo mediante selección, cruce y mutación. En IA se usan para optimizar y \"evolucionar\" soluciones, por ejemplo al diseñar o ajustar sistemas.",
  "sources": [
   {
    "name": "Russell, S. y Norvig, P.",
    "text": "Describen los algoritmos genéticos como una variante de la búsqueda de haz estocástica en la que los estados sucesores se generan combinando dos estados padres mediante selección, cruce y mutación.",
    "url": "https://www.pearson.com/en-us/subject-catalog/p/artificial-intelligence-a-modern-approach/P200000003500"
   }
  ]
 }
]
