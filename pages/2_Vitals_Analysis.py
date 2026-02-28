import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="AI Triage - Vitals Monitor", layout="wide")

st.title("🩺 AI-Based Patient Vitals Monitoring System")

# -------------------------------------------------
# Get Patient Info
# -------------------------------------------------
patient_name = st.session_state.get("patient_name", "Not Registered")
patient_id = st.session_state.get("patient_id", "N/A")
age = st.session_state.get("patient_age", "N/A")
gender = st.session_state.get("patient_gender", "N/A")
phone = st.session_state.get("patient_phone", "N/A")

st.subheader("👤 Patient Information")

colp1, colp2 = st.columns(2)

with colp1:
    st.markdown(f"**Patient Name:** {patient_name}")
    st.markdown(f"**Age:** {age}")
    st.markdown(f"**Gender:** {gender}")

with colp2:
    st.markdown(f"**Patient ID:** {patient_id}")
    st.markdown(f"**Phone:** {phone}")

st.divider()

# -------------------------------------------------
# Initialize Data
# -------------------------------------------------
if "vitals_data" not in st.session_state:
    st.session_state.vitals_data = pd.DataFrame()

# -------------------------------------------------
# Generate Vitals
# -------------------------------------------------
def generate_vitals():
    return {
        "HeartRate": np.random.randint(60, 140),
        "SpO2": np.random.randint(85, 100),
        "Temperature": round(np.random.uniform(97, 103), 1),
        "SystolicBP": np.random.randint(85, 150),
        "DiastolicBP": np.random.randint(55, 100)
    }

# -------------------------------------------------
# Risk Logic
# -------------------------------------------------
def calculate_risk(v):
    score = 0
    reasons = []

    if v["HeartRate"] > 120:
        score += 2
        reasons.append("High Heart Rate (Tachycardia > 120 bpm)")

    if v["SpO2"] < 90:
        score += 3
        reasons.append("Low Oxygen Saturation (SpO₂ < 90%)")

    if v["Temperature"] > 101:
        score += 1
        reasons.append("High Fever (> 101°F)")

    if v["SystolicBP"] < 90:
        score += 3
        reasons.append("Low Blood Pressure (Hypotension)")

    return score, reasons

# -------------------------------------------------
# Generate Button
# -------------------------------------------------
if st.button("Generate New Vitals"):

    new_vitals = generate_vitals()
    risk_score, reasons = calculate_risk(new_vitals)

    st.session_state.latest_vitals = new_vitals
    st.session_state.risk_score = risk_score
    st.session_state.reasons = reasons

# -------------------------------------------------
# Display Latest Vitals in Numbers
# -------------------------------------------------
if "latest_vitals" in st.session_state:

    v = st.session_state.latest_vitals
    score = st.session_state.risk_score
    reasons = st.session_state.reasons

    st.subheader("📊 Current Vitals")

    col1, col2, col3 = st.columns(3)

    col1.metric("❤️ Heart Rate (bpm)", v["HeartRate"])
    col2.metric("🫁 SpO₂ (%)", v["SpO2"])
    col3.metric("🌡 Temperature (°F)", v["Temperature"])

    col4, col5 = st.columns(2)

    col4.metric("🩸 Systolic BP", v["SystolicBP"])
    col5.metric("🩸 Diastolic BP", v["DiastolicBP"])

    st.divider()

    # ------------------------------
    # Risk Assessment
    # ------------------------------
    if score <= 2:
        condition = "Stable"
    elif 3 <= score <= 5:
        condition = "Moderate Risk"
    else:
        condition = "Critical"

    st.subheader("📊 AI Risk Assessment")

    colr1, colr2 = st.columns(2)
    colr1.metric("Risk Score", score)
    colr2.markdown(f"**Condition:** {condition}")

    st.subheader("🧠 Reason for Risk Score")

    if reasons:
        for r in reasons:
            st.write(f"• {r}")
    else:
        st.write("Vitals are within normal clinical limits.")

    st.divider()

    # ------------------------------
    # Send to Nurse
    # ------------------------------
    if st.button("➜ Send to Nurse Approval"):

        st.session_state.ai_result = {
            "patient_name": patient_name,
            "patient_id": patient_id,
            "age": age,
            "gender": gender,
            "phone": phone,
            "risk_score": score,
            "condition": condition,
            "reasons": reasons
        }

        st.switch_page("pages/3_Nurse_Approval.py")