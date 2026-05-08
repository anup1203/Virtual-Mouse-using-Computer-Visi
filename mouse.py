import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import time

# Screen size
screen_w, screen_h = pyautogui.size()

# Camera
cap = cv2.VideoCapture(0)

# Mediapipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

# Smoothing
smoothening = 7
prev_x, prev_y = 0, 0

# Delay control
prev_time = 0

def fingers_up(hand):
    tips = [4, 8, 12, 16, 20]
    fingers = []

    # Thumb
    if hand.landmark[tips[0]].x < hand.landmark[tips[0]-1].x:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other fingers
    for i in range(1,5):
        if hand.landmark[tips[i]].y < hand.landmark[tips[i]-2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers

def distance(p1, p2, hand, w, h):
    x1, y1 = int(hand.landmark[p1].x * w), int(hand.landmark[p1].y * h)
    x2, y2 = int(hand.landmark[p2].x * w), int(hand.landmark[p2].y * h)
    return np.hypot(x2 - x1, y2 - y1)

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    h, w, _ = img.shape

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

            fingers = fingers_up(hand)

            # Index finger position
            x = int(hand.landmark[8].x * w)
            y = int(hand.landmark[8].y * h)

            screen_x = np.interp(x, (0, w), (0, screen_w))
            screen_y = np.interp(y, (0, h), (0, screen_h))

            # Smooth movement
            curr_x = prev_x + (screen_x - prev_x) / smoothening
            curr_y = prev_y + (screen_y - prev_y) / smoothening

            # ✋ Move
            if fingers == [0,1,0,0,0]:
                pyautogui.moveTo(curr_x, curr_y)

            prev_x, prev_y = curr_x, curr_y

            curr_time = time.time()

            # 🤏 Left Click (thumb + index close)
            if distance(4,8,hand,w,h) < 30 and curr_time - prev_time > 0.7:
                pyautogui.click()
                prev_time = curr_time

            # 🤙 Right Click
            if fingers == [0,0,0,0,1] and curr_time - prev_time > 1:
                pyautogui.rightClick()
                prev_time = curr_time

            # ✌️ Double Click
            if fingers == [0,1,1,0,0] and curr_time - prev_time > 1:
                pyautogui.doubleClick()
                prev_time = curr_time

            # 🤌 Drag (hold thumb + index)
            if distance(4,8,hand,w,h) < 25:
                pyautogui.mouseDown()
            else:
                pyautogui.mouseUp()

            # 🖐️ Scroll mode
            if fingers == [1,1,1,1,1]:
                pyautogui.scroll(30)

            # ✌️ Copy
            if fingers == [0,1,1,0,0] and curr_time - prev_time > 2:
                pyautogui.hotkey('ctrl', 'c')
                prev_time = curr_time

            # 🤟 Paste
            if fingers == [0,1,1,1,0] and curr_time - prev_time > 2:
                pyautogui.hotkey('ctrl', 'v')
                prev_time = curr_time

            # ✊ Pause
            if fingers == [0,0,0,0,0]:
                cv2.putText(img, "PAUSED", (50,50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 3)

    cv2.imshow("Virtual Mouse PRO", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()