"""Optional local desktop UI; the CLI and library own the analysis."""
from pathlib import Path
import json
import sys
from perception_cli import ROOT, format_summary, inspect, load_frames, version

def analyse_file(path: Path) -> tuple[dict, str]:
    report = inspect(load_frames(path))
    return report, format_summary(report)

def main():
    try:
        import tkinter as tk
        from tkinter import filedialog, messagebox, ttk
    except ImportError:
        print("Tkinter is unavailable. Use CLI or install Python Tk support.", file=sys.stderr)
        return 2
    try:
        root = tk.Tk()
    except tk.TclError:
        print("Desktop display unavailable. Use the CLI.", file=sys.stderr)
        return 2
    root.title(f"Robo Perception {version()}")
    root.minsize(480, 300)
    body = ttk.Frame(root, padding=16)
    body.pack(fill="both", expand=True)
    ttk.Label(body, text="Robo Perception", font=("TkDefaultFont", 16, "bold")).pack(anchor="w")
    status = tk.StringVar(value="Open a local JSON recording or try the synthetic demo.")
    ttk.Label(body, textvariable=status, wraplength=440).pack(anchor="w", pady=(8, 12))
    buttons = ttk.Frame(body)
    buttons.pack(fill="x")
    output = tk.Text(body, height=12, wrap="word", state="disabled")
    output.pack(fill="both", expand=True, pady=(12, 0))
    report = None

    def analyse(path):
        nonlocal report
        report = None
        save.state(["disabled"])
        output.configure(state="normal")
        output.delete("1.0", "end")
        try:
            report, summary = analyse_file(path)
            output.insert("1.0", summary)
            status.set(f"Analysed: {path.name}")
            save.state(["!disabled"])
        except (OSError, ValueError, TypeError, OverflowError, ImportError) as exc:
            status.set("Analysis failed. Check the recording and library installation.")
            messagebox.showerror("Analysis failed", type(exc).__name__, parent=root)
        finally:
            output.configure(state="disabled")

    def choose():
        name = filedialog.askopenfilename(parent=root, filetypes=[("JSON recordings", "*.json"), ("All files", "*")])
        if name:
            analyse(Path(name))

    def export():
        if report is None:
            return
        name = filedialog.asksaveasfilename(parent=root, defaultextension=".json", filetypes=[("JSON report", "*.json")], confirmoverwrite=True)
        if name:
            try:
                Path(name).write_text(json.dumps(report, allow_nan=False, indent=2) + "\n", encoding="utf-8")
                status.set("Report saved.")
            except (OSError, ValueError) as exc:
                messagebox.showerror("Export failed", type(exc).__name__, parent=root)

    ttk.Button(buttons, text="Open recording", command=choose).pack(side="left", padx=(0, 8))
    ttk.Button(buttons, text="Demo", command=lambda: analyse(ROOT / "examples/frames.synthetic.json")).pack(side="left", padx=(0, 8))
    save = ttk.Button(buttons, text="Save report", command=export, state="disabled")
    save.pack(side="left")
    root.mainloop()
    return 0
