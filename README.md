# Zenith

## AI-based Patient Triage System

> ⚠️ **Medical disclaimer:** Zenith is an AI-assisted clinical **decision-support**
> tool intended to help staff prioritize patients. It is **not** a diagnostic
> device and is **not** a substitute for professional medical judgment or
> emergency medical care. In a medical emergency, call your local emergency
> number immediately.

### Features
- Real-time vitals monitoring
- AI risk scoring
- Rule-based safety checks
- Dashboard visualization

### Run Instructions
1. `pip install -r requirements.txt`
2. `streamlit run dashboard.py`

## Deployment

### 1. Prerequisites
- Python 3.9+
- pip
- (Optional) A Twilio account if you want patient SMS notifications from the
  Nurse Approval page

### 2. Local installation
```bash
git clone https://github.com/Sanjithasri/zenith.git
cd zenith
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

### 3. Dependency installation
```bash
pip install -r requirements.txt
```

### 4. Local testing
```bash
streamlit run dashboard.py
```
This opens the app in your browser at `http://localhost:8501`. Use the
sidebar to move through **Patient Registration → Vitals Analysis → Nurse
Approval**.

### 5. Streamlit Cloud deployment
1. Push this repository to your own GitHub account.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in.
3. Click **New app**, select this repository and branch.
4. Set **Main file path** to `dashboard.py`.
5. Under **Advanced settings → Secrets**, add the environment variables
   listed below (only needed if you want SMS notifications).
6. Click **Deploy**.

### 6. Required environment variables
None are required for the app to start and run. These are optional and only
enable the SMS step on the Nurse Approval page:

| Variable | Purpose |
|---|---|
| `TWILIO_ACCOUNT_SID` | Twilio account SID |
| `TWILIO_AUTH_TOKEN` | Twilio auth token |
| `TWILIO_PHONE_NUMBER` | Twilio sender number, e.g. `+10000000000` |

See `.env.example` for a template. Without these set, the app runs normally
and shows a clear error only when a nurse attempts to send an SMS.

### 7. Machine Learning Model & System Architecture
- Trained model binaries (`models/triage_model.pkl` and `models/scaler.pkl`) are trained via `notebooks/model_training.py` using `data/processed/patient_vital_clean.csv` (`LogisticRegression` + `StandardScaler`).
- `ai_engine/inference.py` loads these model binaries automatically to predict risk probabilities and risk categories, combining them with rule-based safety overrides (e.g. SpO₂ < 90% forcing CRITICAL emergency status).
- `iot/data_receiver.py` and `iot/esp32_code/` provide optional physical hardware/sensor integration. They are decoupled from the Streamlit web dashboard. The web dashboard runs fully independently on Streamlit Cloud with manual entry and built-in IoT vital sign simulation.
- SMS notifications require optional Twilio credentials (`TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_PHONE_NUMBER`). Without these set in Secrets, the app functions normally and simulates SMS dispatches safely.