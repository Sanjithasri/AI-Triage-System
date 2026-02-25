import streamlit as st
import random

st.header("📊 AI Vitals Analysis")

# Ensure storage exists
if "triage_batches" not in st.session_state:
    st.session_state.triage_batches = []

if "current_batch" not in st.session_state:
    st.session_state.current_batch = []

# Ensure patient registered
if (
    "current_patient" not in st.session_state
    or st.session_state.current_patient is None
):
    st.warning("Please register patient first.")
    st.stop()

# Generate vitals once
if (
    "current_vitals" not in st.session_state
    or st.session_state.current_vitals is None
):
    st.session_state.current_vitals = {
        "heart_rate": random.randint(70, 150),
        "spo2": random.randint(82, 99),
        "temperature": round(random.uniform(36.5, 40.0), 1),
        "bp_systolic": random.randint(110, 190),
    }

# Merge safely
patient = {
    **st.session_state.current_patient,
    **st.session_state.current_vitals
}

st.subheader("Live Sensor Readings")
st.json(patient)

# -------- Risk Calculation --------
risk_score = 0
reasons = []

if patient["spo2"] < 90:
    risk_score += 3
    reasons.append("Low SpO₂")

if patient["heart_rate"] > 120:
    risk_score += 2
    reasons.append("High Heart Rate")

if patient["temperature"] > 38:
    risk_score += 1
    reasons.append("High Fever")

if patient["bp_systolic"] > 160:
    risk_score += 2
    reasons.append("High Blood Pressure")

if risk_score >= 5:
    condition = "CRITICAL"
elif risk_score >= 3:
    condition = "MODERATE"
else:
    condition = "STABLE"

st.subheader(f"Condition: {condition}")
st.write("Reason:", ", ".join(reasons) if reasons else "Normal")
st.write("Risk Score:", risk_score)

# -------- Send to Nurse --------
if st.button("Send to Nurse Approval"):

    # 🔥 GUARANTEE fields exist BEFORE storing
    patient["risk_score"] = risk_score
    patient["condition"] = condition

    # Add to current batch
    st.session_state.current_batch.append(patient)

    # Reorder only within current batch
    st.session_state.current_batch = sorted(
        st.session_state.current_batch,
        key=lambda x: x["risk_score"],
        reverse=True
    )

    # Lock batch if size 5
    if len(st.session_state.current_batch) == 5:
        st.session_state.triage_batches.append(
            st.session_state.current_batch.copy()
        )
        st.session_state.current_batch = []

    # Clear
    st.session_state.current_patient = None
    st.session_state.current_vitals = None

    st.success("Patient added to triage batch.")