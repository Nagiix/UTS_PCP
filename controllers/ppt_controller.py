import pyautogui
import time

class PPTController:
    def __init__(self):
        self.last_action = "None"
        self.last_trigger_time = 0
        self.cooldown = 1.0  # seconds
        self.is_playing = False

    def execute(self, gesture):
        now = time.time()

        # ⛔ prevent spam
        if now - self.last_trigger_time < self.cooldown:
            return

        if gesture == "SWIPE_RIGHT":
            pyautogui.press("right")
            self.last_action = "Next Slide"

        elif gesture == "SWIPE_LEFT":
            pyautogui.press("left")
            self.last_action = "Previous Slide"

        elif gesture == "OPEN_PALM" and not self.is_playing:
            pyautogui.press("space")
            self.last_action = "Play"
            self.is_playing = True

        elif gesture == "FIST" and self.is_playing:
            pyautogui.press("space")
            self.last_action = "Pause"
            self.is_playing = False

        elif gesture == "THREE":
            pyautogui.keyDown("ctrl")
            pyautogui.press("=")
            pyautogui.keyUp("ctrl")
            self.last_action = "Zoom In"

        elif gesture == "TWO":
            pyautogui.keyDown("ctrl")
            pyautogui.press("subtract")
            pyautogui.keyUp("ctrl")
            self.last_action = "Zoom Out"

        self.last_trigger_time = now