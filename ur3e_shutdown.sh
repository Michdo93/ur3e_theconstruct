#! /usr/bin/env bash

function kill_all_children {
    children=$(ps -o pid= --ppid "$1")

    echo $children

    for pid_child in $children
    do
        kill -9 $pid_child
    done
}

function kill_controllers {
    PID_NUM=$(ps faux | grep "theconstruct_ur3_bringup.launch" | awk '{print $2}')

    for pid in $PID_NUM
    do
        # kill_all_children $pid; kill -9 pid
        sudo kill -9 $pid
    done   
}

function kill_rosmaster {
    PID_NUM=$(ps faux | grep "rosmaster" | awk '{print $2}')

    for pid in $PID_NUM
    do
        # kill_all_children $pid; kill -9 pid
        # echo $pid
        sudo kill -9 $pid
    done
}

function kill_robot_state {
    PID_NUM=$(ps faux | grep "robot_state.py" | awk '{print $2}')

    for pid in $PID_NUM
    do
        # kill_all_children $pid; kill -9 pid
        sudo kill -9 $pid
    done
}

function kill_protective_stop_reset {
    PID_NUM=$(ps faux | grep "protective_stop_reset.py" | awk '{print $2}')

    for pid in $PID_NUM
    do
        # kill_all_children $pid; kill -9 pid
        sudo kill -9 $pid
    done
}

function kill_gripper_controller {
    PID_NUM=$(ps faux | grep "ur_gripper_controller" | awk '{print $2}')

    for pid in $PID_NUM
    do
        # kill_all_children $pid; kill -9 pid
        sudo kill -9 $pid
    done
}

function kill_hardware_interface {
    PID_NUM=$(ps faux | grep "ur_hardware_interface" | awk '{print $2}')

    for pid in $PID_NUM
    do
        # kill_all_children $pid; kill -9 pid
        sudo kill -9 $pid
    done
}

function main {
    # kill_controllers
    kill_rosmaster
    kill_robot_state
    kill_protective_stop_reset
    kill_gripper_controller
    kill_hardware_interface
}

main

