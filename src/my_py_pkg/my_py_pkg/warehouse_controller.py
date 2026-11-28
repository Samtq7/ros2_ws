import math
import rclpy
from std_msgs.msg import Int64MultiArray
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from my_py_pkg.warehouse_map import warehouses, delivery_point


class WarehouseControllerNode(Node):

    def __init__(self):
        super().__init__("warehouse_controller")

        self.orders_ = []
        self.pose_ = None
        self.target_ = None
        self.state_ = "IDLE"

        self.create_service(AddTwoInts, "/add_order", self.order_callback)
        self.create_subscription(Pose, "/turtle1/pose", self.pose_callback, 10)
        self.publisher_ = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)

        self.create_timer(0.1, self.move_robot)

        self.get_logger().info("Warehouse Controller Started")

        self.completed_ = 0
        self.pending_ = 0

        self.status_pub_ = self.create_publisher(
        Int64MultiArray, "/warehouse_status", 10
        )

        self.create_timer(0.5, self.publish_status)

    def order_callback(self, request, response):
        if request.a not in warehouses or request.b <= 0:
            response.sum = 0
            return response

        for i in range(request.b):
            self.orders_.append(request.a)

        self.pending_ += request.b

        response.sum = request.b
        return response

    def pose_callback(self, msg):
        self.pose_ = msg

    def move_to_target(self):
        dx = self.target_[0] - self.pose_.x
        dy = self.target_[1] - self.pose_.y

        distance = math.hypot(dx, dy)
        angle = math.atan2(dy, dx) - self.pose_.theta
        angle = math.atan2(math.sin(angle), math.cos(angle))

        msg = Twist()

        if distance < 0.08:
            self.publisher_.publish(msg)
            return True

        if abs(angle) > 0.05:
            msg.angular.z = 4.0 * angle
        else:
            msg.linear.x = min(3.0, distance * 5.0)

        self.publisher_.publish(msg)
        return False

    def move_robot(self):
        if self.pose_ is None:
            return

        if self.state_ == "IDLE":
            if self.orders_:
                warehouse_id = self.orders_.pop(0)
                self.target_ = warehouses[warehouse_id]
                self.state_ = "WAREHOUSE"

        elif self.state_ == "WAREHOUSE":
            if self.move_to_target():
                self.get_logger().info("Package Received")
                self.target_ = delivery_point
                self.state_ = "DELIVERY"

        elif self.state_ == "DELIVERY":
            if self.move_to_target():

                self.completed_ += 1
                self.pending_ -= 1

                self.get_logger().info("Delivery Completed")
                self.state_ = "IDLE"

    def publish_status(self):
        msg = Int64MultiArray()

        msg.data = [self.completed_, self.pending_]

        self.status_pub_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = WarehouseControllerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
