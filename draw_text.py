import cv2
import numpy as np

capture = cv2.VideoCapture(0, cv2.CAP_DSHOW)
capture.set(3,240) # 3 = wight
capture.set(4,320) # 4 = height

while True:
    _, img1 = capture.read()
    #print(img.shape)

    img2 = cv2.flip(img1,0)
    img3 = cv2.flip(img1, 1)
    img4 = cv2.flip(img1,-1)

    Hori1 = np.concatenate((img1, img2),axis=1)
    Hori2 = np.concatenate((img3, img4), axis=1)
    Verti = np.concatenate((Hori1, Hori2),axis=0)

    cv2.imshow ("frame", Verti)


    if cv2.waitKey(20) & 0xff == ord('q'):
        break

capture.release()
cv2.destroyAllWindows()


# capture = cv2.VideoCapture('Resources/dog.mp4')
#
# while True:
#     success, img = capture.read()
#
#     img2 = cv2.resize(img, (int(img.shape[1] / 1.5), int(img.shape[0] / 1.5)))
#     imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#     font = cv2.FONT_HERSHEY_SIMPLEX
#
#
#     cv2.putText(img, 'I am PP', (100, 300), font, 1, (255, 255, 255), 2, cv2.LINE_AA)
#     cv2.imshow("frame",img)
#     if cv2.waitKey(20) & 0xff == ord('q'):
#         break
#
# capture.release()
# cv2.destroyAllWindows()



# img = cv2.imread('Resources/lena.png')
#
# font =cv2.FONT_HERSHEY_SIMPLEX
# cv2.putText(img, 'I am Lena', (100,300), font, 2, (255,255,255), 2, cv2.LINE_AA)

# img = np.zeros((500, 500,3), np.uint8)
#
# img = cv2.line(img, (0,0), (500,500), (0,100,255), 5)
# img = cv2.circle(img, (400,100), 50, (0,0,255), -1)
# img = cv2.rectangle(img, (250,300), (400,325), (0,0,255), 4)
#
#
# pts = np.array([[10,100], [100,300], [70,20], [300,50], [200,60]], np.int32)
# img = cv2.polylines(img,[pts], True, (0,255,255))
#
# print(img.shape)
# print(img)

# cv2.imshow("img",img)
#
# cv2.waitKey(0)