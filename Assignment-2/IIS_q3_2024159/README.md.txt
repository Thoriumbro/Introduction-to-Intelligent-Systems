First build your workspace through colcon:
cd ~/ros2_ws
colcon build

source it whenever using a new terminal:
source ~/ros2_ws/install/setup.bash

first run:
ros2 run turtlesim turtlesim_node

second run:
ros2 run turtle_controller turtle_odometer
