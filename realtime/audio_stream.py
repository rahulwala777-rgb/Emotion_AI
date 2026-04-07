import queue
import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
import tempfile
import scipy.io.wavfile as wav

q = queue.Queue()
model = WhisperModel("base")

def audio_callback(indata, frames, time, status):
    q.put(indata.copy())

def record_and_transcribe(duration=5, samplerate=16000):
    recording = []

    with sd.InputStream(samplerate=samplerate, channels=1, callback=audio_callback):
        for _ in range(int(samplerate / 1024 * duration)):
            data = q.get()
            recording.append(data)

    audio = np.concatenate(recording, axis=0)

    # Save temp WAV
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        wav.write(f.name, samplerate, audio)
        segments, _ = model.transcribe(f.name)

    text = " ".join([seg.text for seg in segments])
    return text