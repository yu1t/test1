#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from person_msg.msg import Person


def main():
    rclpy.init()
    node = Node("listener")

    def cb(msg):
        node.get_logger().info(
            "名前: %s, 年齢: %d" % (msg.name, msg.age)
        )

    node.create_subscription(Person, "person", cb, 10)

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
