# TurtleBot3 GPS Localization with ROS 2 Humble

## Project Overview

This project demonstrates global localization of a TurtleBot3 Waffle robot using:

- ROS 2 Humble
- robot_localization
- GPS
- IMU
- ODOM
- Gazebo

## Custom Modifications

The TurtleBot3 Waffle Gazebo model was modified to include a GPS sensor.

The modified file is located at:

modified_files/turtlebot3_gazebo/models/turtlebot3_waffle/model.sdf

Replace the original TurtleBot3 `model.sdf` with this version before launching the simulation.

## Configuration Files

- `src/config/local_ekf.yaml`
- `src/config/global_fusion.yaml`

## RViz Configuration

- `src/rviz/tb3_localization_ekf.rviz`

## Custom Node

- `src/scripts/square_patrol.py`

## Author

Gayan Saravanan
