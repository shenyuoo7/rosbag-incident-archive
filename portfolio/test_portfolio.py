import tempfile
import unittest
from pathlib import Path

from bag_qa import inspect_bag


class BagQATest(unittest.TestCase):
    def create(self, root, relative, times):
        from rosbags.rosbag1 import Writer
        from rosbags.typesys import Stores, get_typestore

        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        store = get_typestore(Stores.ROS1_NOETIC)
        message_type = "std_msgs/msg/String"
        message = store.types[message_type]("synthetic")
        with Writer(target) as writer:
            conn = writer.add_connection("/camera", message_type, typestore=store)
            for stamp in times:
                writer.write(conn, stamp, store.serialize_ros1(message, message_type))
        return target

    def test_rosbag_timing_limits_and_origins(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            first = self.create(root, "run-a/camera.bag", [100, 200, 200, 900])
            second = self.create(root, "run-b/camera.bag", [100, 200, 300])
            bad = inspect_bag(first, {"/camera": 250, "/odom": 250})
            good = inspect_bag(second, {"/camera": 250})
            self.assertEqual(bad["topics"]["/camera"]["duplicates"], [200])
            self.assertEqual(bad["topics"]["/camera"]["gaps"], [[200, 900]])
            self.assertEqual(bad["topics"]["/odom"]["status"], "missing")
            self.assertEqual(good["topics"]["/camera"]["gaps"], [])
            self.assertNotEqual(bad["sha256"], good["sha256"])
