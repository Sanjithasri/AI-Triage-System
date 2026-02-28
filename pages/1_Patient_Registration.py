import streamlit as st

st.set_page_config(page_title="Patient Registration", layout="wide")

st.title("📝 Patient Registration")

# ----------------------------
# Input Fields
# ----------------------------
patient_name = st.text_input("Patient Name")
patient_id = st.text_input("Patient ID")
age = st.number_input("Age", min_value=1, max_value=120)
gender = st.selectbox("Gender", ["Male", "Female", "Other"])
phone = st.text_input("Phone Number")

# ----------------------------
# Register Button
# ----------------------------
if st.button("Register Patient"):

    if not patient_name or not patient_id or not phone:
        st.error("Please fill all required fields.")
    else:
        # Store in session state
        st.session_state.patient_name = patient_name
        st.session_state.patient_id = patient_id
        st.session_state.patient_age = age
        st.session_state.patient_gender = gender
        st.session_state.patient_phone = phone

        st.success("✅ Patient Registered Successfully")

        st.switch_page("pages/2_Vitals_Analysis.py")