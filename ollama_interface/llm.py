import requests
from config import OLLAMA_URL, OLLAMA_MODEL

def generate_suggestions(state):
    prompt = f"""
    User emotional state:
    {state}

    Give:
    1. Mood summary
    2. Stress level
    3. 3 actionable suggestions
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