import cv2
import numpy as np

img = cv2.imread("boy.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)

mag = np.sqrt(gx**2 + gy**2)
mag = cv2.normalize(mag, None, 0, 255, cv2.NORM_MINMAX)
mag = np.uint8(mag)

# Thresholding
_, edge = cv2.threshold(mag, 80, 255, cv2.THRESH_BINARY)

# _,edge = cv2.threshold(mag,80,255,cv2.THRESH_BINARY)

cv2.imshow("Gradient Magnitude", mag)
cv2.imshow("Threshold Edge", edge)

cv2.waitKey(0)
cv2.destroyAllWindows()