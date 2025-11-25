#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para iniciar el servidor FastAPI con CORS habilitado
para probar la aplicación con la interfaz web de test_camera.html
"""
import sys
import io
import os
from pathlib import Path

# Configurar UTF-8 para Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Agregar el directorio padre al path para importar 'app'
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

import uvicorn
from app.main import app
from fastapi.middleware.cors import CORSMiddleware

# Configurar CORS para permitir peticiones desde el navegador
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especifica los orígenes permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 Iniciando servidor DSWorkout AI - TEST")
    print("=" * 60)
    print("\n📋 Instrucciones:")
    print("1. Servidor TEST corriendo en: http://localhost:8001")
    print("2. API Docs disponible en: http://localhost:8001/docs")
    print("3. Abre test_camera.html en tu navegador para probar")
    print("\n💡 Nota: El servidor principal puede correr en puerto 8000")
    print("⚠️  Presiona Ctrl+C para detener el servidor\n")
    print("=" * 60)
    
    uvicorn.run(
        "run_server:app",
        host="0.0.0.0",
        port=8001,  # Puerto 8001 para testing
        reload=True,
        log_level="info"
    )
