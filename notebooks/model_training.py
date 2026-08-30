import os
import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "processed", "patient_vital_clean.csv")
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "triage_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "..", "models", "scaler.pkl")

df = pd.read_csv(DATA_PATH)

X = df[["heart_rate", "systolic_bp", "spo2", "temperature"]]
y = df["risk_label"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = LogisticRegression(multi_class="multinomial", max_iter=1000)
model.fit(X_scaled, y)

os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
joblib.dump(model, MODEL_PATH)
joblib.dump(scaler, SCALER_PATH)
print("Model and scaler successfully saved!")

