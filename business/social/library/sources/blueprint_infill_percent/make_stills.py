#!/usr/bin/env python3
"""Crops for the Maker's Blueprint video on infill percent (2026-12-18).

Scott's REAL top-down photo of the printed infill sampler
(openscad_models/test_prints/infill_sampler/real/01_black_open_boxes_top_down.jpg),
cropped to 9:16 around the sparsest gyroid box (5%), the densest (40%), and all seven.
Only cropped and resized: no retouching, so every shot made from these is labeled REAL.

Which box is which: the settings embossed on the boxes can't be read in the photo, so only the
two that can't be mistaken are named. Of the five gyroid boxes, the one with the largest cells is
5% and the one with the smallest is 40% (PACK.md: gyroid 5 / 10 / 15 / 20 / 40%).

    python3 make_stills.py
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
SRC = ROOT / "openscad_models" / "test_prints" / "infill_sampler" / "real" / "01_black_open_boxes_top_down.jpg"
CROPS = {                      # name: (center x, center y, width) in the 1512 x 2016 photo
    "gyroid_5_box": (1155, 504, 560),
    "gyroid_40_box": (742, 1320, 560),
    "all_boxes": (770, 900, 1134),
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
