import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Int32
from trajectory_msgs.msg import JointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
class Control(Node):
    def __init__(self):
        super().__init__('control')
        self.subscription = self.create_subscription(JointState, '/joint_states', self.joint_callback, 10)
        self.move_subscriiption = self.create_subscription(Int32, '/move_command', self.move_callback, 10)
        self.move_publisher = self.create_publisher(JointTrajectory, '/scaled_joint_trajectory_controller/joint_trajectory', 10)
        self.position = {}
        self.create_timer(1.0, self.show_position)
    def joint_callback(self, msg):
        self.position = dict(zip(msg.name, msg.position))
    def move_callback(self, msg):
        self.get_logger().info(f'Command: {msg.data}')
        if len(self.position) != 6:
            return
        target_position = self.position.copy()
        if msg.data == -1:
            target_position['shoulder_pan_joint'] -= 0.1
        elif msg.data == 1:
            target_position['shoulder_pan_joint'] += 0.1
        else:
            return
        trajectory = JointTrajectory()
        trajectory.joint_names = list(target_position.keys())
        point = JointTrajectoryPoint()
        point.positions = list(target_position.values())
        point.time_from_start.sec = 1
        trajectory.points.append(point)
        self.move_publisher.publish(trajectory)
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