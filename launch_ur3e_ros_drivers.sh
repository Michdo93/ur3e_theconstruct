#! /usr/bin/env bash

function start_ur3e_ros_drivers {
    source /home/theconstruct/ros2_ws/install/setup.bash
    ros2 launch ur_robot_driver theconstruct_bringup.launch.xml &
}

function main { 
    start_ur3e_ros_drivers
}

main
