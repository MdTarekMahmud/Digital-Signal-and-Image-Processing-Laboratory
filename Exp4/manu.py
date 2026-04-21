import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('boy.png')

h, w, c = img.shape

enhanced = np.zeros((h, w, c), dtype=np.uint8)

# Loop through all pixels and channels
for i in range(h):
    for j in range(w):
        for k in range(3):   # B, G, R
            
            value = 1.2 * img[i, j, k]   # enhance
            
            # Clip
            if value > 255:
                value = 255
                
            enhanced[i, j, k] = int(value)

# Display
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
enh_rgb = cv2.cvtColor(enhanced, cv2.COLOR_BGR2RGB)

plt.subplot(1,2,1)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(enh_rgb)
plt.title("Enhanced")
plt.axis('off')

plt.show()