#!/bin/bash
source ~/ros2_ws/install/setup.bash

#sleep 2;
#ros2 run robot_state robot_state.py &
sleep 2;
python3 Documents/ur3e_theconstruct/protective_stop_reset.py &
sleep 2;
ros2 launch ur_robot_driver theconstruct_bringup.launch.xml &
sleep 10;
python3 Documents/ur3e_theconstruct/play_program.py &

