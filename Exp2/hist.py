# import cv2
# import matplotlib.pyplot as plt

# # Step 1: Read input image
# img = cv2.imread('boy.png')   # replace with your image path

# # Step 2: Convert to grayscale
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# # Step 3: Calculate histogram
# hist = cv2.calcHist([gray], [0], None, [256], [0,255])
# # hist = cv2.calcHist()

# # Step 4: Show original image
# plt.subplot(1,2,1)
# plt.imshow(gray, cmap='gray')
# plt.title("Grayscale Image")
# plt.axis('off')

# # Step 5: Show histogram
# plt.subplot(1,2,2)
# plt.hist(hist.ravel(),bins=256)
# plt.title("Histogram")
# plt.xlabel("Pixel Value")
# plt.ylabel("Frequency")

# # Step 6: Display
# plt.show()



import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read image
image_path = "boy.png"
img = cv2.imread(image_path)

# Check if image loaded
if img is None:
    print("Error: Could not read image.")
    exit()

# Convert BGR (OpenCV default) to RGB
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Calculate statistics
mean_val = np.mean(gray)
min_val = np.min(gray)
max_val = np.max(gray)

print("Image Statistics:")
print(f"Mean: {mean_val:.2f}")
print(f"Min: {min_val}")
print(f"Max: {max_val}")

# Show image
plt.figure()
plt.subplot(121)
plt.imshow(img_rgb)
plt.title("Original Image")
plt.axis("off")

# Plot histogram
plt.subplot(122)
plt.hist(gray.ravel(), bins=256)
plt.title("Grayscale Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")

plt.show()