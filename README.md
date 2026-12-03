# 机器人 ROS 采集包话题完整性与采样间隔诊断系统

现场采集人员要决定哪一路传感器需要重采，通常先看预期话题有没有录到，再定位录制中断的时间段。MARV Robotics 按采集目录扫描并归组录包，从包内提取元数据和按话题划分的消息流，再交给归档站点检索。这里的诊断程序单独读取一个 ROS 1 bag，针对指定话题输出消息数、重复记录时间和超过阈值的间隔，同时带上原路径和文件 SHA-256，供归档时区分不同批次的同名包。

## 同名的两包相机数据

回归用例用 ROS 1 写入器在临时目录生成 `run-a/camera.bag` 和 `run-b/camera.bag`，相机消息的正文都是一个合成字符串。以下时间与阈值均为纳秒。

| 输入 | 结果 |
| --- | --- |
| A 包期望 `/camera`，阈值 250。录到 100、200、200、900 | 状态 `present`，计数 4，重复时间为 `[200]`。最后两条相隔 700，缺口记作 `[[200, 900]]`。 |
| A 包还期望 `/odom`，阈值 250 | 状态 `missing`，计数 0，保留在报告中。 |
| B 包期望 `/camera`，录到 100、200、300 | 同一阈值下没有超期间隔，且文件摘要与 A 包不同。 |

诊断采用录包写入时的记录时间，逐话题比较相邻消息，判断的是记录流是否连续。它不依赖正文里的传感器时间戳，所以纯字符串消息也能参与。每路话题可分别设定正整数阈值，间隔恰好等于阈值时通过。随附的 `topic_thresholds.json` 另给出相机 100 毫秒、里程计 200 毫秒的配置示例。

## 在仓库根目录生成并检查两包数据

使用 Python 3.11 或以上版本。示例复用测试中的写包函数，在临时目录生成 A 包并打印两路话题的诊断。最后的回归测试还会生成 B 包，核对两份录包的差异。

```sh
cd project-extensions/rosbag-incident-archive
python -m pip install rosbags
python -B - <<'PY'
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from bag_qa import inspect_bag
from test_portfolio import BagQATest

with TemporaryDirectory() as tmp:
    bag = BagQATest().create(Path(tmp), "run-a/camera.bag", [100, 200, 200, 900])
    report = inspect_bag(bag, {"/camera": 250, "/odom": 250})
    print(json.dumps(report["topics"], indent=2))
PY
python -B -m unittest discover -s . -v
```
