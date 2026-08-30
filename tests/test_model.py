import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from ai_engine.feature_engineering import extract_features
from ai_engine.inference import triage_patient


def test_features():
    vitals = {
        "heart_rate": 80,
        "systolic_bp": 110,
        "spo2": 97,
        "temperature": 36.8
    }
    features = extract_features(vitals)
    assert len(features) == 4


def test_triage_inference():
    normal_vitals = {"heart_rate": 72, "sys_bp": 120, "spo2": 98, "temperature": 36.6}
    res_normal = triage_patient(normal_vitals)
    assert res_normal.condition in ["NON-URGENT", "Stable"]

    critical_vitals = {"heart_rate": 135, "sys_bp": 185, "spo2": 85, "temperature": 39.5}
    res_critical = triage_patient(critical_vitals)
    assert res_critical.condition == "CRITICAL"

