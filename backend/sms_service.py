import streamlit as st
from backend.sms_service import send_sms

st.title("👩‍⚕️ Nurse Approval Panel")

if "current_patient" not in st.session_state:
    st.error("No patient found")
    st.stop()

p = st.session_state.current_patient

st.info(f"Patient: {p['name']}")
st.info(f"Token Number: {p['token']}")
st.info(f"Condition: {p['condition']}")
st.info(f"Severity Score: {p['severity']}")

if st.button("Approve Patient"):
    st.success("Patient Approved")

    try:
        send_sms(
            p["phone"],
            f"Doctor visit confirmed. Token: {p['token']}"
        )
        st.success("SMS sent")
    except:
        st.info("Demo mode: SMS not sent")

if st.button("Back to Registration"):
    st.switch_page("pages/1_Patient_Registration.py")