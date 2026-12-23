#!/usr/bin/env python3
"""The Swan Crown clip's lit shot: a portrait still from the listing set's night render.

    python3 lit_still.py        # writes ../out/swan_crown/lit_portrait.png

The night render (openscad_models/valentine_2027/lantern_listing/renders/swan_night.png) is the
v2 lantern's own parts lit from inside by a light at tea-light height, in Cycles, 512 samples.
This takes the upright strip of it that holds the lantern and gives it the listing set's
treatment (noise out, exposure lifted, the flat back wall set to the night color). It is a
simulation: it shows which parts light up, and says nothing about how bright a real print is.
make_cut.py gives a still its slow push-in.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
VAL = ROOT / "openscad_models" / "valentine_2027"
LIST = VAL / "lantern_listing"
sys.path.insert(0, str(VAL / "shops" / "listing"))      # lit_tile lives with the shops' set
import build_listing as b  # noqa: E402

OUT = HERE.parent / "out" / "swan_crown" / "lit_portrait.png"
BOX = (306, 0, 1093, 1400)      # 9:16 of the 1400 px square, centered on the drum

if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    im = b.lit_tile("swan", BOX, folder=LIST / "renders")
    im.save(OUT)
    print(OUT, im.size)
