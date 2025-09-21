import cv2
cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
#image
'''
img= cv2.imread("twilight.jpg")
gray_img=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
faces_img=cascade.detectMultiScale(gray_img,scaleFactor=1.1,minNeighbors=5)

for (x, y, w, h) in faces_img:
    cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
cv2.imshow("Face Detection-Photo",img) 
'''
#live webcam
cap = cv2.VideoCapture(0)
cap.set(3,600) 
cap.set(4,400)
while True:
    ret,live = cap.read()  
    img = cv2.flip(live,1)
    gray = cv2.cvtColor(img,7) 
    faces = cascade.detectMultiScale(gray,1.5,5)
    for (x,y,w,h) in faces:
        cv2.rectangle(live,(x,y),(x+w,y+h),(0,255,0),2)
        roi_gray = gray[y:y+h,x:x+w] 
        roi_col = img[y:y+h,x:x+w]
    cv2.imshow("Face Detection-Webcam",live) 
    k = cv2.waitKey(30) & 0xff 
    if k == 27: 
        break
cap.release() 
cv2.destroyAllWindows()
