#!/bin/bash

# Script para activar el virtual environment e iniciar la aplicación Flask

echo ""
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║       API de Productos - Flask + MySQL                   ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""

# Verificar si el venv existe
if [ ! -d ".venv" ]; then
    echo "Error: El virtual environment no está creado."
    echo "Por favor ejecuta: python3 -m venv .venv"
    exit 1
fi

# Activar el venv
echo "Activando virtual environment..."
source .venv/bin/activate

if [ $? -ne 0 ]; then
    echo "Error al activar el virtual environment"
    exit 1
fi

echo ""
echo "✓ Virtual environment activado"
echo ""

# Instalar dependencias si es necesario
echo "Verificando dependencias..."
pip show flask > /dev/null 2>&1

if [ $? -ne 0 ]; then
    echo "Instalando dependencias..."
    pip install -r requirements.txt
fi

echo ""
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║           Iniciando servidor Flask...                    ║"
echo "║                                                           ║"
echo "║  URL:       http://localhost:5000                        ║"
echo "║  Docs:      http://localhost:5000/docs                   ║"
echo "║  HTML:      http://localhost:5000/test_api.html          ║"
echo "║  Health:    http://localhost:5000/health                 ║"
echo "║                                                           ║"
echo "║  Presiona Ctrl+C para detener el servidor                ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""

# Iniciar la aplicación
python app.py
