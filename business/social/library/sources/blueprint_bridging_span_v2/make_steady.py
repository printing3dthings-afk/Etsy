#!/usr/bin/env python3
"""Steady frames of the Bridging Span Test timelapse, for the Maker's Blueprint re-cut (2026-12-18).

Greg held the first cut on Dec 18: "the moving print head is motion-blurred through much of the
middle". The chamber camera takes one frame per layer while the head is still moving, so in about
half of the 84 frames the head is a white smear across the picture.

This keeps only the frames where the head is parked and the print is sharp, in their own order,
and writes two clips. No frame is altered: frames are chosen, repeated to slow the playback, and
re-encoded. So shots made from these are still REAL.

How the frames were chosen (measured on each 1280 x 720 frame, then checked by eye):
- the print is sharp: Laplacian variance of (x 380-960, y 380-600) at least 430;
- the head is not smeared: under 30% of (x 380-960, y 0-380) brighter than 170, and that band's
  own Laplacian variance at least 190;
- then by eye: 39 dropped (head smeared), and from the bridge layers only 74, 77 and 81 kept
  (72 has the bridges but the head smears across the top of it).

    python3 make_steady.py
"""
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
SRC = ROOT / "openscad_models" / "real_timelapses" / "bridge_test_2026-11-22.mp4"
BUILD = [19, 20, 22, 24, 25, 27, 28, 30, 31, 32, 34, 35, 37, 38, 42, 44, 47, 48, 50, 53, 54, 55, 58, 59,
         60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70]          # base and posts going up (1-based frame numbers)
BRIDGES = [74, 77, 81]                                        # the bridge layers
CLIPS = {"bridge_build_steady_REAL.mp4": (BUILD, 4),          # name: (frames, how many times each is shown at 24 fps)
         "bridge_bridges_steady_REAL.mp4": (BRIDGES, 22)}

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(SRC), f"{td}/f_%04d.png"], check=True)
        for name, (frames, hold) in CLIPS.items():
            lst = Path(td) / "list.txt"
            lst.write_text("".join(f"file '{td}/f_{n:04d}.png'\nduration {hold / 24}\n" for n in frames)
                           + f"file '{td}/f_{frames[-1]:04d}.png'\n")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                            "-vf", "fps=24", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p",
                            str(HERE / name)], check=True)
            print(name, len(frames), "frames,", round(len(frames) * hold / 24, 2), "s")
