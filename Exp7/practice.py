import cv2
import numpy as np
import sys
from matplotlib import pyplot as plt

def resize_img(img,width=600,height=400):
    return cv2.resize(img,(width,height))
img = cv2.imread('butterfly.png')

if img is None:
    print("eORR")
    sys.exit()


kernel = np.array([[0, -1, 0],
                   [-1, 5, -1],
                   [0, -1, 0]])

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

sharp = cv2.filter2D(img,-1,kernel)

sharp_r = resize_img(sharp)

cv2.imshow('ori',img)
cv2.imshow('sh',sharp_r)
cv2.waitKey(0)
cv2.destroyAllWindows()


sharp_r = cv2.cvtColor(sharp_r,cv2.COLOR_BGR2RGB)

plt.imshow(sharp_r)
plt.show()
