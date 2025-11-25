@echo off
chcp 65001 >nul
cd /d "%~dp0\.."
echo ============================================================
echo 🧪 Verificando sistema DSWorkout
echo ============================================================
echo.

.venv\Scripts\python.exe TEST\verify_system.py

echo.
echo ============================================================
echo Presiona cualquier tecla para continuar...
pause >nul
