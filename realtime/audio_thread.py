import threading
from realtime.audio_stream import record_and_transcribe
from realtime.shared_state import audio_queue

def audio_worker():
    while True:
        text = record_and_transcribe(duration=3)
        audio_queue.put(text)

def start_audio_thread():
    threading.Thread(target=audio_worker, daemon=True).start()