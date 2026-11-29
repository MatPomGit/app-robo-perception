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

    def test_demo_and_version(self):
        cli = [sys.executable, str(ROOT / "src/perception_cli.py")]
        version = json.loads((ROOT / "config/component.json").read_text())["version"]
        p = subprocess.run(cli + ["--version"], capture_output=True, text=True, timeout=10)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(p.stdout.strip(), version)
        p = subprocess.run(cli + ["--demo", "--summary"], capture_output=True, text=True, timeout=10)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("Frames: 2", p.stdout)
        self.assertIn("50.0% valid samples", p.stdout)
        p = subprocess.run(cli, capture_output=True, text=True, timeout=10)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("--demo", p.stdout)

    def test_dependency_installation_pin_matches_manifest(self):
        dep = json.loads((ROOT / "config/perception-dependencies.json").read_text())["dependencies"][0]
        requirement = (ROOT / "requirements.txt").read_text().strip()
        self.assertEqual(requirement, f"{dep['package'].replace(chr(95), chr(45))} @ git+https://github.com/{dep['repository']}.git@{dep['commit']}")
        self.assertRegex(dep["commit"], r"^[0-9a-f]{40}$")

    def test_gui_analysis_uses_same_report_as_cli(self):
        from perception_gui import analyse_file
        from perception_cli import format_summary
        path = ROOT / "examples/frames.synthetic.json"
        report, summary = analyse_file(path)
        self.assertEqual(report, inspect(load_frames(path)))
        self.assertEqual(summary, format_summary(report))
        self.assertIn("Frames: 2", summary)

    def test_gui_rejects_conflicting_options(self):
        p = subprocess.run([sys.executable, str(ROOT / "src/perception_cli.py"), "--gui", "--demo"], capture_output=True, text=True, timeout=10)
        self.assertEqual(p.returncode, 2)
