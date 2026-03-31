import cv2
import mediapipe as mp

cam  =cv2.VideoCapture(0, cv2.CAP_DSHOW)

mpHands = mp.solutions.hands
hands = mpHands.Hands(max_num_hands= 2,
                      min_detection_confidence=0.8, min_tracking_confidence=0.6)

mpDraw = mp.solutions.drawing_utils

while True:
    _, img = cam.read()
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:
        
        for hand_landmarks in results.multi_hand_landmarks:
            for id, lm in enumerate(hand_landmarks.landmark):
                height, width, channel = img.shape
                cx, cy = int(lm.x * width), int(lm.y * height)

                if id == 0:
                    cv2.circle(img, (cx, cy), 10, (125, 0, 125), 3)

                if id == 16:
                    cv2.circle(img, (cx, cy), 10, (125, 125, 125), 3)

            mpDraw.draw_landmarks(img, hand_landmarks, mpHands.HAND_CONNECTIONS)


    print(results)
    cv2.imshow("Image", img)
    if cv2.waitKey(1) & 0xFF == 27:
        break
