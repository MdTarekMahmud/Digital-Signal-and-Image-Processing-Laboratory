import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read image
img = cv2.imread('boy.png')
if img is None:
    print("Error: Could not read image.")
    exit()

# Apply contrast enhancement
alpha = 1.5   # contrast factor
contrast = cv2.convertScaleAbs(img, alpha=alpha, beta=0)

# Convert for display
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
con_rgb = cv2.cvtColor(contrast, cv2.COLOR_BGR2RGB)

# Display
plt.subplot(1,2,1)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(con_rgb)
plt.title("Contrast Enhanced")
plt.axis('off')

plt.show()