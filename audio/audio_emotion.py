import librosa
import numpy as np

def extract_audio_features(file_path):
    y, sr = librosa.load(file_path)
    
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    energy = np.mean(librosa.feature.rms(y=y))
    
    return {
        "mfcc_mean": float(np.mean(mfcc)),
        "energy": float(energy)
    }

def simple_audio_emotion(features):
    if features["energy"] > 0.02:
        return {"voice_stress": 0.7}
    return {"voice_stress": 0.3}