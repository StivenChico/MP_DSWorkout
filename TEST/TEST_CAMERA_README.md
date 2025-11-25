# 🏋️ DSWorkout - Testing con Cámara

Scripts y herramientas para probar el proyecto MP_DSWorkout usando la cámara web.

## 📋 Archivos Creados

1. **`test_camera.html`** - Interfaz web interactiva para probar ejercicios con la cámara
2. **`run_server.py`** - Script para iniciar el servidor FastAPI con CORS habilitado
3. **`verify_system.py`** - Script de verificación del sistema completo

## 🚀 Inicio Rápido

### Paso 1: Verificar el Sistema

Ejecuta el script de verificación para asegurarte de que todo funciona:

```bash
python verify_system.py
```

Este script verificará:
- ✅ Dependencias instaladas
- ✅ Acceso a la cámara
- ✅ PoseEstimator de MediaPipe
- ✅ Servidor API (si está corriendo)
- ✅ Endpoints del API

### Paso 2: Iniciar el Servidor

Inicia el servidor FastAPI con CORS habilitado:

```bash
python run_server.py
```

El servidor estará disponible en:
- 🌐 API: http://localhost:8000
- 📚 Documentación: http://localhost:8000/docs

### Paso 3: Abrir la Interfaz Web

Abre `test_camera.html` en tu navegador web favorito:

```bash
# En Windows
start test_camera.html

# En macOS
open test_camera.html

# En Linux
xdg-open test_camera.html
```

O simplemente haz doble clic en el archivo `test_camera.html`.

## 🎮 Uso de la Interfaz Web

### Controles Disponibles

1. **Ejercicio**: Selecciona entre Squat (Sentadilla) o Push-up (Flexión)
2. **Session ID**: Identificador único para tu sesión (mantiene el contador de repeticiones)
3. **Iniciar Cámara**: Comienza la captura y análisis
4. **Detener**: Pausa el análisis
5. **Reiniciar Sesión**: Resetea el contador de repeticiones

### Estadísticas en Tiempo Real

La interfaz muestra:
- **Repeticiones**: Contador de repeticiones completadas
- **Fase Actual**: UP o DOWN (según la posición del ejercicio)
- **FPS**: Frames por segundo procesados
- **Última Métrica**: Ángulo medido (rodilla para squat, codo para push-up)

### Feedback Visual

El panel de feedback muestra:
- ✅ Indicadores de técnica correcta (verde)
- ⚠️ Advertencias de mejora (amarillo)
- ❌ Errores de técnica (rojo)

## 🧪 Testing con Python

También puedes hacer pruebas directamente con Python usando `test_api.py`:

```bash
python test_api.py
```

Este script hace peticiones al API con frames de prueba.

## 📊 Ejercicios Soportados

### 1. Squat (Sentadilla)

**Métricas evaluadas:**
- Ángulo de rodilla (debe ser < 90° para contar como "down")
- Profundidad correcta
- Alineación de rodillas

**Cómo hacer una buena repetición:**
1. Posición inicial: de pie, pies al ancho de hombros
2. Baja hasta que tus rodillas estén a ~90° o menos
3. Sube de nuevo a la posición inicial
4. ✅ ¡Repetición contada!

### 2. Push-up (Flexión)

**Métricas evaluadas:**
- Ángulo de codo (debe ser < 90° para contar como "down")
- Alineación del cuerpo
- Posición de los brazos

**Cómo hacer una buena repetición:**
1. Posición inicial: plancha alta, brazos extendidos
2. Baja el cuerpo hasta que los codos estén a ~90°
3. Sube de nuevo a la posición inicial
4. ✅ ¡Repetición contada!

## 🔧 Solución de Problemas

### "No se pudo conectar con el servidor"

**Solución:**
```bash
# Verifica que el servidor esté corriendo
python run_server.py
```

### "No se pudo acceder a la cámara"

**Posibles causas:**
1. La cámara está siendo usada por otra aplicación
2. No diste permiso al navegador para acceder a la cámara
3. No tienes cámara disponible

**Solución:**
- Cierra otras aplicaciones que usen la cámara (Zoom, Teams, etc.)
- Cuando el navegador pida permiso, haz clic en "Permitir"
- Verifica que tu cámara funcione con: `python verify_system.py`

### "No se detectó pose en la imagen"

**Solución:**
- Asegúrate de estar visible frente a la cámara
- Mejora la iluminación de tu espacio
- Mantén todo tu cuerpo visible en el cuadro

### Error de CORS

Si ves errores de CORS en la consola del navegador:

**Solución:**
- Asegúrate de usar `run_server.py` en lugar de ejecutar el servidor directamente
- Este script ya tiene CORS configurado correctamente

## 🎯 Consejos para Mejores Resultados

1. **Iluminación**: Trabaja en un espacio bien iluminado
2. **Posición**: Mantén todo tu cuerpo visible en la cámara
3. **Fondo**: Un fondo simple ayuda a la detección
4. **Ropa**: Usa ropa que contraste con el fondo
5. **Distancia**: Colócate a 2-3 metros de la cámara
6. **Ángulo**: La cámara debe estar a la altura de tu pecho

## 📝 Notas Técnicas

### Arquitectura

```
test_camera.html (Frontend)
      ↓ HTTP POST /exercise/analyze
run_server.py (FastAPI + CORS)
      ↓
exercise_router.py
      ↓
PoseEstimator (MediaPipe)
      ↓
analyze_squat() / analyze_pushup()
      ↓
RepetitionTracker
```

### Frecuencia de Análisis

- El frontend captura frames continuamente
- Se envía cada frame al backend para análisis
- El backend procesa con MediaPipe y devuelve resultados
- FPS típico: 10-30 fps (depende de tu hardware)

### Session Management

- Cada sesión tiene un `session_id` único
- El backend mantiene un `RepetitionTracker` por sesión
- Al cambiar el `session_id`, se crea un nuevo tracker
- Los trackers se mantienen en memoria (para producción, usar Redis)

## 🚀 Próximos Pasos

1. **Agregar más ejercicios**: Implementa análisis para deadlift, bench press, etc.
2. **Guardar datos**: Integra con base de datos para guardar historial
3. **Mejorar UI**: Añade gráficos de progreso, historial de sesiones, etc.
4. **Modo offline**: Implementa procesamiento local con TensorFlow.js
5. **Mobile**: Crea una app móvil usando React Native o Flutter

## 📚 Recursos

- [MediaPipe Pose](https://google.github.io/mediapipe/solutions/pose.html)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [OpenCV Python](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html)

---

¿Preguntas o problemas? Revisa la consola del navegador y los logs del servidor para más detalles.
