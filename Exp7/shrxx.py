import cv2
import numpy as np
import matplotlib.pyplot as plt

def unsharp_mask(image_path, sigma=1.0, strength=1.5):
    # 1. Load the image
    img = cv2.imread(image_path)
    if img is None:
        print("Error: Image not found.")
        return

    # 2. Apply Gaussian Blur to create the "mask"
    # ksize=(0,0) allows the function to determine kernel size based on sigma
    blurred = cv2.GaussianBlur(img, (0, 0), sigma)

    # 3. Calculate the sharpened image
    # Formula: sharpened = original + (original - blurred) * amount
    # We use cv2.addWeighted for efficiency:
    # dst = src1 * alpha + src2 * beta + gamma
    sharpened = cv2.addWeighted(img, 1.0 + strength, blurred, -strength, 0)

    # 4. Display results
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    sharpened_rgb = cv2.cvtColor(sharpened, cv2.COLOR_BGR2RGB)

    plt.figure(figsize=(12, 6))
    plt.subplot(1, 2, 1)
    plt.title("Original")
    plt.imshow(img_rgb)
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.title(f"Unsharp Mask (Strength: {strength})")
    plt.imshow(sharpened_rgb)
    plt.axis('off')

    plt.show()

# Execution
unsharp_mask('boy.png', sigma=2.0, strength=0.8)