# import cv2
# import numpy as np
# import matplotlib.pyplot as plt

# # Read image
# img = cv2.imread('boy.png')
# # img = cv2.imread('cat.jpg')

# if img is None:
#     print("Error: Could not read image.")
#     exit()
# # Sharpening kernel
# kernel = np.array([
#     [0, -1, 0],
#     [-1, 5, -1],
#     [0, -1, 0]
# ])

# # Apply filter
# sharpen = cv2.filter2D(img, -1, kernel)

# # Convert for display
# img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# sharp_rgb = cv2.cvtColor(sharpen, cv2.COLOR_BGR2RGB)

# # Display
# plt.subplot(1,2,1)
# plt.imshow(img_rgb)
# plt.title("Original")
# plt.axis('off')

# plt.subplot(1,2,2)
# plt.imshow(sharp_rgb)
# plt.title("Sharpened")
# plt.axis('off')

# plt.show()


import cv2
import numpy as np
import matplotlib.pyplot as plt

def sharpen_image(image_path):
    # 1. Load the image
    # cv2.imread loads in BGR format by default
    img = cv2.imread(image_path)
    if img is None:
        print("Error: Could not load image.")
        return

    # 2. Define the Sharpening Kernel
    # The center value is high, and neighbors are negative to pull out edges.
    kernel = np.array([[0, -1, 0],
                       [-1, 5, -1],
                       [0, -1, 0]])

    # 3. Apply the filter
    # -1 indicates the output image will have the same depth as the source
    sharpened = cv2.filter2D(img, -1, kernel)

    # 4. Convert BGR to RGB for Matplotlib display
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    sharpened_rgb = cv2.cvtColor(sharpened, cv2.COLOR_BGR2RGB)

    # 5. Visualize Results
    plt.figure(figsize=(12, 6))
    
    plt.subplot(1, 2, 1)
    plt.title("Original Image")
    plt.imshow(img_rgb)
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.title("Sharpened Image")
    plt.imshow(sharpened_rgb)
    plt.axis('off')

    plt.tight_layout()
    plt.show()

# To run the function:
sharpen_image('boy.png')