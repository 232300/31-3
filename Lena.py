# import cv2
#
# print(cv2.__version__)
#
# img = cv2.imread('resources/lena.png')
#
# print(img.shape)
#
# img2 = cv2.resize(img,(int(img.shape[1]/1.5), int(img.shape[0]/1.5)))
# img3 = cv2.resize(img,(500,400))
#
# imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#
# cv2.imshow("Lena",img)
# cv2.imshow("Lena2",img2)
# cv2.imshow("Lena3",img3)
# cv2.imshow("LenaGray",imgGray)
#
#
#
# cv2.waitKey(0)


import cv2

img = cv2.imread('resources/lena.png')

# gaussian_blur = cv2.GaussianBlur(img, (7, 7), 0)
hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
canny_edges = cv2.Canny(img, 100, 200)
imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imshow("Original", img)
# cv2.imshow("Gaussian Blur", gaussian_blur)
cv2.imshow("HSV Color Space", hsv_img)
cv2.imshow("Canny Edges", canny_edges)
cv2.imshow("LenaGray",imgGray)

# Wait until a key is pressed, then close all windows
cv2.waitKey(0)
cv2.destroyAllWindows()

