import numpy as np
import cv2
# read image
img=cv2.imread("objects.jpg")
#convert to HSV
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
# upper & lower range of HSV
#red
'''
lower_red1= np.array([0, 120, 70])
upper_red1= np.array([10, 255, 255])
lower_red2= np.array([170, 120, 70])
upper_red2= np.array([180, 255, 255])
mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
mask = mask1 | mask2
res=cv2.bitwise_and(img,img,mask=mask)'''

#green
'''
lower_green = np.array([40, 70, 70])
upper_green = np.array([80, 255, 255])
mask=cv2.inRange(hsv,lower_green,upper_green)
res=cv2.bitwise_and(img,img,mask=mask)'''

#blue
lower_blue  = np.array([100, 150, 0])
upper_blue = np.array([140, 255, 255])
mask=cv2.inRange(hsv,lower_blue,upper_blue)
res=cv2.bitwise_and(img,img,mask=mask)
'''
#pink
lower_pink=np.array([145,100,100])
upper_pink=np.array([170,255,255])
mask=cv2.inRange(hsv,lower_pink,upper_pink)
res=cv2.bitwise_and(img,img,mask=mask)'''
#rectange box and contours
contours, _ = cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
for cnt in contours:
    area = cv2.contourArea(cnt)
    if area > 500:  # filter small noise
        x, y, w, h = cv2.boundingRect(cnt)
        cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
cv2.imshow("Original",img)
cv2.imshow("Mask",mask)
cv2.imshow("Blue Objects",res)
cv2.waitKey(0)
cv2.destroyAllWindows()
      


