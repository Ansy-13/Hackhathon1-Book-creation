# Quickstart Guide: AI Robot Brain (NVIDIA Isaac)

## Overview

This quickstart guide provides a fast path to getting started with the AI Robot Brain (NVIDIA Isaac) module. It covers the essential setup steps to run your first simulation with a humanoid robot using NVIDIA Isaac ecosystem.

## Prerequisites

Before starting, ensure you have:

- **Hardware**: NVIDIA RTX GPU (RTX 3080 or higher recommended)
- **Operating System**: Windows 10/11 or Ubuntu 20.04/22.04
- **Software**:
  - CUDA 11.8 or higher
  - Docker (optional, for containerized setup)
  - Git for version control
- **Knowledge**: Basic understanding of robotics concepts and ROS 2

## Step 1: System Setup

### 1.1 Verify Hardware Requirements

```bash
# Check NVIDIA GPU and CUDA version
nvidia-smi
nvcc --version
```

### 1.2 Install Isaac Sim

1. Download Isaac Sim from [NVIDIA Developer website](https://developer.nvidia.com/isaac-sim)
2. Follow the installation guide for your operating system
3. Verify installation by launching Isaac Sim:

```bash
# On Windows (from Isaac Sim installation directory)
python.exe -m omni.isaac.sim.python
```

```bash
# On Linux (from Isaac Sim installation directory)
python3 -m omni.isaac.sim.python
```

## Step 2: Environment Configuration

### 2.1 Set up Isaac Sim Workspace

```bash
# Create a workspace directory
mkdir ~/isaac_workshop
cd ~/isaac_workshop

# Clone essential assets
git clone https://github.com/NVIDIA-Omniverse/Isaac-Sim.git
```

### 2.2 Install Isaac ROS Bridge (if using ROS integration)

```bash
# Install Isaac ROS dependencies
sudo apt update
sudo apt install ros-humble-isaac-ros-common
sudo apt install ros-humble-isaac-ros-visual-slam
sudo apt install ros-humble-isaac-ros-point-cloud-transport
```

## Step 3: Launch Your First Simulation

### 3.1 Start Isaac Sim

```bash
# Launch Isaac Sim with a simple scene
python3 -m omni.isaac.sim.python -c "from omni.isaac.examples.simple_robots import RobotWorld; RobotWorld().run()"

# Or launch the GUI directly from your Isaac Sim installation
```

### 3.2 Load a Humanoid Robot Model

1. In Isaac Sim, go to the "Content" tab
2. Navigate to `Isaac/Robots/Unitree/Go1` or similar humanoid model
3. Drag and drop the robot into the scene
4. Position the robot in the environment

### 3.3 Run a Basic Simulation

```python
# Example Python script to control the robot
import omni
from omni.isaac.core import World
from omni.isaac.core.utils.stage import add_reference_to_stage
from omni.isaac.core.utils.nucleus import get_assets_root_path

# Initialize world
world = World(stage_units_in_meters=1.0)

# Add humanoid robot to the scene
assets_root_path = get_assets_root_path()
if assets_root_path is None:
    print("Could not find Isaac Sim assets. Please enable Isaac Sim Nucleus server.")
else:
    # Add your humanoid robot
    add_reference_to_stage(
        usd_path=assets_root_path + "/Isaac/Robots/Unitree/Go1/Go1.usd",
        prim_path="/World/Robot"
    )

# Play the simulation
world.reset()
for i in range(100):
    world.step(render=True)
```

## Step 4: Explore Isaac ROS Integration

### 4.1 Launch Isaac ROS Visual SLAM

```bash
# Terminal 1: Launch Isaac Sim with ROS bridge
ros2 launch isaac_ros_visual_slam isaac_ros_visual_slam_isaac_sim.launch.py

# Terminal 2: Run your robot controller
python3 robot_controller.py
```

### 4.2 Visualize in RViz

```bash
# Launch RViz to visualize the robot and SLAM results
ros2 run rviz2 rviz2 -d /opt/ros/humble/share/isaac_ros_visual_slam/rviz/isaac_ros_visual_slam.rviz
```

## Step 5: Navigation with NAV2

### 5.1 Set up NAV2 for Humanoid Robot

```bash
# Launch NAV2 with humanoid-specific configuration
ros2 launch nav2_bringup navigation_launch.py \
  use_sim_time:=true \
  params_file:=~/isaac_workshop/config/humanoid_nav2_params.yaml
```

### 5.2 Send Navigation Goals

```bash
# Send a navigation goal to the robot
ros2 action send_goal /navigate_to_pose \
  nav2_msgs/action/NavigateToPose \
  "{pose: {position: {x: 1.0, y: 1.0, z: 0.0}, orientation: {z: 0.5, w: 0.5}}}"
```

## Troubleshooting

### Common Issues

1. **Isaac Sim won't launch**:
   - Ensure CUDA drivers are up to date
   - Check GPU compatibility with Isaac Sim requirements

2. **ROS bridge not connecting**:
   - Verify ROS 2 humble installation
   - Check that Isaac Sim ROS bridge extensions are enabled

3. **Simulation running slowly**:
   - Reduce scene complexity
   - Check GPU memory usage

### Getting Help

- Check the [NVIDIA Isaac Sim documentation](https://docs.omniverse.nvidia.com/isaacsim/latest/overview.html)
- Visit the [Isaac ROS documentation](https://nvidia-isaac-ros.github.io/repositories_and_packages/isaac_ros_visual_slam/index.html)
- Join the [NVIDIA Developer Forums](https://forums.developer.nvidia.com/)

## Next Steps

After completing this quickstart:

1. **Chapter 1**: Dive deeper into Isaac Sim capabilities and advanced simulation techniques
2. **Chapter 2**: Learn about Isaac ROS for perception and VSLAM
3. **Chapter 3**: Master NAV2 for humanoid-specific path planning

## Resources

- [NVIDIA Isaac Sim Documentation](https://docs.omniverse.nvidia.com/isaacsim/latest/overview.html)
- [Isaac ROS GitHub Repository](https://github.com/NVIDIA-ISAAC-ROS)
- [ROS 2 Navigation (NAV2) Documentation](https://navigation.ros.org/)
- [NVIDIA Isaac Examples](https://github.com/NVIDIA-Omniverse/Isaac-Samples)

---

*This quickstart guide provides the essential steps to get started. For comprehensive learning, proceed with the full curriculum modules.*