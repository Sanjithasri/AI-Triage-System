import streamlit as st
import pandas as pd
import sys
import os

# Include backend in python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

try:
    from backend.sms_service import send_sms
    SMS_AVAILABLE = True
except Exception:
    SMS_AVAILABLE = False

st.set_page_config(page_title="Nurse Approval - Zenith", layout="wide")

st.title("👩‍⚕️ Nurse Approval & Doctor Allocation Queue")
st.caption("Review clinical AI risk assessments, validate doctor assignments, and dispatch patient notifications.")

# Initialize session queue
if "case_history" not in st.session_state or not st.session_state.case_history:
    st.session_state.case_history = [
        {
            "Patient Name": "Ramesh Kumar",
            "Patient ID": "P003",
            "Doctor": "Dr. Rajesh Kumar – Critical Care Specialist",
            "Risk Score": 75,
            "Condition": "Critical",
            "Risk Reasons": "Low Oxygen Saturation (SpO₂ < 90%), High Heart Rate"
        },
        {
            "Patient Name": "Alex Pandian",
            "Patient ID": "P001",
            "Doctor": "Dr. Arjun Narayanan – Emergency Specialist",
            "Risk Score": 45,
            "Condition": "Moderate Risk",
            "Risk Reasons": "Hypertension & Tachycardia"
        },
        {
            "Patient Name": "Priya Sharma",
            "Patient ID": "P002",
            "Doctor": "Dr. Meena Krishnan – General Medicine",
            "Risk Score": 20,
            "Condition": "Stable",
            "Risk Reasons": "Slight Fever"
        }
    ]

# Doctor Pool Registry
doctors = {
    "General": "Dr. Meena Krishnan – General Medicine",
    "Emergency": "Dr. Arjun Narayanan – Emergency Specialist",
    "ICU": "Dr. Rajesh Kumar – Critical Care Specialist",
}

# Current AI Case to Review
if "ai_result" in st.session_state:
    data = st.session_state.ai_result
    patient_name = data.get("patient_name", "Alex Pandian")
    patient_id = data.get("patient_id", "P001")
    age = data.get("age", 68)
    gender = data.get("gender", "Male")
    phone = data.get("phone", "+91 98765 43210")
    risk_score = data.get("risk_score", 45)
    condition = data.get("condition", "Moderate Risk")
    risk_reasons = data.get("reasons", ["Elevated BP"])
else:
    patient_name = "Alex Pandian"
    patient_id = "P001"
    age = 68
    gender = "Male"
    phone = "+91 98765 43210"
    risk_score = 45
    condition = "Moderate Risk"
    risk_reasons = ["Hypertension & Tachycardia"]

# Automatic Allocation Rule
if risk_score >= 60:
    auto_doctor = doctors["ICU"]
elif risk_score >= 30:
    auto_doctor = doctors["Emergency"]
else:
    auto_doctor = doctors["General"]

st.subheader("📋 Patient Pending Approval")

c1, c2 = st.columns(2)
with c1:
    st.markdown(f"**Patient Name:** {patient_name}")
    st.markdown(f"**Patient ID:** `{patient_id}`")
    st.markdown(f"**Age / Gender:** {age} / {gender}")
    st.markdown(f"**Contact Phone:** {phone}")

with c2:
    st.metric("AI Risk Score", f"{risk_score} / 100")
    if condition == "Critical":
        st.error(f"**Condition:** {condition}")
    elif condition == "Moderate Risk":
        st.warning(f"**Condition:** {condition}")
    else:
        st.success(f"**Condition:** {condition}")

st.markdown("#### Risk Reasons:")
for r in risk_reasons:
    st.write(f"• {r}")

st.divider()

st.subheader("👨‍⚕️ Doctor Allocation & Final Nurse Decision")
st.info(f"💡 **AI Recommendation:** Auto-assigned to **{auto_doctor}** based on risk severity.")

decision = st.radio("Nurse Action Options:", ["Approve Recommended Allocation", "Override Doctor Assignment"])

final_doctor = auto_doctor
if decision == "Override Doctor Assignment":
    final_doctor = st.selectbox("Select Alternate Specialist", list(doctors.values()))

remarks = st.text_area("Clinical Remarks / Special Instructions", placeholder="Add nursing notes or priority flags...")

if st.button("Submit Final Decision & Send SMS Notification 📩", use_container_width=True):
    # Add to case queue
    new_case = {
        "Patient Name": patient_name,
        "Patient ID": patient_id,
        "Doctor": final_doctor,
        "Risk Score": risk_score,
        "Condition": condition,
        "Risk Reasons": ", ".join(risk_reasons) if risk_reasons else "Normal"
    }
    st.session_state.case_history.append(new_case)
    
    st.success(f"✅ Case Approved! Patient **{patient_name}** assigned to **{final_doctor}**.")
    
    # SMS Trigger
    if phone:
        msg = f"Hello {patient_name}, your triage case is approved. Assigned Doctor: {final_doctor}. Condition: {condition}. Score: {risk_score}. AI Triage System"
        try:
            if SMS_AVAILABLE:
                sid = send_sms(phone, msg)
                st.success(f"📩 Real Twilio SMS sent! SID: `{sid}`")
            else:
                st.info(f"📲 SMS Dispatch Simulated to {phone}: '{msg}'")
        except Exception as e:
            st.info(f"📲 SMS Notification Simulated to {phone}: '{msg}'")

st.divider()

# Risk-Based Priority Queue Table
st.subheader("📋 Allocated Patients List (Sorted by Emergency Priority)")
df_queue = pd.DataFrame(st.session_state.case_history)
df_queue = df_queue.sort_values(by="Risk Score", ascending=False).reset_index(drop=True)
df_queue["Priority Rank"] = df_queue.index + 1

st.dataframe(df_queue, use_container_width=True)
