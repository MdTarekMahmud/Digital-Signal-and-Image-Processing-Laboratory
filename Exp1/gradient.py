import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

img = cv.imread('cat.png',1)
if img is None:
    print("Error: Could not read image.")
    exit()
    
img_r = cv.cvtColor(img,cv.COLOR_BGR2RGB)

sobelx = cv.Sobel(img,cv.CV_64F,1,0,ksize=5)
sobely = cv.Sobel(img,cv.CV_64F,0,1,ksize=5)
lap = cv.Laplacian(img,cv.CV_64F)

# gradient = np.sqrt(sobelx**2 + sobely**2)
def grad_mag(x,y):
    return cv.magnitude(x,y)

gradient = grad_mag(sobelx,sobely)

gradient = cv.normalize(gradient, None, 0, 255, cv.NORM_MINMAX)
gradient = np.uint8(gradient)

plt.figure()
plt.subplot(2,2,1),plt.imshow(img_r,cmap='gray')
plt.title('Original')
plt.xticks([])
plt.yticks([])

plt.subplot(2,2,2),plt.imshow(sobelx,cmap='gray')
plt.title('Sobel X')
plt.xticks([])
plt.yticks([])

plt.subplot(2,2,3),plt.imshow(sobely,cmap='gray')
plt.title('Sobel Y')
plt.xticks([])
plt.yticks([])

plt.subplot(2,2,4),plt.imshow(lap,cmap='gray')
plt.title('Laplacian')
plt.xticks([])
plt.yticks([])

plt.figure()
plt.imshow(gradient,cmap='gray')
plt.title('Gradient Magnitude')
plt.xticks([])
plt.yticks([])
plt.show()