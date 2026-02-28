import requests

def send_vitals(data):
    requests.post("http://localhost:8000/triage", json=data)
