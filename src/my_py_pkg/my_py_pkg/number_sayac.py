#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64

class NumberSayac(Node):
    def __init__(self):
        super().__init__("number_sayac")

        self.counter_ = 1

        self.publisher_ = self.create_publisher(
            Int64, "robot_news", 10
        )

        self.timer_ = self.create_timer(
            0.5, self.publish_number
        )

        self.get_logger().info("Number sayac started.")

    def publish_number(self):
       msg = Int64()
       msg.data = self.counter_
       self.publisher_.publish(msg)
       self.get_logger().info(f"Publishing: {self.counter_}")
       self.counter_ += 1


def main(args=None):
    rclpy.init(args=args)
    node = NumberSayac()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()