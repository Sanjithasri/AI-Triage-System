from ai_engine.feature_engineering import extract_features

def test_features():
    vitals = {
        "heart_rate": 80,
        "systolic_bp": 110,
        "spo2": 97,
        "temperature": 36.8
    }
    features = extract_features(vitals)
    assert len(features) == 4
