#!/usr/bin/env python3
"""Christmas cutoff reel v2 (Greg's QA of v1, Dec 1): two order dates and the Payhip link.

    python3 cutoff_reel_v2.py         # writes out/christmas_cutoff_reel_v2.mp4, timeline_v2, SCRIPT_v2

v1 (cutoff_reel.py, final.mp4) stays as it was. Greg's four fixes: the end shows the Payhip URL
through the follow line, never "link in bio"; REAL on every frame; tag, watermark and captions
inside the safe zones (all three in compose_v2.py now); and the two Tin shots back to back, with
the printer shot before them.

Template v2 (../design_process/compose_v2.py): full-frame 9:16, words on dark boxes above the
bottom 20%, the follow line merged into the last shot, silent (Benson adds sound). Every shot is
Scott's own print, so every shot is tagged REAL. The reel claims only: the two order dates (Greg's
plan, Dec 1), that the village files download instantly (Payhip delivers files on purchase), and
the store link. It does not say any one item shown is orderable as a physical print: which ones
are is the Sales Lead's confirmation, still pending (see FACTS.md).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / "design_process"))
from compose_v2 import render, write_script  # noqa: E402

OUT = HERE / "out"
SANTA = ROOT / "openscad_models/christmas_village/victorian/santas_workshop/v2/real/timelapse_2026-10-26.mp4"
GLOBE = ROOT / "openscad_models/christmas_ornaments/name_globe/real/photos/02_front_angle.jpg"
TIN = ROOT / "openscad_models/clickers/gingerbread_tin/real/photos"
CROP = "420:720:560:0"          # the building, out of the 16:9 printer-camera frame

SEGMENTS = [
    dict(kind="video", path=str(SANTA), start=26.0, dur=2.6, speed=5.0, crop=CROP, chip="REAL", fade=0.25,
         big=[[0.0, "PERSONALISED OR IN STOCK?"], [1.3, "2 DATES FOR CHRISTMAS"]]),
    dict(kind="image", path=str(GLOBE), dur=2.8, zoom=[1.0, 1.1], centre=[0.5, 0.5], chip="REAL",
         label="PERSONALISED: ORDER BY DEC 13"),
    # the printer before the two Tin shots, so the Tin is one moment (Greg's QA fix 4)
    dict(kind="video", path=str(SANTA), start=8.0, dur=2.6, speed=5.0, crop=CROP, chip="REAL",
         label="HAVE A PRINTER?", captions=[[0, "Our village files download instantly."]]),
    dict(kind="image", path=str(TIN / "05-photo-canister-1.jpg"), dur=2.8, zoom=[1.0, 1.1], centre=[0.5, 0.5],
         chip="REAL", label="IN STOCK: ORDER BY DEC 16"),
    dict(kind="image", path=str(TIN / "08-photo-canister-4.jpg"), dur=3.6, zoom=[1.0, 1.08], centre=[0.5, 0.5],
         chip="REAL", label="ORDER HERE", captions=[[0, "payhip.com/OnBrandCraftz"]]),
]

STATUS = ("QA: requested (Greg), v2. Not posted. Scott approved the content and the caption (QA_GREG.md); "
          "silent cut: Benson adds sound after QA.")
SOURCES = [
    ("Order by Dec 13 (personalised), Dec 16 (in stock)", "STATUS.md on main, Greg's plan for Dec 1, Priorities 1 (Christmas cutoffs)"),
    ("Payhip link payhip.com/OnBrandCraftz", "STATUS.md on main, Greg's plan for Dec 1 (\"Every path points to ...\")"),
    ("Our village files download instantly", "Payhip delivers digital files on purchase; the store holds the village files (muse_log, Nov 25: 27 products)"),
    ("Shot 1 and 4: Santa's Workshop v2 printing", "openscad_models/christmas_village/victorian/santas_workshop/v2/real/timelapse_2026-10-26.mp4 (Scott's P1S camera, sped 5x)"),
    ("Shot 2: Snow Globe ornament, JESSEE 2026", "openscad_models/christmas_ornaments/name_globe/real/photos/02_front_angle.jpg (Scott's photo; already public on IG, Nov 25)"),
    ("Shots 3 and 5: Gingerbread Tin", "openscad_models/clickers/gingerbread_tin/real/photos/05-photo-canister-1.jpg, 08-photo-canister-4.jpg (Scott's photos)"),
]

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    tl = render(SEGMENTS, OUT / "christmas_cutoff_reel_v2.mp4")
    (OUT / "timeline_v2.json").write_text(json.dumps(tl, indent=1))
    write_script(tl, OUT / "SCRIPT_v2.md", "Christmas cutoff reel v2", STATUS, SOURCES)
    print(f"{tl['total']:.1f} s")
