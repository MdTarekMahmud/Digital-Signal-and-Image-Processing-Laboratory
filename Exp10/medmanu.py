import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('boy.png')

h, w, c = img.shape

median_img = np.zeros((h, w, c), dtype=np.uint8)

k = 3
pad = k // 2

# Edge padding (important)
padded = np.pad(img, ((pad,pad),(pad,pad),(0,0)), mode='edge')

# Apply median filter
for i in range(h):
    for j in range(w):
        for ch in range(3):
            
            values = []
            
            for m in range(k):
                for n in range(k):
                    values.append(int(padded[i+m, j+n, ch]))
            
            median_value = int(np.median(values))
            median_img[i, j, ch] = median_value

# Convert for display
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
med_rgb = cv2.cvtColor(median_img, cv2.COLOR_BGR2RGB)

# Display
plt.subplot(1,2,1)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(med_rgb)
plt.title("Median (Manual)")
plt.axis('off')

plt.show()