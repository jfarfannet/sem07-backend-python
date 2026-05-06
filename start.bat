@echo off
REM Script para activar el virtual environment e iniciar la aplicación Flask

echo.
echo ╔═══════════════════════════════════════════════════════════╗
echo ║       API de Productos - Flask + MySQL                   ║
echo ╚═══════════════════════════════════════════════════════════╝
echo.

REM Verificar si el venv existe
if not exist ".venv" (
    echo Error: El virtual environment no está creado.
    echo Por favor ejecuta: python -m venv .venv
    pause
    exit /b 1
)

REM Activar el venv
echo Activando virtual environment...
call .venv\bin\Activate.ps1
if errorlevel 1 (
    echo Error al activar el virtual environment
    pause
    exit /b 1
)

echo.
echo ✓ Virtual environment activado
echo.

REM Instalar dependencias si es necesario
echo Verificando dependencias...
.venv\bin\pip show flask > nul 2>&1
if errorlevel 1 (
    echo Instalando dependencias...
    .venv\bin\pip install -r requirements.txt
)

echo.
echo ╔═══════════════════════════════════════════════════════════╗
echo ║           Iniciando servidor Flask...                    ║
echo ║                                                           ║
echo ║  URL:       http://localhost:5000                        ║
echo ║  Docs:      http://localhost:5000/docs                   ║
echo ║  HTML:      http://localhost:5000/test_api.html          ║
echo ║  Health:    http://localhost:5000/health                 ║
echo ║                                                           ║
echo ║  Presiona Ctrl+C para detener el servidor                ║
echo ╚═══════════════════════════════════════════════════════════╝
echo.

REM Iniciar la aplicación
.venv\bin\python app.py

pause
