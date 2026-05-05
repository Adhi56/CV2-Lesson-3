import cv2

flower = cv2.imread('/Users/adhi/Desktop/Open CV/Lesson3/flower.png')
cv2.imshow('output', flower)

(row, column) = flower.shape[0:2]
M = cv2.getRotationMatrix2D((column / 2, row / 2), 45, 1)
output = cv2.warpAffine(flower, M, (column, row))
cv2.imshow('output1', output)

M2 = cv2.getRotationMatrix2D((column / 2, row / 2), 75, 1)
output1 = cv2.warpAffine(flower, M2, (column, row))
cv2.imshow('output2', output1)

cv2.waitKey(0)
cv2.destroyAllWindows()