import os
import joblib
import numpy as np
import pandas as pd


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.normpath(os.path.join(BASE_DIR, "..", "models", "triage_model.pkl"))
SCALER_PATH = os.path.normpath(os.path.join(BASE_DIR, "..", "models", "scaler.pkl"))

_model = None
_scaler = None

def load_ml_artifacts():
    global _model, _scaler
    if _model is None and os.path.exists(MODEL_PATH):
        try:
            _model = joblib.load(MODEL_PATH)
        except Exception as e:
            print(f"[ai_engine] Could not load ML model: {e}")
    if _scaler is None and os.path.exists(SCALER_PATH):
        try:
            _scaler = joblib.load(SCALER_PATH)
        except Exception as e:
            print(f"[ai_engine] Could not load Scaler: {e}")

class TriageResult(tuple):
    def __new__(cls, condition, score, reasons, ml_pred=None):
        return super(TriageResult, cls).__new__(cls, (condition, score, reasons))

    def __init__(self, condition, score, reasons, ml_pred=None):
        self.condition = condition
        self.risk_score = score
        self.reasons = reasons
        self.ml_pred = ml_pred
        if condition in ["CRITICAL", "Critical"]:
            self.priority = 1
            self.priority_label = "Priority 1 - Critical Emergency"
        elif condition in ["MODERATE", "Moderate Risk"]:
            self.priority = 2
            self.priority_label = "Priority 2 - Moderate Risk"
        else:
            self.priority = 3
            self.priority_label = "Priority 3 - Non-Urgent / Stable"

    def __getitem__(self, item):
        if isinstance(item, str):
            if item == "condition": return self.condition
            if item == "risk_score": return self.risk_score
            if item == "reasons": return self.reasons
            if item == "priority": return self.priority
            if item == "priority_label": return self.priority_label
            if item == "ml_pred": return self.ml_pred
            raise KeyError(item)
        return super().__getitem__(item)

    def get(self, item, default=None):
        try:
            return self[item]
        except KeyError:
            return default


def triage_patient(vitals):
    load_ml_artifacts()

    hr = vitals.get("heart_rate", vitals.get("HeartRate", 75))
    sys_bp = vitals.get("sys_bp", vitals.get("systolic_bp", vitals.get("SystolicBP", 120)))
    spo2 = vitals.get("spo2", vitals.get("SpO2", 98))
    temp = vitals.get("temperature", vitals.get("Temperature", 36.6))
    resp = vitals.get("resp_rate", vitals.get("RespRate", 16))

    temp_c = (temp - 32) * 5/9 if temp > 45 else temp

    ml_score = 0
    ml_class = 0
    if _model is not None and _scaler is not None:
        try:
            X_df = pd.DataFrame([[hr, sys_bp, spo2, temp_c]], columns=["heart_rate", "systolic_bp", "spo2", "temperature"])
            X_scaled = _scaler.transform(X_df)
            probabilities = _model.predict_proba(X_scaled)[0]
            ml_class = int(np.argmax(probabilities))
            if len(probabilities) == 3:
                ml_score = int(probabilities[1] * 40 + probabilities[2] * 100)
            else:
                ml_score = int(probabilities[-1] * 100)
        except Exception as e:
            print(f"[ai_engine] ML inference fallback: {e}")


    reasons = []
    rule_score = 0

    if spo2 < 90:
        rule_score += 40
        reasons.append("Severe Hypoxia (SpO₂ < 90%) - Immediate oxygen support required")
    elif spo2 < 95:
        rule_score += 15
        reasons.append("Mild Hypoxia (SpO₂ 90-94%)")

    if hr > 120:
        rule_score += 25
        reasons.append("Severe Tachycardia (HR > 120 bpm)")
    elif hr > 100:
        rule_score += 10
        reasons.append("Moderate Tachycardia (HR > 100 bpm)")

    if sys_bp > 160 or sys_bp < 90:
        rule_score += 25
        reasons.append("Hypertensive Crisis or Severe Hypotension (Systolic BP abnormal)")
    elif sys_bp > 140:
        rule_score += 10
        reasons.append("Stage 1 Hypertension (Systolic BP > 140)")

    if temp > 38.5 or temp > 101.3:
        rule_score += 15
        reasons.append("High Fever / Potential Hyperthermia (> 38.5°C / 101.3°F)")

    if resp > 24:
        rule_score += 15
        reasons.append("Tachypnea / Rapid Breathing (> 24 breaths/min)")

    final_score = max(ml_score, rule_score)
    final_score = min(final_score, 100)

    if spo2 < 90 or sys_bp > 180 or sys_bp < 90 or hr > 130 or temp > 39:
        condition = "CRITICAL"
        final_score = max(final_score, 60)
    elif final_score >= 50 or ml_class == 2:
        condition = "CRITICAL"
    elif final_score >= 25 or ml_class == 1:
        condition = "MODERATE"
    else:
        condition = "NON-URGENT"

    return TriageResult(condition, final_score, reasons, ml_pred={"class": ml_class, "ml_score": ml_score})