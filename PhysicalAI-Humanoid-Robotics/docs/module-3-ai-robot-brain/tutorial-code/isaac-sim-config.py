"""
Isaac Sim Configuration and Basic Control Script

This script demonstrates basic Isaac Sim configuration and control
for humanoid robot simulation. It shows how to set up a simulation
environment, load a humanoid robot, and run basic control.

Author: NVIDIA
License: MIT
"""

import omni
from omni.isaac.core import World
from omni.isaac.core.utils.stage import add_reference_to_stage
from omni.isaac.core.utils.nucleus import get_assets_root_path
from omni.isaac.core.utils.prims import get_prim_at_path
from omni.isaac.core.robots import Robot
from omni.isaac.core.utils.viewports import set_camera_view
import numpy as np
import carb


class IsaacSimController:
    """
    Controller class for Isaac Sim humanoid robot simulation
    """

    def __init__(self):
        """
        Initialize the Isaac Sim controller
        """
        self.world = None
        self.robot = None
        self.assets_root_path = None

    def setup_world(self):
        """
        Set up the Isaac Sim world with proper units and settings
        """
        # Create the world with 1-meter stage units
        self.world = World(stage_units_in_meters=1.0)

        # Set up the physics context
        self.world.scene.add_default_ground_plane()

        # Get the assets root path
        self.assets_root_path = get_assets_root_path()
        if self.assets_root_path is None:
            print("Could not find Isaac Sim assets. Please enable Isaac Sim Nucleus server.")
            return False

        print(f"Assets root path: {self.assets_root_path}")
        return True

    def load_humanoid_robot(self, robot_path="/Isaac/Robots/Unitree/Go1/Go1.usd", prim_path="/World/Robot"):
        """
        Load a humanoid robot into the simulation

        Args:
            robot_path (str): Path to the robot USD file relative to assets root
            prim_path (str): Prim path where to place the robot in the stage
        """
        if self.assets_root_path is None:
            print("Assets root path not available. Call setup_world() first.")
            return False

        # Add the robot to the stage
        full_robot_path = self.assets_root_path + robot_path
        print(f"Loading robot from: {full_robot_path}")

        add_reference_to_stage(
            usd_path=full_robot_path,
            prim_path=prim_path
        )

        # Add the robot to the world
        self.robot = self.world.scene.add(
            Robot(
                prim_path=prim_path,
                name="humanoid_robot",
                position=np.array([0.0, 0.0, 0.5]),
                orientation=np.array([1.0, 0.0, 0.0, 0.0])
            )
        )

        print("Humanoid robot loaded successfully")
        return True

    def setup_camera_view(self):
        """
        Set up the camera view for better visualization
        """
        # Set a good camera view to see the robot
        set_camera_view(eye=np.array([2.0, 2.0, 1.5]), target=np.array([0.0, 0.0, 0.5]))
        print("Camera view set up")

    def run_basic_simulation(self, steps=100):
        """
        Run a basic simulation with the humanoid robot

        Args:
            steps (int): Number of simulation steps to run
        """
        if self.world is None:
            print("World not initialized. Call setup_world() first.")
            return

        print(f"Running simulation for {steps} steps...")

        # Reset the world
        self.world.reset()

        # Run simulation steps
        for i in range(steps):
            # Step the world
            self.world.step(render=True)

            # Print progress every 20 steps
            if i % 20 == 0:
                print(f"Simulation step: {i}/{steps}")

            # Example: Apply simple control to the robot
            # In a real implementation, you would implement more sophisticated control
            if self.robot and i > 10:  # Wait a bit before applying control
                # This is a placeholder - real humanoid control would be more complex
                pass

    def run_advanced_simulation(self, steps=500):
        """
        Run an advanced simulation with more complex robot control

        Args:
            steps (int): Number of simulation steps to run
        """
        if self.world is None:
            print("World not initialized. Call setup_world() first.")
            return

        print(f"Running advanced simulation for {steps} steps...")

        # Reset the world
        self.world.reset()

        # Initialize robot position tracking
        initial_positions = []

        for i in range(steps):
            # Step the world
            self.world.step(render=True)

            # Print progress every 100 steps
            if i % 100 == 0:
                print(f"Advanced simulation step: {i}/{steps}")

            # Example: Collect robot position data
            if self.robot:
                current_position = self.robot.get_world_poses()[0][0]
                initial_positions.append(current_position)

                # Example: Apply simple movement after a few steps
                if i > 50:
                    # In a real implementation, this would involve complex humanoid control
                    # such as inverse kinematics, balance control, etc.
                    pass

    def cleanup(self):
        """
        Clean up the simulation environment
        """
        if self.world:
            self.world.clear()
            print("Simulation environment cleaned up")


def create_synthetic_data_config():
    """
    Create configuration for synthetic data generation
    """
    config = {
        "synthetic_data": {
            "enabled": True,
            "output_dir": "/path/to/synthetic/data/output",
            "data_types": [
                "rgb",
                "depth",
                "segmentation",
                "bounding_boxes",
                "poses"
            ],
            "scene_variations": {
                "lighting": ["morning", "noon", "evening"],
                "weather": ["clear", "overcast", "rainy"],
                "backgrounds": ["urban", "indoor", "outdoor"]
            },
            "capture_frequency": 10,  # Every 10 simulation steps
            "image_resolution": [1920, 1080]
        },
        "annotation_settings": {
            "bounding_box_format": "xyxy",
            "segmentation_format": "instance_mask",
            "pose_format": "6dof"
        }
    }

    return config


def setup_physics_properties():
    """
    Configure physics properties for humanoid simulation
    """
    physics_config = {
        "gravity": [0.0, 0.0, -9.81],
        "solver_type": "TGS",  # Time-stepping Gauss-Seidel
        "min_position_iteration_count": 4,
        "max_position_iteration_count": 8,
        "min_velocity_iteration_count": 1,
        "max_velocity_iteration_count": 4,
        "default_buffer_size_multiplier": 0.5
    }

    return physics_config


def create_robot_control_config():
    """
    Create configuration for robot control
    """
    control_config = {
        "control_frequency": 200,  # Hz
        "max_velocity": 1.0,
        "max_acceleration": 2.0,
        "position_tolerance": 0.01,
        "orientation_tolerance": 0.1,
        "balance_control": {
            "enabled": True,
            "zmp_controller": True,
            "capture_point_control": True
        },
        "joint_limits": {
            "position": 3.14,
            "velocity": 10.0,
            "effort": 100.0
        }
    }

    return control_config


def main():
    """
    Main function demonstrating Isaac Sim setup and control
    """
    print("Starting Isaac Sim Configuration Example")

    # Create controller instance
    controller = IsaacSimController()

    try:
        # Set up the world
        if not controller.setup_world():
            print("Failed to set up the world")
            return

        # Load a humanoid robot
        # Note: The actual robot path may vary depending on your Isaac Sim installation
        robot_loaded = controller.load_humanoid_robot(
            robot_path="/Isaac/Robots/Unitree/Go1/Go1.usd",
            prim_path="/World/HumanoidRobot"
        )

        if not robot_loaded:
            print("Failed to load robot, trying alternative path...")
            # Try alternative robot if Go1 is not available
            controller.load_humanoid_robot(
                robot_path="/Isaac/Robots/Franka/franka_alt.usd",
                prim_path="/World/HumanoidRobot"
            )

        # Set up camera view
        controller.setup_camera_view()

        # Run basic simulation
        controller.run_basic_simulation(steps=100)

        # Run advanced simulation
        controller.run_advanced_simulation(steps=300)

        print("Simulation completed successfully")

    except Exception as e:
        print(f"An error occurred during simulation: {str(e)}")
        carb.log_error(str(e))

    finally:
        # Clean up
        controller.cleanup()

        # Shutdown Isaac Sim
        print("Shutting down Isaac Sim")


if __name__ == "__main__":
    main()