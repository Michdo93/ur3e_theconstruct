#!/bin/bash
ros_config="/home/streamer/ros_config.sh"
ros_noetic="/opt/ros/noetic/setup.bash"
catkin_ws="/home/streamer/catkin_ws/devel/setup.bash"
source $ros_config
source $ros_noetic
source $catkin_ws

sleep 2;
roscore &
sleep 2;
rosrun robot_state robot_state.py &
sleep 2;
python3 Documents/ur3e_theconstruct/protective_stop_reset.py &
sleep 2;
roslaunch ur_robot_driver theconstruct_ur3_bringup.launch &
sleep 5;
python3 Documents/ur3e_theconstruct/play_program.py &

