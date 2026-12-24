#!/usr/bin/env python3
"""Cord-free glow test (2026-12-24): a RENDER of a village house lifted off its tealight.

Greg, Dec 24, 11:00 AM: "build the 11-second cord-free glow beats as a RENDER (labeled
RENDER, showing the open-base lift off the LED tea light)". The beats are the brief's
(business/muse_claude/video_queue/brief_cord_free_glow_test/BRIEF.md on main).

    python3 make.py --stills 40 130 190 300     (test frames, frames/still_NNNN.png)
    python3 make.py --from 1 --to 110           (part of the clip; safe to run in parallel)
    python3 make.py --report                    (motion table only: out/motion.json)
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
G = ROOT / "openscad_models" / "christmas_village" / "gingerbread"
# part colours: each building's PRINTING.md table
COL = {"body": "#C68642", "roof": "#5A3825", "trim": "#F7F3EE", "accent": "#D7263D"}
FRAMES = 330


def parts(folder, stem):
    return [[str(G / folder / f"{stem}_{p}.stl"), c] for p, c in COL.items()]


HOUSES = [
    {"name": "gingerbread_cottage", "parts": parts("cottage", "gingerbread_cottage"), "at": [-0.046, 0.0],
     "light": [1.0, 0.86, 0.68], "watts": 0.5, "glow": 5.0, "flicker": 0.0,       # steady warm white
     # frames: up 80-112, hold, tip 166-188, hold, back 206-222, down 222-240
     "lift": [[1, 0.0], [80, 0.0], [112, 110.0], [206, 110.0], [222, 110.0], [240, 0.0]],
     "tilt": [[1, 0.0], [166, 0.0], [188, -105.0], [206, -105.0], [222, 0.0]]},
    {"name": "gingerbread_candy_cane_chapel", "parts": parts("candy_cane_chapel", "gingerbread_candy_cane_chapel"),
     "at": [0.050, 0.0], "light": [1.0, 0.45, 0.10], "watts": 0.55, "glow": 3.2, "flicker": 0.45,   # flickering amber
     "show_from": 241},
]
SHOTS = [   # [first frame, last frame], camera position and look-at point at each end, vertical field of view
    {"frames": [1, 75], "fov": 26, "pos": [[-0.046, -0.62, 0.100], [-0.046, -0.53, 0.092]],
     "look": [[-0.046, 0.0, 0.041], [-0.046, 0.0, 0.031]]},
    {"frames": [76, 240], "fov": 31, "pos": [[-0.020, -0.62, 0.125], [-0.070, -0.62, 0.115]],
     "look": [[-0.046, 0.0, 0.054], [-0.046, 0.0, 0.054]]},
    {"frames": [241, 330], "fov": 29, "pos": [[0.002, -0.66, 0.115], [0.002, -0.60, 0.108]],
     "look": [[0.002, 0.0, 0.057], [0.002, 0.0, 0.052]]},
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", type=int, nargs="*")
    ap.add_argument("--from", dest="f0", type=int, default=1)
    ap.add_argument("--to", dest="f1", type=int, default=FRAMES)
    ap.add_argument("--samples", type=int, default=32)
    ap.add_argument("--size", type=int, default=1080)
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    frames = HERE / "frames"
    frames.mkdir(exist_ok=True)
    (HERE / "out").mkdir(exist_ok=True)
    cfg = {"houses": HOUSES, "shots": SHOTS, "frames": FRAMES, "samples": a.samples,
           "size": [a.size, a.size * 16 // 9], "out": str(frames) + ("/" if a.stills else "/f_"),
           "from": a.f0, "to": a.f1, "report": str(HERE / "out" / "motion.json")}
    if a.stills:
        cfg["stills"] = a.stills
    if a.report:
        cfg["report_only"] = True
    with tempfile.TemporaryDirectory() as td:
        cj = Path(td) / "cfg.json"
        cj.write_text(json.dumps(cfg))
        r = subprocess.run(["xvfb-run", "-a", "blender", "-b", "--python", str(HERE / "scene.py"), "--", str(cj)],
                           capture_output=True, text=True)
    if "SCENE_OK" not in r.stdout:
        sys.exit(r.stdout[-3000:] + r.stderr[-3000:])
    print("ok", frames)


if __name__ == "__main__":
    main()
