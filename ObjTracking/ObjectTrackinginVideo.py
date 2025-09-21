import cv2
cap = cv2.VideoCapture("ballon.mp4")  
tracker=cv2.TrackerCSRT_create()  
ret, frame = cap.read()
if not ret:
    print("Error: Cannot read video")
    cap.release()
    exit()
bbox = cv2.selectROI("Tracking", frame, fromCenter=False, showCrosshair=True)
tracker.init(frame, bbox)

while True:
    ret, frame=cap.read()
    if not ret:
        break
    success, bbox=tracker.update(frame)
    
    if success:
        x,y,w,h=[int(v) for v in bbox]
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        cv2.putText(frame,"Tracking",(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,255,0),2)
    else:
        cv2.putText(frame, "Lost Tracking", (50, 50),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,0,255),2)
    cv2.imshow("Object Tracking", frame)
    k=cv2.waitKey(30) & 0xff 
    if k == 27 :
        break
cap.release()
cv2.destroyAllWindows()
