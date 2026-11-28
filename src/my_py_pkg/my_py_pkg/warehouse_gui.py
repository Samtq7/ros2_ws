import sys
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtGui import QPainter, QColor, QFont
from PyQt5.QtCore import Qt, QRectF
from my_py_pkg.warehouse_map import warehouses, delivery_point
import math
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from PyQt5.QtCore import QTimer
from std_msgs.msg import Int64MultiArray

class WarehouseGuiNode(Node):

    def __init__(self):
        super().__init__("warehouse_gui")

        self.x = 5.5
        self.y = 5.5
        self.theta = 0.0

        self.create_subscription(
            Pose, "/turtle1/pose", self.pose_callback, 10
        )

        self.completed_ = 0
        self.pending_ = 0

        self.create_subscription(
        Int64MultiArray,
        "/warehouse_status",
        self.status_callback,
        10
        )

    def pose_callback(self, msg):
        self.x = msg.x
        self.y = msg.y
        self.theta = msg.theta

    def status_callback(self, msg):
        self.completed_ = msg.data[0]
        self.pending_ = msg.data[1]

class WarehouseWindow(QWidget):

    def __init__(self, node):
        super().__init__()

        self.node_ = node

        self.setWindowTitle("Warehouse Robot System")
        self.setFixedSize(800, 600)
        self.setStyleSheet("background-color: #0f172a;")

        self.timer_ = QTimer()
        self.timer_.timeout.connect(self.update_robot)
        self.timer_.start(30)

    def convert_coordinates(self, x, y):
        screen_x = 50 + x * 63
        screen_y = 550 - y * 43

        return screen_x, screen_y

    def draw_title(self, painter):
        painter.setPen(QColor("white"))
        painter.setFont(QFont("Arial", 18))
        painter.drawText(QRectF(0, 0, 800, 50),
                         Qt.AlignCenter, "WAREHOUSE ROBOT SYSTEM")

    def draw_grid(self, painter):
        painter.setPen(QColor("#334155"))

        for x in range(50, 751, 50):
            painter.drawLine(x, 70, x, 550)

        for y in range(70, 551, 40):
            painter.drawLine(50, y, 750, y)

    def draw_area(self, painter, x, y, color, name):
        x, y = self.convert_coordinates(x, y)

        rect = QRectF(x - 60, y - 40, 120, 80)

        painter.setBrush(QColor(color))
        painter.setPen(Qt.NoPen)
        painter.drawRoundedRect(rect, 8, 8)

        painter.setPen(QColor("white"))
        painter.drawText(rect, Qt.AlignCenter, name)

    def draw_robot(self, painter):
        x, y = self.convert_coordinates(
            self.node_.x, self.node_.y
        )

        painter.save()

        painter.translate(x, y)
        painter.rotate(-math.degrees(self.node_.theta))

        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor("#3b82f6"))
        painter.drawRoundedRect(QRectF(-25, -20, 50, 40), 8, 8)

        painter.setBrush(QColor("#94a3b8"))

        for wheel_x in [-18, 8]:
            painter.drawRect(QRectF(wheel_x, -25, 10, 8))
            painter.drawRect(QRectF(wheel_x, 17, 10, 8))

        painter.setBrush(QColor("white"))
        painter.drawEllipse(QRectF(12, -5, 10, 10))

        painter.restore()

        painter.setPen(QColor("white"))
        painter.drawText(
            QRectF(x - 30, y + 28, 60, 20),
            Qt.AlignCenter, "Robot"
        )

    def draw_status(self, painter):
        completed = self.node_.completed_
        pending = self.node_.pending_
        total = completed + pending

        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor("#1e293b"))
        painter.drawRoundedRect(QRectF(50, 390, 260, 160), 10, 10)

        painter.setFont(QFont("Arial", 14))
        painter.setPen(QColor("white"))
        painter.drawText(70, 420, "ORDER STATUS")

        painter.setFont(QFont("Arial", 12))

        painter.setPen(QColor("#4ade80"))
        painter.drawText(70, 455, f"Completed: {completed}")

        painter.setPen(QColor("#fbbf24"))
        painter.drawText(70, 490, f"Pending: {pending}")

        painter.setPen(QColor("white"))
        painter.drawText(70, 525, f"Total: {total}")

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        self.draw_title(painter)
        self.draw_grid(painter)

        painter.setFont(QFont("Arial", 11))

        colors = ["#ca8a04", "#16a34a", "#ea580c"]

        for warehouse_id, (x, y) in warehouses.items():
            self.draw_area(painter, x, y, colors[warehouse_id - 1],
                           f"Warehouse {warehouse_id}")

        x, y = delivery_point
        self.draw_area(painter, x, y, "#0891b2", "Delivery")

        self.draw_robot(painter)

        self.draw_status(painter)
        self.draw_robot(painter)

    def update_robot(self):
        rclpy.spin_once(self.node_, timeout_sec=0)
        self.update()


def main(args=None):
    rclpy.init(args=args)

    node = WarehouseGuiNode()
    app = QApplication(sys.argv)

    window = WarehouseWindow(node)
    window.show()

    app.exec_()

    window.timer_.stop()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()