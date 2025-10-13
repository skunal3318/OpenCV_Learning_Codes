import cv2 as cv

img = cv.imread('sample_image.jpg')
cv.imshow('sample_image', img)

cv.waitKey(0)
