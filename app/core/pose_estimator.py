# app/core/pose_estimator.py
import mediapipe as mp
import numpy as np
import base64
import cv2

class PoseEstimator:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

    def decode_base64(self, base64_string):
        # acepta con o sin header
        if "," in base64_string:
            base64_string = base64_string.split(",", 1)[1]
        img_data = base64.b64decode(base64_string)
        np_arr = np.frombuffer(img_data, np.uint8)
        return cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    def process_frame(self, frame_base64: str):
        image = self.decode_base64(frame_base64)
        if image is None:
            return {"success": False, "error": "Imagen inválida"}

        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = self.pose.process(rgb)

        if not results.pose_landmarks:
            return {"success": False, "error": "No pose detected"}

        landmarks = {}
        for idx, lm in enumerate(results.pose_landmarks.landmark):
            landmarks[idx] = (float(lm.x), float(lm.y), float(lm.z), float(lm.visibility))

        return {"success": True, "landmarks": landmarks}
