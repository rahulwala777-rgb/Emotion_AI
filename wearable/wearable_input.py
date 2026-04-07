def get_wearable_data():
    # Mock data (replace with real API later)
    heart_rate = 90
    hrv = 25

    stress = "high" if hrv < 30 else "normal"

    return {
        "heart_rate": heart_rate,
        "hrv": hrv,
        "wearable_stress": stress
    }