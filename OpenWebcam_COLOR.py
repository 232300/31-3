import cv2
import numpy as np

video = cv2.VideoCapture(0, cv2.CAP_DSHOW)

while True:
    ret, frame = video.read()

    frame = cv2.resize(frame, (520, 440))

    imgGray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    hsv_image = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    edges = cv2.Canny(frame, 100, 200)

    cv2.imshow('Frame Image', frame)
    cv2.imshow('Gray', imgGray)
    cv2.imshow('HSV Color Space', hsv_image)
    cv2.imshow('Canny Edges', edges)

    # Exit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()