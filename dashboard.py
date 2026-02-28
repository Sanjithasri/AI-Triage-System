import streamlit as st

st.set_page_config(page_title="AI Triage System", layout="centered")

st.title("🩺 AI Patient Triage System")
st.write("Use the sidebar to navigate the workflow.")
import streamlit as st

st.set_page_config(page_title="AI Triage System", layout="wide")

# 🔑 GLOBAL STATE INITIALIZATION (CRITICAL)
if "triage_queue" not in st.session_state:
    st.session_state.triage_queue = []

if "current_patient" not in st.session_state:
    st.session_state.current_patient = None

if "current_vitals" not in st.session_state:
    st.session_state.current_vitals = None

st.title("🏥 AI Patient Triage System")
# 🔑 GLOBAL SHARED STATE
if "triage_queue" not in st.session_state:
    st.session_state.triage_queue = []

st.markdown("""
### Workflow
1️⃣ Patient Registration  
2️⃣ AI-based Vitals Analysis  
3️⃣ Nurse Approval  
""")