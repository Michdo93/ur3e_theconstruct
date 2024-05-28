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
# ROBOT_HOST = '192.168.1.49'
ROBOT_HOST = '192.168.2.49'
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

def play_program():
    dash.sendAndReceive('load ros_control_ur3e_gripper_rg2_onrobot.urp')
    time.sleep(1)
    dash.sendAndReceive('play')

if __name__ == "__main__":
    # Set up Dashboard monitor.
    dash = Dashboard(ROBOT_HOST)
    dash.connect()
    rState = RtdeState(ROBOT_HOST, rtde_config, frequency=500)
    rState.initialize()
    play_program()

    
    
