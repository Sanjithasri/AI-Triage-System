import streamlit as st

st.set_page_config(page_title="Patient Registration - Zenith AI", layout="wide")

st.title("📝 Patient Intake & Registration")
st.caption("Register new patients or load existing profiles for vital analysis and wearable tracking.")

# Session state initialization check
if "registered_patients" not in st.session_state:
    st.session_state.registered_patients = []

# Form layout
with st.form("patient_registration_form"):
    st.subheader("👤 Patient Demographics")
    c1, c2 = st.columns(2)
    with c1:
        patient_name = st.text_input("Patient Full Name", placeholder="e.g. Alex Pandian")
        patient_id = st.text_input("Patient ID / Medical Record No.", placeholder="e.g. P005")
        age = st.number_input("Age", min_value=1, max_value=120, value=65)
    with c2:
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        phone = st.text_input("Contact Phone (Format: +91XXXXXXXXXX)", placeholder="+91 98765 43210")
        arrival_mode = st.selectbox("Arrival Mode", ["Walk-in Emergency", "Ambulance Transfer", "Physician Referral", "Outpatient Checkup"])

    st.subheader("🩺 Clinical Profile & Wearable Options")
    symptoms = st.text_area("Chief Symptoms / Presenting Complaints", placeholder="e.g. Sudden shortness of breath, dizziness, high blood pressure")
    history = st.multiselect("Pre-existing Medical Conditions", ["Hypertension", "Diabetes", "Heart Disease", "Asthma / COPD", "Dementia / Cognitive Impairment", "None"])
    
    link_wearable = st.checkbox("🔗 Link Wearable GPS Tracking Band for Geofencing Monitor", value=True)

    submitted = st.form_submit_button("Register Patient & Proceed to Vitals ➜", use_container_width=True)

if submitted:
    if not patient_name or not patient_id or not phone:
        st.error("❌ Please complete all required fields (Name, Patient ID, Phone Number).")
    else:
        new_patient = {
            "patient_id": patient_id,
            "name": patient_name,
            "age": age,
            "gender": gender,
            "phone": phone,
            "symptoms": symptoms,
            "history": ", ".join(history) if history else "None",
            "arrival_mode": arrival_mode,
            "has_wearable": link_wearable
        }
        
        # Save into session state
        st.session_state.registered_patients.append(new_patient)
        st.session_state.current_patient = new_patient
        st.session_state.patient_name = patient_name
        st.session_state.patient_id = patient_id
        st.session_state.patient_age = age
        st.session_state.patient_gender = gender
        st.session_state.patient_phone = phone

        if link_wearable and "wearable_patient" in st.session_state:
            st.session_state.wearable_patient["name"] = patient_name

        st.success(f"✅ Patient **{patient_name}** ({patient_id}) Registered Successfully!")
        st.switch_page("pages/2_Vitals_Analysis.py")

st.divider()

# Existing Registered Patients Table
if st.session_state.registered_patients:
    st.subheader("📋 Currently Registered Patients")
    import pandas as pd
    df_p = pd.DataFrame(st.session_state.registered_patients)
    st.dataframe(df_p, use_container_width=True)