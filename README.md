# 机器人 ROS 采集包话题完整性与采样间隔诊断系统

针对多传感器录包，按预期话题及各自最大允许间隔审查 ROS bag。输出每路消息数量、重复时间、超期间隔和缺失话题，便于采集人员判断要重采哪一路。

## 定位录包中的话题缺失与采样间隔

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/rosbag-incident-archive
python -m pip install rosbags
python -B -m unittest discover -s . -v
```

在合成 ROS 1 bag 中将相机间隔阈值设为 250 纳秒，定位到 200 纳秒时的重复记录及 200 至 900 纳秒的缺口，同时报出里程计话题缺失。

输入文件用法见下方的格式说明。示例测试会生成所需数据。

## 实现与文档

- [查看核心源码 · bag_qa.py](project-extensions/rosbag-incident-archive/bag_qa.py)
- [rosbag读取](code/marv-robotics/marv_robotics/bag.py) · [索引与服务](code/marv) · [站点配置](sites) · [使用示例](tutorial)
- [接口、输入格式与示例](project-extensions/rosbag-incident-archive/IMPLEMENTATION.md)

## 开源组件与许可

MARV Robotics 提供ROS 数据包读取与索引。 [MARV Robotics 固定版本](https://github.com/ternaris/marv-robotics/tree/473ca28d85ac55a7190edaa19347936ce3a6553a) · [构建文档](README.rst) · [许可说明](LICENSE.txt)
