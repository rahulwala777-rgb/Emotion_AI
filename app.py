from audio.speech_to_text import transcribe_audio
from audio.audio_emotion import extract_audio_features, simple_audio_emotion
from text.text_emotion import analyze_text_emotion
from video.face_emotion import capture_face_emotion
from wearable.wearable_input import get_wearable_data
from fusion.fusion_engine import fuse_emotions
from ollama_interface.llm import generate_suggestions
from config import AUDIO_FILE


def main():
    print("🎤 Processing Audio...")
    text = transcribe_audio(AUDIO_FILE)
    print("Transcribed Text:", text)

    print("\n💬 Text Emotion...")
    text_emotion = analyze_text_emotion(text)
    print(text_emotion)

    print("\n🎧 Audio Emotion...")
    features = extract_audio_features(AUDIO_FILE)
    audio_emotion = simple_audio_emotion(features)
    print(audio_emotion)

    print("\n🎥 Face Emotion...")
    face_emotion = capture_face_emotion()
    print(face_emotion)

    print("\n⌚ Wearable Data...")
    wearable = get_wearable_data()
    print(wearable)

    print("\n🔗 Fusion...")
    final_state = fuse_emotions(text_emotion, audio_emotion, face_emotion, wearable)
    print(final_state)

    print("\n🤖 Suggestions...")
    suggestions = generate_suggestions(final_state)
    print(suggestions)


if __name__ == "__main__":
    main()