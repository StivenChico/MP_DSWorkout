# app/schemas/frame.py
from pydantic import BaseModel
from typing import Optional

class FrameInput(BaseModel):
    exercise: str
    frame_base64: str
    session_id: Optional[str] = None