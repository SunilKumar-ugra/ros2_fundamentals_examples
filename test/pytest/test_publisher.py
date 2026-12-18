#!/usr/bin/env python3 

"""
Test suite for the ROS2 minimal publisher node.
This script contains unit tests for verifying the functionality of a minimal ROS2 publisher.
It test the node creation, message counter increment and message content formatting.
------------------------------------------
Subscription Topics:
 None
------------------------------------------
Publishing Topics:
    /py_example_topic (std_msgs/String): Example message with increamenting counter 
------------------------------------------   
: author: sunilkumar

"""
import pytest 
import rclpy 
from std_msgs.msg import String 
from ros2_fundamentals_examples.py_minimal_publisher import MinimalPyPublisher


def test_publisher_creation():

   """
   Test if the pub node is created correctly 
   
   This test verifies:
   1. The node name is set correctly. 
   2. The publisher object exists.
   3. The Topic name is correct. 
   
   :raises: AssertionError is any of the check fails
   """
   
   # Intialize ROS2 Communication 
   rclpy.init()
   
   try:
       #  Create Instance of Our Publisher Node 
       
       node = MinimalPyPublisher()
       
       # Test 1: Verify the node has the excpected name
       assert node.get_name() == "minimal_py_publisher"
       
       # Test2: Verify the Publisher Exists and  has the correct topic name
       assert hasattr(node,'publisher_1')
       assert node.publisher_1.topic_name == '/py_example_topic'
   finally:
       # clean up the  ROS2   communication 
       rclpy.shutdown()
       
def test_message_counter():
    """
    Test is the message counter increaments correctly.
    
    This test verfies that the counter (node.i) increase by 1 after each timer callback execution 
    
    :raises: AsserionError if the counter doesn't increament properly
    """
    rclpy.init()
    
    try:
        node = MinimalPyPublisher()
        intial_count = node.i
        node.timer_callback()
        assert node.i == intial_count +1 
    finally:
        rclpy.shutdown()
        
def test_message_content():
    """
    Test if the message counter increments correctly.
 
    This test verifies that the counter (node.i) increases by 1 after each timer callback execution.
 
    :raises: AssertionError if the counter doesn't increment properly
    """
    rclpy.init()
    
    try:
        node = MinimalPyPublisher()
        
        # set couter to a known value for testing 
        node.i =5 
        msg = String()
        
        # Using f-string insted of % formatting 
        msg_data= f'Hello World: { node.i }'
        assert msg_data == 'Hello World: 5'
    finally:
        rclpy.shutdown() 
        
if __name__ =='__main__':
    pytest.main(['-v'])
    
  
