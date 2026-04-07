from deepface import DeepFace
import cv2

def capture_face_emotion():
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    cap.release()

    if not ret:
        return {"face_emotion": "unknown"}

    try:
        result = DeepFace.analyze(frame, actions=['emotion'])
        return {"face_emotion": result[0]['dominant_emotion']}
    except:
        return {"face_emotion": "error"}