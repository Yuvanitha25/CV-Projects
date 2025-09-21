import cv2
#import matplotlib.pyplot as plt
img=cv2.imread("clock.jpg")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
g=cv2.GaussianBlur(img,(9,9),0)
edges=cv2.Canny(g,threshold1=100,threshold2=200)
cv2.imshow("Original",img)
cv2.imshow("Canny Edges",edges)
cv2.imshow("Gray",gray)
cv2.waitKey(0)
cv2.destroyAllWindows()
