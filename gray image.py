import cv2

x=cv2.imread("example.jpg")

gray=cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
M11=cv2.resize(gray,(300,500))
cv2.imshow("Gray image is",M11)
key=cv2.waitKey(0)
if key== ord('s'):
    cv2.imwrite("gray.jpg",M11)
    print("Image saved")
else:
    exit()

cv2.destroyAllWindows()
print("the shape of the image is",M11.shape)
    

