import streamlit as st

st.header("🧍 Patient Registration")

name = st.text_input("Patient Name")
phone = st.text_input("Phone Number", max_chars=10)

if st.button("Register Patient"):
    if name.strip() == "":
        st.warning("Name is required")
    elif not phone.isdigit() or len(phone) != 10:
        st.warning("Enter a valid 10-digit phone number")
    else:
        st.session_state.current_patient = {
            "patient_id": len(st.session_state.get("triage_queue", [])) + 1,
            "name": name,
            "phone": phone
        }

        st.success(f"Patient {name} registered successfully")