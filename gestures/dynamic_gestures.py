from collections import deque

# This should NOT be recreated every frame
positions = deque(maxlen=5)

def get_swipe(landmarks, history):
    # Use wrist (landmark 0)
    wrist_x = landmarks[0].x
    history.append(wrist_x)

    if len(history) < 5:
        return None

    dx = history[-1] - history[0]

    if dx > 0.15:
        history.clear()
        return "SWIPE_RIGHT"

    elif dx < -0.15:
        history.clear()
        return "SWIPE_LEFT"

    return None