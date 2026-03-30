import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    pkg_name = 'msc_ros2'
    # pkg_share_dir = get_package_share_directory(pkg_name)
    
    ros2_drive_pkg_name = 'morai_standard'
    ros2_drive_pkg_share_dir = get_package_share_directory(ros2_drive_pkg_name)
    rviz_config_path = os.path.join(ros2_drive_pkg_share_dir, 'rviz', 'morai_standard.rviz')

    morai_node = Node(
        package=pkg_name,
        executable='msc_ros2_node',
        name='msc_ros2',
        output='screen'
    )

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_path],
        output='screen'
    )

    return LaunchDescription([
        morai_node,
        rviz_node
    ])