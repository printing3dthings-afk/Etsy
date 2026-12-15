#!/usr/bin/env python3
"""Yahtzee Dice Tray v5 (2026-12-15): v4 at a 240 mm body. Scott, Dec 15: "It needs to be slightly smaller."
Same shape and parts as v4 (models_yahtzee_tray.py). The divider moves in proportion so the
parking lane keeps its share; the lettering is 130 mm so it stays on the flat of the shorter front wall.

    python3 models_yahtzee_tray_v5.py OUTDIR    # writes yahtzee_dice_tray_v5.stl
"""
import sys
from pathlib import Path
import models_yahtzee_tray as Y
from models import save

SIDE = 240.0
P5 = dict(Y.P, side=SIDE, div_y=Y.P["div_y"] * SIDE / 250.0, text_len=130.0)

if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    t = save(Y.tray(P5), out / "yahtzee_dice_tray_v5.stl")
    print("size", [round(float(x), 2) for x in t.extents], "volume cm3", round(t.volume / 1000, 1))
