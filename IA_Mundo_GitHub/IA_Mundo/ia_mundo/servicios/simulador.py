"""Simulador: pasos de la búsqueda lineal y binaria."""


def pasos_lineal(arr, x):
    n, pasos = len(arr), []
    for i, v in enumerate(arr):
        est = ["descartado"] * i + ["medio"] + ["activo"] * (n - i - 1)
        if v == x:
            est[i] = "encontrado"
            pasos.append({"estados": est, "caption": "A[%d] = %d es igual a %d → ¡encontrado en la posición %d!" % (i, v, x, i),
                          "comps": i + 1, "fin": True})
            return pasos
        pasos.append({"estados": est, "caption": "A[%d] = %d no es %d → sigo con el siguiente" % (i, v, x),
                      "comps": i + 1, "fin": False})
    pasos.append({"estados": ["descartado"] * n, "caption": "Se revisó toda la lista: %d no está en el arreglo" % x,
                  "comps": n, "fin": True})
    return pasos


def pasos_binaria(arr, x):
    n, bajo, alto, comps, pasos = len(arr), 0, len(arr) - 1, 0, []
    while bajo <= alto:
        medio = (bajo + alto) // 2
        comps += 1
        est = ["descartado"] * n
        for i in range(bajo, alto + 1):
            est[i] = "activo"
        est[medio] = "medio"
        if arr[medio] == x:
            est[medio] = "encontrado"
            pasos.append({"estados": est, "caption": "medio = %d → %d = %d → ¡encontrado en la posición %d!" % (medio, arr[medio], x, medio),
                          "comps": comps, "fin": True})
            return pasos
        if arr[medio] < x:
            cap = "medio = %d → %d < %d → bajo = %d" % (medio, arr[medio], x, medio + 1)
            bajo = medio + 1
        else:
            cap = "medio = %d → %d > %d → alto = %d" % (medio, arr[medio], x, medio - 1)
            alto = medio - 1
        pasos.append({"estados": est, "caption": cap, "comps": comps, "fin": False})
    pasos.append({"estados": ["descartado"] * n, "caption": "El intervalo quedó vacío: %d no está en el arreglo" % x,
                  "comps": comps, "fin": True})
    return pasos
