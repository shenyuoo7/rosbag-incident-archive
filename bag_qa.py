"""Find data gaps in a stored ROS 1 bag using message record times."""
import argparse
import hashlib
import json
from pathlib import Path


def inspect_bag(path, topic_gap_ns):
    from rosbags.rosbag1 import Reader

    path = Path(path)
    if not topic_gap_ns:
        raise ValueError("at least one topic and gap threshold are required")
    if any(type(limit) is not int or limit <= 0 for limit in topic_gap_ns.values()):
        raise ValueError("topic gap thresholds must be positive integer nanoseconds")
    with path.open("rb") as source:
        sha256 = hashlib.file_digest(source, "sha256").hexdigest()
    topics = {
        name: {"status": "missing", "count": 0, "duplicates": [], "gaps": []}
        for name in sorted(topic_gap_ns)
    }
    previous = {}
    with Reader(path) as bag:
        selected = [connection for connection in bag.connections if connection.topic in topics]
        if selected:
            for connection, stamp, _ in bag.messages(connections=selected):
                name = connection.topic
                result = topics[name]
                result["status"] = "present"
                result["count"] += 1
                if name in previous:
                    if stamp == previous[name]:
                        result["duplicates"].append(stamp)
                    elif stamp - previous[name] > topic_gap_ns[name]:
                        result["gaps"].append([previous[name], stamp])
                previous[name] = stamp
    return {"source": path.as_posix(), "sha256": sha256, "topics": topics}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bag", type=Path)
    parser.add_argument("topic_thresholds", type=Path, help="JSON topic-to-max-gap map in ns")
    args = parser.parse_args()
    topic_thresholds = json.loads(args.topic_thresholds.read_text(encoding="utf-8"))
    print(json.dumps(inspect_bag(args.bag, topic_thresholds), indent=2))


if __name__ == "__main__":
    main()
