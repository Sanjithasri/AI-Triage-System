import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="AI Vitals Monitor - Zenith", layout="wide")

st.title("🩺 AI-Based Patient Vitals & Risk Analysis")
st.caption("Real-time clinical vitals evaluation and automated emergency risk scoring.")

# Get Active Patient Info
if "current_patient" in st.session_state and st.session_state.current_patient:
    patient = st.session_state.current_patient
    patient_name = patient.get("name", "N/A")
    patient_id = patient.get("patient_id", "N/A")
    age = patient.get("age", "N/A")
    gender = patient.get("gender", "N/A")
    phone = patient.get("phone", "N/A")
else:
    patient_name = st.session_state.get("patient_name", "Alex Pandian (Demo)")
    patient_id = st.session_state.get("patient_id", "P001")
    age = st.session_state.get("patient_age", 68)
    gender = st.session_state.get("patient_gender", "Male")
    phone = st.session_state.get("patient_phone", "+91 98765 43210")

st.subheader("👤 Selected Patient Profile")
c1, c2, c3, c4 = st.columns(4)
c1.markdown(f"**Name:** {patient_name}")
c2.markdown(f"**ID:** `{patient_id}`")
c3.markdown(f"**Age / Gender:** {age} yrs / {gender}")
c4.markdown(f"**Phone:** {phone}")

st.divider()

# Input Mode Tabs
tab_manual, tab_iot = st.tabs(["📝 Manual Vitals Entry", "📡 Live IoT Wearable Stream"])

with tab_manual:
    with st.form("vitals_input_form"):
        col_v1, col_v2, col_v3 = st.columns(3)
        with col_v1:
            hr = st.number_input("Heart Rate (bpm)", min_value=30, max_value=220, value=118)
            spo2 = st.number_input("SpO₂ Oxygen Saturation (%)", min_value=50, max_value=100, value=88)
        with col_v2:
            temp = st.number_input("Temperature (°F)", min_value=90.0, max_value=110.0, value=101.5)
            resp = st.number_input("Respiratory Rate (breaths/min)", min_value=8, max_value=60, value=26)
        with col_v3:
            sys_bp = st.number_input("Systolic BP (mmHg)", min_value=60, max_value=240, value=155)
            dia_bp = st.number_input("Diastolic BP (mmHg)", min_value=40, max_value=150, value=95)
        
        calc_manual = st.form_submit_button("Run AI Risk Scoring Algorithm ⚡", use_container_width=True)

with tab_iot:
    st.write("Simulate real-time Bluetooth / IoT sensor transmission from patient's smart band.")
    if st.button("🎲 Generate Live Stream Vitals Batch"):
        hr = np.random.randint(65, 145)
        spo2 = np.random.randint(84, 100)
        temp = round(float(np.random.uniform(97.2, 103.5)), 1)
        resp = np.random.randint(14, 34)
        sys_bp = np.random.randint(90, 175)
        dia_bp = np.random.randint(60, 110)
        st.session_state.active_vitals = {
            "HeartRate": hr, "SpO2": spo2, "Temperature": temp,
            "RespRate": resp, "SystolicBP": sys_bp, "DiastolicBP": dia_bp
        }
        st.success("📡 New IoT vitals packet received!")

if "active_vitals" not in st.session_state or 'calc_manual' in locals() and calc_manual:
    st.session_state.active_vitals = {
        "HeartRate": hr if 'hr' in locals() else 118,
        "SpO2": spo2 if 'spo2' in locals() else 88,
        "Temperature": temp if 'temp' in locals() else 101.5,
        "RespRate": resp if 'resp' in locals() else 26,
        "SystolicBP": sys_bp if 'sys_bp' in locals() else 155,
        "DiastolicBP": dia_bp if 'dia_bp' in locals() else 95
    }

v = st.session_state.active_vitals

st.subheader("📊 Live Vital Signs Display")
m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("❤️ Heart Rate", f"{v['HeartRate']} bpm", delta="High" if v['HeartRate'] > 100 else "Normal")
m2.metric("🫁 SpO₂ Saturation", f"{v['SpO2']}%", delta="Critical Dip" if v['SpO2'] < 90 else "Normal", delta_color="inverse" if v['SpO2'] < 90 else "normal")
m3.metric("🌡 Body Temp", f"{v['Temperature']} °F", delta="Fever" if v['Temperature'] > 100.4 else "Normal")
m4.metric("🩸 Blood Pressure", f"{v['SystolicBP']}/{v['DiastolicBP']}")
m5.metric("🫁 Resp Rate", f"{v['RespRate']} /min")

st.divider()

# Risk Logic Engine via AI Engine Inference Pipeline
try:
    from ai_engine.inference import triage_patient
    triage_res = triage_patient(v)
    condition = triage_res.condition
    if condition == "CRITICAL":
        condition = "Critical"
    elif condition == "MODERATE":
        condition = "Moderate Risk"
    elif condition == "NON-URGENT":
        condition = "Stable"
    score = triage_res.risk_score
    reasons = triage_res.reasons
except Exception as e:
    # Fallback to local clinical risk calculation if import fails
    def calculate_clinical_risk(v):
        score = 0
        reasons = []

        if v["SpO2"] < 90:
            score += 40
            reasons.append("Severe Hypoxia (SpO₂ < 90%) - Requires immediate O2 support")
        elif v["SpO2"] < 95:
            score += 15
            reasons.append("Mild Hypoxia (SpO₂ 90-94%)")

        if v["HeartRate"] > 120:
            score += 25
            reasons.append("Severe Tachycardia (HR > 120 bpm)")
        elif v["HeartRate"] > 100:
            score += 10
            reasons.append("Moderate Tachycardia (HR > 100 bpm)")

        if v["SystolicBP"] > 160 or v["SystolicBP"] < 90:
            score += 25
            reasons.append("Hypertensive Crisis or Hypotension (Systolic BP abnormal)")
        elif v["SystolicBP"] > 140:
            score += 10
            reasons.append("Stage 1 Hypertension (Systolic BP > 140)")

        if v["Temperature"] > 101.5:
            score += 15
            reasons.append("High Fever / Potential Hyperthermia (> 101.5°F)")

        if v["RespRate"] > 24:
            score += 15
            reasons.append("Tachypnea / Rapid Breathing (> 24 breaths/min)")

        score = min(score, 100)

        if score >= 50 or v["SpO2"] < 90:
            condition = "Critical"
        elif score >= 25:
            condition = "Moderate Risk"
        else:
            condition = "Stable"

        return score, condition, reasons

    score, condition, reasons = calculate_clinical_risk(v)


st.subheader("🧠 AI Risk Scoring & Clinical Classification")

col_r1, col_r2 = st.columns([1, 2])
with col_r1:
    st.metric("AI Emergency Risk Score", f"{score} / 100")
    if condition == "Critical":
        st.error("🔴 **CONDITION: CRITICAL (Priority 1)**")
    elif condition == "Moderate Risk":
        st.warning("🟡 **CONDITION: MODERATE RISK (Priority 2)**")
    else:
        st.success("🟢 **CONDITION: STABLE (Priority 3)**")

with col_r2:
    st.write("#### Clinical Risk Drivers Identified:")
    if reasons:
        for r in reasons:
            st.write(f"• ⚠️ {r}")
    else:
        st.write("✅ All vital parameters are within expected clinical limits.")

st.divider()

# Dispatch to Nurse Approval
if st.button("➜ Send Patient to Nurse Approval & Emergency Queue", use_container_width=True):
    ai_result = {
        "patient_name": patient_name,
        "patient_id": patient_id,
        "age": age,
        "gender": gender,
        "phone": phone,
        "risk_score": score,
        "condition": condition,
        "reasons": reasons,
        "vitals": v
    }
    st.session_state.ai_result = ai_result
    
    # Auto append to queue if not present
    if "case_history" not in st.session_state:
        st.session_state.case_history = []
    
    st.session_state.case_history.append({
        "Patient Name": patient_name,
        "Patient ID": patient_id,
        "Doctor": "Unassigned (Pending Nurse Review)",
        "Risk Score": score,
        "Condition": condition,
        "Risk Reasons": ", ".join(reasons) if reasons else "Normal"
    })
    
    st.success("✅ Case successfully dispatched to Nurse Approval Queue!")
    st.switch_page("pages/4_Nurse_Approval.py")