import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('boy.png')

h, w, c = img.shape

bright = np.zeros((h, w, c), dtype=np.uint8)

beta = 50   # brightness value

# Loop
for i in range(h):
    for j in range(w):
        for k in range(3):   # B, G, R
            
            value = int(img[i, j, k]) + beta
            
            # Clip to [0,255]
            if value > 255:
                value = 255
            elif value < 0:
                value = 0
                
            bright[i, j, k] = value

# Display
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
bright_rgb = cv2.cvtColor(bright, cv2.COLOR_BGR2RGB)

plt.subplot(1,2,1)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(bright_rgb)
plt.title("Brightness Enhanced")
plt.axis('off')

plt.show()