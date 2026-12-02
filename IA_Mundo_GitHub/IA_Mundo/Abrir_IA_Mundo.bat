@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if not errorlevel 1 (
    py -3 -c "import tkinter" >nul 2>nul
    if not errorlevel 1 (
        py -3 main.py
        goto :fin
    )
)

where python >nul 2>nul
if not errorlevel 1 (
    python -c "import tkinter" >nul 2>nul
    if not errorlevel 1 (
        python main.py
        goto :fin
    )
)

echo No se encontro Python 3 con tkinter.
echo Instala Python 3 en esta computadora y vuelve a abrir este archivo.

:fin
echo.
pause
