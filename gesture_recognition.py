import cv2
import mediapipe as mp
import math
import pyautogui
import time
import numpy as np
from collections import deque

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

# Gesture smoothing
GESTURE_HISTORY_LEN = 5
gesture_history = deque(maxlen=GESTURE_HISTORY_LEN)
prev_action_time = 0

# Utility functions
def dist(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)

def angle_between(v1, v2):
    v1 = np.array(v1)
    v2 = np.array(v2)
    cos = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
    return np.degrees(np.arccos(np.clip(cos, -1, 1)))

def finger_up(tip, pip):
    return tip.y < pip.y

def thumb_up(lm):
    # Right hand assumption
    return lm[4].y < lm[2].y and lm[4].x < lm[3].x

def thumb_down(lm):
    return lm[4].y > lm[2].y and lm[4].x > lm[3].x

def hand_size(lm):
    return dist(lm[0], lm[9])

# Recognize gestures
def recognize_gesture(lm):
    # Finger states
    fingers = {
        "thumb": thumb_up(lm),
        "index": finger_up(lm[8], lm[6]),
        "middle": finger_up(lm[12], lm[10]),
        "ring": finger_up(lm[16], lm[14]),
        "pinky": finger_up(lm[20], lm[18])
    }

    size = hand_size(lm)
    pinch_distance = dist(lm[4], lm[8]) / size

    # OK Sign (thumb + index close)
    if pinch_distance < 0.15:
        return "SCREENSHOT", "OK Sign (Thumb + Index close)"

    # THUMBS UP / DOWN
    if thumb_up(lm) and not any([fingers["index"], fingers["middle"], fingers["ring"], fingers["pinky"]]):
        return "THUMBS_UP", "Thumb up"
    elif thumb_down(lm) and not any([fingers["index"], fingers["middle"], fingers["ring"], fingers["pinky"]]):
        return "THUMBS_DOWN", "Thumb down"

    # FIST
    if not any(fingers.values()):
        return "FIST", "All fingers folded"

    # OPEN PALM
    if all(fingers.values()):
        return "OPEN_PALM", "All fingers extended"

    # PEACE (index + middle)
    if fingers["index"] and fingers["middle"] and not fingers["ring"] and not fingers["pinky"]:
        return "PEACE", "Index + Middle extended"

    # POINT (only index)
    if fingers["index"] and not any([fingers["middle"], fingers["ring"], fingers["pinky"], fingers["thumb"]]):
        return "POINT", "Index finger only"

    # PINCH (thumb + index close together, others down)
    if pinch_distance < 0.2 and not any([fingers["middle"], fingers["ring"], fingers["pinky"]]):
        return "PINCH", f"Pinch distance {pinch_distance:.2f}"

    return "UNKNOWN", "No rule matched"

# Perform actions for gestures
def perform_action(gesture, frame=None):
    global prev_action_time
    now = time.time()
    if now - prev_action_time < 1:
        return

    if gesture == "FIST":
        pyautogui.press("playpause")
    elif gesture == "THUMBS_UP":
        pyautogui.press("volumeup")
    elif gesture == "THUMBS_DOWN":
        pyautogui.press("volumedown")
    elif gesture == "PEACE":
        pyautogui.press("volumemute")
    elif gesture == "POINT":
        pyautogui.press("nexttrack")
    elif gesture == "PINCH":
        pyautogui.scroll(300)
    elif gesture == "SCREENSHOT":
        filename = f"screenshot_{int(time.time())}.png"
        screenshot = pyautogui.screenshot()
        screenshot.save(filename)
        print(f"Screenshot saved: {filename}")

    prev_action_time = now

# Main loop
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_lms in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_lms, mp_hands.HAND_CONNECTIONS)
            gesture, reason = recognize_gesture(hand_lms.landmark)
            gesture_history.append(gesture)
            most_common_gesture = max(set(gesture_history), key=gesture_history.count)
            perform_action(most_common_gesture, frame)
            cv2.putText(frame, f"Gesture: {most_common_gesture}", (30, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(frame, f"Why: {reason}", (30, 80),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

    cv2.imshow("Explainable Gesture Control", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
