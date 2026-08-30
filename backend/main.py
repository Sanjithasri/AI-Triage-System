# backend/main.py
from fastapi import FastAPI
from backend.api import router

app = FastAPI(title="Zenith AI Triage API")

app.include_router(router)

@app.get("/")
def root():
    return {"status": "AI Triage Backend Running"}