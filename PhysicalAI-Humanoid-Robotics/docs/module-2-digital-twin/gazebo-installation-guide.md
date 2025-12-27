---
title: Gazebo Garden Installation Guide
sidebar_position: 100
---

# Gazebo Garden Installation Guide

## Overview

This guide provides step-by-step instructions for installing Gazebo Garden, the latest Long Term Support (LTS) version of the Gazebo robotics simulator. Gazebo Garden (gz-sim) provides the most stable and feature-complete physics simulation environment for robotics education.

## System Requirements

- **Operating System**: Ubuntu 20.04+ (recommended), macOS 10.14+, or Windows 10+
- **RAM**: 8GB minimum (16GB recommended)
- **Storage**: 2GB available space
- **Graphics**: OpenGL 3.3+ compatible GPU

## Installation on Ubuntu

### 1. Set up the Gazebo APT Repository

```bash
sudo apt update
sudo apt install wget lsb-release gnupg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/gazebo-archive-keyring.gpg] http://packages.osrfoundation.org/gazebo/ubuntu-stable $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/gazebo-stable.list > /dev/null
wget https://packages.osrfoundation.org/gazebo.key -O - | sudo gpg --dearmor -o /usr/share/keyrings/gazebo-archive-keyring.gpg
```

### 2. Update Package Lists

```bash
sudo apt update
```

### 3. Install Gazebo Garden

```bash
sudo apt install gz-garden
```

### 4. Verify Installation

```bash
gz sim --version
```

## Installation on macOS

### 1. Install Homebrew (if not already installed)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### 2. Install Gazebo Garden

```bash
brew install osrf/simulation/gz-garden
```

### 3. Verify Installation

```bash
gz sim --version
```

## Installation on Windows

### 1. Install WSL2 (Windows Subsystem for Linux)

Follow the official Microsoft guide to install WSL2 with Ubuntu:
- Go to Microsoft Store and install Ubuntu
- Launch Ubuntu and complete the initial setup

### 2. Install Gazebo Garden in WSL2

Follow the Ubuntu installation instructions above within your WSL2 Ubuntu terminal.

### 3. Configure Display for GUI Applications

To run Gazebo with GUI, you'll need an X Server like VcXsrv or X410:

- Install VcXsrv from the Microsoft Store
- Start X Server with these settings:
  - Display number: 0
  - Check "Disable access control"
  - Check "Native opengl"

- Set the DISPLAY environment variable in WSL2:
```bash
export DISPLAY=:0
```

## Post-Installation Setup

### 1. Set Environment Variables

Add these lines to your `~/.bashrc` (Linux/macOS) or WSL2 profile:

```bash
export GZ_SIM_SYSTEM_PLUGIN_PATH=~/.gazebo/plugins:$GZ_SIM_SYSTEM_PLUGIN_PATH
export GZ_SIM_RESOURCE_PATH=~/.gazebo/models:$GZ_SIM_RESOURCE_PATH
```

### 2. Install Additional Models and Resources

```bash
# Clone the Gazebo models repository
git clone https://github.com/gazebo-community/gazebo_models.git ~/.gazebo/models
```

### 3. Test Installation

Run a simple simulation to verify everything works:

```bash
gz sim -v 1
```

## Troubleshooting

### Common Issues

1. **OpenGL Error**: If you encounter OpenGL errors:
   - Ensure your graphics drivers are up to date
   - For WSL2 users, verify X Server is running and configured correctly

2. **Missing Models**: If models don't appear:
   - Verify the GZ_SIM_RESOURCE_PATH environment variable is set correctly
   - Check that the models directory exists and contains model files

3. **Performance Issues**: For slow simulation:
   - Close other resource-intensive applications
   - Reduce the complexity of the scene
   - Check that hardware acceleration is enabled

## Verification

To verify your installation is complete and functional:

1. Launch Gazebo Garden:
   ```bash
   gz sim
   ```

2. You should see the Gazebo interface with a default empty world
3. Try adding a simple model (e.g., a cube) to confirm physics simulation works

## Next Steps

After successfully installing Gazebo Garden, you can:
- Explore the built-in tutorials and examples
- Download and test robot models from the Gazebo database
- Begin working with the physics simulation examples in this documentation

## References

- [Official Gazebo Garden Installation Guide](https://gazebosim.org/docs/garden/install)
- [Gazebo Community Models](https://github.com/gazebo-community/gazebo_models)
- [Troubleshooting Guide](https://gazebosim.org/docs/garden/troubleshooting)