def calculate_risk_score(v):
    score = 0

    if v["spo2"] < 90: score += 30
    if v["temperature"] > 38: score += 20
    if v["sys_bp"] > 140: score += 15
    if v["heart_rate"] > 100: score += 15
    if v["resp_rate"] > 24: score += 10
    if v["diabetes"]: score += 5
    if v["hypertension"]: score += 5

    return min(score, 100)
