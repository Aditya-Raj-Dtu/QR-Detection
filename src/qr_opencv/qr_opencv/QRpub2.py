import cv2 as cv
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge
from pyzbar import pyzbar

class QRImagePublisher(Node):
    def __init__(self):
        super().__init__('image_publisher')

        # CvBridge for converting OpenCV images to ROS Image
        self.bridge = CvBridge()

        # Publishers
        self.image_pub = self.create_publisher(Image, 'topic_image', 10)
        self.text_pub = self.create_publisher(String, 'topic_text', 10)

        # Timers: separate for image and text
        self.timer_image = self.create_timer(0.05, self.publish_image)   # 20 Hz
        self.timer_text  = self.create_timer(0.5, self.publish_text)     # 2 Hz

        # Camera capture
        self.cap = cv.VideoCapture(0)
        if not self.cap.isOpened():
            self.get_logger().error("Cannot open camera!")
        
        # State
        self.frame_index = 0
        self.last_qr_data = "None"
        self.scanned_qrs = set()

    def publish_image(self):
        try:
            ret, frame = self.cap.read()
            if not ret or frame is None:
                self.get_logger().warn("Camera frame not received")
                return

            # Detect QR codes
            barcodes = pyzbar.decode(frame)
            for barcode in barcodes:
                qr_data = barcode.data.decode("utf-8")
                if qr_data not in self.scanned_qrs:
                    self.scanned_qrs.add(qr_data)
                    self.get_logger().info(f"New QR detected: {qr_data}")
                self.last_qr_data = qr_data

                # Draw rectangle and text
                x, y, w, h = barcode.rect
                cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv.putText(frame, qr_data, (x, y - 30),
                           cv.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 2)

            # Resize for RViz (optional)
            frame_resized = cv.resize(frame, (640, 480), interpolation=cv.INTER_AREA)

            # Convert to ROS Image and publish
            msg = self.bridge.cv2_to_imgmsg(frame_resized, encoding="bgr8")
            self.image_pub.publish(msg)
            self.get_logger().info(f"Published frame {self.frame_index}")
            self.frame_index += 1

        except Exception as e:
            self.get_logger().error(f"Exception in publish_image: {e}")

    def publish_text(self):
        try:
            msg = String()
            msg.data = f"Index: {self.frame_index} | QR Data: {self.last_qr_data}"
            self.text_pub.publish(msg)
            # self.get_logger().info(f"Published QR text: {msg.data}")
        except Exception as e:
            self.get_logger().error(f"Exception in publish_text: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = QRImagePublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.cap.release()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()
