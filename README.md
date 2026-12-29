# Hi, I'm Charles 👋

I'm an applied mathematics undergraduate working on mobile robots and interactive software. I use small, repeatable experiments to find out where a robot's decisions can go wrong.

## Robotics · ROS 2

Replay TurtleBot3 drives from Gazebo or compare two synthetic rover routes. Both tools run locally with Python, without a ROS installation.

| [Nav2 Run Bench](https://github.com/MTMT0111/nav2-run-bench) | [Rover Clearance](https://github.com/MTMT0111/rover-clearance) |
| --- | --- |
| [![Three measured Nav2 trajectories and their endpoint errors on the nine-pillar map](https://raw.githubusercontent.com/MTMT0111/ros2-turtlebot3-autonomous-robot/main/docs/gazebo.svg)](https://github.com/MTMT0111/nav2-run-bench) | [![Direct and detour routes finish at the same point, but the direct path intersects the other rover](https://raw.githubusercontent.com/MTMT0111/rover-clearance/main/docs/comparison.svg)](https://github.com/MTMT0111/rover-clearance) |
| How close is close enough? On the farthest goal, a tighter XY tolerance cut the observed error from **9.19 to 2.27 cm** at a cost of **2.3 s** in Gazebo. | Can two rovers pass each other? Both routes finish **48 cm** apart. Only the detour keeps the footprints apart at every sampled pose. |
| [10 cm log](https://github.com/MTMT0111/nav2-run-bench/blob/main/examples/gazebo.jsonl) · [3 cm log](https://github.com/MTMT0111/nav2-run-bench/blob/main/examples/gazebo-3cm.jsonl) · [Humble tests](https://github.com/MTMT0111/nav2-run-bench/actions/workflows/check.yml) · [中文](https://github.com/MTMT0111/nav2-run-bench/blob/main/README.zh-CN.md) | [Geometry](https://github.com/MTMT0111/rover-clearance/blob/main/rover_clearance/geometry.py) · [Replay tests](https://github.com/MTMT0111/rover-clearance/actions/workflows/checks.yml) · [中文](https://github.com/MTMT0111/rover-clearance/blob/main/README.zh-CN.md) |

### Experiments behind the tools

- [TurtleBot3](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot) · Did reaching the goal preserve the view? On the farthest route, the two endpoint cells had a line of sight to **12 and 17** frontier cells on the saved map. [Protocol](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot/tree/main/experiments/gazebo) · [中文笔记](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot/blob/main/PORTFOLIO.md)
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
