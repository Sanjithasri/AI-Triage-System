# backend/schemas.py
from pydantic import BaseModel

class Vitals(BaseModel):
    sys_bp: int
    dia_bp: int
    spo2: int
    heart_rate: int
    temperature: float