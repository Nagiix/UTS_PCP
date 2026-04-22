def get_finger_states(landmarks):
    states = []

    # Thumb
    states.append(1 if landmarks[4].x > landmarks[3].x else 0)

    # Other fingers
    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]

    for tip, pip in zip(tips, pips):
        states.append(1 if landmarks[tip].y < landmarks[pip].y else 0)

    return states