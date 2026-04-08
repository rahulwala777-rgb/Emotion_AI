import streamlit as st
import time

from realtime.audio_stream import record_and_transcribe
from realtime.video_stream import get_face_emotion
from text.text_emotion import analyze_text_emotion
from fusion.fusion_engine import fuse_emotions
from ollama_interface.llm import generate_suggestions

# -----------------------------
# Page setup
# -----------------------------
st.set_page_config(page_title="Emotion AI", layout="wide")
st.title("🧠 Real-Time Emotion Assessment System")

# -----------------------------
# Session state initialization
# -----------------------------
if "history" not in st.session_state:
    st.session_state.history = []

if "running" not in st.session_state:
    st.session_state.running = False

# -----------------------------
# Control buttons
# -----------------------------
col1, col2 = st.columns(2)
with col1:
    start = st.button("▶ Start Live Analysis")
with col2:
    stop = st.button("⏹ Stop")

# -----------------------------
# Control logic
# -----------------------------
if start:
    st.session_state.running = True

if stop:
    st.session_state.running = False

# -----------------------------
# Main app loop (Streamlit-friendly)
# -----------------------------
if st.session_state.running:

    # --- Audio input & transcription ---
    st.subheader("🎤 Listening...")
    text = record_and_transcribe(duration=4)
    st.write("Text:", text)

    # --- Face emotion ---
    st.subheader("🎥 Face Emotion")
    face_emotion = get_face_emotion()
    st.write(face_emotion)

    # --- Text emotion ---
    st.subheader("💬 Text Emotion")
    text_emotion = analyze_text_emotion(text)
    st.write(text_emotion)

    # --- Audio & wearable placeholder (replace with real modules if available) ---
    audio_emotion = {"voice_stress": 0.5}  # Example placeholder
    wearable = {"hrv": 28}  # Example placeholder

    # --- Fusion ---
    st.subheader("🔗 Fusion")
    final_state = fuse_emotions(
        text_emotion,
        audio_emotion,
        {"face_emotion": face_emotion},
        wearable
    )
    st.json(final_state)

    # --- LLM Suggestions ---
    st.subheader("🤖 Suggestions")
    suggestions = generate_suggestions(final_state)
    st.write(suggestions)

    # --- History & stress chart ---
    st.session_state.history.append(final_state)
    stress_values = [h["stress_score"] for h in st.session_state.history]
    st.line_chart(stress_values)

    # --- Auto-refresh for next iteration ---
    time.sleep(1)
    st.rerun()