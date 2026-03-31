# import cv2
# import numpy as np
#
# capture = cv2.VideoCapture(0, cv2.CAP_DSHOW)
# capture.set(3,240) # 3 = wight
# capture.set(4,320) # 4 = height
#
#
# while True:
#     _, img = capture.read()
#     #print(img.shape)
#
#     img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#
#     imgBlur = cv2.GaussianBlur(img, (21,21), 3)
#
#     imgCanny = cv2.Canny(img, 100, 100)
#
#     kernel = np.ones((5,5), np.uint8)
#
#     imgDilation = cv2.dilate(imgCanny, kernel, iterations=1)
#
#     imgerosion = cv2.erode(imgDilation, kernel, iterations=1)
#
#     cv2.imshow ("frame", img)
#     cv2.imshow("frameCanny", imgCanny)
#     cv2.imshow("frameDilation", imgCanny)
#     cv2.imshow("frameerosed", imgCanny)
#
#
#     if cv2.waitKey(20) & 0xff == ord('q'):
#         break
#
# capture.release()
# cv2.destroyAllWindows()

import cv2
import numpy as np

video = cv2.VideoCapture(0, cv2.CAP_DSHOW)

while True:
    ret, frame = video.read()

    frame = cv2.resize(frame, (500, 400))

    flip_horizontal = cv2.flip(frame, 1)   # Flip horizontally
    flip_vertical = cv2.flip(frame, 0)     # Flip vertically
    flip_both = cv2.flip(frame, -1)        # Flip both axes

    top_row = np.hstack((frame, flip_horizontal))
    bottom_row = np.hstack((flip_vertical, flip_both))
    combined = np.vstack((top_row, bottom_row))

    cv2.imshow("Webcam Flips (Press 'q' to quit)", combined)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

(video.release())
cv2.destroyAllWindows()