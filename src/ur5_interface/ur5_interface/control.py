import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

class Control(Node):
    def __init__(self):
        super().__init__('control')
        self.subscription = self.create_subscription(JointState, '/joint_states', self.joint_callback, 10)
        self.position = {}
        self.create_timer(1.0, self.show_position)
    def joint_callback(self, msg):
        self.position = dict(zip(msg.name, msg.position))
    def show_position(self):
        if 'shoulder_pan_joint' in self.position:
            angle = self.position['shoulder_pan_joint']
            self.get_logger().info(f'angle: {angle:.3f} rad')
def main(args=None):
    rclpy.init(args = args)
    node = Control()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
if __name__ == '__main__':
    main()