import streamlit as st
import time

from realtime.audio_stream import record_and_transcribe
from realtime.video_stream import get_face_emotion
from text.text_emotion import analyze_text_emotion
from fusion.fusion_engine import fuse_emotions
from ollama_interface.llm import generate_suggestions

st.set_page_config(page_title="Emotion AI", layout="wide")

st.title("🧠 Real-Time Emotion Assessment System")

# Session state
if "history" not in st.session_state:
    st.session_state.history = []

col1, col2 = st.columns(2)

start = st.button("▶ Start Live Analysis")
stop = st.button("⏹ Stop")

running = start and not stop

placeholder = st.empty()

while running:
    with placeholder.container():

        st.subheader("🎤 Listening...")
        text = record_and_transcribe(duration=4)
        st.write("Text:", text)

        st.subheader("🎥 Face Emotion")
        face_emotion = get_face_emotion()
        st.write(face_emotion)

        st.subheader("💬 Text Emotion")
        text_emotion = analyze_text_emotion(text)
        st.write(text_emotion)

        # Fake audio + wearable (for now)
        audio_emotion = {"voice_stress": 0.5}
        wearable = {"hrv": 28}

        st.subheader("🔗 Fusion")
        final_state = fuse_emotions(text_emotion, audio_emotion, {"face_emotion": face_emotion}, wearable)
        st.json(final_state)

        st.subheader("🤖 Suggestions")
        suggestions = generate_suggestions(final_state)
        st.write(suggestions)

        # Save history
        st.session_state.history.append(final_state)

        # Chart
        st.subheader("📊 Stress Trend")
        stress_values = [h["stress_score"] for h in st.session_state.history]
        st.line_chart(stress_values)

    time.sleep(1)