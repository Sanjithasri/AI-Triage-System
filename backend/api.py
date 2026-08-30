# backend/api.py
from fastapi import APIRouter

router = APIRouter()

@router.post("/vitals")
def receive_vitals(data: dict):
    return {"message": "Vitals received", "data": data}

@router.post("/triage")
def receive_triage(data: dict):
    return {"message": "Triage vitals received", "data": data}