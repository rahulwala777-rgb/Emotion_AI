import requests
from config import OLLAMA_URL, OLLAMA_MODEL

def analyze_text_emotion(text):
    prompt = f"""
    Analyze emotion from text:
    "{text}"
    
    Return JSON:
    {{
        "emotion": "...",
        "stress": 0-1,
        "mood": "positive/neutral/negative"
    }}
    """

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]