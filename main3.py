import cv2

flower = cv2.imread('/Users/adhi/Desktop/Open CV/Lesson3/flower.png')
cv2.imshow('output', flower)

output1 = cv2.rotate(flower, cv2.ROTATE_90_CLOCKWISE)
cv2.imshow('output1', output1)

output2 = cv2.rotate(flower, cv2.ROTATE_180)
cv2.imshow('output2', output2)

output3 = cv2.rotate(flower, cv2.ROTATE_90_COUNTERCLOCKWISE)
cv2.imshow('output3', output3)

cv2.waitKey(0)
cv2.destroyAllWindows()