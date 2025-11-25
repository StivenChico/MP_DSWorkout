# app/core/utils.py
import numpy as np

def _safe_normalize(v):
    norm = np.linalg.norm(v)
    if norm == 0:
        return v
    return v / norm

def angle(a, b, c):
    """
    Ángulo ABC en grados (ángulo en el punto b formado por a-b-c).
    a, b, c: tuplas/listas/ndarray (x,y[,z])
    """
    a = np.array(a[:3], dtype=float)
    b = np.array(b[:3], dtype=float)
    c = np.array(c[:3], dtype=float)

    ba = a - b
    bc = c - b

    # normalizar y proteger contra errores numéricos
    ba_n = _safe_normalize(ba)
    bc_n = _safe_normalize(bc)
    cos_angle = np.dot(ba_n, bc_n)
    cos_angle = np.clip(cos_angle, -1.0, 1.0)
    ang = np.degrees(np.arccos(cos_angle))
    return float(round(ang, 2))


def distance(a, b):
    a = np.array(a[:3], dtype=float)
    b = np.array(b[:3], dtype=float)
    return float(np.linalg.norm(a - b))


def is_back_straight(shoulder, hip, knee, tolerance_deg=15):
    """
    Aproximación simple: calcula el ángulo shoulder-hip-knee.
    Si está cercano a 180 (línea recta vertical en la cámara) -> espalda recta.
    tolerance_deg: margen en grados.
    """
    ang = angle(shoulder, hip, knee)
    # Para un torso recto el ángulo será cercano a 180 (o 0 si la cámara está invertida),
    # tomamos la diferencia al 180.
    diff = abs(180.0 - ang)
    return diff < tolerance_deg, float(round(ang, 2))


def torso_inclination(shoulder, hip):
    """
    Devuelve la inclinación del torso como ángulo respecto a la vertical de la cámara.
    Calculamos el vector shoulder->hip y medimos su orientación respecto al eje Y (vertical de la imagen).
    Retorna ángulo en grados (0 = vertical perfecto).
    """
    s = np.array(shoulder[:3], dtype=float)
    h = np.array(hip[:3], dtype=float)
    v = h - s  # vector torso
    # Vector vertical hacia abajo en coordenadas de imagen (y aumenta hacia abajo)
    vertical = np.array([0.0, 1.0, 0.0])
    v_n = _safe_normalize(v)
    cosang = np.dot(v_n, vertical)
    cosang = np.clip(cosang, -1.0, 1.0)
    ang = np.degrees(np.arccos(cosang))
    return float(round(ang, 2))
