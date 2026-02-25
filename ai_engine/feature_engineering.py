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
