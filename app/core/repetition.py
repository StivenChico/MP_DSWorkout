# app/core/repetition.py
from enum import Enum
import time

class Phase(Enum):
    UP = "up"
    DOWN = "down"
    UNKNOWN = "unknown"

class RepetitionTracker:
    """
    Tracker simple por sesión:
    - detecta cambios de fase (down -> up) para contar repeticiones
    - aplica un debounce temporal mínimo para evitar rebotes
    - guarda history simple (último timestamp, fase actual, count)
    """

    def __init__(self, min_interval_s=0.4):
        self.phase = Phase.UNKNOWN
        self.count = 0
        self.last_transition_ts = 0.0
        self.min_interval_s = min_interval_s
        self.last_metric = None  # para referencias (p.ej. min angle)

    def update(self, metric_down: bool, metric_value: float = None, ts: float = None):
        """
        metric_down: bool que indica si estamos en fase 'down' (p.ej. rodilla menor a umbral o codo < umbral)
        metric_value: valor numérico auxiliar (p.ej. ángulo)
        ts: timestamp actual (opcional)
        Retorna: dict { phase, count, event (bool si acabó una repetición), info... }
        """
        now = ts if ts is not None else time.time()
        event = False

        # Inicializamos fase si UNKNOWN
        if self.phase == Phase.UNKNOWN:
            self.phase = Phase.DOWN if metric_down else Phase.UP
            self.last_transition_ts = now
            self.last_metric = metric_value
            return {"phase": self.phase.value, "count": self.count, "event": False}

        # Si estamos DOWN y metric_down == False => transición a UP
        if self.phase == Phase.DOWN and not metric_down:
            # debounce temporal
            if now - self.last_transition_ts >= self.min_interval_s:
                self.phase = Phase.UP
                self.last_transition_ts = now
                # cuando subimos desde DOWN -> contamos 1 repetición completada
                self.count += 1
                event = True

        # Si estamos UP and metric_down == True => transición a DOWN
        elif self.phase == Phase.UP and metric_down:
            if now - self.last_transition_ts >= self.min_interval_s:
                self.phase = Phase.DOWN
                self.last_transition_ts = now

        self.last_metric = metric_value
        return {
            "phase": self.phase.value,
            "count": self.count,
            "event": event,
            "last_metric": self.last_metric
        }

    def reset(self):
        self.phase = Phase.UNKNOWN
        self.count = 0
        self.last_transition_ts = 0.0
        self.last_metric = None
