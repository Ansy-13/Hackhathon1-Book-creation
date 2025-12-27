#!/usr/bin/env python3

"""
Isaac ROS Perception Node Example

This script demonstrates a basic Isaac ROS perception node that processes
camera images and publishes detections. This is a simplified example
that would be expanded with actual Isaac ROS GPU-accelerated processing.

Author: NVIDIA
License: MIT
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
from vision_msgs.msg import Detection2DArray
from cv_bridge import CvBridge
import cv2
import numpy as np
import yaml


class IsaacPerceptionNode(Node):
    """
    A perception node that processes sensor data using Isaac ROS principles
    """

    def __init__(self):
        super().__init__('isaac_perception_node')

        # Initialize CV bridge for image processing
        self.bridge = CvBridge()

        # Declare parameters
        self.declare_parameter('confidence_threshold', 0.5)
        self.declare_parameter('model_path', '/path/to/trt_model.plan')

        # Get parameters
        self.confidence_threshold = self.get_parameter('confidence_threshold').value
        self.model_path = self.get_parameter('model_path').value

        # Create subscribers
        self.image_sub = self.create_subscription(
            Image,
            'camera/image_raw',
            self.image_callback,
            10
        )

        self.camera_info_sub = self.create_subscription(
            CameraInfo,
            'camera/camera_info',
            self.camera_info_callback,
            10
        )

        # Create publishers
        self.detection_pub = self.create_publisher(
            Detection2DArray,
            'detections',
            10
        )

        self.processed_image_pub = self.create_publisher(
            Image,
            'camera/image_processed',
            10
        )

        # Internal state
        self.camera_info = None
        self.has_model = False

        # Log initialization
        self.get_logger().info('Isaac Perception Node initialized')
        self.get_logger().info(f'Confidence threshold: {self.confidence_threshold}')
        self.get_logger().info(f'Model path: {self.model_path}')

    def camera_info_callback(self, msg):
        """Handle camera info messages"""
        self.camera_info = msg
        self.get_logger().info('Camera info received', throttle_duration_sec=5)

    def image_callback(self, msg):
        """Process incoming image messages"""
        if self.camera_info is None:
            self.get_logger().warn('Waiting for camera info...', throttle_duration_sec=1)
            return

        try:
            # Convert ROS Image to OpenCV
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')

            # Process the image (in a real Isaac ROS implementation,
            # this would use GPU-accelerated processing)
            detections, processed_image = self.process_image(cv_image)

            # Publish detections if any found
            if detections:
                detection_msg = self.create_detection_message(detections, msg.header)
                self.detection_pub.publish(detection_msg)

            # Publish processed image
            processed_msg = self.bridge.cv2_to_imgmsg(processed_image, encoding='bgr8')
            processed_msg.header = msg.header
            self.processed_image_pub.publish(processed_msg)

        except Exception as e:
            self.get_logger().error(f'Error processing image: {str(e)}')

    def process_image(self, cv_image):
        """Process image and detect objects

        In a real Isaac ROS implementation, this would use
        GPU-accelerated processing via TensorRT or other
        NVIDIA-accelerated libraries.
        """
        # For demonstration purposes, we'll simulate detection
        # In a real Isaac ROS implementation, this would use
        # actual GPU-accelerated perception algorithms
        height, width = cv_image.shape[:2]

        # Simulated detections (in real implementation, this would come from actual detection)
        detections = []

        # Example: detect a rectangle in the center of the image
        center_x, center_y = width // 2, height // 2
        rect_width, rect_height = width // 4, height // 4

        # Create a detection if confidence is high enough
        if np.random.random() > 0.3:  # Simulate detection probability
            # Create a detection with proper coordinates
            detection = {
                'center_x': float(center_x),
                'center_y': float(center_y),
                'size': (rect_width, rect_height),
                'confidence': 0.8,  # Simulated confidence
                'label': 'object'
            }
            detections.append(detection)

        # Draw detections on image for visualization
        processed_image = cv_image.copy()
        for det in detections:
            center_x = int(det['center_x'])
            center_y = int(det['center_y'])
            w, h = det['size']

            top_left = (center_x - w//2, center_y - h//2)
            bottom_right = (center_x + w//2, center_y + h//2)

            # Draw rectangle
            cv2.rectangle(processed_image, top_left, bottom_right, (0, 255, 0), 2)

            # Draw label
            cv2.putText(
                processed_image,
                f"{det['label']}: {det['confidence']:.2f}",
                (top_left[0], top_left[1] - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                1
            )

        return detections, processed_image

    def create_detection_message(self, detections, header):
        """Create a Detection2DArray message from detections"""
        detection_array = Detection2DArray()
        detection_array.header = header

        for det in detections:
            if det['confidence'] >= self.confidence_threshold:
                # In a real implementation, you would create actual detection objects
                # For this example, we'll just continue the loop
                continue

        return detection_array


def main(args=None):
    """Main function"""
    rclpy.init(args=args)

    perception_node = IsaacPerceptionNode()

    try:
        rclpy.spin(perception_node)
    except KeyboardInterrupt:
        pass
    finally:
        perception_node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()