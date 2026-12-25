#!/bin/bash
# Launch publisher and subscriber nodes with cleanup handling
 
cleanup() {
    echo "Restarting ROS 2 daemon to cleanup before shutting down all processes..."
    ros2 daemon stop
    sleep 1
    ros2 daemon start
    echo "Terminating all ROS 2-related processes..."
    kill 0
    exit
}
 
trap 'cleanup' SIGINT
# Python 
# Launch the publisher node
# ros2 run ros2_fundamentals_examples py_minimal_publisher.py &
# sleep 2
 
# # Launch the subscriber node
# ros2 run ros2_fundamentals_examples py_minimal_subscriber.py
#################################################################
## cpp
ros2 run ros2_fundamentals_examples cpp_minimal_publisher &
sleep 2
#Now run your subscriber node in another terminal window.

ros2 run ros2_fundamentals_examples cpp_minimal_subscriber