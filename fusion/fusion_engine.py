def fuse_emotions(text, audio, face, wearable):

    text_stress = text.get("sadness", 0) + text.get("anger", 0)
    face_stress = 1 if face.get("face_emotion") in ["angry", "sad"] else 0
    audio_stress = audio.get("voice_stress", 0.5)
    hrv_factor = 1 - (wearable.get("hrv", 30) / 100)

    stress_score = (
        0.4 * text_stress +
        0.3 * audio_stress +
        0.2 * face_stress +
        0.1 * hrv_factor
    )

    return {
        "stress_score": round(stress_score, 2),
        "dominant_emotion": max(text, key=text.get) if text else "neutral"
    }