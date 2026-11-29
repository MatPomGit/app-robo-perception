import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from perception_cli import load_frames, inspect

class OfflinePerceptionTests(unittest.TestCase):
    def test_synthetic_replay(self):
        frames = load_frames(ROOT / "examples/frames.synthetic.json")
        report = inspect(frames, "rgb", "depth", 5)
        self.assertEqual(report["frames"][1]["quality"]["valid_fraction"], 0.5)
        self.assertEqual(report["pairing"]["matched"], 1)
        self.assertEqual(report["pairs"][0]["delta_ns"], 5)
        self.assertEqual(inspect(frames,"rgb","depth",4)["pairing"]["matched"],0)

    def test_missing_stream(self):
        with self.assertRaises(ValueError):
            inspect(load_frames(ROOT / "examples/frames.synthetic.json"), "rgb", "missing", 5)

    def test_invalid_input(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.json"
            p.write_text("{}")
            with self.assertRaises(ValueError):
                load_frames(p)

    def test_cli(self):
        p = subprocess.run([sys.executable, str(ROOT/"src/perception_cli.py"),
                            str(ROOT/"examples/frames.synthetic.json")],
                           capture_output=True,text=True,timeout=10)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(json.loads(p.stdout)["frame_count"],2)
