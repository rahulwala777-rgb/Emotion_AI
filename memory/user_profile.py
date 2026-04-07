class UserProfile:
    def __init__(self):
        self.avg_hrv = 40
        self.mood_history = []

    def update(self, state):
        self.mood_history.append(state.get("dominant_emotion", "neutral"))

        if len(self.mood_history) > 50:
            self.mood_history.pop(0)

    def get_baseline(self):
        if not self.mood_history:
            return {"avg_hrv": self.avg_hrv, "normal_mood": "neutral"}

        return {
            "avg_hrv": self.avg_hrv,
            "normal_mood": max(set(self.mood_history), key=self.mood_history.count)
        }