# import cv2
# import numpy as np
# def resize_image(img, width=600, height=400):
#  return cv2.resize(img, (width, height))


# img = cv2.imread('boy.png')
# if img is None:
#  print("Error: Image not found!")
#  exit()

# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=5)
# sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=5)
# grad_gray = cv2.magnitude(sobelx, sobely)

# print(grad_gray)
# grad_gray = cv2.convertScaleAbs(grad_gray)
# print(grad_gray)

# b, g, r = cv2.split(img)

# def gradient_channel(channel):
#  sx = cv2.Sobel(channel, cv2.CV_64F, 1, 0, ksize=5)
#  sy = cv2.Sobel(channel, cv2.CV_64F, 0, 1, ksize=5)
#  return cv2.convertScaleAbs(cv2.magnitude(sx, sy))


# grad_b = gradient_channel(b)
# grad_g = gradient_channel(g)
# grad_r = gradient_channel(r)

# grad_rgb = cv2.merge((grad_b, grad_g, grad_r))

# img_resized = resize_image(img)
# gray_resized = resize_image(gray)
# grad_gray_resized = resize_image(grad_gray)
# grad_rgb_resized = resize_image(grad_rgb)

# cv2.imshow('Original Image', img_resized)
# cv2.imshow('Grayscale Image', gray_resized)
# cv2.imshow('Grayscale Gradient', grad_gray_resized)
# cv2.imshow('RGB Gradient', grad_rgb_resized)
# cv2.waitKey(0)
# cv2.destroyAllWindows()



import cv2

# Read image
img = cv2.imread('boy.png')

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply threshold
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
_,thresh = cv2.threshold(gray,127,255,cv2.THRESH_BINARY)

# Show results
cv2.imshow('Original', gray)
cv2.imshow('Threshold', thresh)

cv2.waitKey(0)
cv2.destroyAllWindows()