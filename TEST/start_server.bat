@echo off
chcp 65001 >nul
cd /d "%~dp0\.."
echo ============================================================
echo 🚀 Iniciando servidor DSWorkout AI - TEST (Puerto 8001)
echo ============================================================
echo.
echo Presiona Ctrl+C para detener el servidor
echo.
echo Servidor TEST iniciando en: http://localhost:8001
echo API Docs: http://localhost:8001/docs
echo.
echo Nota: El proyecto principal puede correr en puerto 8000
echo.
echo ============================================================
echo.

.venv\Scripts\python.exe TEST\run_server.py
