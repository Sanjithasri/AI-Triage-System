import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Analytics & Reports - Zenith", layout="wide")

st.title("📊 Clinical Triage Analytics & System Reports")
st.caption("Data insights, vital sign distributions, doctor workload metrics, and downloadable patient reports.")

# Session data load check
if "case_history" not in st.session_state or not st.session_state.case_history:
    st.session_state.case_history = [
        {"Patient Name": "Ramesh Kumar", "Patient ID": "P003", "Doctor": "Dr. Rajesh Kumar – Critical Care Specialist", "Risk Score": 75, "Condition": "Critical", "Risk Reasons": "Hypoxia, Tachycardia"},
        {"Patient Name": "Alex Pandian", "Patient ID": "P001", "Doctor": "Dr. Arjun Narayanan – Emergency Specialist", "Risk Score": 45, "Condition": "Moderate Risk", "Risk Reasons": "Hypertension"},
        {"Patient Name": "Priya Sharma", "Patient ID": "P002", "Doctor": "Dr. Meena Krishnan – General Medicine", "Risk Score": 20, "Condition": "Stable", "Risk Reasons": "Mild Fever"}
    ]

df_cases = pd.DataFrame(st.session_state.case_history)

# Key Performance Metrics
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Patients Processed", len(df_cases))
c2.metric("Average Risk Score", f"{round(df_cases['Risk Score'].mean(), 1)} / 100")
c3.metric("Critical Ratio", f"{int((sum(df_cases['Condition'] == 'Critical') / len(df_cases)) * 100)}%")
c4.metric("Avg Triage Wait Time", "4.2 mins", delta="-1.5 mins")

st.divider()

col_ch1, col_ch2 = st.columns(2)

with col_ch1:
    st.subheader("📈 Risk Category Distribution")
    cond_counts = df_cases["Condition"].value_counts()
    st.bar_chart(cond_counts)

with col_ch2:
    st.subheader("👨‍⚕️ Doctor Workload Allocation")
    doc_counts = df_cases["Doctor"].value_counts()
    st.bar_chart(doc_counts)

st.divider()

# Sample Vitals Trend Data Visualizer
st.subheader("📊 Vital Sign Simulation Correlation")
sample_vitals_df = pd.DataFrame({
    "Patient": ["Alex Pandian", "Priya Sharma", "Ramesh Kumar", "Lakshmi N."],
    "Heart Rate (bpm)": [118, 76, 128, 110],
    "SpO2 (%)": [88, 97, 85, 92],
    "Systolic BP (mmHg)": [155, 118, 170, 145]
})
st.line_chart(sample_vitals_df.set_index("Patient"))

st.divider()

# Export Functionality
st.subheader("📥 Export Clinical Records & Reports")

csv_data = df_cases.to_csv(index=False).encode('utf-8')

col_exp1, col_exp2 = st.columns([1, 2])
with col_exp1:
    st.download_button(
        label="📄 Download Triage Log (CSV)",
        data=csv_data,
        file_name="zenith_triage_clinical_report.csv",
        mime="text/csv",
        use_container_width=True
    )
with col_exp2:
    st.caption("Generates a standardized clinical report compatible with Hospital Information Systems (HIS) and EHR formats.")
