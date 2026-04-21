import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('boy.png')

h, w, c = img.shape

# Gaussian kernel
kernel = np.array([
    [1,2,1],
    [2,4,2],
    [1,2,1]
], dtype=np.float32) / 16

k = 3
pad = 1

# Edge padding (important fix)
padded = np.pad(img, ((pad,pad),(pad,pad),(0,0)), mode='edge')

gaussian = np.zeros((h, w, c), dtype=np.uint8)

# Apply filter
for i in range(h):
    for j in range(w):
        for ch in range(3):
            
            value = 0.0
            
            for m in range(k):
                for n in range(k):
                    value += int(padded[i+m, j+n, ch]) * kernel[m, n]
            
            # Clip
            value = min(255, max(0, int(value)))
            
            gaussian[i, j, ch] = value

# Convert for display
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
gauss_rgb = cv2.cvtColor(gaussian, cv2.COLOR_BGR2RGB)

# Display
plt.subplot(1,2,1)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(gauss_rgb)
plt.title("Gaussian (Manual)")
plt.axis('off')

plt.show()