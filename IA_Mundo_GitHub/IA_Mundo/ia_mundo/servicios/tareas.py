"""Trabajo en segundo plano (para no congelar la ventana al consultar el modelo)."""

import queue
import threading


COLA = queue.Queue()


def en_segundo_plano(func, callback, *args):
    def tarea():
        try:
            r, err = func(*args), None
        except Exception as e:
            r, err = None, e
        COLA.put((callback, r, err))
    threading.Thread(target=tarea, daemon=True).start()
