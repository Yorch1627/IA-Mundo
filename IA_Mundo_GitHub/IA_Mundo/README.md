# IA Mundo

Aplicación educativa de escritorio para aprender los principios de la inteligencia artificial. Incluye contenidos, cuestionarios, exámenes, simuladores y un laboratorio de redes neuronales convolucionales (CNN).

## Requisitos

- Python 3.9 o posterior.
- Tkinter (normalmente incluido en la instalación de Python para Windows).

La aplicación utiliza la biblioteca estándar de Python; no requiere instalar paquetes externos con `pip`.

## Cómo ejecutar

### Windows

Haz doble clic en `Abrir_IA_Mundo.bat`.

### Cualquier sistema con Python y Tkinter

Desde esta carpeta, ejecuta:

```bash
python main.py
```

## Estructura

```text
main.py                  # Punto de entrada
ia_mundo/
  config.py               # Configuración y estilos
  datos/                  # Contenido educativo, imágenes y pesos del modelo CNN
  servicios/              # Lógica de la aplicación
  ui/                     # Interfaz gráfica y páginas
ia_mundo_datos.json       # Se genera localmente al usar la aplicación; no se versiona
```

## Laboratorio CNN

La sección «Laboratorio CNN» utiliza una red neuronal convolucional preentrenada para clasificar dígitos manuscritos de 8×8. La inferencia está implementada en Python puro y los pesos se encuentran en `ia_mundo/datos/cnn_modelo.py`.

## Datos locales y privacidad

El progreso y la configuración local se guardan en `ia_mundo_datos.json`, junto a `main.py`. Este archivo está excluido de Git para evitar publicar datos locales o claves de API. Cada usuario lo generará en su equipo al utilizar la aplicación.

**No publiques claves de API, contraseñas ni otros secretos en este repositorio.** Configura cualquier clave desde la propia aplicación y mantenla fuera del control de versiones.
