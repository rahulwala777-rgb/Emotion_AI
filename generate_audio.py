import pyttsx3

engine = pyttsx3.init()

# Voice settings
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 155)
engine.setProperty('volume', 1.0)

# Multi-emotion script
text = """
I feel very happy and excited today!
But sometimes I feel sad and low.
Right now I am a bit angry and frustrated.
I also feel scared about the future.
Sometimes I feel calm and relaxed.
And other times I feel surprised by what happens.
"""

engine.save_to_file(text, "C:\\Users\\rahul\\Desktop\\Emotion_AI\\audio\\sample.wav")
engine.runAndWait()

print("Multi-emotion sample.wav created!")
