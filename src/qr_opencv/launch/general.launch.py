from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg_share = get_package_share_directory('qr_opencv')
    rviz_config = os.path.join(pkg_share, 'rviz', 'qr_scanner.rviz')

    return LaunchDescription([
        Node(
            package='qr_opencv',
            executable='Qp2ublish',
            name='image_publisher',
            output='screen',
        ),

        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d', rviz_config],
            output='screen'
        ),
        Node(
        package='qr_opencv',
        executable='Qtext',   # string_data.py
        name='text_subscriber',
        output='screen'
    ),
    ])

