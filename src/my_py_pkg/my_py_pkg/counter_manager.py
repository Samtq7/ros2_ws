import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
from example_interfaces.srv import Trigger

class CounterManagerNode(Node):
    def __init__(self):
        super().__init__("counter_manager")
        self.counter_ = 0
        self.subscriber_ = self.create_subscription(
            Int64, "number", self.callback_number, 10)
        self.publisher_ = self.create_publisher(
            Int64, "counter_total", 10)
        self.server_ = self.create_service(
            Trigger, "reset_counter", self.callback_reset)
        self.get_logger().info("Counter Manager has been started.")

    def callback_number(self, msg):
        self.counter_ += msg.data
        self.publish_counter()

    def publish_counter(self):
        msg = Int64()
        msg.data = self.counter_
        self.publisher_.publish(msg)

    def callback_reset(self, request, response):
        self.counter_ = 0
        self.publish_counter()
        response.success = True
        response.message = "Counter has been reset."
        return response

def main(args=None):
    rclpy.init(args=args)
    node = CounterManagerNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()