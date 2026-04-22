from collections import deque

positions = deque(maxlen=5)

def get_swipe(landmarks, history):
    wrist_x = landmarks[0].x
    history.append(wrist_x)

    if len(history) < 5:
        return None

    dx = history[-1] - history[0]

    if dx > 0.15:
        history.clear()
        return "SWIPE_RIGHT"

    if dx < -0.15:
        history.clear()
        return "SWIPE_LEFT"