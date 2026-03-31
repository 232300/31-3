import cv2
import numpy as np

img = cv2.imread('resources/lena.png')
img2 = cv2.resize(img,(int(img.shape[1]/1.5), int(img.shape[0]/1.5)))

roi = img[120:400, 120:400]
cv2.imshow('ROI', roi)

imgGray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
imgGray = cv2.cvtColor(imgGray, cv2.COLOR_GRAY2BGR)

img[120:400, 120:400] = imgGray
cv2.imshow('Lena', img)
cv2.imshow('Gary', imgGray)

cv2.waitKey(0)