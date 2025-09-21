import cv2
from pyzbar import pyzbar
# Load Image
image = cv2.imread("innovators_qr.png")
# Detect and Decode
decoded_objects = pyzbar.decode(image)
for obj in decoded_objects:
    # Draw rectangle
    (x, y, w, h) = obj.rect
    cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)
    # Extract data
    qr_data = obj.data.decode("utf-8")
    qr_type = obj.type
    print(f"Detected {qr_type}: {qr_data}")
    # Show text on image
    cv2.putText(image, qr_data, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 
                0.6, (255, 0, 0), 2)
# Show result
cv2.imshow("QR Code Scanner", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
