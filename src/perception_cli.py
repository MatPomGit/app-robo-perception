"""Offline frame inspection; no network, hardware or robot commands."""
from __future__ import annotations
import argparse
from dataclasses import asdict
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]

def version():
    return json.loads((ROOT / "config/component.json").read_text(encoding="utf-8"))["version"]

MAX_BYTES = 8 * 1024 * 1024
MAX_SAMPLES = 1_000_000

def load_frames(path: Path) -> list[Frame]:
    from lib_prct import Frame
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
    from lib_prct import measure_quality, pair_frames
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

def format_summary(report: dict) -> str:
    lines = [f"Frames: {report['frame_count']}"]
    for row in report["frames"]:
        lines.append(f"{row['sensor_id']} ({row['modality']}): {row['quality']['valid_fraction']:.1%} valid samples")
    if "pairing" in report:
        lines.append(f"Matched pairs: {report['pairing']['matched']}")
    return "\n".join(lines)

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", help="local JSON file with sensor frames")
    parser.add_argument("--version", action="version", version=version())
    parser.add_argument("--demo", action="store_true", help="inspect included synthetic recording")
    parser.add_argument("--gui", action="store_true", help="open optional desktop window")
    parser.add_argument("--summary", action="store_true", help="show concise readable report instead of JSON")
    parser.add_argument("--left")
    parser.add_argument("--right")
    parser.add_argument("--tolerance-ns", type=int, default=0)
    args = parser.parse_args(argv)
    if args.gui:
        if args.input is not None or args.demo or args.left or args.right or args.summary or args.tolerance_ns:
            parser.error("--gui opens the file selection window; use it without analysis options.")
        from perception_gui import main as gui_main
        return gui_main()
    if args.demo and args.input is not None:
        parser.error("Choose either an input file or --demo.")
    if not args.demo and args.input is None:
        parser.print_help()
        return 0
    source = ROOT / "examples/frames.synthetic.json" if args.demo else args.input
    try:
        if args.tolerance_ns < 0:
            raise ValueError("negative tolerance")
        report = inspect(load_frames(source), args.left, args.right, args.tolerance_ns)
        if args.summary:
            print(format_summary(report))
        else:
            print(json.dumps(report, allow_nan=False, indent=2))
    except ModuleNotFoundError as exc:
        if exc.name != "lib_prct":
            raise
        print("Install lib-prct as described in README.md.", file=sys.stderr)
        return 2
    except (OSError, ValueError, TypeError, OverflowError) as exc:
        print(f"Invalid input or analysis: {type(exc).__name__}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
