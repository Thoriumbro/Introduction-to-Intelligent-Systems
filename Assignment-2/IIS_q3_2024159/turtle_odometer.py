import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose

x = None
y = None
total_distance = 0.0

def handle_pose(msg):
    global x, y, total_distance

    if x is None and y is None:
        x = msg.x
        y = msg.y
        return

    dx = msg.x - x
    dy = msg.y - y
    distance = (dx**2 + dy**2)**(0.5)
    total_distance += distance
    x = msg.x
    y = msg.y

    print(f"Total Distance Travelled: {total_distance:.2f}")

def start_turtle_odometer():
    rclpy.init()
    node = Node('turtle_odometer')

    node.create_subscription(Pose, '/turtle1/pose', handle_pose, 10)

    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

def main():
    start_turtle_odometer()

if __name__ == '__main__':
    main()
