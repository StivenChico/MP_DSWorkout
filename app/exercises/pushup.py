# app/exercises/pushup.py
from app.core.utils import angle, torso_inclination
import mediapipe as mp

mp_pose = mp.solutions.pose.PoseLandmark

def _get_keypoint(keypoints, landmark):
    kp = keypoints.get(landmark) if isinstance(keypoints, dict) else None
    if kp is None and isinstance(keypoints, list):
        for item in keypoints:
            if item.get("id") == landmark:
                return (item["x"], item["y"], item.get("z", 0), item.get("visibility", 0))
        return None
    return kp

def analyze_pushup(keypoints):
    """
    Heurística para push-up:
    - Medimos ángulo del codo (shoulder - elbow - wrist). Cuando < umbral => abajo.
    - Medimos inclinación torso (shoulder-hip). Si torso muy inclinado => posible cadera levantada.
    - Reglas:
        down if elbow_angle < 90 (umbral ajustable)
        up if elbow_angle > 160
    - Devuelve métricas, errores y boolean 'down' que usa RepetitionTracker
    """
    # Obtener puntos para lado con mejor visibilidad (izq o der)
    left_shoulder = _get_keypoint(keypoints, mp_pose.LEFT_SHOULDER.value)
    left_elbow = _get_keypoint(keypoints, mp_pose.LEFT_ELBOW.value)
    left_wrist = _get_keypoint(keypoints, mp_pose.LEFT_WRIST.value)
    left_hip = _get_keypoint(keypoints, mp_pose.LEFT_HIP.value)

    right_shoulder = _get_keypoint(keypoints, mp_pose.RIGHT_SHOULDER.value)
    right_elbow = _get_keypoint(keypoints, mp_pose.RIGHT_ELBOW.value)
    right_wrist = _get_keypoint(keypoints, mp_pose.RIGHT_WRIST.value)
    right_hip = _get_keypoint(keypoints, mp_pose.RIGHT_HIP.value)

    # Preferimos el lado con mayor visibilidad (heurística simple)
    def vis(kp):
        try:
            return float(kp[3])
        except Exception:
            return 0.0

    left_vis = min(vis(left_shoulder), vis(left_elbow), vis(left_wrist), vis(left_hip)) if left_shoulder and left_elbow and left_wrist and left_hip else 0
    right_vis = min(vis(right_shoulder), vis(right_elbow), vis(right_wrist), vis(right_hip)) if right_shoulder and right_elbow and right_wrist and right_hip else 0

    use_side = "left" if left_vis >= right_vis else "right"

    if use_side == "left":
        shoulder, elbow, wrist, hip = left_shoulder, left_elbow, left_wrist, left_hip
    else:
        shoulder, elbow, wrist, hip = right_shoulder, right_elbow, right_wrist, right_hip

    if not (shoulder and elbow and wrist and hip):
        return {
            "exercise": "pushup",
            "success": False,
            "error": "No hay puntos suficientes para evaluar push-up"
        }

    # Ángulo de codo (shoulder - elbow - wrist)
    elbow_ang = angle(shoulder, elbow, wrist)

    # Inclinación torso (shoulder - hip)
    torso_ang = torso_inclination(shoulder, hip)

    # Heurísticas (ajustables)
    down_threshold = 95.0   # cuando el ángulo del codo es menor que esto consideramos DOWN
    up_threshold = 160.0    # cuando es mayor consideramos UP
    torso_threshold = 25.0  # si torso_ang > esto => torso inclinado (malo)

    is_down = elbow_ang < down_threshold
    is_up = elbow_ang > up_threshold

    errors = []
    if torso_ang > torso_threshold:
        errors.append("Mantén el torso recto: evita que las caderas se levanten.")

    # Score simple
    score = 100
    if torso_ang > torso_threshold:
        score -= 30
    if elbow_ang > 140 and elbow_ang < 160:
        # medio rango -> penaliza ligeramente
        score -= 10

    score = max(0, score)

    result = {
        "exercise": "pushup",
        "success": True,
        "score": score,
        "metrics": {
            "elbow_angle": float(round(elbow_ang,2)),
            "torso_angle": float(round(torso_ang,2))
        },
        "is_down": bool(is_down),
        "is_up": bool(is_up),
        "errors": errors
    }

    return result
