import threading
from realtime.video_stream import get_face_emotion
from realtime.shared_state import video_queue

def video_worker():
    while True:
        emotion = get_face_emotion()
        video_queue.put(emotion)

def start_video_thread():
    threading.Thread(target=video_worker, daemon=True).start()