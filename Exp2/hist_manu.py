import cv2
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Read image
img = cv2.imread('boy.png')

# Step 2: Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Step 3: Get height and width
h, w = gray.shape

# Step 4: Initialize histogram
hist = np.zeros(256)

# Step 5: Loop using h and w
for i in range(h):
    for j in range(w):
        pixel = gray[i, j]
        hist[pixel] += 1

# Step 6: Display image
plt.subplot(1,2,1)
plt.imshow(gray, cmap='gray')
plt.title("Grayscale Image")
plt.axis('off')

# Step 7: Display histogram
plt.subplot(1,2,2)
plt.plot(hist, color='blue')
plt.title("Manual Histogram (h,w loop)")
plt.xlabel("Pixel Value")
plt.ylabel("Frequency")

plt.show()


# import cv2
# import matplotlib.pyplot as plt
# import numpy as np

# # Read image
# img = cv2.imread('boy.png')

# # Convert to grayscale
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# # Get height and width
# h, w = gray.shape

# # Manual histogram
# hist = np.zeros(256)

# for i in range(h):
#     for j in range(w):
#         pixel = gray[i, j]
#         hist[pixel] += 1

# # Display image
# plt.subplot(1,2,1)
# plt.imshow(gray, cmap='gray')
# plt.title("Grayscale Image")
# plt.axis('off')

# # Display histogram as bars (THIS IS THE CHANGE)
# plt.subplot(1,2,2)
# plt.bar(range(256), hist, width=1.0)
# plt.title("Bar Histogram")
# plt.xlabel("Pixel Value")
# plt.ylabel("Frequency")

# plt.show()