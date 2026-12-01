# bag_qa

From the repo root, install rosbags in your environment.

```bash
python -m pip install rosbags
python -B -m unittest discover -s portfolio -v
python portfolio/bag_qa.py /path/to/camera.bag portfolio/topic_thresholds.json
```

Thresholds and report timestamps are integer nanoseconds. A gap reports the two adjacent message record times when their difference exceeds the topic threshold. ROS 1 bag record times are used directly; message header stamps are not decoded. Archive systems such as MARV can associate the report with the original path and file hash. The test generates ROS 1 bag inputs with the writer. MARV site deployment and ROS 2 storage formats are outside this test.

Upstream contract reference: [MARV Robotics ROS bag 归档及 marv_robotics.bag 消息记录时间](https://github.com/ternaris/marv-robotics/tree/473ca28d85ac55a7190edaa19347936ce3a6553a).
