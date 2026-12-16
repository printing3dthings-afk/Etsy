#!/usr/bin/env python3
"""Crops for the Versus reel "Grid vs Lightning" (2026-12-16).

Scott's REAL top-down photo of the printed infill sampler
(openscad_models/test_prints/infill_sampler/real/01_black_open_boxes_top_down.jpg),
cropped to 9:16 around the grid box, the lightning box, and the two together.
Only cropped and resized: no retouching, so every shot made from these is labeled REAL.

    python3 make_stills.py
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
SRC = ROOT / "openscad_models" / "test_prints" / "infill_sampler" / "real" / "01_black_open_boxes_top_down.jpg"
CROPS = {                      # name: (center x, center y, width) in the 1512 x 2016 photo
    "grid_box": (742, 500, 560),
    "lightning_box": (340, 898, 560),
    "both_boxes": (560, 760, 880),
}

if __name__ == "__main__":
    im = Image.open(SRC).convert("RGB")
    for name, (cx, cy, w) in CROPS.items():
        h = round(w * 16 / 9)
        x0 = min(max(cx - w // 2, 0), im.width - w)
        y0 = min(max(cy - h // 2, 0), im.height - h)
        out = im.crop((x0, y0, x0 + w, y0 + h)).resize((1620, 2880), Image.LANCZOS)
        out.save(HERE / f"{name}.jpg", quality=92)
        print(name, (x0, y0, x0 + w, y0 + h))
