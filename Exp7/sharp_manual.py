import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('boy.png')

h, w, c = img.shape

# Sharpening kernel
# kernel = np.array([
#     [0, -1, 0],
#     [-1, 5, -1],
#     [0, -1, 0]
# ])
kernel = np.array([
    [-1, -1, -1],
    [-1, 9, -1],
    [-1, -1, -1]
])

pad = 1
padded = np.pad(img, ((pad,pad),(pad,pad),(0,0)), mode='constant')

sharp = np.zeros((h, w, c), dtype=np.uint8)

# Apply filter
for i in range(h):
    for j in range(w):
        for ch in range(3):
            
            value = 0
            
            for m in range(3):
                for n in range(3):
                    value += padded[i+m, j+n, ch] * kernel[m, n]
            
            # Clip
            value = min(255, max(0, int(value)))
            
            sharp[i, j, ch] = value




# for i in range(h):
#     for j in range(w):
#         for ch in range(3):     
#             value = 0
#             for m in range(3):
#                 for n in range(3):
#                     value += padded[i+m,j+n,ch]*kernel[m,n]


#             value = np.min(255,np.max(0,int(value)))

#             sharp[i,j,ch] = value
# Display
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
sharp_rgb = cv2.cvtColor(sharp, cv2.COLOR_BGR2RGB)

plt.subplot(1,2,1)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(sharp_rgb)
plt.title("Sharpened (Manual)")
plt.axis('off')

plt.show()