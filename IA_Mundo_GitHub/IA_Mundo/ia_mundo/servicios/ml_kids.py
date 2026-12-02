"""Conexión con Machine Learning for Kids."""

import difflib
import json
import urllib.parse
import urllib.request

from ia_mundo.servicios.almacenamiento import CFG


ETIQUETAS_CONOCIDAS = ["informada", "no_informada", "evolutiva", "ninguna"]


def corregir_etiqueta(e):
    """Corrige errores de dedo en la etiqueta (ej. 'no_inforamda' -> 'no_informada')."""
    e = e.strip()
    if e in ETIQUETAS_CONOCIDAS:
        return e
    cercano = difflib.get_close_matches(e, ETIQUETAS_CONOCIDAS, n=1, cutoff=0.85)
    return cercano[0] if cercano else e


def bonito(etiqueta):
    t = etiqueta.replace("_", " ").strip()
    return t[:1].upper() + t[1:]


def hay_api():
    return bool(CFG.get("api_key", "").strip())


def clasificar(texto):
    """Manda el texto al modelo y regresa la lista de resultados que él devuelve."""
    clave = CFG.get("api_key", "").strip()
    if not clave:
        raise RuntimeError("Falta la API key")
    url = "https://machinelearningforkids.co.uk/api/scratch/" + clave + "/classify"
    consulta = urllib.parse.urlencode({"data": texto})
    with urllib.request.urlopen(url + "?" + consulta, timeout=20) as resp:
        resultados = json.loads(resp.read().decode("utf-8"))
    for r in resultados:
        r["class_name"] = corregir_etiqueta(r["class_name"])
    return resultados


def consultar_modelo(texto):
    """Regresa (etiqueta, confianza) o None si no hay API key o falla la conexión."""
    if not hay_api():
        return None
    try:
        mejor = clasificar(texto)[0]
        return mejor["class_name"], float(mejor["confidence"])
    except Exception:
        return None
