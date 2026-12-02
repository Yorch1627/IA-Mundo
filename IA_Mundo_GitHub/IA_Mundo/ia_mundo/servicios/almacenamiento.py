"""Guardado local de la clave API y del progreso (ia_mundo_datos.json)."""

import json
import os

from ia_mundo.config import API_KEY_POR_DEFECTO, CARPETA_PROYECTO


def _ruta_datos():
    try:
        carpeta = CARPETA_PROYECTO
        prueba = os.path.join(carpeta, ".prueba_escritura")
        with open(prueba, "w") as f:
            f.write("x")
        os.remove(prueba)
    except Exception:
        carpeta = os.path.expanduser("~")
    return os.path.join(carpeta, "ia_mundo_datos.json")


def cargar_config():
    cfg = {"api_key": API_KEY_POR_DEFECTO, "examen": [], "quiz": []}
    try:
        with open(_ruta_datos(), encoding="utf-8") as f:
            cfg.update(json.load(f))
    except Exception:
        pass
    return cfg


def guardar_config():
    try:
        with open(_ruta_datos(), "w", encoding="utf-8") as f:
            json.dump(CFG, f, ensure_ascii=False, indent=1)
    except Exception:
        pass


CFG = cargar_config()
