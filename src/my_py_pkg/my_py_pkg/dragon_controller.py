import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from turtlesim.srv import SetPen
from my_py_pkg.dragon_pattern import dragon_points


class DragonControllerNode(Node):
    def __init__(self):
        super().__init__("dragon_controller")

        self.publisher_ = self.create_publisher(
            Twist, "/turtle1/cmd_vel", 10
        )

        self.subscriber_ = self.create_subscription(
            Pose, "/turtle1/pose", self.pose_callback, 10
        )

        self.pose_ = None

        self.points_ = dragon_points
        self.index_ = 0

        self.timer_ = self.create_timer(
            0.05, self.move_turtle
        )

        self.get_logger().info("Dragon Controller Started")

        self.aligned_ = False

        self.pen_client_ = self.create_client(
        SetPen, "/turtle1/set_pen"
        )

        self.pen_future_ = None
        self.pen_off_ = None

    def pose_callback(self, msg):
        self.pose_ = msg

    def set_pen(self, off, r=255, g=255, b=255, width=3):
        if self.pen_future_ is not None:
            if not self.pen_future_.done():
                return False

            self.pen_future_.result()
            self.pen_future_ = None

        pen_state = (off, r, g, b, width)

        if self.pen_off_ == pen_state:
            return True

        if not self.pen_client_.service_is_ready():
            return False

        request = SetPen.Request()
        request.r = r
        request.g = g
        request.b = b
        request.width = width
        request.off = off

        self.pen_future_ = self.pen_client_.call_async(request)
        self.pen_off_ = pen_state

        return False

    def move_turtle(self):
        if self.pose_ is None:
            return

        target_x, target_y, draw, r, g, b, width = self.points_[self.index_]

        dx = target_x - self.pose_.x
        dy = target_y - self.pose_.y

        distance = math.hypot(dx, dy)

        target_angle = math.atan2(dy, dx)
        angle_error = target_angle - self.pose_.theta

        angle_error = math.atan2(
            math.sin(angle_error),
            math.cos(angle_error)
        )

        msg = Twist()

        if distance < 0.05:
            self.publisher_.publish(msg)

            if not self.set_pen(1):
                return

            self.index_ += 1
            self.aligned_ = False

            if self.index_ >= len(self.points_):
                self.timer_.cancel()
                self.get_logger().info("Drawing Completed")

            return

        if not self.aligned_:
            if self.set_pen(1):
                if abs(angle_error) > 0.003:
                    msg.angular.z = 2.0 * angle_error
                else:
                    self.aligned_ = True
        else:
            if self.set_pen(0 if draw else 1, r, g, b, width):
                speed = 64.0 if draw else 128.0
                msg.linear.x = min(speed, distance / 0.1)

        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = DragonControllerNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()