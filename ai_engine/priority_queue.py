from ai_engine.inference import triage_patient

def rank_patients(df):
    results = []

    for _, row in df.iterrows():
        vitals = row.to_dict()
        triage = triage_patient(vitals)

        results.append({
            "patient_id": vitals["patient_id"],
            "risk_score": triage["risk_score"],
            "priority": triage["priority"],
            "priority_label": triage["priority_label"]
        })

    # Sort: Priority 1 first, then highest risk
    results.sort(key=lambda x: (x["priority"], -x["risk_score"]))

    return results
