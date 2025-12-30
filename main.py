import cv2
import mediapipe as mp
import numpy as np
from pynput.keyboard import Controller, Key
import time
from collections import deque, Counter

# =========================
# MediaPipe Initialization
# =========================
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)

# =========================
# Webcam (FIXED)
# =========================
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if not cap.isOpened():
    print("❌ Error: Could not open webcam.")
    exit()

cv2.namedWindow("AI Hand Gesture Controller", cv2.WINDOW_NORMAL)

print("✅ AI Gesture Controller Started")
print("👉 Press 'q' to quit")

# =========================
# Variables
# =========================
prev_center = None
movement_threshold = 0.02

gesture_window = deque(maxlen=8)
smoothed_gesture = "IDLE"

keyboard = Controller()

# Gesture → Keyboard mapping
gesture_keys = {
    "LEFT": Key.left,
    "RIGHT": Key.right,
    "SLIDE": Key.down,
    "JUMP": Key.up
}

last_action_time = 0
cooldown_period = 0.6  # seconds

# =========================
# Main Loop
# =========================
while True:
    ret, frame = cap.read()
    print("Frame captured")  
    if not ret:
        print("⚠️ Camera frame not received")
        continue

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb_frame)
    gesture = "IDLE"

    if results.multi_hand_landmarks:
        print("Hand detected")
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            landmarks = np.array([[lm.x, lm.y] for lm in hand_landmarks.landmark])
            center = landmarks.mean(axis=0)

            if prev_center is not None:
                dx = center[0] - prev_center[0]
                dy = center[1] - prev_center[1]

                if abs(dx) > movement_threshold or abs(dy) > movement_threshold:
                    if abs(dx) > abs(dy):
                        gesture = "RIGHT" if dx > 0 else "LEFT"
                    else:
                        if dy > movement_threshold:
                            gesture = "SLIDE"
                        elif dy < -movement_threshold:
                            gesture = "JUMP"
                        else:
                            gesture = "IDLE"

            prev_center = center

    gesture_window.append(gesture)

    if gesture_window:
        smoothed_gesture = Counter(gesture_window).most_common(1)[0][0]

    current_time = time.time()
    if smoothed_gesture in gesture_keys and (current_time - last_action_time) > cooldown_period:
        print("Sending key:", smoothed_gesture)
        key = gesture_keys[smoothed_gesture]
        keyboard.press(key)
        keyboard.release(key)
        last_action_time = current_time

    cv2.putText(
        frame,
        f"Gesture: {smoothed_gesture}",
        (10, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("AI Hand Gesture Controller", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break

# =========================
# Cleanup
# =========================
cap.release()
cv2.destroyAllWindows()
hands.close()
