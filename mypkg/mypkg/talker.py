#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from person_msg.msg import Person


def main():
    rclpy.init()
    node = Node("talker")
    pub = node.create_publisher(Person, "person", 10)
    n = 0

    def cb():
        nonlocal n
        msg = Person()
        msg.name = "太郎"
        msg.age = n % 256
        pub.publish(msg)
        n += 1

    node.create_timer(0.5, cb)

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
