import rclpy
from rclpy.node import Node
from example_interfaces.msg import Float64

class TemperatureMonitorNode(Node):
    def __init__(self):
        super().__init__("temperature_monitor")
        self.subscriber_ = self.create_subscription(
            Float64, "temperature", self.callback_temperature, 10)
        self.get_logger().info("Temperature Monitor has been started")

    def callback_temperature(self, msg):
        temperature = msg.data

        if temperature < 20:
            self.get_logger().warn(f"Low temperature: {temperature:.2f} C")

        elif temperature > 35:
            self.get_logger().warn(f"High temperature: {temperature:.2f} C")

        else:
            self.get_logger().info(f"Normal temperature: {temperature:.2f} C")

def main(args=None):
    rclpy.init(args=args)
    node = TemperatureMonitorNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()