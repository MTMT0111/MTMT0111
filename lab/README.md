# Robotics notebook

[Download the bilingual notebook](https://github.com/MTMT0111/MTMT0111/raw/main/lab/robotics.zip) and open `robotics.html`. All charts and map pixels are embedded. Only the links to GitHub need a network connection.

## Follow-up experiments

Each tab opens on the follow-up. Select **First study** to revisit the earlier controls. The three tabs use simulation and recorded sensor streams. Hardware performance remains untested.

- **Mapping** — On seed 2026, compare net area at the 60-second cutoff. The frontier controller spent 46.60 seconds commanding turns in place. Its gain per metre was higher than the random control, yet it mapped 1.1925 m² less. The initial grids differ, so subtract each drive’s own starting area. The map frames are independent.
- **Fleet** — The two rows with a steering position offset have the smallest body gaps. Compare the R3 wait column with and without a delayed release. Each setting produced identical telemetry across three seeds. The four-way player can jump to the closest approach and the later release.
- **Sensor fusion** — Select five bad headings, drive 701 and the 10–20 s outage. The independent reference helped, but the estimate took 79.10 seconds to recover. Compare the shared fault row. Nine windows reuse three recordings on one route. The [test plan](https://github.com/MTMT0111/robot-sensor-fusion/blob/227a1f92b931c00a2f32400faff0b17f96fb68d9/docs/switchback-protocol.md) predates the recordings.

## First studies

- **Mapping.** Compare the first planning stop with the next two maps. Known area is the number of observed cells multiplied by the cell area. Measured travel and time cover both legs. The two runs have different initial grids and match the planned path length per leg. The control selects a point by heading, which was a weak alternative in this particular room.
- **Fleet.** Compare the same task assignments and paths. The local controller waits at conflicting segments. The third drive adds simulated clearance-message delays and position offsets. Each combination ran once.
- **Sensor fusion.** Switch from three to five bad initial readings. The four-reading confirmation rule was developed after the early failure was observed. The eight conditions and five methods reuse three outage windows from each of four drives. The 480 rows are paired replay results with synthetic compass errors. They do not establish performance on new hardware.

## Rebuild

Clone this repository and the three sources into sibling directories. The [workflow](../.github/workflows/notebook.yml) specifies exact checkouts.

```sh
git clone https://github.com/MTMT0111/MTMT0111.git
git clone https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot.git
git -C ros2-turtlebot3-autonomous-robot checkout --detach 5fc96d3df403c7fb94126be33f4030d6855dfb0a
git clone https://github.com/MTMT0111/multi-robot-task-allocation.git
git -C multi-robot-task-allocation checkout --detach ea73e99d3ce42f729679ce33e6a9d6244665a546
git clone https://github.com/MTMT0111/robot-sensor-fusion.git
git -C robot-sensor-fusion checkout --detach 68986a5942014c72804c4e76e8a52704b4eb65b2
python MTMT0111/lab/build.py --check
python MTMT0111/lab/build.py --html notebook.html
```

Python 3.10+ is sufficient. The check reads 648 rows (495 original and 153 follow-up) and 30 map images from the pinned projects and compares the generated HTML and SVG with the downloads. Use a fresh filename for `--html`. Running without options rebuilds both files inside this folder.

## 中文使用说明

解压后在浏览器打开 `robotics.html`，右上角可切换语言。三个页面默认显示复测，可随时切回首轮实验。数据来自 Gazebo 仿真与传感器日志回放，尚未做实车验证。

1. **建图**　先看种子 2026。前沿选点每米探明的面积更大，但用去 46.60 秒下发原地转向指令，60 秒内少探明了 1.1925 平方米。切换起点和终点，比较各自的净增面积。
2. **协同**　对照位置偏移与放行延迟，分别查看车身净距和 R3 等待时间。三个种子的遥测在相同条件下完全一致，十二次运行只有四条不同轨迹。
3. **融合**　选择前五次故障、记录 701、断流窗口 10–20 秒。独立参照帮助定位恢复，但持续达标用了 79.10 秒。再看两路同时出错时的结果。
