#!/usr/bin/env python3
"""Christmas cutoff reel v3 (Greg's QA of v2 and his Dec 2 plan): two order dates and the Payhip link.

    python3 cutoff_reel_v3.py         # writes out/christmas_cutoff_reel_v3.mp4, timeline_v3, SCRIPT_v3

v1 and v2 stay as they were. v3 adds, per QA_GREG_v2.md and Greg's Dec 2 plan:
  - the first second is a house glowing on, with no sales headline. No real footage of a lit
    Christmas house exists yet, so it is the approved Village Night render (the Gingerbread
    village files, each lit by a battery LED tea light), tagged RENDER, cropped below its own
    baked-in "3D animation of the design files" line;
  - "battery LED tea light only" on screen (open and the "Have a printer?" shot) and in the caption;
  - the cutoff headlines split (PERSONALISED / IN STOCK over "Order by Dec 13/16."), which also
    pulls the wide Dec 13 headline in from the right edge (Greg's note);
  - a question close that matches the caption, and a timed voice-over script for Benson.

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
NIGHT = ROOT / "business/social/animations/village_night/village_night.mp4"
TIN = ROOT / "openscad_models/clickers/gingerbread_tin/real/photos"
CROP = "420:720:560:0"          # the building, out of the 16:9 printer-camera frame

NIGHT_CROP = "640:1138:220:400"   # the three houses, below the render's own top line

SEGMENTS = [
    # a house glowing on (Village Night render, 2x: the cottage at 1.8 s, the chapel at 3.3 s)
    dict(kind="video", path=str(NIGHT), start=1.4, dur=1.3, speed=2.0, crop=NIGHT_CROP, chip="RENDER", fade=0.25,
         captions=[[0.45, "Lit by a battery LED tea light. Never a flame."]]),
    dict(kind="video", path=str(SANTA), start=26.0, dur=2.6, speed=5.0, crop=CROP, chip="REAL", fade=0.25,
         big=[[0.0, "PERSONALISED OR IN STOCK?"], [1.3, "2 DATES FOR CHRISTMAS"]]),
    dict(kind="image", path=str(GLOBE), dur=2.8, zoom=[1.0, 1.1], centre=[0.5, 0.5], chip="REAL",
         label="PERSONALISED", captions=[[0, "Order by Dec 13."]]),
    # the printer before the two Tin shots, so the Tin is one moment (Greg's QA fix 4)
    dict(kind="video", path=str(SANTA), start=8.0, dur=2.6, speed=5.0, crop=CROP, chip="REAL",
         label="HAVE A PRINTER?", captions=[[0, "Our village files download instantly."], [1.3, "Battery LED tea light only."]]),
    dict(kind="image", path=str(TIN / "05-photo-canister-1.jpg"), dur=2.8, zoom=[1.0, 1.1], centre=[0.5, 0.5],
         chip="REAL", label="IN STOCK", captions=[[0, "Order by Dec 16."]]),
    dict(kind="image", path=str(TIN / "08-photo-canister-4.jpg"), dur=3.6, zoom=[1.0, 1.08], centre=[0.5, 0.5],
         chip="REAL", label="PERSONALISED OR IN STOCK?", captions=[[0, "payhip.com/OnBrandCraftz"]]),
]

STATUS = ("QA: requested (Greg), v3. Not posted. Scott approved the content and the caption (QA_GREG.md); v3 answers QA_GREG_v2.md and Greg's Dec 2 plan; "
          "silent cut: Benson adds sound after QA.")
SOURCES = [
    ("Order by Dec 13 (personalised), Dec 16 (in stock)", "STATUS.md on main, Greg's plan for Dec 1, Priorities 1 (Christmas cutoffs)"),
    ("Payhip link payhip.com/OnBrandCraftz", "STATUS.md on main, Greg's plan for Dec 1 (\"Every path points to ...\")"),
    ("Our village files download instantly", "Payhip delivers digital files on purchase; the store holds the village files (muse_log, Nov 25: 27 products)"),
    ("Battery LED tea light only, never a flame", "Team rule (STATUS.md, QA_SELF_CHECK #2); the village README's LIGHTING section: each house is a lantern over a battery LED tealight"),
    ("Shot 1: the houses glowing on (RENDER)", "business/social/animations/village_night/village_night.mp4 (approved Village Night render of the Gingerbread village files; source 1.4-4.0 s at 2x)"),
    ("Shots 2 and 4: Santa's Workshop v2 printing", "openscad_models/christmas_village/victorian/santas_workshop/v2/real/timelapse_2026-10-26.mp4 (Scott's P1S camera, sped 5x)"),
    ("Shot 3: Snow Globe ornament, JESSEE 2026", "openscad_models/christmas_ornaments/name_globe/real/photos/02_front_angle.jpg (Scott's photo; already public on IG, Nov 25)"),
    ("Shots 5 and 6: Gingerbread Tin", "openscad_models/clickers/gingerbread_tin/real/photos/05-photo-canister-1.jpg, 08-photo-canister-4.jpg (Scott's photos)"),
]

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    tl = render(SEGMENTS, OUT / "christmas_cutoff_reel_v3.mp4")
    (OUT / "timeline_v3.json").write_text(json.dumps(tl, indent=1))
    write_script(tl, OUT / "SCRIPT_v3.md", "Christmas cutoff reel v3", STATUS, SOURCES)
    print(f"{tl['total']:.1f} s")
