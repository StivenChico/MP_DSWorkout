# 🏋️ TEST - Sistema de Pruebas con Cámara

Esta carpeta contiene todas las herramientas para probar el proyecto **MP_DSWorkout** usando tu cámara web.

## 🚀 Inicio Rápido

### Opción Más Fácil ⭐

Ejecuta el script todo-en-uno:

```bash
cd TEST
start_all.bat
```

Este script automáticamente:
1. ✅ Verifica que el sistema funcione correctamente
2. ✅ Inicia el servidor FastAPI
3. ✅ Abre la interfaz web en tu navegador

### Opción Manual

```bash
cd TEST

# Paso 1: Verificar el sistema
verify.bat

# Paso 2: Iniciar el servidor
start_server.bat

# Paso 3: Abrir la interfaz web
start test_camera.html
```

## 📁 Archivos en esta Carpeta

### 🌐 Interfaz Web
- **`test_camera.html`** - Interfaz web interactiva para probar ejercicios
  - Diseño moderno con gradientes púrpura
  - Captura de video en tiempo real
  - Estadísticas y feedback visual
  - Controles para gestionar sesiones

### 🐍 Scripts Python
- **`run_server.py`** - Inicia el servidor FastAPI con CORS
- **`verify_system.py`** - Verifica que todo funcione correctamente

### 📜 Scripts Batch (Windows)
- **`start_all.bat`** ⭐ - Ejecuta todo automáticamente
- **`start_server.bat`** - Solo inicia el servidor
- **`verify.bat`** - Solo ejecuta la verificación

### 📚 Documentación
- **`TEST_CAMERA_README.md`** - Guía completa y detallada
- **`README.md`** - Este archivo

## 🎮 Cómo Usar la Interfaz Web

1. **Ejecuta** `start_all.bat`
2. **Permite** el acceso a la cámara cuando te lo pida el navegador
3. **Selecciona** un ejercicio:
   - 🏋️ Squat (Sentadilla)
   - 💪 Push-up (Flexión)
4. **Haz clic** en "📷 Iniciar Cámara"
5. **¡Comienza** a ejercitarte!

### Estadísticas que Verás

- **Repeticiones** - Contador automático de reps completadas
- **Fase Actual** - UP o DOWN (tu posición actual)
- **FPS** - Frames procesados por segundo
- **Última Métrica** - Ángulo medido (rodilla o codo)

## 🧪 Verificación del Sistema

El script `verify_system.py` verifica:

✅ **Dependencias** - FastAPI, MediaPipe, OpenCV, NumPy, Uvicorn  
✅ **Cámara** - Acceso y funcionamiento  
✅ **PoseEstimator** - Detección de pose con MediaPipe  
✅ **Servidor API** - Conexión y endpoints  

Ejecuta `verify.bat` para diagnosticar problemas.

## 🏋️ Ejercicios Disponibles

### Squat (Sentadilla)

**Cómo hacer una buena repetición:**
1. Posición inicial: de pie, pies al ancho de hombros
2. Baja hasta que tus rodillas estén a ~90° o menos
3. Sube de nuevo a la posición inicial
4. ✅ ¡Repetición contada!

**Métricas evaluadas:**
- Ángulo de rodilla
- Profundidad correcta
- Alineación

### Push-up (Flexión)

**Cómo hacer una buena repetición:**
1. Posición inicial: plancha alta, brazos extendidos
2. Baja el cuerpo hasta que los codos estén a ~90°
3. Sube de nuevo a la posición inicial
4. ✅ ¡Repetición contada!

**Métricas evaluadas:**
- Ángulo de codo
- Alineación del cuerpo
- Posición de brazos

## 💡 Consejos para Mejores Resultados

1. 💡 **Iluminación** - Trabaja en un espacio bien iluminado
2. 📏 **Distancia** - Colócate a 2-3 metros de la cámara
3. 👕 **Ropa** - Usa ropa que contraste con el fondo
4. 📐 **Posición** - Asegúrate de que todo tu cuerpo sea visible
5. 📷 **Ángulo** - La cámara debe estar a la altura de tu pecho
6. 🎨 **Fondo** - Simple y sin distracciones

## 🐛 Solución de Problemas

### "No se pudo conectar con el servidor"
**Causa:** El servidor no está corriendo  
**Solución:** Ejecuta `start_server.bat` o `start_all.bat`

### "No se pudo acceder a la cámara"
**Causas posibles:**
- La cámara está siendo usada por otra app
- No diste permiso al navegador
- No hay cámara disponible

**Soluciones:**
- Cierra otras apps (Zoom, Teams, etc.)
- Permite el acceso cuando el navegador lo pida
- Verifica con `verify.bat`

### "No se detectó pose en la imagen"
**Causa:** MediaPipe no puede detectar tu cuerpo  
**Soluciones:**
- Asegúrate de estar visible frente a la cámara
- Mejora la iluminación
- Mantén todo tu cuerpo en el cuadro
- Muévete ligeramente para que detecte

### Error de CORS
**Causa:** El servidor no tiene CORS habilitado  
**Solución:** Usa `run_server.py` (los scripts .bat ya lo hacen)

### Error "No module named 'app'"
**Causa:** Los scripts se ejecutan desde la ubicación incorrecta  
**Solución:** Los scripts .bat ya manejan esto automáticamente

## 🔗 Enlaces Útiles

- **Servidor TEST:** http://localhost:8001
- **Documentación API:** http://localhost:8001/docs
- **ReDoc:** http://localhost:8001/redoc
- **Servidor Principal:** http://localhost:8000 (proyecto principal)

## 📖 Documentación Completa

Para más información detallada, consulta:
- **`TEST_CAMERA_README.md`** - Guía completa de uso
- **`../README.md`** - README principal del proyecto

## 🚀 Arquitectura del Sistema

```
test_camera.html (Frontend)
      ↓
   HTTP POST /exercise/analyze
      ↓
run_server.py (FastAPI + CORS)
      ↓
../app/core/exercise_router.py
      ↓
../app/core/pose_estimator.py (MediaPipe)
      ↓
../app/exercises/squat.py | pushup.py
      ↓
../app/core/repetition.py (RepetitionTracker)
```

## 🎯 Próximos Pasos Sugeridos

Después de probar el sistema, podrías:

1. **Agregar más ejercicios** - Deadlifts, bench press, etc.
2. **Guardar historial** - Integrar con base de datos
3. **Gráficos de progreso** - Visualizar tu evolución
4. **App móvil** - Versión para smartphone
5. **Análisis de video** - Subir videos pregrabados

---

**¿Preguntas?** Consulta `TEST_CAMERA_README.md` para información detallada o abre un issue en el repositorio.

¡Disfruta probando tu proyecto! 🏋️💪
