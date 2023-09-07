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
        kill_all_children $pid; kill -9 pid
    done   
}

function main {
    kill_controllers
}

main

