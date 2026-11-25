import rclpy
from rclpy.node import Node
from example_interfaces.msg import Float64
import random

class TemperatureSensorNode(Node):
    def __init__(self):
        super().__init__("temperature_sensor")

        self.get_logger().info("Temperature sensor has been started.")

        self.publisher_ = self.create_publisher(Float64, "temperature", 10)

        self.timer_ = self.create_timer(1.0, self.publish_temperature)

    def publish_temperature(self):
        temperature = random.uniform(15.0, 45.0)
        msg = Float64()
        msg.data = temperature
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = TemperatureSensorNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
