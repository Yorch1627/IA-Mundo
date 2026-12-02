"""Red neuronal convolucional (CNN) en Python puro: lee los pesos entrenados y clasifica dígitos de 8x8.

Capas: convolución 3x3 (12 filtros) -> ReLU -> MaxPool 2x2 -> capa densa (10 clases) -> softmax.
"""

import math

from ia_mundo.datos.cnn_modelo import (EJEMPLOS, FILTROS, METRICAS, PESOS_DENSA, SESGOS_CONV,
                                       SESGOS_DENSA)

LADO = 8
N_FILTROS = len(FILTROS)


def convolucion(img):
    """Desliza cada filtro 3x3 sobre la imagen 8x8 y regresa N_FILTROS mapas de 6x6 (antes de ReLU)."""
    mapas = []
    for f in range(N_FILTROS):
        k, sesgo, mapa = FILTROS[f], SESGOS_CONV[f], []
        for i in range(LADO - 2):
            fila = []
            for j in range(LADO - 2):
                s = sesgo
                for a in range(3):
                    for b in range(3):
                        s += img[i + a][j + b] * k[a][b]
                fila.append(s)
            mapa.append(fila)
        mapas.append(mapa)
    return mapas


def relu(mapas):
    return [[[v if v > 0 else 0.0 for v in fila] for fila in m] for m in mapas]


def maxpool(mapas):
    """Se queda con el valor más grande de cada bloque de 2x2: 6x6 -> 3x3."""
    return [[[max(m[2 * i][2 * j], m[2 * i][2 * j + 1], m[2 * i + 1][2 * j], m[2 * i + 1][2 * j + 1])
              for j in range(3)] for i in range(3)] for m in mapas]


def softmax(z):
    mx = max(z)
    e = [math.exp(v - mx) for v in z]
    s = sum(e)
    return [v / s for v in e]


def clasificar(pixeles):
    """pixeles: lista 8x8 con valores de 0 a 16. Regresa un dict con probabilidades y mapas de cada capa."""
    img = [[min(16.0, max(0.0, float(v))) / 16.0 for v in fila] for fila in pixeles]
    conv = convolucion(img)
    act = relu(conv)
    pool = maxpool(act)
    plano = [v for m in pool for fila in m for v in fila]          # 12 * 3 * 3 = 108 valores
    z = [SESGOS_DENSA[c] + sum(plano[i] * PESOS_DENSA[i][c] for i in range(len(plano))) for c in range(10)]
    prob = softmax(z)
    mejor = max(range(10), key=lambda c: prob[c])
    return {"prob": prob, "digito": mejor, "confianza": prob[mejor] * 100.0, "activaciones": act, "pool": pool}


def hay_tinta(pixeles):
    return any(v > 0 for fila in pixeles for v in fila)


def desplazar(pixeles, dfila, dcol):
    """Mueve la imagen dfila/dcol celdas (lo que sale se pierde, lo que entra es blanco)."""
    n = len(pixeles)
    nueva = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            a, b = i - dfila, j - dcol
            if 0 <= a < n and 0 <= b < n:
                nueva[i][j] = pixeles[a][b]
    return nueva


def evaluar_ejemplos():
    """Revisa los ejemplos guardados con la CNN y regresa cuántos acierta."""
    ok = sum(1 for e in EJEMPLOS if clasificar(e["img"])["digito"] == e["etiqueta"])
    return ok, len(EJEMPLOS)


__all__ = ["clasificar", "desplazar", "hay_tinta", "evaluar_ejemplos", "EJEMPLOS", "METRICAS", "N_FILTROS", "FILTROS"]
