# 机器人 ROS 采集包话题完整性与采样间隔诊断系统

针对多传感器录包，按预期话题及各自最大允许间隔审查 ROS bag。输出每路消息数量、重复时间、超期间隔和缺失话题，便于采集人员判断要重采哪一路。

**[查看核心源码 · `bag_qa.py`](bag_qa.py)**

[test_portfolio.py](test_portfolio.py) · [topic_thresholds.json](topic_thresholds.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python -m pip install rosbags
python -B -m unittest discover -s . -v
```

## 验证范围

在合成 ROS 1 bag 中将相机间隔阈值设为 250 纳秒，定位到 200 纳秒时的重复记录及 200 至 900 纳秒的缺口，同时报出里程计话题缺失。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 marv-robotics。[来源与对应版本](UPSTREAM.md)
