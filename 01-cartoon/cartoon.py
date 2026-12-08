import cv2 as cv
img = cv.imread("photo.jpg")
for _ in range(6):
    img = cv.bilateralFilter(img, 9, 75, 75)
gray = cv.medianBlur(cv.cvtColor(img, cv.COLOR_BGR2GRAY), 7)
edges = cv.adaptiveThreshold(gray, 255, cv.ADAPTIVE_THRESH_MEAN_C, cv.THRESH_BINARY, 9, 6)
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
hsv[..., 1] = cv.multiply(hsv[..., 1], 1.5)
img = cv.cvtColor(hsv, cv.COLOR_HSV2BGR) // 20 * 20
cv.imwrite("cartoon.jpg", cv.bitwise_and(img, img, mask=edges))
