#!/usr/bin/env python3
"""Swan Crown Lantern v2 going together: the take for the animated test clip (2026-12-23).

    python3 swan_crown_assembly.py            # render the missing frames
    python3 swan_crown_assembly.py --check    # the fit check only (no rendering)

Greg, 2026-12-23, passing on Scott's "I'm ok using ai video as long as it looks correct. Like
correct parts correct movement": two short animated test clips, every part and every movement
physically accurate. No AI generator here. The parts are the v2 lantern's exported STLs
(openscad_models/valentine_2027/swan_crown_v2/): the drum's four parts, the lid, and the crown
as it stands in the lid (crown_shown). The print is one matte white, so every part is that white.
The tea light is a plain stand-in cylinder with a cone for its flame, drawn gray so it cannot be
taken for a printed part; it is the guide's stand-in (swan_crown_v2/guide/render_guide.py).

One take, 225 frames at 30 a second:
  1-34     the drum comes down over the tea light (it is open at both ends, 78 mm inside)
  30-78    the lid comes down into the collar on the drum's rim (0.3 mm of room round it)
  74-128   the crown comes down and its tab pushes into the slot in the lid's boss (the last
           8 mm, frames 114-128, is the push)
  129-225  nothing is added: the camera goes round the finished lantern to its names
Every part moves straight down, the only way these parts go together. --check proves that
nothing passes through anything on the way: at steps along each part's path, its overlap with
every part it meets is measured.

The cut is business/social/library/swan_crown_goes_together.json (make_cut.py). Its lit shot is
swan_crown/lit_frames.py, from a night render of the same parts.
"""
import json
import sys
from pathlib import Path

import trimesh

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE.parent))
from storyboard import part, render_shots  # noqa: E402

LAMP = ROOT / "openscad_models" / "valentine_2027" / "swan_crown_v2"
STEM = "swan_crown_lantern_v2_"
OUT = HERE.parent / "out" / "swan_crown"
SHOTS, MESH = OUT / "shots_anim", OUT / "meshes"
ZT = 17 + 64 + 4          # the rim's top, where the lid sits (ZP + H + RH in the .scad)
TOP = 300                 # parts wait above the frame
PUSH = 8                  # the crown's last millimetres: the tab going into the slot
FRAMES = 225


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]


WHITE, GRAY = lin("#F4F1EA"), lin("#6E6E73")
PORT = dict(res=[1080, 1920], look="soft", samples=16, horizon_rgb=[1.22, 1.22, 1.22])
# keys: [frame, [dx, dy, dz], turn]. The drum's first key is before frame 1, so it is already
# coming down on the first frame.
DRUM = [[-14, [0, 0, 95], 0], [34, [0, 0, 0], 0]]
LID = [[1, [0, 0, ZT + TOP], 0], [30, [0, 0, ZT + TOP], 0], [78, [0, 0, ZT], 0]]
CROWN = [[1, [0, 0, TOP], 0], [74, [0, 0, TOP], 0], [114, [0, 0, PUSH], 0], [128, [0, 0, 0], 0]]


def stl(name):
    return LAMP / f"{STEM}{name}.stl"


def tealight():
    f = MESH / "tealight_standin.stl"
    if not f.exists():
        MESH.mkdir(parents=True, exist_ok=True)
        body = trimesh.creation.cylinder(radius=19, height=16, sections=64).apply_translation([0, 0, 8])
        flame = trimesh.creation.cone(radius=4, height=14, sections=32).apply_translation([0, 0, 16])
        trimesh.util.concatenate([body, flame]).export(f)
    return f


def shots():
    parts = [part(tealight(), GRAY),
             *[part(stl(n), WHITE, DRUM) for n in ("frame", "glass", "art", "text")],
             part(stl("lid"), WHITE, LID),
             part(stl("crown_shown"), WHITE, CROWN)]
    cam = dict(keys=[[1, 30, 22, 1.0], [128, 14, 17, 1.05], [FRAMES, -12, 13, 1.12]])
    return {"a_take": (dict(PORT, frames=FRAMES, camera=cam, parts=parts), dict(target=[0, 0, 66], radius=96))}


def fit():
    """Overlap (mm3) of each moving part with what it meets, at steps along its straight path
    down. Rows of (what, height above its seat in mm, overlap)."""
    sys.path.insert(0, str(ROOT / "tools"))
    import part_mesh
    load = lambda p: trimesh.load(p, force="mesh")
    man = lambda m, n: part_mesh.to_manifold(m, n)
    frame, glass = man(load(stl("frame")), "frame"), man(load(stl("glass")), "glass")
    tea = man(load(tealight()), "tea light")
    rows = []
    for dz in (95, 60, 30, 16, 8, 2, 0):
        d = [man(load(stl(n)).apply_translation([0, 0, dz]), n) for n in ("frame", "glass", "art", "text")]
        rows.append(("drum over the tea light", dz, max((x ^ tea).volume() for x in d)))
    for dz in (40, 10, 4, 2, 1, 0):
        lid = man(load(stl("lid")).apply_translation([0, 0, ZT + dz]), "lid")
        rows.append(("lid into the collar", dz, max((lid ^ frame).volume(), (lid ^ glass).volume())))
    seated = man(load(stl("lid")).apply_translation([0, 0, ZT]), "lid")
    for dz in (40, PUSH, 6, 4, 2, 1, 0):
        crown = man(load(stl("crown_shown")).apply_translation([0, 0, dz]), "crown")
        rows.append(("crown's tab into the lid", dz, max((crown ^ seated).volume(), (crown ^ frame).volume())))
    return rows


if __name__ == "__main__":
    if "--check" in sys.argv:
        rows = fit()
        for what, dz, v in rows:
            print(f"{what:28s} {dz:5.1f} mm above its seat   overlap {v:.4f} mm3")
        worst = max(r[2] for r in rows)
        print(f"FIT {'OK' if worst < 0.01 else 'FAIL'}: worst overlap {worst:.4f} mm3 over {len(rows)} poses")
        sys.exit()
    for name, (s, cam) in shots().items():
        render_shots({name: s}, SHOTS, cam)
    print(json.dumps({k: v[0]["frames"] for k, v in shots().items()}))
