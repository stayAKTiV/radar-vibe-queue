---
name: ros2-node-engineering
description: Build, test and profile ROS 2 nodes, launch files and interfaces. Use for ROS 2 packages, rclpy/rclcpp nodes, QoS and timing problems, tf2, rosbag replay and robot bring-up.
---

# ROS 2 Node Engineering

Verify timing and QoS before debugging logic. A ROS 2 system that "works" at the wrong rate is broken.

## Inputs

- The ROS 2 distribution in use (record it; APIs differ between Humble, Jazzy and Rolling).
- The package layout, existing launch files and message definitions.
- The target: simulator, recorded bag, or hardware.

## Procedure

1. **Inspect the workspace.** `colcon list`, package.xml, existing launch and parameter files. Confirm the distribution with `ros2 --help` or the environment.
2. **Define the interface first.** Topic/service/action names, message types, QoS (reliability, durability, history depth) and rate. Write them down before the node.
3. **Implement the node.** One responsibility per node. Parameters for anything tunable. Lifecycle nodes where startup ordering matters.
4. **Write the launch file.** Explicit parameters, namespaces and remappings. No hidden defaults.
5. **Test.** Unit-test callbacks; replay a rosbag for integration; assert on message counts and timing.
6. **Profile.** Measure publish rate, callback latency and CPU. Compare against the required rate.
7. **Record.** Distribution, build command, launch command, measured rates.

## Common failure modes

| Symptom | Likely cause |
|---|---|
| Nodes connect but no messages arrive | QoS mismatch (reliability/durability) |
| tf lookup fails | Missing frame, wrong timestamp, or static transform not published |
| Works in sim, fails on hardware | Timing or clock source (`use_sim_time`) |
| Node dies on shutdown | Unjoined executor thread or unhandled signal |

## Quality standards

- Builds with a recorded `colcon build` command.
- Launch file starts the system with no manual steps.
- Timing measured, not assumed.
- No hard-coded device paths or credentials.

## Security

- Do not expose ROS 2 topics to an untrusted network without an explicit decision.
- Never commit calibration secrets or device credentials.

## References

`source.ros2`, `source.ros2-jazzy`, `source.ros2-tutorials`, `source.micro-ros`, `source.nav2`, `source.moveit`.
