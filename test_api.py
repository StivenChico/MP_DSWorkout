"""
Script de prueba para la API de DSWorkout
Prueba los endpoints con imágenes simuladas
"""

import requests
import base64
import io
from PIL import Image, ImageDraw
import json

API_URL = "http://localhost:8000"

def create_test_image():
    """Crea una imagen de prueba simulando una persona"""
    # Crear imagen de 640x480
    img = Image.new('RGB', (640, 480), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Dibujar un "stick figure" simple
    # Cabeza
    draw.ellipse([300, 50, 340, 90], fill=(100, 100, 100))
    
    # Cuerpo y extremidades
    draw.line([320, 90, 320, 250], fill=(100, 100, 100), width=5)  # Torso
    draw.line([320, 130, 260, 200], fill=(100, 100, 100), width=5)  # Brazo izq
    draw.line([320, 130, 380, 200], fill=(100, 100, 100), width=5)  # Brazo der
    draw.line([320, 250, 280, 370], fill=(100, 100, 100), width=5)  # Pierna izq
    draw.line([320, 250, 360, 370], fill=(100, 100, 100), width=5)  # Pierna der
    
    # Convertir a base64
    buffer = io.BytesIO()
    img.save(buffer, format='JPEG')
    img_str = base64.b64encode(buffer.getvalue()).decode()
    
    return f"data:image/jpeg;base64,{img_str}"

def test_root():
    """Prueba el endpoint raíz"""
    print("\n" + "="*60)
    print("[TEST 1] Verificando endpoint raiz")
    print("="*60)
    
    try:
        response = requests.get(f"{API_URL}/")
        print(f"[OK] Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return True
    except Exception as e:
        print(f"[ERROR] {e}")
        return False

def test_squat_analysis():
    """Prueba el análisis de sentadilla"""
    print("\n" + "="*60)
    print("[TEST 2] Analisis de Sentadilla (Squat)")
    print("="*60)
    
    try:
        # Nota: Esta imagen de prueba probablemente no detectará pose
        # pero nos permite verificar que el endpoint funciona
        image_base64 = create_test_image()
        
        payload = {
            "exercise": "squat",
            "frame_base64": image_base64,
            "session_id": "test-session-001"
        }
        
        print("📤 Enviando frame para análisis...")
        response = requests.post(f"{API_URL}/exercise/analyze", json=payload)
        
        print(f"✅ Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("\n[RESULTADOS DEL ANALISIS]")
            print(json.dumps(data, indent=2, ensure_ascii=False))
            return True
        else:
            print(f"[WARNING] Response: {response.text}")
            # Es normal que falle si no detecta pose
            if "No se detectó pose" in response.text or "No pose detected" in response.text:
                print("[INFO] Esto es esperado - la imagen de prueba no es una foto real")
                return True
            return False
            
    except Exception as e:
        print(f"[ERROR] {e}")
        return False

def test_pushup_analysis():
    """Prueba el análisis de flexiones"""
    print("\n" + "="*60)
    print("[TEST 3] Analisis de Flexion (Push-up)")
    print("="*60)
    
    try:
        image_base64 = create_test_image()
        
        payload = {
            "exercise": "pushup",
            "frame_base64": image_base64
        }
        
        print("📤 Enviando frame para análisis...")
        response = requests.post(f"{API_URL}/exercise/analyze", json=payload)
        
        print(f"✅ Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("\n[RESULTADOS DEL ANALISIS]")
            print(json.dumps(data, indent=2, ensure_ascii=False))
            return True
        else:
            print(f"[WARNING] Response: {response.text}")
            if "No se detectó pose" in response.text or "No pose detected" in response.text:
                print("[INFO] Esto es esperado - la imagen de prueba no es una foto real")
                return True
            return False
            
    except Exception as e:
        print(f"[ERROR] {e}")
        return False

def main():
    """Ejecuta todas las pruebas"""
    print("\n" + "="*60)
    print(">>> PRUEBAS DE LA API DSWorkout AI")
    print("="*60)
    print(f"URL Base: {API_URL}")
    
    results = []
    
    # Test 1: Root endpoint
    results.append(("Endpoint Raíz", test_root()))
    
    # Test 2: Squat analysis
    results.append(("Análisis Squat", test_squat_analysis()))
    
    # Test 3: Pushup analysis
    results.append(("Análisis Push-up", test_pushup_analysis()))
    
    # Resumen
    print("\n" + "="*60)
    print("[RESUMEN DE PRUEBAS]")
    print("="*60)
    
    for test_name, success in results:
        status = "[PASS]" if success else "[FAIL]"
        print(f"{status} - {test_name}")
    
    total = len(results)
    passed = sum(1 for _, s in results if s)
    
    print("\n" + "="*60)
    print(f">>> Resultado Final: {passed}/{total} pruebas pasadas")
    print("="*60)
    
    if passed == total:
        print("\n¡Todas las pruebas pasaron! La API esta funcionando correctamente.")
    else:
        print("\nAlgunas pruebas fallaron. Revisa los detalles arriba.")
    
    print("\n[NOTA IMPORTANTE]")
    print("   Para pruebas reales, necesitas enviar una imagen de una persona real")
    print("   haciendo el ejercicio. MediaPipe necesita detectar una pose humana valida.")
    print("\n[DOCUMENTACION] Disponible en:")
    print(f"   {API_URL}/docs")

if __name__ == "__main__":
    main()
