import cv2
import numpy as np

img = cv2.imread('/Users/adhi/Desktop/Open CV/Lesson2/flower.png')

cv2.imshow('original', img)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('grayscale', gray)

average_gray = np.mean(img, axis=2).astype(np.uint8)
cv2.imshow('average grayscale', average_gray)

edges = cv2.Canny(img, 100, 200)
cv2.imshow('edge detection', edges)

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
cv2.imshow('hsv image', hsv)

height, width = img.shape[:2]

rotation_matrix = cv2.getRotationMatrix2D((width / 2, height / 2), 45, 1)

rotated = cv2.warpAffine(img, rotation_matrix, (width, height))
cv2.imshow('rotated image', rotated)

cv2.waitKey(0)
cv2.destroyAllWindows()