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
 
SunilKumar

# How to Create a ROS 2 pkg – Jazzy
Let’s create our first ROS 2 package.

Open a terminal window.

Type the following commands

```bash
cd ~/ros2_ws/src
```
Best practice is to create your ROS 2 packages inside the src directory.

Now let’s run the ros2 command for creating our first package.

```bash 
ros2 pkg create --build-type ament_cmake --license Apache-2.0 ros2_fundamentals_examples
```
This command creates a new ROS 2 package named <code>ros2_fundamentals_examples</code>. We could have called our package any name, but I chose to call it <code>ros2_fundamentals_examples</code>.

* <code> –build-type ament_cmake</code> specifies that the package should use the ament_cmake build system, which is the recommended build system for ROS 2 packages written in C++. Think of it as a set of instructions and tools that help you put together all the pieces of your ROS 2 package, making sure everything is properly compiled, linked, and ready to run.
* <code>–license Apache-2.0</code> sets the license for the package to Apache License 2.0, which is a license that has minimal restrictions on how others can use, modify, and distribute the software.
Now let’s build our new package. First navigate to the root of the workspace.

```bash 
cd ~/ros2_ws
colcon build
 ```

Either open a new terminal window or source the bashrc file like this:

```bash
source ~/.bashrc
ros2 pkg list
```
## Add the “build” Alias to the Bashrc File
```bash
echo "alias build='cd ~/ros2_ws && colcon build'" >> ~/.bashrc && source ~/.bashrc
```
This single command adds the alias called “build” to your .bashrc file. Anytime you want to build all the packages in your ros2 workspace, all you have to do now is type:
```bash
build
```
To build a specific package, you would type:
```bash 
colcon build --packages-select ros2_fundamentals_examples
```

## Install Useful Packages (Optional but Recommended)

Let’s install some useful ROS 2 packages. You don’t need to worry about what these packages do for now. 

Open a terminal window, and type the following:
```bash
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
```
```bash
echo "deb [signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu noble main" | sudo tee /etc/apt/sources.list.d/ros2.list
```
```bash
sudo apt update
```
```bash
sudo apt-get install -y ros-${ROS_DISTRO}-ros-gz ros-${ROS_DISTRO}-gz-ros2-control ros-${ROS_DISTRO}-gz-ros2-control-demos ros-${ROS_DISTRO}-joint-state-publisher-gui ros-${ROS_DISTRO}-moveit ros-${ROS_DISTRO}-xacro ros-${ROS_DISTRO}-ros2-control ros-${ROS_DISTRO}-ros2-controllers libserial-dev python3-pip ros-${ROS_DISTRO}-urdf-tutorial
```
That’s it! Keep building!

# Understand Important ROS 2 Vocabulary

## What Are Publisher Nodes?
In a complex robot, you are going to have many pieces of code in your system that need to communicate with each other. 

For example, the code that is responsible for making navigation decisions needs to subscribe to laser scan messages from the LIDAR to be able to avoid obstacles properly. 

You might have another piece of code that reads from the robot’s battery and publishes the percentage battery remaining.

In ROS 2, the parts of your system that are responsible for publishing messages to the rest of the robot – like the distance to an obstacle – are known as publisher nodes. These nodes are usually written in C++ and Python.

You have many different types of built-in messages that you can publish over ROS 2. 

For example, if you want to send distance information from a LIDAR sensor, you have a special sensor message called LaserScan. You can see the definition of this [message type on this link](https://docs.ros2.org/latest/api/sensor_msgs/msg/LaserScan.html).

For battery health, you even have a special sensor message type for that called [BatteryState](https://docs.ros2.org/latest/api/sensor_msgs/msg/BatteryState.html).

You also have other sensor message types, [which you can see on this list.](https://docs.ros2.org/latest/api/sensor_msgs/index-msg.html)

[In a previous tutorial](https://automaticaddison.com/how-to-install-ros-2-jazzy/), we published the text message “Hello World” from a publisher node called talker. This [message type is a string](https://docs.ros2.org/latest/api/std_msgs/msg/String.html), which is one of the standard message types in ROS 2. 

[On this link,](https://docs.ros2.org/latest/api/std_msgs/index-msg.html) you can see we have standard message types for integers, floating-point numbers, booleans (like True and False), and many more.

The beauty of ROS 2 is that there is a message type for 95% of robotic scenarios. For the other 5%, you can create your own custom message type. I will show you how to do that in a future tutorial.

## What Are Subscriber Nodes?
The parts of your system that subscribe to messages sent from publishers are known as subscriber nodes. 

Subscriber nodes are pieces of code, usually written in C++ or Python, that are responsible for receiving information. 

For example, the robot’s path planning code could be a subscriber node since it subscribes to LIDAR data to plan a collision-free path from an initial location to a goal location.

## What Are Messages?
Messages are the data packets that the publisher nodes send out. They can include information like LIDAR scan data, camera images, ultrasonic sensor readings, numbers, text, or even complex data structures. 

You can find a master list of the different types of messages b[y going here to the ROS 2 documentation](https://docs.ros2.org/latest/api/). You even have [other message types](https://github.com/ros-perception/vision_msgs/blob/ros2/README.md) to represent things like bounding boxes for object detection.

# How to Create a ROS 2 Python Publisher – Jazzy
## What Are Topics?
Topics are the named channels over which messages are sent out. 

For example, in many real-world mobile robotics applications where you are using a LIDAR, messages about the distance to obstacles are sent on a topic named “/scan”. By convention, the name of a topic in ROS 2 has a leading forward slash before the name.

Topics allow different parts of a robot or rather different nodes in a robotic system to communicate with each other by subscribing to and publishing messages on these named channels.

## Write the Code
```bash
cd ~/ros2_ws/src/ros2_fundamentals/
```
Type <code>“ros2_fundamentals_examples”</code> to create a new folder for our <code>Python script</code>.
```bash
mkdir -p ros2_fundamentals_examples
```
Copy this to py_minimal_publisher.py
```py
#! /usr/bin/env python3
 
"""
Description:
    This ROS 2 node periodically publishes "Hello World" messages on a topic.
    It demonstrates basic ROS concepts such as node creation, publishing, and
    timer usage.
-------
Publishing Topics:
    The channel containing the "Hello World" messages
    /py_example_topic - std_msgs/String
-------
Subscription Topics:
    None
-------
Author: Sunil Kumar
Date: December 25, 2026
"""
 
import rclpy  # Import the ROS 2 client library for Python
from rclpy.node import Node  # Import the Node class for creating ROS 2 nodes
 
from std_msgs.msg import String  # Import the String message type for publishing
 
 
class MinimalPyPublisher(Node):
    """Create MinimalPyPublisher node.
 
    """
 
    def __init__(self):
        """ Create a custom node class for publishing messages
 
        """
 
        # Initialize the node with a name
        super().__init__('minimal_py_publisher')
 
        # Creates a publisher on the topic "topic" with a queue size of 10 messages
        self.publisher_1 = self.create_publisher(String, '/py_example_topic', 10)
 
        # Create a timer with a period of 0.5 seconds to trigger the callback function
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
 
        # Initialize a counter variable for message content
        self.i = 0
 
    def timer_callback(self):
        """Callback function executed periodically by the timer.
 
        """
        # Create a new String message object
        msg = String()
 
        # Set the message data with a counter
        msg.data = 'Hello World: %d' % self.i
 
        # Publish the message on the topic
        self.publisher_1.publish(msg)
 
        # Log a message indicating that the message has been published
        self.get_logger().info('Publishing: "%s"' % msg.data)
 
        # Increment the counter for the next message
        self.i = self.i + 1
 
 
def main(args=None):
    """Main function to start the ROS 2 node.
 
    Args:
        args (List, optional): Command-line arguments. Defaults to None.
    """
 
    # Initialize ROS 2 communication
    rclpy.init(args=args)
 
    # Create an instance of the MinimalPublisher node
    minimal_py_publisher = MinimalPyPublisher()
 
    # Keep the node running and processing events.
    rclpy.spin(minimal_py_publisher)
 
    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_py_publisher.destroy_node()
 
    # Shutdown ROS 2 communication
    rclpy.shutdown()
 
 
if __name__ == '__main__':
    # Execute the main function if the script is run directly
    main()
```

Create the __init__.py file
```bash
touch ~/ros2_ws/src/ros2_fundamentals/ros2_fundamentals/__init__.py
```
## Create a README.md
touch ~/ros2_ws/src/ros2_fundamentals/README.md
```md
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
```
## Modify the package.xml File
~/ros2_ws/src/ros2_fundamentals_examples/package.xml
```xml
<!--Specify build tools that are needed to compile the package-->
<buildtool_depend>ament_cmake_python</buildtool_depend>
<!--Declares package dependencies that are required for building the package-->
  <depend>rclcpp</depend>
  <depend>rclpy</depend>
  <depend>std_msgs</depend>

```

The package.xml file is an important part of any ROS 2 package. Think of package.xml as your ROS 2 package’s identification card. Just like how your ID card contains essential information about you – your name, date of birth, ID number, and address – package.xml holds key details about your package.

Here’s a breakdown of the key elements you’ll find in a typical package.xml file. You don’t need to memorize this. Just come back to this tutorial if you are ever in doubt:

1. Basic Information:

    `name`: The unique identifier for the package, often corresponding to the folder name.

    `version:` The package’s version.

    `description:` A brief explanation of the package’s purpose and functionality.

    `maintainer:` Who is maintaining the package.

    `license:` Specifies the license under which the package is distributed, indicating how others are permitted to use, modify, and redistribute the package’s code and other assets.

2. Dependencies:

      `buildtool_depend:` Build tools (like compilers) needed for building the package.

      `depend:` Package dependencies that are required for building the package. Since we are publishing a message of type std_msgs/String, we need to make sure we declare a dependency on the std_msgs ROS 2 package.

      `test_depend:` Tools used for checking the code for bugs and errors.

3. Build Configuration:

    `export:` Defines properties and settings used during package installation.
    `build_type:` Specifies the build system (e.g., ament_cmake).

## Modify the CMakeLists.txt File
```cmake
cmake_minimum_required(VERSION 3.8)
project(ros2_fundamentals_examples)
 
# Check if the compiler being used is GNU's C++ compiler (g++) or Clang.
# Add compiler flags for all targets that will be defined later in the
# CMakeLists file. These flags enable extra warnings to help catch
# potential issues in the code.
# Add options to the compilation process
if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()
 
# Locate and configure packages required by the project.
find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclpy REQUIRED)
find_package(std_msgs REQUIRED)
 
# Define a CMake variable named dependencies that lists all
# ROS 2 packages and other dependencies the project requires.
set(dependencies
  rclcpp
  std_msgs
)
 
# Add the specified directories to the list of paths that the compiler
# uses to search for header files. This is important for C++
# projects where you have custom header files that are not located
# in the standard system include paths.
include_directories(
  include
)
 
# Tells CMake to create an executable target named minimal_cpp_publisher
# from the source file src/minimal_cpp_publisher.cpp. Also make sure CMake
# knows about the program's dependencies.
#add_executable(minimal_cpp_publisher src/minimal_cpp_publisher.cpp)
#ament_target_dependencies(minimal_cpp_publisher ${dependencies})
 
#add_executable(minimal_cpp_subscriber src/minimal_cpp_subscriber.cpp)
#ament_target_dependencies(minimal_cpp_subscriber ${dependencies})
 
# Copy necessary files to designated locations in the project
install (
  DIRECTORY ros2_fundamentals_examples
  DESTINATION share/${PROJECT_NAME}
)
 
install(
  DIRECTORY include/
  DESTINATION include
)
 
# Install cpp executables
#install(
#  TARGETS
#  minimal_cpp_publisher
#  minimal_cpp_subscriber
#  DESTINATION lib/${PROJECT_NAME}
#)
 
# Install Python modules for import
ament_python_install_package(${PROJECT_NAME})
 
# Add this section to install Python scripts
install(
  PROGRAMS
  ros2_fundamentals_examples/py_minimal_publisher.py
  DESTINATION lib/${PROJECT_NAME}
)
 
# Automates the process of setting up linting for the package, which
# is the process of running tools that analyze the code for potential
# errors, style issues, and other discrepancies that do not adhere to
# specified coding standards or best practices.
if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()
 
# Used to export include directories of a package so that they can be easily
# included by other packages that depend on this package.
ament_export_include_directories(include)
 
# Generate and install all the necessary CMake and environment hooks that
# allow other packages to find and use this package.
ament_package()
```
The standard sections of a CMakeLists.txt file for ROS 2 are as follows:

1. `cmake_minimum_required(VERSION X.X)` Specifies the minimum required version of CMake for building the package. This is typically set to a version that is known to be compatible with ROS 2.

2. `project(ros2_fundamentals_examples)
`
    Specifies the name of the ROS 2 package. 

3. `find_package(ament_cmake REQUIRED)` Finds and loads the necessary dependencies for the ROS 2 package. 

4. `set(dependencies…):` Lists all the packages and libraries needed by the project.

5. `include_directories(include):` Tells the compiler where to find header files for C++ code. We aren’t going to use this line yet because our publisher is written in Python.

6. `add_executable(…): ` Creates an executable program using the specified source file. We will add this publisher in the next tutorial.

7. `ament_target_dependencies(<program name>. ${dependencies}):` Links the program with the required dependencies.

8. `install(DIRECTORY <project_name> scripts DESTINATION share/${PROJECT_NAME}): ` Copies folders to the project’s install directory for sharing.

9. `install(DIRECTORY include/ DESTINATION include):`  Installs header files to the project’s install directory.

10. `install(TARGETS <program names go here separated by space> DESTINATION lib/${PROJECT_NAME}):`  Installs the built C++ programs to the project’s install directory. We will write these C++ programs later. 

11. ` ament_python_install_package(${PROJECT_NAME}): ` Installs Python modules for the project.

12. `if(BUILD_TESTING) … endif():` Sets up code checking (linting) if testing is enabled.

13. `ament_export_include_directories(include):`  Allows other packages to use this package’s header files.

14. `ament_package(): ` Generates necessary files for other packages to find and use this package.

## Build the Workspace
```
build
```
If this command doesn’t work, type these commands:
```
echo "alias build='cd ~/ros2_ws/ && colcon build && source ~/.bashrc'" >> ~/.bashrc
build
```

## Run the Node 
<code>ros2 run <package_name> <python_script_name>.py</code>

Here’s a breakdown of the components:

* `<package_name>`: Replace this with the name of your ROS 2 package containing the Python script.
* `<python_script_name>`.py: Replace this with the name of your Python script file that contains the ROS 2 node.
```bash
ros2 run ros2_fundamentals_examples py_minimal_publisher.py
```

## Examine Common ROS 2 Commands
### Topics
```bash
ros2 topic list
```

```/parameter_events``` and ```/rosout``` topics appear even when no nodes are actively running due to the presence of system-level components and the underlying architecture of the ROS 2 middleware. 

The ```/parameter_events``` topic facilitates communication about parameter changes, and the `/rosout` topic provides a centralized way to access log messages generated by different nodes within the ROS 2 network. You can ignore both topics.

``/py_example_topic`` is the topic we created with our Python node. Let’s see what data is being published to this topic.
```bash
ros2 topic echo /py_example_topic
ros2 topic hz /py_example_topic
ros2 topic info /py_example_topic
ros2 topic info /py_example_topic --verbose
```

### Nodes
```bash
ros2 node list
ros2 node info /minimal_py_publisher
rqt_graph
```

# How to Create a ROS 2 C++ Publisher – Jazzy

## Why C++?
So why should we write a publisher node in C++ instead of in Python?

Using C++ instead of Python for a ROS 2 node is like choosing a high-performance sports car over a regular sedan for a race. C++ is generally faster and more efficient, which is important for real-time applications where quick responses are necessary.

Also, C++ gives us better control over how the robot’s brain (the node) uses its resources, like memory and processing power. 

And while Python is easier to work with, especially for beginners, C++ provides the speed and precision needed for complex tasks, making it the preferred choice for developing ROS 2 nodes in scenarios where performance is important.
```bash
cd ~/ros2_ws && code .
```
```bash 
touch src/ros2_fundamentals_examples/src/cpp_minimal_publisher.cpp
```
Copy this to cpp_minimal_publisher.cpp
```cpp
/**
 * @file cpp_minimal_publisher.cpp
 * @brief Demonstrates publishing string messages to a ROS 2 topic.
 *
 * Description: Demonstrates the basics of publishing messages within
 * the ROS 2 framework.
 *
 * The core functionality of this publisher is to repeatedly send out
 * string messages at a fixed frequency.
 *
 * -------
 * Subscription Topics:
 *   None
 * -------
 * Publishing Topics:
 *   String message
 *   /cpp_example_topic - std_msgs/String
 * -------
 * @author Sunil Kumar
 * @date December 25, 2026
 */
 
#include "rclcpp/rclcpp.hpp" // ROS 2 C++ client library
#include "std_msgs/msg/string.hpp" // Standard message type for strings
 
using namespace std::chrono_literals; // Handles time duration
 
/**
 * @class MinimalCppPublisher
 * @brief Defines a minimal ROS 2 publisher node.
 *
 * This class inherits from rclcpp::Node and demonstrates creating a
 * publisher, publishing messages, and using a timer callback in ROS 2.
 */
class MinimalCppPublisher : public rclcpp::Node
{
public:
    /**
     * @brief Constructs a MinimalCppPublisher node.
     *
     * Sets up a publisher for 'std_msgs::msg::String' messages on
     * the "/cpp_example_topic" topic and initializes a timer to call
     * the timerCallback method.
     */
    MinimalCppPublisher() : Node("minimal_cpp_publisher"), count_(0)
    {
        // Create a publisher object for sending string messages
        // with a queue size of 10.
        publisher_ = create_publisher<std_msgs::msg::String>(
          "/cpp_example_topic", 10);
 
        // Set up a timer to call the timerCallback function
        timer_ = create_wall_timer(500ms,
          std::bind(&MinimalCppPublisher::timerCallback, this));
 
        RCLCPP_INFO(get_logger(), "Publishing at 2 Hz");
    }
 
    /**
     * @brief Timer callback function.
     *
     * This method is called at a fixed interval.
     * It publishes a string message
     * containing "Hello World" followed by a sequence number.
     *
     *  @return void
     */
    void timerCallback()
    {
        // Create a new String message object.
        auto message = std_msgs::msg::String();
        message.data = "Hello World! " +  std::to_string(count_++);
 
        // Publish the message
        publisher_->publish(message);
    }
 
private:
  // Member variables
  size_t count_;  // Keep track of the number of messages published
  rclcpp::Publisher<std_msgs::msg::String>::SharedPtr
    publisher_;  // The publisher object
  rclcpp::TimerBase::SharedPtr timer_;  // Timer
};
 
/**
 * @brief Main function.
 *
 * Initializes the ROS 2 system and runs the minimal_cpp_publisher node.
 * It keeps the node alive until it is manually terminated.
 */
int main(int argc, char * argv[])
{
 
  // Initialize ROS 2.
  rclcpp::init(argc, argv);
 
  // Create an instance of the MinimalCppPublisher node and keep it running.
  auto minimal_cpp_publisher_node = std::make_shared<MinimalCppPublisher>();
  rclcpp::spin(minimal_cpp_publisher_node);
 
  // Shutdown ROS 2 upon node termination.
  rclcpp::shutdown();
 
  // End of program.
  return 0;
}
```
## Configure CMakeLists.txt
add this or uncomment it
```cmake
add_executable(cpp_minimal_publisher src/cpp_minimal_publisher.cpp)
ament_target_dependencies(cpp_minimal_cpp_publisher ${dependencies})
```
add 
cpp_minimal_publisher 
```cmake
# Install cpp executables
install(
  TARGETS
  cpp_minimal_publisher
#  cpp_minimal_subscriber
  DESTINATION lib/${PROJECT_NAME}
)
```
## Configure package.xml
add this to package.xml
```
 <buildtool_depend>ament_cmake</buildtool_depend>
```

## Build the Workspace
To build the workspace, open a terminal window, and type:
```bash
build
```
If this command doesn’t work, type these commands:
```bash
echo "alias build='cd ~/ros2_ws/ && colcon build && source ~/.bashrc'" >> ~/.bashrc
build
```

## Run the Node

```bash
ros2 run ros2_fundamentals_examples cpp_minimal_publisher 
```
copy one by one to another terminal
```bash
ros2 topic list

ros2 topic echo /cpp_example_topic 

ros2 topic hz /cpp_example_topic
```


# How to Create a ROS 2 Python Subscriber – Jazzy
```bash
cd ~/ros2_ws && code .
```
create file py_minimal_subscriber.py
```bash
touch youtube/src/ros2_fundamentals_examples/ros2_fundamentals_examples/py_minimal_subscriber.py
```

Copy this to py_minimal_subscriber.py
```py
#! /usr/bin/env python3

"""
Description:
    This ROS 2 node subscribes to "Hello World" messages on a topic.
    It demonstrates basic ROS concepts such as node creation and subscribing.
-------
Publishing Topics:
    None
-------
Subscription Topics:
    The channel containing the "Hello World" messages
    /py_example_topic - std_msgs/String
-------
Author: Sunil Kumar
Date: December 25, 2026
"""

import rclpy  # Import the ROS 2 client library for Python
from rclpy.node import Node  # Import the Node class for creating ROS 2 nodes
 
from std_msgs.msg import String  # Import the String message type
 
 
class MinimalPySubscriber(Node):
    """Create Minimal Subscriber node.
 
    """
 
    def __init__(self):
        """ Create a custom node class for subscribing
 
        """
 
        # Initialize the node with a name
        super().__init__('minimal_py_subscriber')
 
        # Creates a subscriber
        self.subscriber_1 = self.create_subscription(
            String,
            '/py_example_topic',
            self.listener_callback,
            10)
 
    def listener_callback(self, msg):
        """Call this function every time a new message is published on
            the topic.
 
        """
        # Log a message indicating that the message has been published
        self.get_logger().info(f'I heard: "{msg.data}"')
 
 
def main(args=None):
    """Main function to start the ROS 2 node.
 
    Args:
        args (List, optional): Command-line arguments. Defaults to None.
    """
 
    # Initialize ROS 2 communication
    rclpy.init(args=args)
 
    # Create an instance of the MinimalPySubscriber node
    minimal_py_subscriber = MinimalPySubscriber()
 
    # Keep the node running and processing events.
    rclpy.spin(minimal_py_subscriber)
 
    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_py_subscriber.destroy_node()
 
    # Shutdown ROS 2 communication
    rclpy.shutdown()
 
 
if __name__ == '__main__':
    # Execute the main function if the script is run directly
    main()
```

## Configure CMakeLists.txt
Add ros2_fundamentals_examples/py_minimal_subscriber.py
```cmake
# Add this section to install Python scripts
install(
  PROGRAMS
  ros2_fundamentals_examples/py_minimal_publisher.py
  ros2_fundamentals_examples/py_minimal_subscriber.py
  DESTINATION lib/${PROJECT_NAME}
)
```

## Build the Workspace
```bash
build
```

If this command doesn’t work, type these commands:
```bash
echo "alias build='cd ~/ros2_ws/ && colcon build && source ~/.bashrc'" >> ~/.bashrc
build
```
## Run the Node 

Open a terminal window, and type the following command to run the publisher node:
```bash
ros2 run ros2_fundamentals_examples py_minimal_publisher.py
```
Open another terminal window, and type the following command to run the subscriber node:
```bash
ros2 run ros2_fundamentals_examples py_minimal_subscriber.py
```

Open a new terminal window.

Let’s see a list of all currently active topics.
```
ros2 topic list
```
What are the currently active nodes?
```
ros2 node list
```

## Creating a Bash Script to Launch Nodes in Sequence
```bash
mkdir src/ros2_fundamentals_examples/scripts
touch src/ros2_fundamentals_examples/scripts/minimal_pub_sub_launch.sh
```
```
sudo chmod +x ~/ros2_ws/src/ros2_fundamentals_examples/scripts/minimal_pub_sub_launch.sh
```

Now let’s configure the CMakeLists.txt file to add the scripts folder. Change this line:

#### Copy necessary files to designated locations in the project
```cmake
install (
  DIRECTORY ros2_fundamentals_examples 
  DESTINATION share/${PROJECT_NAME}
)
```
To this:

#### Copy necessary files to designated locations in the project
```cmake
install (
  DIRECTORY ros2_fundamentals_examples scripts
  DESTINATION share/${PROJECT_NAME}
)
```
### Launch
minimal_pub_sub_launch.sh
```sh 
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
 
trap 'cleanup' SIGINT```
 
# Launch the publisher node
ros2 run ros2_fundamentals_examples py_minimal_publisher.py &
sleep 2
 
# Launch the subscriber node
ros2 run ros2_fundamentals_examples py_minimal_subscriber.py 

```
```
build
```
Now we launch the nodes.
```
cd ~/ros2_ws/src/ros2_fundamentals_examples/scripts
./minimal_pub_sub_launch.sh
```
You could have also written:
```
bash minimal_pub_sub_launch.sh
```

#  How to Create a Subscriber Node in C++ – Jazzy
```bash
cd ~/ros2_ws && code .\
```
```bash
touch src/ros2_fundamentals_examples/src/cpp_minimal_subscriber.cpp
```
Copy this to cpp_minimal_subscriber.cpp
```cpp
/**
 * @file cpp_minimal_subscriber.cpp
 * @brief Demonstrates subscribing to string messages on a ROS 2 topic.
 *
 * Description: Demonstrates the basics of subscribing to messages within
 *   the ROS 2 framework. The core functionality of this subscriber is to
 *   display output to the terminal window when a message is received over
 *   a topic.
 *
 * -------
 * Subscription Topics:
 *   String message
 *   /cpp_example_topic - std_msgs/String
 * -------
 * Publishing Topics:
 *   None
 * -------
 * @author Sunil Kumar
 * @date December 25, 2026
 */
 
#include "rclcpp/rclcpp.hpp" // ROS 2 C++ client library
#include "std_msgs/msg/string.hpp" // Handle tring messages
using std::placeholders::_1; // Placeholder for callback function argument
 
/**
 * @class MinimalCppSubscriber
 * @brief Defines a minimal ROS 2 subscriber node.
 *
 * This class inherits from rclcpp::Node and
 * demonstrates creating a subscriber and
 * subscribing to messages.
 */
class MinimalCppSubscriber : public rclcpp::Node
{
public:
    /**
     * @brief Constructs a MinimalCppSubscriber node.
     *
     * Sets up a subscriber for 'std_msgs::msg::String' messages
     * on the "/cpp_example_topic" topic.
     */
    MinimalCppSubscriber() : Node("minimal_cpp_subscriber")
    {
        // Create a subscriber object for listening to string messages on
        // with a queue size of 10.
        subscriber_ = create_subscription<std_msgs::msg::String>
        (
            "/cpp_example_topic",
            10,
            std::bind(
                &MinimalCppSubscriber::topicCallback,
                this,
                _1
            )
        );
    }
 
    /**
     * @brief This function runs every time a message is received on the topic.
     *
     * This is the callback function of the subscriber. It publishes a
     * string message every time a message is received on the topic.
     *
     * @param msg The string message received on the topic
     * @return void
     */
    void topicCallback(const std_msgs::msg::String &msg) const
    {
        // Write a message every time a new message is received on the topic.
        RCLCPP_INFO_STREAM(get_logger(), "I heard: " << msg.data.c_str());
 
    }
 
private:
    // Member variables.
    rclcpp::Subscription<std_msgs::msg::String>::SharedPtr subscriber_;
};
 
/**
 * @brief Main function.
 *
 * Initializes the ROS 2 system and runs the minimal_cpp_subscriber node.
 * It keeps the node alive until it is manually terminated.
 */
int main(int argc, char * argv[])
{
 
  // Initialize ROS 2.
  rclcpp::init(argc, argv);
 
  // Create an instance of the MinimalCppSubscriber node and keep it running.
  auto minimal_cpp_subscriber_node = std::make_shared<MinimalCppSubscriber>();
  rclcpp::spin(minimal_cpp_subscriber_node);
 
  // Shutdown ROS 2 upon node termination.
  rclcpp::shutdown();
 
  // End of program.
  return 0;
}
```


## Configure CMakeLists.txt
add this or uncomment this 
```cmake
add_executable(cpp_minimal_subscriber src/cpp_minimal_subscriber.cpp)
ament_target_dependencies(cpp_minimal_subscriber ${dependencies})
```

 cpp_minimal_subscriber

## Build the Workspace
```
build
```
If this command doesn’t work, type these commands:
```
echo "alias build='cd ~/ros2_ws/ && colcon build && source ~/.bashrc'" >> ~/.bashrc
build
```
## Run the Nodes
```bash
ros2 run ros2_fundamentals_examples cpp_minimal_publisher 
```
Now run your subscriber node in another terminal window.
```bash
ros2 run ros2_fundamentals_examples cpp_minimal_subscriber
```
---
Add this  to src/ros2_fundamentals/scripts/minimal_pub_sub.sh
```bash
ros2 run ros2_fundamentals_examples cpp_minimal_publisher &
sleep 2
#Now run your subscriber node in another terminal window.
ros2 run ros2_fundamentals_examples cpp_minimal_subscriber
```
## Launch
```
build
```
Now we launch the nodes.
```
cd ~/ros2_ws/src/ros2_fundamentals_examples/scripts
./minimal_pub_sub_launch.sh
```
You could have also written:
```
bash minimal_pub_sub_launch.sh
```
# Create a Unit Test 
```bash
cd ~/ros2_ws/src/ros2_fundamentals_examples/
mkdir -p test/pytest
touch  ros2_ws/src/ros2_fundamentals_examples/test/pytest/test_publisher.py
```
```py
#!/usr/bin/env python3
"""
Test suite for the ROS2 minimal publisher node.
 
This script contains unit tests for verifying the functionality of a minimal ROS2 publisher.
It tests the node creation, message counter increment, and message content formatting.
 
Subscription Topics:
    None
 
Publishing Topics:
    /py_example_topic (std_msgs/String): Example messages with incrementing counter
 
:author: Sunil Kumar
:date: December 25, 2026
"""
 
import pytest
import rclpy
from std_msgs.msg import String
from ros2_fundamentals_examples.py_minimal_publisher import MinimalPyPublisher
 
 
def test_publisher_creation():
    """
    Test if the publisher node is created correctly.
 
    This test verifies:
    1. The node name is set correctly
    2. The publisher object exists
    3. The topic name is correct
 
    :raises: AssertionError if any of the checks fail
    """
    # Initialize ROS2 communication
    rclpy.init()
    try:
        # Create an instance of our publisher node
        node = MinimalPyPublisher()
 
        # Test 1: Verify the node has the expected name
        assert node.get_name() == 'minimal_py_publisher'
 
        # Test 2: Verify the publisher exists and has the correct topic name
        assert hasattr(node, 'publisher_1')
        assert node.publisher_1.topic_name == '/py_example_topic'
    finally:
        # Clean up ROS2 communication
        rclpy.shutdown()
 
 
def test_message_counter():
    """
    Test if the message counter increments correctly.
 
    This test verifies that the counter (node.i) increases by 1 after
    each timer callback execution.
 
    :raises: AssertionError if the counter doesn't increment properly
    """
    rclpy.init()
    try:
        node = MinimalPyPublisher()
        initial_count = node.i
        node.timer_callback()
        assert node.i == initial_count + 1
    finally:
        rclpy.shutdown()
 
 
def test_message_content():
    """
    Test if the message content is formatted correctly.
 
    This test verifies that the message string is properly formatted
    using an f-string with the current counter value.
 
    :raises: AssertionError if the message format doesn't match expected output
    """
    rclpy.init()
    try:
        node = MinimalPyPublisher()
        # Set counter to a known value for testing
        node.i = 5
        msg = String()
        # Using f-string instead of % formatting
        msg.data = f'Hello World: {node.i}'
        assert msg.data == 'Hello World: 5'
    finally:
        rclpy.shutdown()
 
 
if __name__ == '__main__':
    pytest.main(['-v'])

```
### Edit CMakeLists.txt

```bash
if(BUILD_TESTING)
  #find_package(ament_lint_auto REQUIRED)
  find_package(ament_cmake_pytest REQUIRED)
  #set(ament_cmake_copyright_FOUND TRUE)
  #set(ament_cmake_cpplint_FOUND TRUE)
  #ament_lint_auto_find_test_dependencies()
 
  ament_add_pytest_test(minimal_publisher_test test/pytest/test_publisher.py
   TIMEOUT 60
  )
endif()
```
### Edit the package.xml File
```xml
<test_depend>ament_cmake_pytest</test_depend>
```
### Build and Run
```bash
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --packages-select ros2_fundamentals_examples
source ~/.bashrc
colcon test --packages-select ros2_fundamentals_examples
```

To get more detail, you could also have done:
```bash
colcon test --packages-select ros2_fundamentals_examples --event-handlers console_direct+
```

Now once that is finished, check the results:
```bash
colcon test-result --all
```
To see which test cases failed, type:
```bash
colcon test-result --all --verbose

```
## Why Use GTest
Imagine you’re building a complex robot using ROS 2, with multiple C++ nodes working together to control its behavior. Every time you update your code, install a new version of ROS 2, or upgrade any dependencies, something could break without you realizing it. This is where GTest comes in handy.

GTest is like a safety net for your robot’s C++ code. It automatically checks that everything still works correctly after you make changes. For example, if you update your navigation code or install a new version of a sensor driver, GTest can quickly verify that your nodes are still publishing the right messages at the right times. This helps you catch problems early – before your robot starts behaving unexpectedly in the real world.

## Create the Unit Test
```bash
cd ~/ros2_ws/src/ros2_fundamentals_examples/
mkdir -p test/gtest
touch  ros2_ws/src/ros2_fundamentals_examples/test/gtest/test_publisher.cpp
```

```cpp
/**
 * @file test_publisher.cpp
 * @brief Unit tests for the ROS 2 minimal publisher node.
 *
 * This file contains test cases to verify the functionality of our minimal publisher.
 * We test two main things:
 * 1. That the node is created correctly with the right name and topic
 * 2. That it publishes the expected "Hello World!" message
 *
 * Testing Framework:
 *   Google Test (gtest) for C++ unit testing
 *
 * Tests:
 *   TestNodeCreation: Verifies node name and publisher setup
 *   TestMessageContent: Verifies published message format
 *
 * @author Sunil Kumar
 * @date December 25, 2026
 */
 
// Include necessary header files for testing
#include <gtest/gtest.h>
#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"
 
// Tell the compiler our node class exists without including full definition yet
class MinimalCppPublisher;
 
// This prevents the main() function in the implementation file from being included
// which would conflict with our test's main() function
#define TESTING_EXCLUDE_MAIN
#include "../../src/cpp_minimal_publisher.cpp"
 
/**
 * @class TestMinimalPublisher
 * @brief Test fixture for the MinimalCppPublisher tests
 *
 * This class sets up and tears down the testing environment for each test.
 * It initializes ROS 2 and creates our publisher node before each test,
 * and cleans up afterward.
 */
class TestMinimalPublisher : public ::testing::Test
{
protected:
    /**
     * @brief Set up the test fixture before each test
     *
     * Initializes ROS 2 and creates a new publisher node
     */
    void SetUp() override
    {
        rclcpp::init(0, nullptr);
        node = std::make_shared<MinimalCppPublisher>();
    }
 
    /**
     * @brief Clean up after each test completes
     *
     * Shuts down the node and ROS 2
     */
    void TearDown() override
    {
        node.reset();
        rclcpp::shutdown();
    }
 
    // The node we're testing
    std::shared_ptr<MinimalCppPublisher> node;
};
 
/**
 * @test TestNodeCreation
 * @brief Verify the publisher node is created correctly
 *
 * This test checks two things:
 * 1. The node has the correct name "minimal_cpp_publisher"
 * 2. The node has exactly one publisher on the topic "/cpp_example_topic"
 */
TEST_F(TestMinimalPublisher, TestNodeCreation)
{
    // Check if the node name matches what we expect
    EXPECT_EQ(std::string(node->get_name()), std::string("minimal_cpp_publisher"));
 
    // Get information about publishers on our topic and verify there's exactly one
    auto pub_endpoints = node->get_publishers_info_by_topic("/cpp_example_topic");
    EXPECT_EQ(pub_endpoints.size(), 1u);
}
 
/**
 * @test TestMessageContent
 * @brief Verify the published message has correct content
 *
 * This test:
 * 1. Creates a subscription to capture the published message
 * 2. Triggers the publisher to send a message
 * 3. Verifies the message starts with "Hello World!"
 */
TEST_F(TestMinimalPublisher, TestMessageContent)
{
    // Variable to store the received message
    std::shared_ptr<std_msgs::msg::String> received_msg;
 
    // Create a subscription to capture the published message
    auto subscription = node->create_subscription<std_msgs::msg::String>(
        "/cpp_example_topic", 10,
        [&received_msg](const std_msgs::msg::String::SharedPtr msg) {
            received_msg = std::make_shared<std_msgs::msg::String>(*msg);
        });
 
    // Trigger the publisher to send a message
    node->timerCallback();
 
    // Process any incoming messages
    rclcpp::spin_some(node);
 
    // Check if the message starts with "Hello World!"
    EXPECT_EQ(received_msg->data.substr(0, 12), "Hello World!");
}
 
/**
 * @brief Main function to run all tests
 *
 * This function initializes the Google Test framework and runs all tests
 */
int main(int argc, char** argv)
{
    testing::InitGoogleTest(&argc, argv);
    return RUN_ALL_TESTS();
}

```

Edit the C++ Publisher
```cpp
#ifndef TESTING_EXCLUDE_MAIN
int main(int argc, char * argv[])
{
    .
    .
    .
    .
    .
}
#endif
```

## Edit CMakeLists.txt

```bash
if(BUILD_TESTING)
  # Find required test packages
  find_package(ament_lint_auto REQUIRED)
  find_package(ament_cmake_pytest REQUIRED)
  find_package(ament_cmake_gtest REQUIRED)
   
  # Python tests
  ament_add_pytest_test(minimal_publisher_test test/pytest/test_publisher.py
    TIMEOUT 60
  )
   
  # C++ tests
  ament_add_gtest(cpp_minimal_publisher_test
    test/gtest/test_publisher.cpp
  )
   
  # Add dependencies for the C++ test executable
  ament_target_dependencies(cpp_minimal_publisher_test
    ${dependencies}
  )
   
  # Optional: Enable other linting tools
  #set(ament_cmake_copyright_FOUND TRUE)
  #set(ament_cmake_cpplint_FOUND TRUE)
  #ament_lint_auto_find_test_dependencies()
endif()
```

## Edit package.xml
```xml
<test_depend>ament_cmake_gtest</test_depend>
```
## Build and Run
Build and run the tests:
```bash
cd ~/ros2_ws
colcon build --packages-select ros2_fundamentals_examples
source ~/.bashrc
```
```bash
colcon test --packages-select ros2_fundamentals_examples
```
To see detailed test results, type:
```bash
colcon test --packages-select ros2_fundamentals_examples --event-handlers console_direct+
```

To check test results:
```bash
colcon test-result --all
```
To see which test cases failed (if any):
```bash
colcon test-result --all --verbose
```


---
That’s it. Keep building! 
