#! /usr/bin/env bash

function start_ur3e_ros_drivers {
    source ~/catkin_ws/devel/setup.bash
    roslaunch ur_robot_driver theconstruct_ur3_bringup.launch &
}

function main { 
    start_ur3e_ros_drivers
}

main
