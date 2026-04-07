import streamlit as st
import time

from realtime.audio_thread import start_audio_thread
from realtime.video_thread import start_video_thread
from realtime.shared_state import audio_queue, video_queue

from text.text_emotion import analyze_text_emotion
from audio.audio_emotion import analyze_audio_emotion
from fusion.fusion_engine import fuse_emotions
from memory.user_profile import UserProfile

from ui.components import show_stress, show_alert, show_emotion_chart

st.set_page_config(page_title="Emotion AI", layout="wide")
st.title("🧠 Real-Time Emotion AI System")

# Init session
if "started" not in st.session_state:
    start_audio_thread()
    start_video_thread()
    st.session_state.started = True

if "history" not in st.session_state:
    st.session_state.history = []

if "user_profile" not in st.session_state:
    st.session_state.user_profile = UserProfile()

latest_text = ""
latest_face = ""

placeholder = st.empty()

while True:
    with placeholder.container():

        if not audio_queue.empty():
            latest_text = audio_queue.get()

        if not video_queue.empty():
            latest_face = video_queue.get()

        st.subheader("🎤 Text")
        st.write(latest_text)

        text_emotion = analyze_text_emotion(latest_text)
        if not text_emotion:
            text_emotion = {"neutral": 1.0}

        st.subheader("💬 Text Emotion")
        st.write(text_emotion)

        # Dummy audio (replace later with real stream)
        audio_emotion = {"voice_stress": 0.5}

        # Face
        face_data = {"face_emotion": latest_face}

        # Wearable dummy
        wearable = {"hrv": 30}

        final_state = fuse_emotions(
            text_emotion,
            audio_emotion,
            face_data,
            wearable
        )

        # Memory update
        st.session_state.user_profile.update(final_state)
        baseline = st.session_state.user_profile.get_baseline()

        if final_state["stress_score"] > baseline["avg_hrv"] * 1.2:
            final_state["alert"] = "high_stress"

        # UI
        show_stress(final_state)
        show_alert(final_state)
        show_emotion_chart(text_emotion)

        st.json(final_state)

        st.session_state.history.append(final_state)

        stress_values = [h["stress_score"] for h in st.session_state.history]
        st.line_chart(stress_values)

    time.sleep(1)