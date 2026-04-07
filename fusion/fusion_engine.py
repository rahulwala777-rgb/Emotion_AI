def fuse_emotions(text_data, audio_data, face_data, wearable_data):
    stress_score = 0

    if "stress" in text_data:
        try:
            stress_score += float(text_data.split("stress")[1][:4])
        except:
            pass

    stress_score += audio_data.get("voice_stress", 0)

    if wearable_data["hrv"] < 30:
        stress_score += 0.5

    if stress_score > 1:
        final_emotion = "high_stress"
    elif stress_score > 0.5:
        final_emotion = "moderate_stress"
    else:
        final_emotion = "calm"

    return {
        "final_emotion": final_emotion,
        "stress_score": stress_score,
        "face_emotion": face_data.get("face_emotion")
    }