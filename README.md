# 机器人 ROS 采集包话题完整性与采样间隔诊断系统

针对多传感器录包，按预期话题及各自最大允许间隔审查 ROS bag。输出每路消息数量、重复时间、超期间隔和缺失话题，便于采集人员判断要重采哪一路。

## 系统源码

系统采用 [marv-robotics](https://github.com/ternaris/marv-robotics/tree/473ca28d85ac55a7190edaa19347936ce3a6553a) 的源码快照，点击下列目录或文件即可查看实现。

- [rosbag读取](code/marv-robotics/marv_robotics/bag.py)
- [索引与服务](code/marv)
- [站点配置](sites)
- [使用示例](tutorial)

[原工程构建与运行说明](README.rst)

## 本仓库扩展

**[查看核心源码 · `bag_qa.py`](project-extensions/rosbag-incident-archive/bag_qa.py)**

[扩展说明、输入样例及运行步骤](project-extensions/rosbag-incident-archive/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/rosbag-incident-archive`。

