import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Zenith AI - Triage & Caregiver Suite",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Slate / Modern Medical Theme
st.markdown("""
<style>
    .main {
        background-color: #0F172A;
        color: #F8FAFC;
    }
    .stApp {
        background-color: #0F172A;
    }
    div[data-testid="stMetricValue"] {
        font-size: 28px;
        font-weight: 700;
        color: #0EA5E9;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session State
if "registered_patients" not in st.session_state:
    st.session_state.registered_patients = []

if "triage_queue" not in st.session_state:
    st.session_state.triage_queue = []

if "case_history" not in st.session_state:
    st.session_state.case_history = []

if "current_patient" not in st.session_state:
    st.session_state.current_patient = None

if "current_vitals" not in st.session_state:
    st.session_state.current_vitals = None

if "wearable_patient" not in st.session_state:
    st.session_state.wearable_patient = {
        "name": "Alex Pandian",
        "device_id": "WRB-9942",
        "status": "safe",
        "battery": 0.82,
        "lat": 12.91345,
        "lng": 80.21784,
        "safe_radius": 150.0,
        "address": "SSN College of Engineering, Rajiv Gandhi Salai (OMR), Kalavakkam, TN 603110",
        "last_updated": "10:35 AM",
        "contacts": [
            {"name": "Caregiver (Primary)", "phone": "+91 98765 43210"},
            {"name": "SSN Medical Room", "phone": "+91 44 2746 9700"}
        ],
        "history": [
            {"time": "10:05 AM", "status": "safe", "address": "SSN Admin Block, Kalavakkam", "lat": 12.91345, "lng": 80.21784},
            {"time": "10:12 AM", "status": "safe", "address": "SSN Central Library, Kalavakkam", "lat": 12.91350, "lng": 80.21790},
            {"time": "10:20 AM", "status": "warning", "address": "OMR Road Junction, Kalavakkam", "lat": 12.91520, "lng": 80.21950},
            {"time": "10:35 AM", "status": "safe", "address": "SSN ECE Department, Kalavakkam", "lat": 12.91345, "lng": 80.21784}
        ]
    }

def load_demo_data():
    st.session_state.registered_patients = [
        {"patient_id": "P001", "name": "Alex Pandian", "age": 68, "gender": "Male", "phone": "+91 98765 43210", "symptoms": "Dizziness & Elevated BP", "history": "Hypertension, Dementia"},
        {"patient_id": "P002", "name": "Priya Sharma", "age": 30, "gender": "Female", "phone": "+91 91234 56789", "symptoms": "Mild Fever", "history": "None"},
        {"patient_id": "P003", "name": "Ramesh Kumar", "age": 52, "gender": "Male", "phone": "+91 99887 76655", "symptoms": "Chest Tightness & Shortness of Breath", "history": "Diabetes, Heart Condition"},
        {"patient_id": "P004", "name": "Lakshmi Narayanan", "age": 75, "gender": "Female", "phone": "+91 97766 55443", "symptoms": "High Fever & SpO2 Dip", "history": "Asthma"}
    ]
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
            "Patient Name": "Priya Sharma",
            "Patient ID": "P002",
            "Doctor": "Dr. Meena Krishnan – General Medicine",
            "Risk Score": 20,
            "Condition": "Stable",
            "Risk Reasons": "Slight Fever"
        }
    ]

# Header Banner
st.title("🏥 Zenith AI Triage & Caregiver Monitoring Suite")
st.caption("Integrated Clinical Decision Support & Real-Time Wearable Geofencing System")

# Action bar
col_btn1, col_btn2 = st.columns([3, 1])
with col_btn2:
    if st.button("⚡ Load Demo Patient Data", use_container_width=True):
        load_demo_data()
        st.success("✅ Demo datasets loaded into session memory!")

st.divider()

# Metrics Row
total_patients = len(st.session_state.registered_patients)
total_cases = len(st.session_state.case_history)
critical_count = sum(1 for c in st.session_state.case_history if c.get("Condition") == "Critical")
wearable_status = st.session_state.wearable_patient.get("status", "safe").upper()

m1, m2, m3, m4 = st.columns(4)
m1.metric("👥 Registered Patients", total_patients if total_patients > 0 else 4)
m2.metric("📋 Active Queue Cases", total_cases if total_cases > 0 else 2)
m3.metric("🚨 Critical Patients", critical_count if critical_count > 0 else 1)
m4.metric("📡 Wearable Tracker", wearable_status, delta="Battery 82%")

st.divider()

# Navigation Grid
st.subheader("🚀 System Workflow Modules")

col1, col2 = st.columns(2)

with col1:
    with st.container():
        st.markdown("### 📝 1. Patient Registration")
        st.write("Register patient intake info, emergency contacts, chief complaints, and medical history.")
        if st.button("Open Registration →", key="btn_reg"):
            st.switch_page("pages/1_Patient_Registration.py")

    st.markdown("<br>", unsafe_allow_html=True)

    with st.container():
        st.markdown("### 📡 3. Caregiver Wearable Tracker")
        st.write("Monitor patient live GPS coordinates, geofence radius, battery level, and wandering alarm alerts.")
        if st.button("Open Wearable Tracker →", key="btn_wear"):
            st.switch_page("pages/3_AI_Wearable_Tracker.py")

with col2:
    with st.container():
        st.markdown("### 🩺 2. AI Vitals Analysis")
        st.write("Input or stream live IoT vitals. Calculate risk scores and auto-categorize risk levels.")
        if st.button("Open Vitals Monitor →", key="btn_vit"):
            st.switch_page("pages/2_Vitals_Analysis.py")

    st.markdown("<br>", unsafe_allow_html=True)

    with st.container():
        st.markdown("### 👩‍⚕️ 4. Nurse Approval & SMS")
        st.write("Review prioritized emergency queue, allocate doctors, override triage, and send SMS alerts.")
        if st.button("Open Nurse Approval →", key="btn_nurse"):
            st.switch_page("pages/4_Nurse_Approval.py")

st.divider()

# Additional module highlight
st.markdown("### 📊 5. Clinical Analytics & System Reports")
st.write("View interactive charts, vital sign distributions, doctor workload analysis, and export CSV reports.")
if st.button("View Analytics & Reports →", key="btn_analytics"):
    st.switch_page("pages/5_Analytics_&_Reports.py")