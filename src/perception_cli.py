"""Offline frame inspection; no network, hardware or robot commands."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path
import sys
from lib_prct import Frame, measure_quality, pair_frames

MAX_BYTES = 8 * 1024 * 1024
MAX_SAMPLES = 1_000_000

def load_frames(path: Path) -> list[Frame]:
    with path.open("rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("input exceeds 8 MiB")
    data = json.loads(raw)
    if not isinstance(data, list) or not data or len(data) > 1024:
        raise ValueError("expected 1 to 1024 frame objects")
    frames = []
    total = 0
    for row in data:
        if not isinstance(row, dict) or not isinstance(row.get("values"), list):
            raise ValueError("frame object with values array required")
        total += len(row["values"])
        if total > MAX_SAMPLES:
            raise ValueError("sample budget exceeded")
        frames.append(Frame(**row))
    return frames

def inspect(frames: list[Frame], left: str | None = None, right: str | None = None,
            tolerance_ns: int = 0) -> dict:
    report = {"schema_version": 1, "frame_count": len(frames), "frames": [
        {"sensor_id": f.sensor_id, "clock_id": f.clock_id, "timestamp_ns": f.timestamp_ns,
         "modality": f.modality, "unit": f.unit, "quality": asdict(measure_quality(f))}
        for f in frames], "pairs": []}
    if left is not None or right is not None:
        if not left or not right or left == right:
            raise ValueError("two different sensor IDs required")
        l = [f for f in frames if f.sensor_id == left]
        r = [f for f in frames if f.sensor_id == right]
        if not l or not r:
            raise ValueError("requested streams missing")
        pairs = pair_frames(l, r, tolerance_ns)
        report["pairs"] = [{"left_timestamp_ns": a.timestamp_ns, "right_timestamp_ns": b.timestamp_ns,
                            "delta_ns": b.timestamp_ns - a.timestamp_ns} for a,b in pairs]
        report["pairing"] = {"left_count": len(l), "right_count": len(r), "matched": len(pairs),
                             "tolerance_ns": tolerance_ns}
    return report

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--left")
    parser.add_argument("--right")
    parser.add_argument("--tolerance-ns", type=int, default=0)
    args = parser.parse_args(argv)
    try:
        if args.tolerance_ns < 0:
            raise ValueError("negative tolerance")
        report = inspect(load_frames(args.input), args.left, args.right, args.tolerance_ns)
        print(json.dumps(report, allow_nan=False, indent=2))
    except (OSError, ValueError, TypeError, OverflowError) as exc:
        print(f"Invalid input or analysis: {type(exc).__name__}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
