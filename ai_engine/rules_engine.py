def rule_based_triage(vitals):
    if vitals["spo2"] < 90:
        return "CRITICAL"
    if vitals["sys_bp"] > 180 or vitals["sys_bp"] < 90:
        return "CRITICAL"
    if vitals["temperature"] > 39:
        return "CRITICAL"
    if vitals["heart_rate"] > 130:
        return "CRITICAL"
    return "STABLE"
