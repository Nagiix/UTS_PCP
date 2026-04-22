import cv2
from core.camera import Camera
from core.hand_tracker import HandTracker
from gestures.detector import GestureDetector
from controllers.ppt_controller import PPTController
from utils.window_check import is_ppt_active   # 👈 ADD THIS

cam = Camera()
tracker = HandTracker()
detector = GestureDetector()
ppt = PPTController()

while True:
    frame = cam.get_frame()

    # 1. Detect hand
    landmarks = tracker.get_landmarks(frame)

    # 2. Detect gesture
    gesture = detector.detect(landmarks)

    # 3. Check PPT status
    ppt_active = is_ppt_active()

    # 4. Execute ONLY if PPT is active
    if gesture and ppt_active:
        ppt.execute(gesture)

    # ================= UI SECTION =================

    # Gesture text
    cv2.putText(frame, f"Gesture: {gesture}", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    # Action text
    cv2.putText(frame, f"Action: {ppt.last_action}", (10, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)

    # PPT status
    status_text = "PPT: ACTIVE" if ppt_active else "PPT: NOT ACTIVE"
    color = (0, 255, 0) if ppt_active else (0, 0, 255)

    cv2.putText(frame, status_text, (10, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
    cv2.putText(frame, f"Media: {'Playing' if ppt.is_playing else 'Paused'}",
            (10, 160),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,0), 2)
    # ============================================

    cam.show(frame)

    # Exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cam.cap.release()
cv2.destroyAllWindows()