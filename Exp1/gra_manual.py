import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

# 1. Read image and convert to grayscale
img = cv.imread('boy.png')
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# 2. Define Sobel kernels manually
Gx = np.array([[-1, 0, 1],
               [-2, 0, 2],
               [-1, 0, 1]])

Gy = np.array([[-1, -2, -1],
               [0,  0,  0],
               [1,  2,  1]])

# 3. Get image size
h, w = gray.shape

# 4. Initialize output arrays
sobelx = np.zeros((h, w))
sobely = np.zeros((h, w))

# 5. Manual convolution
for i in range(1, h-1):
    for j in range(1, w-1):
        region = gray[i-1:i+2, j-1:j+2]

        sobelx[i, j] = np.sum(region * Gx)
        sobely[i, j] = np.sum(region * Gy)

# 6. Gradient magnitude
gradient = np.sqrt(sobelx**2 + sobely**2)

# 7. Normalize results (important for display)

# Sobel X
sobelx_disp = (sobelx / np.max(np.abs(sobelx))) * 255
# sobelx_disp = cv.normalize(sobelx,None,0,255,cv.NORM_MINMAX)
sobelx_disp = sobelx_disp.astype(np.uint8)

# Sobel Y
sobely_disp = (sobely / np.max(np.abs(sobely))) * 255
sobely_disp = sobely_disp.astype(np.uint8)

# Gradient
gradient_disp = (gradient / gradient.max()) * 255
gradient_disp = gradient_disp.astype(np.uint8)

# 8. Convert original to RGB for display
img_rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)

# 9. Display all results
plt.figure()

plt.subplot(2,2,1)
plt.imshow(img_rgb)
plt.title('Original')
plt.axis('off')

plt.subplot(2,2,2)
plt.imshow(sobelx_disp, cmap='gray')
plt.title('Manual Sobel X')
plt.axis('off')

plt.subplot(2,2,3)
plt.imshow(sobely_disp, cmap='gray')
plt.title('Manual Sobel Y')
plt.axis('off')

plt.subplot(2,2,4)
plt.imshow(gradient_disp, cmap='gray')
plt.title('Gradient Magnitude')
plt.axis('off')

plt.tight_layout()
plt.show()