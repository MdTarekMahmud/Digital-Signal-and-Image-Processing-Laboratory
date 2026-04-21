import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read image
img = cv2.imread('boy.png')

h, w, c = img.shape

# Output image
smooth = np.zeros((h, w, c), dtype=np.uint8)

k = 3
pad = k // 2

# Better padding (replicate edges instead of zero)
padded = np.pad(img, ((pad,pad),(pad,pad),(0,0)), mode='edge')

# Apply average filter
for i in range(h):
    for j in range(w):
        for ch in range(3):
            
            total = 0
            
            for m in range(k):
                for n in range(k):
                    total += int(padded[i+m, j+n, ch])   # convert to int
            
            avg = total // (k*k)
            
            # Clip (safety)
            avg = min(255, max(0, avg))
            
            smooth[i, j, ch] = avg

# Convert for display
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
smooth_rgb = cv2.cvtColor(smooth, cv2.COLOR_BGR2RGB)

# Display
plt.subplot(1,2,1)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(smooth_rgb)
plt.title("Smoothed (Fixed Manual)")
plt.axis('off')

plt.show()