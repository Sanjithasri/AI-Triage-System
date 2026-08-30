def prepare_features(row):
    return [
        row["age"],
        row["sys_bp"],
        row["dia_bp"],
        row["spo2"],
        row["temperature"],
        row["heart_rate"],
        row["resp_rate"],
        row["diabetes"],
        row["hypertension"]
    ]


def extract_features(vitals):
    return [
        vitals.get("heart_rate", 75),
        vitals.get("systolic_bp", vitals.get("sys_bp", 120)),
        vitals.get("spo2", 98),
        vitals.get("temperature", 36.6)
    ]

