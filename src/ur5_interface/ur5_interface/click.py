import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
import tkinter as tk
class Click(Node):
    def __init__(self):
        super().__init__('click')
        self.publisher = self.create_publisher(Int32, '/move_command', 10)
        self.window = tk.Tk()
        self.window.title('UR5 Control')
        self.window.geometry('400x400')
        self.window.bind('<Button-1>', self.click_callback)
    def click_callback(self, event):
        msg = Int32()
        height = self.window.winfo_height()
        if event.y < height/2:
            msg.data = 1
        elif event.y > height/2:
            msg.data = -1
        else:
            return
        self.publisher.publish(msg)
def main(args = None):
    rclpy.init(args=args)
    node = Click()
    try:
        node.window.mainloop()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
if __name__ == '__main__':
    main()



