@echo off
chcp 65001 >nul
cd /d "%~dp0\.."
echo ============================================================
echo 🏋️ DSWorkout - Inicio Completo
echo ============================================================
echo.
echo Este script hará lo siguiente:
echo 1. Verificar el sistema
echo 2. Iniciar el servidor FastAPI
echo 3. Abrir la interfaz web en el navegador
echo.
echo ============================================================
echo.

REM Verificar sistema
echo [1/3] Verificando sistema...
.venv\Scripts\python.exe TEST\verify_system.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ⚠️  Hubo problemas en la verificación.
    echo    Revisa los errores arriba.
    echo.
    echo Presiona cualquier tecla para continuar de todas formas...
    pause >nul
)

echo.
echo ============================================================
echo [2/3] Iniciando servidor...
echo ============================================================
echo.

REM Iniciar el servidor en segundo plano
start "DSWorkout Server" .venv\Scripts\python.exe TEST\run_server.py

REM Esperar a que el servidor inicie
echo Esperando a que el servidor inicie...
timeout /t 3 /nobreak >nul

REM Abrir el navegador
echo.
echo ============================================================
echo [3/3] Abriendo interfaz web...
echo ============================================================
echo.

start TEST\test_camera.html

echo.
echo ============================================================
echo ✅ ¡Todo listo!
echo ============================================================
echo.
echo La interfaz web se ha abierto en tu navegador.
echo El servidor TEST está corriendo en: http://localhost:8001
echo El proyecto principal puede correr en: http://localhost:8000
echo.
echo Para detener el servidor, cierra la ventana "DSWorkout Server"
echo o presiona Ctrl+C en esa ventana.
echo.
echo ============================================================
echo.
echo Presiona cualquier tecla para cerrar esta ventana...
pause >nul
