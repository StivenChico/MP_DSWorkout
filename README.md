# 🏋️ MP_DSWorkout

Sistema de análisis de ejercicios físicos usando MediaPipe y FastAPI. Detecta y analiza ejercicios en tiempo real mediante visión por computadora.

## 🎯 Características

- ✅ Análisis de **Sentadillas (Squats)** con detección de profundidad y ángulo de rodilla
- ✅ Análisis de **Flexiones (Push-ups)** con detección de ángulo de codo
- ✅ Contador automático de repeticiones
- ✅ Feedback en tiempo real sobre la técnica
- ✅ Interfaz web interactiva con cámara
- ✅ API REST con FastAPI
- ✅ Detección de pose con MediaPipe

## 🚀 Inicio Rápido (Windows)

### Opción 1: Todo-en-Uno (Recomendado) ⭐

Simplemente ejecuta el script que hace todo automáticamente:

```bash
cd TEST
start_all.bat
```

Este script:
1. Verifica que todo esté funcionando
2. Inicia el servidor FastAPI
3. Abre la interfaz web en tu navegador

¡Y listo! Ya puedes comenzar a probar.

### Opción 2: Paso a Paso

1. **Verificar el sistema:**
   ```bash
   cd TEST
   verify.bat
   ```

2. **Iniciar el servidor:**
   ```bash
   cd TEST
   start_server.bat
   ```

3. **Abrir la interfaz web:**
   - Haz doble clic en `TEST\test_camera.html`
   - O ejecuta: `start TEST\test_camera.html`

## 📋 Requisitos

- Python 3.12+
- Cámara web
- Windows (scripts .bat) o adaptar para Linux/Mac

## 🔧 Instalación

1. **Clonar el repositorio:**
   ```bash
   git clone <url-del-repo>
   cd MP_DSWorkout
   ```

2. **Instalar dependencias:**
   ```bash
   uv sync
   ```

   O con pip:
   ```bash
   pip install -e .
   ```

## 📂 Estructura del Proyecto

```
MP_DSWorkout/
├── app/
│   ├── core/
│   │   ├── exercise_router.py    # Rutas del API
│   │   ├── pose_estimator.py     # Estimador de pose con MediaPipe
│   │   └── repetition.py         # Tracker de repeticiones
│   ├── exercises/
│   │   ├── squat.py              # Análisis de sentadillas
│   │   └── pushup.py             # Análisis de flexiones
│   ├── schemas/
│   │   └── frame.py              # Esquemas de datos
│   └── main.py                   # App FastAPI principal
├── TEST/                         # 🧪 Carpeta de testing ⭐
│   ├── test_camera.html          # Interfaz web interactiva
│   ├── run_server.py             # Script del servidor con CORS
│   ├── verify_system.py          # Script de verificación
│   ├── start_all.bat             # Inicia todo automáticamente
│   ├── start_server.bat          # Solo inicia el servidor
│   ├── verify.bat                # Solo verifica el sistema
│   ├── README.md                 # Documentación de TEST
│   └── TEST_CAMERA_README.md     # Guía detallada
├── test_api.py                   # Tests del API
└── pyproject.toml                # Configuración del proyecto
```

## 🎮 Uso de la Interfaz Web

### Controles

1. **Ejercicio**: Selecciona Squat o Push-up
2. **Session ID**: Identificador de sesión (mantiene el contador)
3. **Iniciar Cámara**: Comienza el análisis
4. **Detener**: Pausa el análisis
5. **Reiniciar Sesión**: Resetea el contador

### Estadísticas en Tiempo Real

- **Repeticiones**: Cuenta automática de repeticiones completas
- **Fase**: UP o DOWN (posición actual)
- **FPS**: Frames procesados por segundo
- **Métrica**: Ángulo medido (rodilla o codo)

### Feedback Visual

- 🟢 **Verde**: Técnica correcta
- 🟡 **Amarillo**: Advertencias de mejora
- 🔴 **Rojo**: Errores de técnica

## 🔗 API Endpoints

### `POST /exercise/analyze`

Analiza un frame de video y devuelve el resultado del análisis.

**Body:**
```json
{
  "exercise": "squat",
  "frame_base64": "data:image/jpeg;base64,...",
  "session_id": "user123"
}
```

**Response:**
```json
{
  "analysis": {
    "depth_ok": true,
    "feedback": [],
    "metrics": {
      "min_knee_angle": 85.5
    }
  },
  "repetition": {
    "phase": "down",
    "count": 5,
    "event": false,
    "last_metric": 85.5
  }
}
```

### Documentación Interactiva

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🧪 Testing

### Verificar Sistema

```bash
# Windows
cd TEST
verify.bat

# Linux/Mac
cd TEST
python verify_system.py
```

Esto verifica:
- ✅ Dependencias instaladas
- ✅ Acceso a la cámara
- ✅ Funcionamiento de MediaPipe
- ✅ Conexión al servidor API

### Probar con la Interfaz Web

1. Inicia el servidor: `cd TEST && start_server.bat`
2. Abre `TEST\test_camera.html` en tu navegador
3. Permite el acceso a la cámara
4. ¡Comienza a hacer ejercicios!

### Probar el API directamente

```bash
python test_api.py
```

## 🏋️ Ejercicios Soportados

### Squat (Sentadilla)

**Métricas:**
- Ángulo de rodilla (debe ser < 90° para "down")
- Profundidad correcta
- Alineación de rodillas

**Hacer una buena repetición:**
1. Posición inicial: de pie, pies al ancho de hombros
2. Baja hasta que tus rodillas estén a ~90° o menos
3. Sube de nuevo a la posición inicial
4. ✅ Repetición contada

### Push-up (Flexión)

**Métricas:**
- Ángulo de codo (debe ser < 90° para "down")
- Alineación del cuerpo
- Posición de brazos

**Hacer una buena repetición:**
1. Posición inicial: plancha alta, brazos extendidos
2. Baja hasta que los codos estén a ~90°
3. Sube de nuevo a la posición inicial
4. ✅ Repetición contada

## 🛠️ Desarrollo

### Agregar un Nuevo Ejercicio

1. Crear archivo en `app/exercises/nombre_ejercicio.py`
2. Implementar función `analyze_nombre_ejercicio(landmarks)`
3. Agregar lógica en `app/core/exercise_router.py`
4. Actualizar la interfaz web si es necesario

### Ejecutar en Modo Desarrollo

```bash
# Con hot-reload
python run_server.py

# O directamente con uvicorn
uvicorn app.main:app --reload
```

## 📖 Documentación Adicional

- [TEST/README.md](TEST/README.md) - Guía de la carpeta de testing
- [TEST/TEST_CAMERA_README.md](TEST/TEST_CAMERA_README.md) - Guía detallada del sistema de testing
- [API Docs](http://localhost:8000/docs) - Documentación interactiva del API

## 🐛 Solución de Problemas

### "No se pudo conectar con el servidor"
- Verifica que el servidor esté corriendo: `cd TEST && start_server.bat`
- Comprueba que esté en http://localhost:8000

### "No se pudo acceder a la cámara"
- Cierra otras apps que usen la cámara (Zoom, Teams, etc.)
- Permite el acceso cuando el navegador lo pida
- Ejecuta `cd TEST && verify.bat` para diagnosticar

### "No se detectó pose"
- Asegúrate de estar visible frente a la cámara
- Mejora la iluminación
- Mantén todo tu cuerpo en el cuadro

### Error de CORS
- Usa `run_server.py` en lugar de ejecutar uvicorn directamente
- Este script ya tiene CORS configurado

## 🎯 Consejos para Mejores Resultados

1. **Iluminación**: Espacio bien iluminado
2. **Posición**: Todo el cuerpo visible
3. **Fondo**: Simple y sin distracciones
4. **Ropa**: Que contraste con el fondo
5. **Distancia**: 2-3 metros de la cámara
6. **Ángulo**: Cámara a la altura del pecho

## 🚀 Próximos Pasos

- [ ] Agregar más ejercicios (deadlift, bench press, etc.)
- [ ] Integrar con base de datos para historial
- [ ] Gráficos de progreso
- [ ] App móvil
- [ ] Modo offline con TensorFlow.js
- [ ] Análisis de video pregrabado

## 📚 Tecnologías Utilizadas

- **FastAPI** - Framework web moderno y rápido
- **MediaPipe** - Detección de pose de Google
- **OpenCV** - Procesamiento de imágenes
- **NumPy** - Cálculos numéricos
- **Uvicorn** - Servidor ASGI

## 📄 Licencia

[Especificar licencia aquí]

## 👥 Contribuir

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

---

**¿Preguntas?** Abre un issue o consulta la documentación en [TEST_CAMERA_README.md](TEST_CAMERA_README.md)
