from transformers import pipeline

emotion_model = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=None
)

def analyze_text_emotion(text):
    if not text.strip():
        return {}

    result = emotion_model(text)[0]
    return {r["label"]: r["score"] for r in result}