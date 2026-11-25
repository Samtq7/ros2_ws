import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64


class CounterDisplayNode(Node):
    def __init__(self):
        super().__init__("counter_display")

        self.subscriber_ = self.create_subscription(
            Int64, "counter_total", self.callback_counter, 10)

        self.get_logger().info("Counter display has started.")

    def callback_counter(self, msg):
        self.get_logger().info(f"Counter: {msg.data}")


def main(args=None):
    rclpy.init(args=args)
    node = CounterDisplayNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()