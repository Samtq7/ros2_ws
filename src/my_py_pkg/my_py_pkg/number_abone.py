#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64

class NumberAbone(Node):
    def __init__(self):
        super().__init__("number_abone")
        self.subscriber_ = self.create_subscription(
            Int64,
            "robot_news",
            self.callback_number,
            10
        )
        self.get_logger().info("Number abone has been started.")

    def callback_number(self, msg: Int64):
        self.get_logger().info(f"Received number : {msg.data}")


def main(args=None):
    rclpy.init(args=args)
    node = NumberAbone()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()