# Robotics notebook

[Download the bilingual notebook](https://github.com/MTMT0111/MTMT0111/raw/main/lab/robotics.zip) and open `robotics.html`. All charts and map pixels are embedded. Only the links to GitHub need a network connection.

- **Mapping.** Compare the first planning stop with the next two maps. Known area is the number of observed cells multiplied by the cell area. Measured travel and time cover both legs. The two runs have different initial grids and match the planned path length per leg. The control selects a point by heading, which was a weak alternative in this particular room.
- **Fleet.** Compare the same task assignments and paths. The local controller waits at conflicting segments. The third drive adds simulated clearance-message delays and position offsets. Each combination ran once.
- **Sensor fusion.** Switch from three to five bad initial readings. The four-reading confirmation rule was developed after the early failure was observed. The eight conditions and five methods reuse three outage windows from each of four drives. The 480 rows are paired replay results with synthetic compass errors. They do not establish performance on new hardware.

## Rebuild

Clone this repository and the three sources into sibling directories. The [workflow](../.github/workflows/notebook.yml) specifies exact checkouts.

```sh
git clone https://github.com/MTMT0111/MTMT0111.git
git clone https://github.com/MTMT0111/ros2-turtlebot3-autonomous-robot.git
git -C ros2-turtlebot3-autonomous-robot checkout --detach bf464c57f292fd9303783338d18403b275deba43
git clone https://github.com/MTMT0111/multi-robot-task-allocation.git
git -C multi-robot-task-allocation checkout --detach a0788c3f037f449a58812a33f86886902edd6faa
git clone https://github.com/MTMT0111/robot-sensor-fusion.git
git -C robot-sensor-fusion checkout --detach f9f2790552b9f05f1fd7b424fe54919078b3b91a
python MTMT0111/lab/build.py --check
python MTMT0111/lab/build.py --html notebook.html
```

Python 3.10+ is sufficient. The check reads 495 comparison rows and 18 map images from the pinned projects and compares the generated HTML and SVG with the downloads. Use a fresh filename for `--html`. Running without options rebuilds both files inside this folder.

## 中文使用说明

解压后打开 `robotics.html`，可在右上角切换语言。建图页能切换种子和站点，地图随站点变化，里程和效率是两段合计。协同页比较完工时间与最小车身净距。融合页可选故障类型与行驶记录，观察位置误差和持续达标次数。结果来自仿真与日志回放，未做实车验证。
