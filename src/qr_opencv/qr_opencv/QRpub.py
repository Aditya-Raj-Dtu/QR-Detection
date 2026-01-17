import cv2 as cv
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
# from my_interfaces.msg import Float
from cv_bridge import CvBridge
from pyzbar import pyzbar
from std_msgs.msg import String

class ImagePublisher(Node):
    def __init__(self):
        super().__init__('image_publisher')
        self.bridge = CvBridge()
        self.time_period = 0.02  # seconds

        self.publisher_ = self.create_publisher(Image, 'topic_image', 10)
        self.timer = self.create_timer(self.time_period, self.timer_callback)
        
        self.publisher_2 = self.create_publisher(String, 'topic_text', 10)
        self.timer_period_2= 0.5  # seconds
        self.timer_2= self.create_timer(self.timer_period_2, self.timer_callback_2)

        self.cap = cv.VideoCapture(0)

        self.ind = 0
        self.i = 0
        # self.detector = cv.QRCodeDetector()
        self.scanned_qrs = set()
        self.qr_data = "None"

    def timer_callback(self):
            ret, frame = self.cap.read()

            # retval, data, points, _ = self.detector.detectAndDecodeMulti(frame)

            # if retval and points is not None:
            #     for i, qr_data in enumerate(data):
            #         if qr_data and qr_data not in self.scanned_qrs:
            #             # print(f"New QR detected: {qr_data}")
            #             self.scanned_qrs.add(qr_data)

            # # Draw bounding box
            # if points is None:
            #     self.get_logger().debug("No QR code detected in current frame")
            #     pts = np.array([
            #         [0, 0],
            #         [1, 1,],
            #         [0,1],
            #         [1,0]
            #     ]) 
            #     qr_data = ''
            #     # return
            # else:
            #     pts = points[i].astype(int)

            # for j in range(4):
            #     cv.line(frame, tuple(pts[j]), tuple(pts[(j + 1) % 4]), (0, 255, 0), 2)

            # # Put QR data text
            # x, y = pts[0]

            barcodes = pyzbar.decode(frame)

            for barcode in barcodes:
                self.qr_data = barcode.data.decode("utf-8")

                if self.qr_data not in self.scanned_qrs:
                    self.scanned_qrs.add(self.qr_data)
                    self.get_logger().info(f"New QR detected: {self.qr_data}")

                # Bounding box
                x, y, w, h = barcode.rect

                cv.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (0, 255, 0),
                    2
                )

                cv.putText(
                    frame,
                    self.qr_data,
                    (x, y - 10),
                    cv.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2
                )


            frame = cv.resize(frame,(1000,1000),interpolation=cv.INTER_AREA)
            msg = self.bridge.cv2_to_imgmsg(frame, encoding="bgr8")
            self.publisher_.publish(msg)
            # self.get_logger().info(f"Qr_data : {qr_data}")
            self.get_logger().info(f"Data no :: {self.ind}")
            self.ind += 1
            # cv.putText(frame, qr_data, (x, y - 10),
            #             cv.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    def timer_callback_2(self):
        msg = String()
        msg.data = f'index : {self.i}\n data : {self.qr_data}'
        self.publisher_2.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1


def main(args=None):
    rclpy.init(args=args)
    image_publisher = ImagePublisher()
    rclpy.spin(image_publisher)
    image_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
