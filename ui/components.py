import streamlit as st

def show_stress(state):
    st.metric("Stress Score", state["stress_score"])

def show_alert(state):
    if state.get("alert"):
        st.error("⚠ High Stress Detected")

def show_emotion_chart(text_emotion):
    if text_emotion:
        st.bar_chart(text_emotion)