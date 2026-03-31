import cv2
import numpy as np

faceC = cv2.CascadeClassifier('haarcascade/haarcascade_frontalface_default.xml')
eyeC = cv2.CascadeClassifier('haarcascade/haarcascade_eye_tree_eyeglasses.xml')
smileC = cv2.CascadeClassifier('haarcascade/haarcascade_smile.xml')

# img = cv2.imread('Resources/Lena.png')
capture = cv2.VideoCapture(0, cv2.CAP_DSHOW)
capture.set(3,640)
capture.set(4, 480)

while True:

    _, img = capture.read()

    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = faceC.detectMultiScale(img , 1.05,5)

    print(faces)

    for(x,y,w,h) in faces:
            cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2)

            roiImg = img[y:y+h, x:x+w]
            roiGray = imgGray[y:y+h, x:x+w]

            eyes = eyeC.detectMultiScale(img, 1.425, 5)
            # print(eyes)
            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(img, (ex, ey), (ex + ew, ey + eh), (255, 0, 0), 2)

            smiles= smileC.detectMultiScale(roiGray, 1.1, 20, minSize=(10,10))
            for (sx, sy, sw, sh) in smiles:
                cv2.rectangle(roiImg, (sx, sy), (sx + sw, sy + sh), (0, 0, 255), 2)
                cv2.putText(img, "smiling", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)

    cv2.imshow("img", img)

    if cv2.waitKey(20) & 0xff == ord('q'):
        break

capture.release()
cv2.destroyAllWindows()
