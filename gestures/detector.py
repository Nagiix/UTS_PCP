from .static_gestures import get_static_gesture
from .dynamic_gestures import get_swipe

class GestureDetector:
    def __init__(self):
        self.history = []

    def detect(self, landmarks):
        if not landmarks:
            return None

        gesture = get_static_gesture(landmarks)

        if gesture:
            return gesture

        swipe = get_swipe(landmarks, self.history)
        return swipe