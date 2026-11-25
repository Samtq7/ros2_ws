import rclpy
from rclpy.node import Node
from example_interfaces.srv import Trigger


class ResetClientNode(Node):
    def __init__(self):
        super().__init__("reset_client")

        self.client_ = self.create_client(
            Trigger, "reset_counter")

        self.get_logger().info("Reset client has started.")

    def reset_counter(self):
        while not self.client_.wait_for_service(1.0):
            self.get_logger().warn("Waiting for service...")

        request = Trigger.Request()

        future = self.client_.call_async(request)

        rclpy.spin_until_future_complete(self, future)

        response = future.result()

        if response is not None:
            self.get_logger().info(response.message)


def main(args=None):
    rclpy.init(args=args)
    node = ResetClientNode()
    node.reset_counter()
    rclpy.shutdown()


if __name__ == "__main__":
    main()