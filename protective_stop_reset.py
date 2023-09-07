#!/usr/bin/env python3

# Created by Rodrigo Gonzalez

# This script checks the safety status of UR3e
# through remote TCP/IP connection. If the robot
# enters protective stop mode, this program reenables
# the controllers, loads a safe-home program, and
# reestablishes connection with ROS drivers.

from rtdeState import RtdeState
from Dashboard import Dashboard

import logging
# import rospy
# from std_msgs.msg import String
import time
import sys
import os

# UR3e IP address
ROBOT_HOST = '192.168.1.49'
rtde_config = 'rtdeState.xml'
# robotCommands = 'pnp.txt'

def robot_boot():
      # Check to make sure robot is in remote control.
    remoteCheck = dash.sendAndReceive('is in remote control')
    if 'false' in remoteCheck:
        logging.error('Robot is in local mode. Cannot issue system commands. Exiting...')
        shutdown()
        sys.exit()

def shutdown():
    dash.close()
    rState.con.send_pause()
    rState.con.disconnect()

def protective_stop_reset():
    current_state = dash.sendAndReceive('safetystatus')
    # pub = rospy.Publisher('robot_state', String, queue_size=10)
    # rospy.init_node('robot_state', anonymous=True)
    # rate = rospy.Rate(10)
    # running_str = "robot running"
    # collision_str = "robot collision"
    if 'PROTECTIVE_STOP' in current_state:
        # pub.publish(collision_str)
        print('----------PROTECTIVE STOP ENABLED----------')
        print('Killing ROS Drivers... Unlocking protective stop in 3 seconds...')
        os.system('/home/theconstruct/Documents/ur3e_theconstruct/kill_ur3e_ros_drivers.sh')
        time.sleep(3)
        while 'PROTECTIVE_STOP' in current_state:
            dash.sendAndReceive('unlock protective stop')
            current_state = dash.sendAndReceive('safetystatus')
            if 'NORMAL' in current_state:
                break
        # print('Robot enabled. Loading & playing go_home.urp...')
        # time.sleep(1)
        # dash.sendAndReceive('load go_home.urp')
        # time.sleep(1)
        # dash.sendAndReceive('play')
        # print('Waiting 30s for movement to complete. Launching ROS drivers...')
        time.sleep(20)
        os.system('/home/theconstruct/Documents/ur3e_theconstruct/launch_ur3e_ros_drivers.sh')
        time.sleep(10)
        dash.sendAndReceive('load ros_control_ur3e_gripper_rg2_onrobot.urp')
        time.sleep(1)
        dash.sendAndReceive('play')
        print('ROS drivers back up')
    # elif 'NORMAL' in current_state:
        # pub.publish(running_str)

# def talker():
#     current_state = dash.sendAndReceive('safetystatus')
#     pub = rospy.Publisher('robot_state', String, queue_size=10)
#     rospy.init_node('robot_state', anonymous=True)
#     rate = rospy.Rate(10)
#     while not rospy.is_shutdown():
#         running_str = "robot running"
#         collision_str = "robot collision"
#         if 'NORMAL' in current_state:
#             pub.publish(running_str)
#         else:
#             pub.publish(collision_str)
#         rate.sleep()

if __name__ == "__main__":
    # Set up Dashboard monitor.
    dash = Dashboard(ROBOT_HOST)
    dash.connect()
    rState = RtdeState(ROBOT_HOST, rtde_config, frequency=500)
    rState.initialize()
    # robot_boot()
    while True:
        # try:
        protective_stop_reset()
        # talker()
        # except rospy.ROSInterruptException:
        #     pass
    
    
