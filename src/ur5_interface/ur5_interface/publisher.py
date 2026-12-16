import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class Publisher(Node):
    def __init__(self):
        super().__init__('publisher')
        self.publisher = self.create_publisher(Int32, '/move_command', 10)
        self.get_logger().info('press w or s and then press enter')
    def move_callback(self):
        msg = Int32()
        key = input()
        if key == 'w':
            msg.data = 1
        elif key == 's':
            msg.data = -1
        else:
            return
        self.publisher.publish(msg)
def main(args=None):
    rclpy.init(args=args)
    node = Publisher()
    try:
        while rclpy.ok():
            node.move_callback()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
if __name__ == '__main__':
    main()