# app/core/exercise_router.py
from fastapi import APIRouter, HTTPException
from app.schemas.frame import FrameInput
from app.core.pose_estimator import PoseEstimator
from app.exercises.squat import analyze_squat
from app.exercises.pushup import analyze_pushup
from app.core.repetition import RepetitionTracker

router = APIRouter()
pose_estimator = PoseEstimator()

# TRACKERS en memoria: { session_id: RepetitionTracker() }
# Nota: para producción usar Redis u otro almacenamiento compartido.
TRACKERS = {}

def get_tracker(session_id: str):
    if session_id not in TRACKERS:
        TRACKERS[session_id] = RepetitionTracker()
    return TRACKERS[session_id]

@router.post("/analyze")
def analyze_frame(data: FrameInput):
    """
    Body:
    {
      "exercise": "squat" | "pushup",
      "frame_base64": "data:image/jpeg;base64,...." or raw base64,
      "session_id": "optional string"
    }
    """
    if not data.exercise:
        raise HTTPException(status_code=400, detail="exercise is required")

    frame_b64 = data.frame_base64
    if "," in frame_b64:
        frame_b64 = frame_b64.split(",", 1)[1]

    pose_result = pose_estimator.process_frame(frame_b64)
    if not pose_result or not pose_result.get("landmarks"):
        raise HTTPException(status_code=400, detail="No se detectó pose en la imagen")

    landmarks = pose_result["landmarks"]

    ex = data.exercise.lower()
    if ex == "squat":
        analysis = analyze_squat(landmarks)
        # definimos metric_down según profundidad: usar min_knee_angle < 80
        metric_down = analysis.get("depth_ok", False) == True  # depth_ok True = deep -> consider as reached down
        metric_value = analysis.get("metrics", {}).get("min_knee_angle")
    elif ex == "pushup":
        analysis = analyze_pushup(landmarks)
        # metric_down = is_down
        metric_down = analysis.get("is_down", False)
        metric_value = analysis.get("metrics", {}).get("elbow_angle")
    else:
        raise HTTPException(status_code=400, detail="Ejercicio no soportado aún")

    # Manejo de repetición si se suministra session_id
    session_id = getattr(data, "session_id", None)
    rep_info = None
    if session_id:
        tracker = get_tracker(session_id)
        rep_info = tracker.update(metric_down=metric_down, metric_value=metric_value)
    else:
        # si no hay session_id devolvemos solo info básica de fase estimada
        rep_info = {
            "phase_estimate": "down" if metric_down else "up",
            "metric_value": metric_value
        }

    return {
        "analysis": analysis,
        "repetition": rep_info
    }
