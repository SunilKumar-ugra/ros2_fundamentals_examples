# ROS 2 Fundamentals Examples
 
This package contains examples demonstrating fundamental ROS 2 concepts and patterns.
 
## Description
 
The package includes minimalist ROS 2 code to demonstrate important ROS 2 concepts and patterns.
- Following ROS 2 Python style guidelines
 
## Prerequisites
 
- ROS 2 installed
- Python 3
- Created ROS 2 workspace (`ros2_ws`)
## Author
 
Sunil Kumar
## Questions 
### What Are Publisher Nodes?
In a complex robot, you are going to have many pieces of code in your system that need to communicate with each other. 

For example, the code that is responsible for making navigation decisions needs to subscribe to laser scan messages from the LIDAR to be able to avoid obstacles properly. 

You might have another piece of code that reads from the robot’s battery and publishes the percentage battery remaining.

In ROS 2, the parts of your system that are <code>responsible for publishing messages to the rest of the robot</code> – like the distance to an obstacle – are known as publisher nodes. These nodes are usually written in C++ and Python.

You have many different types of built-in messages that you can publish over ROS 2. 

For example, if you want to send distance information from a LIDAR sensor, you have a special sensor message called LaserScan. You can see the definition of this message type on this link.

For battery health, you even have a special sensor message type for that called BatteryState.

You also have other sensor message types, which you can see on this list.

In a previous tutorial, we published the text message “Hello World” from a publisher node called talker. This message type is a string, which is one of the standard message types in ROS 2. 

On this link, you can see we have standard message types for integers, floating-point numbers, booleans (like True and False), and many more.

The beauty of ROS 2 is that there is a message type for 95% of robotic scenarios. For the other 5%, you can create your own custom message type. I will show you how to do that in a future tutorial.

### What Are Subscriber Nodes?
The parts of your system that subscribe to <code>messages sent from publishers</code> are known as subscriber nodes. 

Subscriber nodes are pieces of code, usually written in C++ or Python, that are responsible for receiving information. 

For example, the robot’s path planning code could be a subscriber node since it subscribes to LIDAR data to plan a collision-free path from an initial location to a goal location.

### What Are Messages?
<code>Messages are the data packets that the publisher nodes send out.</code> They can include information like LIDAR scan data, camera images, ultrasonic sensor readings, numbers, text, or even complex data structures. 

You can find a master list of the different types of messages by going here to the ROS 2 documentation. You even have other message types to represent things like bounding boxes for object detection.

### What Are Topics?
<code>Topics are the named channels over which messages are sent out. </code>

For example, in many real-world mobile robotics applications where you are using a LIDAR, messages about the distance to obstacles are sent on a topic named “/scan”. By convention, the name of a topic in ROS 2 has a leading forward slash before the name.

Topics allow different parts of a robot or rather different nodes in a robotic system to communicate with each other by subscribing to and publishing messages on these named channels. 

## To Run The ROS2
Create Folder
```bash
mkdir -p ros_ws/src
```
Clone the repository 
```bash
cd ros_ws/src 
git clone https://github.com/SunilKumar-ugra/ros2_fundamentals_examples.git
```
Build the ros2 project
```bash
cd ~/ros_ws
colcon build 
source ~/.bashrc
```
Run the ros2 project 
```bash 
ros2 run ros2 run ros2_fundamentals_examples py_minimal_publisher.py
```
In the new terminal
```bash 
ros2 run ros2 run ros2_fundamentals_examples py_minimal_subscribe.py
```
or

```bash
cd ~/ros2_ws/src/ros2_fundamentals_examples/scripts
./py_minimal_pub_sub_lunch.sh
```

