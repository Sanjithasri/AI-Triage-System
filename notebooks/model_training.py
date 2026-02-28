import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("../data/processed/patient_vital_clean.csv")

X = df[["heart_rate", "systolic_bp", "spo2", "temperature"]]
y = df["risk_label"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = LogisticRegression(multi_class="multinomial", max_iter=1000)
model.fit(X_scaled, y)

joblib.dump(model, "../models/triage_model.pkl")
joblib.dump(scaler, "../models/scaler.pkl")
