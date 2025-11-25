#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de verificación para probar el proyecto MP_DSWorkout
Verifica que todos los componentes estén funcionando correctamente
"""
import sys
import os
from pathlib import Path

# Configurar UTF-8 para Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Agregar el directorio padre al path para importar 'app'
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

import importlib
import cv2
import base64
import requests
import time

def check_dependencies():
    """Verifica que todas las dependencias estén instaladas"""
    print("🔍 Verificando dependencias...")
    dependencies = {
        'fastapi': 'FastAPI',
        'mediapipe': 'MediaPipe',
        'cv2': 'OpenCV',
        'numpy': 'NumPy',
        'uvicorn': 'Uvicorn'
    }
    
    all_ok = True
    for module, name in dependencies.items():
        try:
            importlib.import_module(module)
            print(f"  ✅ {name} instalado")
        except ImportError:
            print(f"  ❌ {name} NO instalado")
            all_ok = False
    
    return all_ok

def check_camera():
    """Verifica que la cámara esté disponible"""
    print("\n📷 Verificando cámara...")
    try:
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("  ❌ No se pudo abrir la cámara")
            return False
        
        ret, frame = cap.read()
        cap.release()
        
        if not ret:
            print("  ❌ No se pudo capturar frame de la cámara")
            return False
        
        print(f"  ✅ Cámara disponible ({frame.shape[1]}x{frame.shape[0]})")
        return True
    except Exception as e:
        print(f"  ❌ Error al acceder a la cámara: {e}")
        return False

def check_pose_estimator():
    """Verifica que el PoseEstimator funcione correctamente"""
    print("\n🤖 Verificando PoseEstimator...")
    try:
        from app.core.pose_estimator import PoseEstimator
        
        # Capturar un frame de prueba
        cap = cv2.VideoCapture(0)
        ret, frame = cap.read()
        cap.release()
        
        if not ret:
            print("  ⚠️  No se pudo capturar frame para prueba")
            return False
        
        # Convertir a base64
        _, buffer = cv2.imencode('.jpg', frame)
        frame_b64 = base64.b64encode(buffer).decode('utf-8')
        
        # Probar pose estimator
        estimator = PoseEstimator()
        result = estimator.process_frame(frame_b64)
        
        if result and result.get('landmarks'):
            print(f"  ✅ PoseEstimator funcionando ({len(result['landmarks'])} landmarks detectados)")
            return True
        else:
            print("  ⚠️  PoseEstimator no detectó pose (esto es normal si no hay una persona frente a la cámara)")
            return True  # No es un error, solo no hay persona
    except Exception as e:
        print(f"  ❌ Error en PoseEstimator: {e}")
        import traceback
        traceback.print_exc()
        return False

def check_api_server():
    """Verifica que el servidor API esté corriendo"""
    print("\n🌐 Verificando servidor API...")
    try:
        response = requests.get("http://localhost:8001/", timeout=2)
        if response.status_code == 200:
            print("  ✅ Servidor TEST corriendo en http://localhost:8001")
            return True
        else:
            print(f"  ⚠️  Servidor respondió con código {response.status_code}")
            return False
    except requests.exceptions.RequestException:
        print("  ❌ Servidor API no está corriendo")
        print("     Ejecuta: python run_server.py")
        return False

def test_api_endpoint():
    """Prueba el endpoint de análisis con un frame real"""
    print("\n🧪 Probando endpoint de análisis...")
    try:
        # Capturar frame
        cap = cv2.VideoCapture(0)
        ret, frame = cap.read()
        cap.release()
        
        if not ret:
            print("  ⚠️  No se pudo capturar frame para prueba")
            return False
        
        # Convertir a base64
        _, buffer = cv2.imencode('.jpg', frame)
        frame_b64 = base64.b64encode(buffer).decode('utf-8')
        
        # Hacer petición al API
        payload = {
            "exercise": "squat",
            "frame_base64": frame_b64,
            "session_id": "test-verification"
        }
        
        response = requests.post(
            "http://localhost:8001/exercise/analyze",
            json=payload,
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            print("  ✅ Endpoint funcionando correctamente")
            print(f"     Análisis: {data.get('analysis', {})}")
            print(f"     Repetición: {data.get('repetition', {})}")
            return True
        else:
            print(f"  ❌ Error en endpoint: {response.status_code}")
            print(f"     {response.text}")
            return False
    except Exception as e:
        print(f"  ❌ Error al probar endpoint: {e}")
        return False

def main():
    print("=" * 60)
    print("🏋️  DSWorkout - Verificación del Sistema")
    print("=" * 60)
    
    results = {
        "Dependencias": check_dependencies(),
        "Cámara": check_camera(),
        "PoseEstimator": check_pose_estimator(),
        "Servidor API": check_api_server(),
    }
    
    # Solo probar el endpoint si el servidor está corriendo
    if results["Servidor API"]:
        results["Endpoint API"] = test_api_endpoint()
    
    print("\n" + "=" * 60)
    print("📊 Resumen de Verificación")
    print("=" * 60)
    
    for component, status in results.items():
        icon = "✅" if status else "❌"
        print(f"{icon} {component}: {'OK' if status else 'FALLO'}")
    
    all_ok = all(results.values())
    
    print("\n" + "=" * 60)
    if all_ok:
        print("🎉 ¡Todo está funcionando correctamente!")
        print("\n📋 Próximos pasos:")
        print("1. Si el servidor no está corriendo: python run_server.py")
        print("2. Abre test_camera.html en tu navegador")
        print("3. Permite el acceso a la cámara cuando te lo pida")
        print("4. ¡Comienza a hacer ejercicios!")
    else:
        print("⚠️  Algunos componentes tienen problemas.")
        print("   Revisa los errores arriba y corrígelos antes de continuar.")
        
        if not results.get("Servidor API", True):
            print("\n💡 Tip: Inicia el servidor con: python run_server.py")
    
    print("=" * 60)
    
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
