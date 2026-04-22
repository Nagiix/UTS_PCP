from .utils import get_finger_states

def get_static_gesture(landmarks):
    if not landmarks:
        return None

    states = get_finger_states(landmarks)

    # ✋ OPEN PALM
    if states == [1,1,1,1,1]:
        return "OPEN_PALM"

    # ✊ FIST
    elif states == [0,0,0,0,0]:
        return "FIST"

    # 👉👉👉 THREE (zoom in)
    elif states == [0,1,1,1,0]:
        return "THREE"

    # 👉👉 TWO (zoom out)
    elif states[1] == 1 and states[2] == 1 and states[3] == 0 and states[4] == 0:
        return "TWO"

    return None