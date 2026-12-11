import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class OrderClientNode(Node):

    def __init__(self):
        super().__init__("order_client")

        self.client_ = self.create_client(
            AddTwoInts,
            "/add_order"
        )

        self.get_logger().info("Order Client Started")

    def send_order(self, warehouse_id, quantity):

        while not self.client_.wait_for_service(1.0):
            self.get_logger().info("Waiting for service...")

        request = AddTwoInts.Request()

        request.a = warehouse_id
        request.b = quantity

        future = self.client_.call_async(request)

        rclpy.spin_until_future_complete(self, future)

        response = future.result()

        if response is not None:
            self.get_logger().info(
                f"Warehouse: {warehouse_id} | "
                f"Accepted: {response.sum}"
            )

def main(args=None):
    rclpy.init(args=args)

    node = OrderClientNode()

    node.send_order(1, 3)
    node.send_order(2, 2)
    node.send_order(3, 5)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()