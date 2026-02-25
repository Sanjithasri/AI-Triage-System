def triage_patient(vitals):
    score = 0
    reasons = []

    if vitals["spo2"] < 90:
        score += 40
        reasons.append("Low oxygen level")

    if vitals["temperature"] > 38.5:
        score += 30
        reasons.append("High temperature")

    if vitals["heart_rate"] > 110:
        score += 20
        reasons.append("High heart rate")

    if vitals["sys_bp"] > 150:
        score += 10
        reasons.append("High blood pressure")

    if score >= 60:
        condition = "CRITICAL"
    elif score >= 30:
        condition = "MODERATE"
    else:
        condition = "NON-URGENT"

    return condition, score, reasons