# Hi, I'm Charles 👋

I'm an applied mathematics undergraduate working on mobile robots and interactive software.

## Robotics · ROS 2

I use ROS 2 Humble, Gazebo and Python to test how robots explore, share space and recover from bad measurements. My notebook pairs each first result with a follow-up that tests where it breaks down.

**[Download the robotics notebook · English / 中文](https://github.com/MTMT0111/MTMT0111/raw/main/lab/robotics.zip)** · [Rebuild from source](https://github.com/MTMT0111/MTMT0111/tree/main/lab) · [Automated checks](https://github.com/MTMT0111/MTMT0111/actions/workflows/notebook.yml)

[![Frontier exploration wins two of three pairs. A steering offset narrows the gap by 5.48 mm. An independent heading improves sustained recovery from three to nine windows.](https://raw.githubusercontent.com/MTMT0111/MTMT0111/main/lab/cover.svg)](https://github.com/MTMT0111/MTMT0111/tree/main/lab)

Unzip and open `robotics.html` offline. Start with **seed 2026**. The robot that mapped more per metre covered less new area in one minute. Switch to **First study** to compare the original distance-matched experiment.

| Project | What the follow-up revealed | Interactive replay |
| --- | --- | --- |
| [TurtleBot3 · live exploration](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot) | In a second world, frontier selection gained more area than random reachable goals in 2 of 3 pairs. In the loss, it spent 46.60 of 60 seconds commanding turns in place. | [Six drives](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot/raw/main/docs/timed-player.zip) · [中文](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot/blob/main/PORTFOLIO.md) |
| [Multi-robot Task Allocation](https://github.com/MTMT0111/multi-robot-task-allocation) | On layout 63, a 4 mm steering position offset cut minimum clearance by 5.484 mm. Delayed notifications added 0.16 s of waiting for one robot. Twelve runs produced four distinct traces. | [Four conditions](https://github.com/MTMT0111/multi-robot-task-allocation/raw/main/docs/factors.zip) · [中文](https://github.com/MTMT0111/multi-robot-task-allocation/blob/main/README.zh-CN.md) |
| [Robot Sensor Fusion](https://github.com/MTMT0111/robot-sensor-fusion) | After five bad headings, sustained recovery rose from 3/9 to 9/9 with an independent simulated reference. It fell back to 3/9 when both headings shared the fault. All nine windows reuse one route. | [Inspect each reading](https://github.com/MTMT0111/robot-sensor-fusion/raw/main/docs/switchback-player.zip) · [中文](https://github.com/MTMT0111/robot-sensor-fusion/blob/main/README.zh-CN.md) |

### Tools and validation

| Project | What the data shows | Try it |
| --- | --- | --- |
| [TurtleBot3 · navigation](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot) | Nav2 reported success in 18 Gazebo drives. Of the 12 using AMCL localization, eight ended more than 3 cm from the target. | [Endpoints](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot/blob/main/docs/endpoint-errors.svg) · [Raw poses](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot/tree/main/experiments/gazebo/captures) |
| [SLAM Map Diff](https://github.com/MTMT0111/slam-map-diff) | The known area grew by 7.25 m² on a Gazebo circuit. In a separate check, a threshold change relabeled 6,973 cells without changing a pixel. | [Maps](https://github.com/MTMT0111/slam-map-diff/blob/main/docs/online.svg) · [中文](https://github.com/MTMT0111/slam-map-diff/blob/main/README.zh-CN.md) |
| [Odom Drift Lab](https://github.com/MTMT0111/odom-drift-lab) | Fitting every increment raised circuit endpoint error from 2.36 m to 7.96 m. On a fresh route, steady fitting and nominal geometry both gave 1.48 m. | [Drift](https://github.com/MTMT0111/odom-drift-lab/blob/main/docs/drift.svg) · [中文](https://github.com/MTMT0111/odom-drift-lab/blob/main/README.zh-CN.md) |
| [Rover Clearance](https://github.com/MTMT0111/rover-clearance) | Earlier braking kept a 12.05 cm gap but stopped short. Only the detour reached inspection and maintained the 10 cm margin. | [Three Gazebo routes](https://github.com/MTMT0111/rover-clearance/blob/main/docs/gazebo.svg) · [中文](https://github.com/MTMT0111/rover-clearance/blob/main/README.zh-CN.md) |
| [Nav2 Run Bench](https://github.com/MTMT0111/nav2-run-bench) | In a separate fixed-alignment comparison, tightening XY tolerance added 1.9–2.6 s across six paired drives. | [Trajectories](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot/blob/main/docs/gazebo.svg) · [中文](https://github.com/MTMT0111/nav2-run-bench/blob/main/README.zh-CN.md) |

### More robotics projects

- [LCOS-R](https://github.com/MTMT0111/lcosr-lunar-construction-system) · Two insertion stages send the same rover to the same place. A [ROS test](https://github.com/MTMT0111/lcosr-lunar-construction-system/blob/main/tests/ros_mission_smoke.py) checks that an old arrival report cannot advance the next stage. [中文笔记](https://github.com/MTMT0111/lcosr-lunar-construction-system/blob/main/docs/mission.md)
- [ros-trace-check](https://github.com/MTMT0111/ros-trace-check) · In a [synthetic example](https://github.com/MTMT0111/ros-trace-check/blob/main/examples/lookahead.svg), all ten scans match within 25 ms if later timestamps count. Requiring a current or earlier timestamp leaves zero matches. [中文指南](https://github.com/MTMT0111/ros-trace-check/blob/main/README.zh-CN.md)

## Other projects

| Project | What you can try |
| --- | --- |
| [TouchWorld · 触界](https://github.com/MTMT0111/touchworld) | Scrub through [six haptic channels](https://github.com/MTMT0111/touchworld/blob/main/docs/haptic-replay.png) and locate the first mismatch in a synthetic replay. |
| [FaceGuard-Risk](https://github.com/MTMT0111/FaceGuard-Risk-Risk-Based-Adaptive-Authentication-Framework) | Compare face-only and context-aware authentication policies on simulated scores. |
| [Memory Assistant · 常伴](https://github.com/MTMT0111/alz-memory-assistant) | Explore reminders, family memory notes and caregiver handoffs in a prototype. |
| [Zhiyi · 知意](https://github.com/MTMT0111/xingyu) | Draft a reply to a shared article or video. [Online demo](https://mtmt0111.github.io/xingyu/) · [Windows download](https://github.com/MTMT0111/xingyu/releases/latest) |
| [Unfinished Office · 烂尾事务所](https://github.com/MTMT0111/unfinished-office) | Revisit an abandoned project in a pixel-art puzzle game. [Play in the browser](https://mtmt0111.github.io/unfinished-office-play/) |

My other modeling work covers portfolio optimization and crowd evacuation. I use Python, C++, Java, ROS 2 and FastAPI.

[Email](mailto:irischarles015@gmail.com) · [@MTMT0111](https://github.com/MTMT0111)
