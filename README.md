# Hi, I'm Charles 👋

I'm an applied mathematics undergraduate working on mobile robots and interactive software. I use small, repeatable experiments to find out where a robot's decisions can go wrong.

## Robotics · ROS 2

**[Try ros-trace-check](https://github.com/MTMT0111/ros-trace-check)** · Two sensors each sent ten messages. Why could only eight scans be matched within 25 ms? Run the [synthetic example](https://github.com/MTMT0111/ros-trace-check#reproduce-the-missing-interval) with Python alone, or [export a Humble bag](https://github.com/MTMT0111/ros-trace-check/blob/main/bag_to_csv.py). [中文指南](https://github.com/MTMT0111/ros-trace-check/blob/main/README.zh-CN.md)

| [TurtleBot3 · Where should it look next?](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot) | [LCOS-R · Did both rovers arrive?](https://github.com/MTMT0111/lcosr-lunar-construction-system) |
| --- | --- |
| [![Grid path to a viewpoint with 17 visible frontier cells](https://raw.githubusercontent.com/MTMT0111/ros2-turtlebot3-autonomous-robot/main/docs/viewpoint.svg)](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot) | [![Rover footprints overlap by two centimetres at the inspection goals](https://raw.githubusercontent.com/MTMT0111/lcosr-lunar-construction-system/main/docs/spacing.svg)](https://github.com/MTMT0111/lcosr-lunar-construction-system) |
| On a saved Gazebo map, the best single viewpoint covers **17 of 130** frontier cells at 60 cm range. Reducing the range to 20 cm cuts that to **one**. | The inspection goals overlap by **2 cm**. A separate ROS test delays one rover's arrival signal and checks that the mission waits before testing the connector. |
| [Search algorithm](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot/blob/main/my_robot/viewpoints.py) · [Nav2 checks](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot/actions/workflows/ros.yml) · [中文笔记](https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot/blob/main/PORTFOLIO.md) | [Mission test](https://github.com/MTMT0111/lcosr-lunar-construction-system/blob/main/tests/ros_mission_smoke.py) · [ROS checks](https://github.com/MTMT0111/lcosr-lunar-construction-system/actions/workflows/ros.yml) · [中文笔记](https://github.com/MTMT0111/lcosr-lunar-construction-system/blob/main/docs/mission.md) |

## Other projects

| Project | What you can try |
| --- | --- |
| [TouchWorld · 触界](https://github.com/MTMT0111/touchworld) | Replay synthetic scenes and [check each frame of haptic output](https://github.com/MTMT0111/touchworld/blob/main/tests/test_replay.py). |
| [FaceGuard-Risk](https://github.com/MTMT0111/FaceGuard-Risk-Risk-Based-Adaptive-Authentication-Framework) | Compare face-only and context-aware authentication policies on simulated scores. |
| [Memory Assistant · 常伴](https://github.com/MTMT0111/alz-memory-assistant) | Explore reminders, family memory notes and caregiver handoffs in a prototype. |
| [Zhiyi · 知意](https://github.com/MTMT0111/xingyu) | Draft a reply to a shared article or video. [Online demo](https://mtmt0111.github.io/xingyu/) · [Windows download](https://github.com/MTMT0111/xingyu/releases/latest) |
| [Unfinished Office · 烂尾事务所](https://github.com/MTMT0111/unfinished-office) | Revisit an abandoned project in a pixel-art puzzle game. [Play in the browser](https://mtmt0111.github.io/unfinished-office-play/) |

My other modeling work covers portfolio optimization and crowd evacuation. I use Python, C++, Java, ROS 2 and FastAPI.

[Email](mailto:irischarles015@gmail.com) · [@MTMT0111](https://github.com/MTMT0111)
