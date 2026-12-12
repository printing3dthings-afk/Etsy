#!/usr/bin/env python3
"""Test piece for the font + SVG tools (Dec 11 2026): a pet tag keychain.

Base plate with a key-ring hole, the name raised in Baloo 2 ExtraBold and an
SVG paw print raised beside it. The raised parts are also saved on their own
so the AMS can print them in a second colour (colour change at the top of the
plate, no supports).

    python3 font_svg_test.py OUTDIR [NAME]
"""
import sys
from pathlib import Path

from manifold3d import CrossSection, JoinType, Manifold

sys.path.insert(0, str(Path(__file__).resolve().parent))
from print_shapes import (extrude, fit, save_stl, svg_section, text_section, thin_report)

OUT = Path(sys.argv[1])
NAME = sys.argv[2] if len(sys.argv) > 2 else "LUNA"
SVG = "/mnt/project-files/assets/svg/originals/paw.svg"
FONT = "Baloo2-ExtraBold.ttf"
OUT.mkdir(parents=True, exist_ok=True)

L, W, T, R = 62.0, 26.0, 3.0, 6.0          # plate mm
RAISE = 1.0                                # raised artwork height mm (5 layers at 0.2)
HOLE_D, HOLE_X = 5.0, -L / 2 + 6.5

plate = CrossSection.square((L - 2 * R, W - 2 * R), center=True).offset(R, JoinType.Round, quality=96)
hole = CrossSection.circle(HOLE_D / 2, 64).translate((HOLE_X, 0))
ring_rim = CrossSection.circle(HOLE_D / 2 + 1.6, 64).translate((HOLE_X, 0))
base = extrude(plate - hole, T)

paw = fit(svg_section(SVG), height=15).translate((HOLE_X + 12.5, 0))
x_text0 = HOLE_X + 12.5 + 8.5 + 2.5         # leave a gap after the paw
word = fit(text_section(NAME, FONT, cap=11))
(x0, y0, x1, y1) = word.bounds()
room = L / 2 - 3.0 - x_text0
if x1 - x0 > room:                          # long names shrink to fit
    word = fit(word, width=room)
(x0, y0, x1, y1) = word.bounds()
word = word.translate((x_text0 - x0, -(y0 + y1) / 2))

art = paw + word + (ring_rim - hole)        # a raised rim stiffens the ring hole
raised = extrude(art, RAISE, T)
whole = base + raised

for nm, m in (("tag_base", base), ("tag_raised", raised), ("tag_full", whole)):
    save_stl(m, str(OUT / f"{nm}.stl"))
rep = {"name": NAME, "font": FONT, "svg": SVG, "paw": thin_report(paw), "text": thin_report(word)}
print(rep)
