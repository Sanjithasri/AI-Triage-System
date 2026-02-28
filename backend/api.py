# backend/api.py
from fastapi import APIRouter

router = APIRouter()

@router.post("/vitals")
def receive_vitals(data: dict):
    return {"message": "Vitals received", "data": data}