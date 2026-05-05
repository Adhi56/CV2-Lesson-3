import cv2

flower = cv2.imread('/Users/adhi/Desktop/Open CV/Lesson3/flower.png')
cv2.imshow('output', flower)

output = cv2.cvtColor(flower , cv2.COLOR_BGR2HSV)
cv2.imshow('output2', output )

cv2.waitKey(0)
cv2.destroyAllWindows()