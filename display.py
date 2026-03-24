import cv2

x=cv2.imread("example.jpg")

cv2.namedWindow("Codingal",cv2.WINDOW_NORMAL)
cv2.resizeWindow("Codingal",400,500)
cv2.imshow("Codingal",x)
cv2.waitKey(0)

cv2.destroyAllWindows()

print("the dimension of image is",x.shape)