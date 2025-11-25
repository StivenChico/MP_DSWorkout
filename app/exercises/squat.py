# app/exercises/squat.py
from app.core.utils import angle, is_back_straight, distance
import mediapipe as mp

mp_pose = mp.solutions.pose.PoseLandmark

def _get_keypoint(keypoints, landmark):
    """
    keypoints: dict o lista con índices de MediaPipe
    landmark: mp_pose.<NAME>.value
    Devuelve (x,y,z, visibility) o None
    """
    kp = keypoints.get(landmark) if isinstance(keypoints, dict) else None
    if kp is None and isinstance(keypoints, list):
        # si keypoints está como lista de dicts con 'id'
        for item in keypoints:
            if item.get("id") == landmark:
                return (item["x"], item["y"], item.get("z", 0), item.get("visibility", 0))
        return None
    return kp

def analyze_squat(keypoints):
    """
    Entrada: keypoints (dict index -> (x,y,z[,visibility]) o lista de dicts)
    Salida: dict con métricas, errores y recomendaciones
    """

    # Obtener puntos (izquierdo)
    left_hip = _get_keypoint(keypoints, mp_pose.LEFT_HIP.value)
    left_knee = _get_keypoint(keypoints, mp_pose.LEFT_KNEE.value)
    left_ankle = _get_keypoint(keypoints, mp_pose.LEFT_ANKLE.value)
    left_shoulder = _get_keypoint(keypoints, mp_pose.LEFT_SHOULDER.value)

    # Obtener puntos (derecho)
    right_hip = _get_keypoint(keypoints, mp_pose.RIGHT_HIP.value)
    right_knee = _get_keypoint(keypoints, mp_pose.RIGHT_KNEE.value)
    right_ankle = _get_keypoint(keypoints, mp_pose.RIGHT_ANKLE.value)
    right_shoulder = _get_keypoint(keypoints, mp_pose.RIGHT_SHOULDER.value)

    # Validar detección mínima
    if not (left_hip and left_knee and left_ankle) and not (right_hip and right_knee and right_ankle):
        return {
            "exercise": "squat",
            "success": False,
            "error": "No se detectan puntos suficientes para evaluar la sentadilla."
        }

    # Calcular ángulos de rodilla en ambos lados (si existen)
    angles = {}
    errors = []

    if left_hip and left_knee and left_ankle:
        lk_ang = angle(left_hip, left_knee, left_ankle)
        angles["left_knee_angle"] = lk_ang
    else:
        lk_ang = None

    if right_hip and right_knee and right_ankle:
        rk_ang = angle(right_hip, right_knee, right_ankle)
        angles["right_knee_angle"] = rk_ang
    else:
        rk_ang = None

    # Usamos el lado que tenga menor ángulo de rodilla (más profundo)
    valid_angles = [a for a in (lk_ang, rk_ang) if a is not None]
    if not valid_angles:
        return {
            "exercise": "squat",
            "success": False,
            "error": "Ángulos no calculables."
        }

    min_knee_angle = min(valid_angles)
    angles["min_knee_angle"] = float(round(min_knee_angle,2))

    # Regla simple de profundidad: ángulo rodilla < 80 => profundidad adecuada
    depth_ok = min_knee_angle < 80.0
    if not depth_ok:
        errors.append("No alcanzas suficiente profundidad: baja más la cadera.")

    # Verificar espalda (comparamos ambos lados si están disponibles)
    back_ok = True
    back_angles = {}
    if left_shoulder and left_hip and left_knee:
        left_back_ok, left_back_ang = is_back_straight(left_shoulder, left_hip, left_knee)
        back_angles["left_back_angle"] = left_back_ang
        back_ok = back_ok and left_back_ok
        if not left_back_ok:
            errors.append("Mantén la espalda más recta (lado izquierdo).")

    if right_shoulder and right_hip and right_knee:
        right_back_ok, right_back_ang = is_back_straight(right_shoulder, right_hip, right_knee)
        back_angles["right_back_angle"] = right_back_ang
        back_ok = back_ok and right_back_ok
        if not right_back_ok:
            errors.append("Mantén la espalda más recta (lado derecho).")

    # Indicador simple de rodillas hacia adentro: comparar distancia rodilla-anca con distancia tobillo-rodilla
    # (heurística muy simple — ajustar con pruebas)
    valgus_issues = []
    if left_knee and left_hip and left_ankle:
        d_knee_hip = distance(left_knee, left_hip)
        d_ankle_knee = distance(left_ankle, left_knee)
        # si rodilla muy cerca de la cadera relativa al tobillo -> posible desplazamiento
        if d_knee_hip < 0.6 * d_ankle_knee:
            valgus_issues.append("left")
    if right_knee and right_hip and right_ankle:
        d_knee_hip = distance(right_knee, right_hip)
        d_ankle_knee = distance(right_ankle, right_knee)
        if d_knee_hip < 0.6 * d_ankle_knee:
            valgus_issues.append("right")
    if valgus_issues:
        errors.append("Evita que las rodillas se hundan hacia adentro al bajar: revisa alineación.")

    # Score simple: empieza en 100 y restar por faltas
    score = 100
    if not depth_ok:
        score -= 40
    if not back_ok:
        score -= 30
    if valgus_issues:
        score -= 20
    score = max(0, score)

    result = {
        "exercise": "squat",
        "success": True,
        "score": score,
        "metrics": {
            **angles,
            **back_angles
        },
        "depth_ok": depth_ok,
        "back_ok": back_ok,
        "valgus_issues": valgus_issues,
        "errors": errors
    }

    return result
