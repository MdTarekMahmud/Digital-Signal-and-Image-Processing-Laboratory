import cv2
import numpy as np
import sys

# Function to resize image
def resize_image(img, width=600, height=400):
    return cv2.resize(img, (width, height))

# Load the image
img = cv2.imread('butterfly.png')

# Check if image loaded properly
if img is None:
    print("Error: Image not found!")
    sys.exit()

# Define sharpening kernel
kernel = np.array([[0, -1, 0],
                   [-1, 5, -1],
                   [0, -1, 0]])

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply sharpening filter
sharp_gray = cv2.filter2D(gray, -1, kernel)
sharp_rgb = cv2.filter2D(img, -1, kernel)

# Resize images for display
img_r = resize_image(img)
gray_r = resize_image(gray)
sharp_gray_r = resize_image(sharp_gray)
sharp_rgb_r = resize_image(sharp_rgb)

# Display images
cv2.imshow('Original Image', img_r)
cv2.imshow('Grayscale Image', gray_r)
cv2.imshow('Sharpened Grayscale', sharp_gray_r)
cv2.imshow('Sharpened RGB', sharp_rgb_r)

# Wait for key press and close windows
cv2.waitKey(0)
cv2.destroyAllWindows()

# Save processed images
cv2.imwrite('sharp_gray.jpg', sharp_gray)
cv2.imwrite('sharp_rgb.jpg', sharp_rgb)