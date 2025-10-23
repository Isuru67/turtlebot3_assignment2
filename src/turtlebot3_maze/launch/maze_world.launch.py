from launch import LaunchDescription
from launch.actions import ExecuteProcess

def generate_launch_description():
    return LaunchDescription([
        ExecuteProcess(
            cmd=[
                'ros2', 'launch', 'ros_gz_sim', 'gz_sim.launch.py',
                f'gz_args:=/home/isuru/turtlebot3_ws/src/turtlebot3_maze/world/maze.world'
            ],
            output='screen'),
    ])

