# import cv2

# cap = cv2.VideoCapture(0)
# detector = cv2.QRCodeDetector()
# scanned_qrs = set()

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     # Correct unpacking for OpenCV >=4.8
#     retval, data, points, _ = detector.detectAndDecodeMulti(frame)

#     if retval and points is not None:
#         for i, qr_data in enumerate(data):
#             if qr_data and qr_data not in scanned_qrs:
#                 print(f"New QR detected: {qr_data}")
#                 scanned_qrs.add(qr_data)

#             # Draw bounding box
#             pts = points[i].astype(int)
#             for j in range(4):
#                 cv2.line(frame, tuple(pts[j]), tuple(pts[(j + 1) % 4]), (0, 255, 0), 2)

#             # Put QR data text
#             x, y = pts[0]
#             cv2.putText(frame, qr_data, (x, y - 10),
#                         cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

#     cv2.imshow("QR Scanner", frame)

#     if cv2.waitKey(1) == 97:
#         break

# cap.release()
# cv2.destroyAllWindows()

import cv2
from pyzbar import pyzbar

cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    print(pyzbar.decode(frame))

    if cv2.waitKey(1) == 97:
        break
