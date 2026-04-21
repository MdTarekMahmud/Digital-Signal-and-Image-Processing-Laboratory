# import cv2
# import numpy as np
# import matplotlib.pyplot as plt

# img = cv2.imread('boy.png')

# h, w, c = img.shape   # c = 3 channels

# negative = np.zeros((h, w, 3), dtype=np.uint8)

# for i in range(h):
#     for j in range(w):
#         for k in range(3):   # loop through B, G, R
#             negative[i, j, k] = 255 - img[i, j, k]

# # Convert for display
# img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# neg_rgb = cv2.cvtColor(negative, cv2.COLOR_BGR2RGB)

# plt.subplot(1,2,1)
# plt.imshow(img_rgb)
# plt.title("Original")
# plt.axis('off')

# plt.subplot(1,2,2)
# plt.imshow(neg_rgb)
# plt.title("Negative")
# plt.axis('off')

# plt.show()

import cv2
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Read image
img = cv2.imread('boy.png')

# Step 2: Get dimensions
h, w, c = img.shape

# Step 3: Initialize channels
b = np.zeros((h, w), dtype=np.uint8)
g = np.zeros((h, w), dtype=np.uint8)
r = np.zeros((h,w),dtype=np.uint8)

# Step 4: Separate channels manually
for i in range(h):
    for j in range(w):
        b[i, j] = img[i, j, 0]
        g[i, j] = img[i, j, 1]
        r[i, j] = img[i, j, 2]

# Step 5: Apply negative on each channel
b_neg = 255 - b
g_neg = 255 - g
r_neg = 255 - r

# Step 6: Merge back
negative_img = cv2.merge((b_neg, g_neg, r_neg))

# Step 7: Convert for display
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
neg_rgb = cv2.cvtColor(negative_img, cv2.COLOR_BGR2RGB)

# Step 8: Show ONLY original and negative
plt.subplot(1,2,1)
plt.imshow(img_rgb)
plt.title("Original Image")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(neg_rgb)
plt.title("Negative Image")
plt.axis('off')

plt.show()