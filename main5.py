import cv2

flower = cv2.imread('/Users/adhi/Desktop/Open CV/Lesson3/flower.png')
cv2.imshow('output', flower)

t_lower = 50
t_upper = 250

output = cv2.Canny(flower, t_lower, t_upper)
cv2.imshow('output2', output)

cv2.waitKey(0)
cv2.destroyAllWindows()