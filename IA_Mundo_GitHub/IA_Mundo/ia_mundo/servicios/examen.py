"""Calificación de las respuestas del examen (modelo + biblioteca de palabras)."""

import re

from ia_mundo.config import CONFIANZA_MIN_CARACTERISTICA, CONFIANZA_MIN_EJEMPLO, CONFIANZA_OTRO_TIPO
from ia_mundo.datos.examen import EJEMPLOS_VALIDOS, PALABRAS_CLAVE, TIPOS_EXAMEN
from ia_mundo.servicios.ml_kids import bonito, consultar_modelo
from ia_mundo.servicios.texto import limpiar


def palabras_encontradas(tipo, texto):
    n = limpiar(texto)
    return [p for p in PALABRAS_CLAVE[tipo] if re.search(r"\b" + re.escape(limpiar(p)), n)]


def buscar_ejemplo(texto):
    n = " " + limpiar(texto) + " "
    candidatos = [(" " + limpiar(f) + " ", tipo, nombre)
                  for tipo, lista in EJEMPLOS_VALIDOS.items() for nombre, formas in lista for f in formas]
    for forma, tipo, nombre in sorted(candidatos, key=lambda c: len(c[0]), reverse=True):
        if forma in n:
            return tipo, nombre
    return None, None


def calificar(tipo, modo, texto):
    """Califica una respuesta del examen usando el modelo y la biblioteca de palabras."""
    modelo = consultar_modelo(texto)
    detalles = []
    if modelo:
        detalles.append("Modelo de Machine Learning: %s (%d%%)" % (bonito(modelo[0]), modelo[1]))
    else:
        detalles.append("Modelo no disponible (revisa tu API key): se calificó solo con la biblioteca de palabras.")
    if modo == "caracteristica":
        palabras = palabras_encontradas(tipo, texto)
        if palabras:
            detalles.append("Palabras clave encontradas: " + ", ".join(palabras[:5]))
        modelo_ok = bool(modelo) and modelo[0] == tipo and modelo[1] >= CONFIANZA_MIN_CARACTERISTICA
        otro_fuerte = (bool(modelo) and modelo[0] in TIPOS_EXAMEN and modelo[0] != tipo
                       and modelo[1] >= CONFIANZA_OTRO_TIPO)
        return {"ok": modelo_ok or (len(palabras) >= 1 and not otro_fuerte), "detalles": detalles}
    tipo_ej, nombre_ej = buscar_ejemplo(texto)
    if tipo_ej == tipo:
        detalles.append("Reconocido en la biblioteca: " + nombre_ej)
        return {"ok": True, "detalles": detalles}
    if tipo_ej is not None:
        detalles.append("«%s» es un ejemplo de %s, no de %s." % (nombre_ej, TIPOS_EXAMEN[tipo_ej][0], TIPOS_EXAMEN[tipo][0]))
        return {"ok": False, "detalles": detalles}
    if modelo and modelo[0] == tipo and modelo[1] >= CONFIANZA_MIN_EJEMPLO:
        return {"ok": True, "detalles": detalles}
    return {"ok": False, "detalles": detalles}
