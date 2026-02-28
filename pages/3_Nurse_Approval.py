import streamlit as st
import pandas as pd
import sys
import os

# Fix backend import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.sms_service import send_sms

st.set_page_config(page_title="Nurse Approval", layout="wide")

st.title("👩‍⚕️ Nurse Approval & Doctor Allocation")

# -------------------------------------------------
# Check if AI Data Exists
# -------------------------------------------------
if "ai_result" not in st.session_state:
    st.warning("⚠ No patient data available.")
    st.stop()

data = st.session_state.ai_result

patient_name = data.get("patient_name", "N/A")
patient_id = data.get("patient_id", "N/A")
age = data.get("age", "N/A")
gender = data.get("gender", "N/A")
phone = data.get("phone", "")
risk_score = data.get("risk_score", 0)
condition = data.get("condition", "N/A")
risk_reasons = data.get("reasons", [])

# -------------------------------------------------
# Doctor Pool
# -------------------------------------------------
doctors = {
    "General": "Dr. Meena Krishnan – General Medicine",
    "Emergency": "Dr. Arjun Narayanan – Emergency Specialist",
    "ICU": "Dr. Rajesh Kumar – Critical Care Specialist",
}

# Automatic Allocation
if risk_score <= 2:
    doctor_name = doctors["General"]
elif 3 <= risk_score <= 5:
    doctor_name = doctors["Emergency"]
else:
    doctor_name = doctors["ICU"]

# -------------------------------------------------
# Patient Details
# -------------------------------------------------
st.subheader("📋 Patient Details")

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"**Patient Name:** {patient_name}")
    st.markdown(f"**Age:** {age}")
    st.markdown(f"**Gender:** {gender}")

with col2:
    st.markdown(f"**Patient ID:** {patient_id}")
    st.markdown(f"**Phone:** {phone}")

st.divider()

# -------------------------------------------------
# AI Risk Assessment
# -------------------------------------------------
st.subheader("📊 AI Risk Assessment")

col3, col4 = st.columns(2)

col3.metric("Risk Score", risk_score)
col4.markdown(f"**Condition:** {condition}")

st.subheader("🧠 Risk Reasons")

if risk_reasons:
    for r in risk_reasons:
        st.write(f"• {r}")
else:
    st.write("Vitals are within normal clinical limits.")

st.divider()

# -------------------------------------------------
# Doctor Allocation
# -------------------------------------------------
st.subheader("👨‍⚕️ Doctor Allocation")

st.success(f"Doctor Allotted: {doctor_name}")
st.info(f"Patient **{patient_name}** assigned to **{doctor_name}**")

st.divider()

# -------------------------------------------------
# Initialize Case History
# -------------------------------------------------
if "case_history" not in st.session_state:
    st.session_state.case_history = []

# -------------------------------------------------
# Nurse Decision
# -------------------------------------------------
decision = st.radio(
    "Select Final Action:",
    ["Approve AI & Doctor Allocation", "Override Allocation"]
)

if decision == "Override Allocation":
    doctor_name = st.selectbox(
        "Select Alternate Doctor",
        list(doctors.values())
    )

remarks = st.text_area("Clinical Remarks")

# -------------------------------------------------
# Submit Decision
# -------------------------------------------------
if st.button("Submit Final Decision"):

    # Add to queue
    st.session_state.case_history.append({
        "Patient Name": patient_name,
        "Patient ID": patient_id,
        "Doctor": doctor_name,
        "Risk Score": risk_score,
        "Condition": condition,
        "Risk Reasons": ", ".join(risk_reasons) if risk_reasons else "Normal"
    })

    st.success(f"✅ Case Assigned to {doctor_name}")

    # -------------------------------------------------
    # SEND SMS TO PATIENT
    # -------------------------------------------------
    if phone and phone.startswith("+"):

        message = f"""
Hello {patient_name},

Your case has been approved.

Doctor Assigned: {doctor_name}
Condition: {condition}
Risk Score: {risk_score}

Please visit hospital when your token is called.

AI Triage System
"""

        try:
            sid = send_sms(phone, message)
            st.success("📩 SMS successfully sent.")
            st.info(f"Message SID: {sid}")

        except Exception as e:
            st.error("⚠ SMS sending failed.")
            st.write(str(e))

    else:
        st.warning("⚠ Invalid or missing phone number. Use +91XXXXXXXXXX format.")

st.divider()

# -------------------------------------------------
# Display Risk-Based Queue (Batch of 5)
# -------------------------------------------------
if st.session_state.case_history:

    st.subheader("📋 Allocated Patients List (Risk-Based Queue)")

    df = pd.DataFrame(st.session_state.case_history)

    df = df.sort_values(by="Risk Score", ascending=False).reset_index(drop=True)

    df["Batch"] = (df.index // 5) + 1
    df["Batch"] = df["Batch"].apply(lambda x: f"Batch {x}")

    st.dataframe(df, use_container_width=True)