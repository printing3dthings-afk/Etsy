#!/usr/bin/env python3
"""Gear Heart, the mechanism turning: shots for the animated test clip (2026-12-23).

    python3 gear_heart_showcase.py            # render the missing frames of both shots
    python3 gear_heart_showcase.py --check    # the meshing check only (no rendering)
    python3 gear_heart_showcase.py --motion   # every gear's speed and angle, read back from the animation

Greg, 2026-12-23, passing on Scott's "I'm ok using ai video as long as it looks correct. Like
correct parts correct movement": two short animated test clips, every part and every movement
physically accurate. This one uses no AI generator. It is the real exported parts (the v2 plate,
its fifteen pins, the fifteen gears) and the same placement and ratios as the design-process
videos: each gear at layout.json's centre and phase, turned by heart.scad's spin() (gear_heart.py).

The knob turns at a steady rate from the first frame ("linear" keys: no easing in or out), so
there is motion in frame 1 and no stutter where the two shots are cut together. Every gear's
angle is the knob's angle times a constant; --motion reads every angle back from the animation
and checks it. --check proves the other half: with the gears posed at the angles the clip uses,
no gear's teeth cut into its neighbour's.

The cut itself is business/social/library/gear_heart_mechanism.json (make_cut.py).
"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import gear_heart as v1  # noqa: E402
from storyboard import part, render_shots  # noqa: E402

SHOTS = v1.OUT / "shots_anim"
PORT = dict(res=[1080, 1920], look="soft", samples=16, horizon_rgb=[1.22, 1.22, 1.22])
RATE = 2.0           # knob degrees a frame: 60 deg/s, one knob turn every 6 s
STEP = 10            # a key every 10 frames, on a straight line, so the turn is steady from frame 1
N1, N2 = 270, 105    # frames: the whole heart (one take), and the same turn seen close on the knob
CUT = 91             # the close shot starts at the angle the wide take has on this frame, so the cut
                     # wide 1-90, close 1-105, wide 196-270 shows one unbroken turn from two cameras


def knob(frame, start=0.0):
    return start + RATE * (frame - 1)


def turning(m, i, frames, start):
    fs = sorted(set(list(range(1, frames + 1, STEP)) + [frames]))
    return dict(part(m[i][0], v1.GEAR, [[f, [0, 0, 0], v1.spin(i, knob(f, start))] for f in fs]),
                pivot=[v1.G[i]["at"][0], v1.G[i]["at"][1], 0], linear=True)


def shots():
    m, order = v1.meshes(), v1.order()
    still = [part(v1.P / "heart_plate_v2.stl", v1.PLATE), *[part(m[i][1], v1.PIN) for i in order]]
    kx, ky = v1.G[v1.KNOB]["at"]
    return {
        # h_wide2 and h_close2 (2026-12-23): the first framing (h_wide) put the heart under the hook
        # words and ran it to the right edge by the last frame; h_wide2 keeps it between the hook and
        # the end card. Both first takes also eased the turn in and out (see "linear" in
        # blender_anim.py), so each started from rest and the cut between them stuttered.
        "h_wide2": (dict(PORT, frames=N1, camera=dict(keys=[[1, -14, 50, 0.92], [N1, 14, 46, 0.96]]),
                         parts=still + [turning(m, i, N1, 0.0) for i in order]),
                    dict(target=[0, 2, 10], radius=70)),
        "h_close2": (dict(PORT, frames=N2, camera=dict(keys=[[1, -32, 34, 1.0], [N2, -6, 30, 1.08]]),
                         parts=still + [turning(m, i, N2, knob(CUT)) for i in order]),
                    dict(target=[kx, ky + 6, 11], radius=36)),
    }


def meshing(step_deg=3.0, turn=96.0):
    """Pose every gear at the knob angles the clip uses and measure how much any two overlap.
    One tooth pitch of the knob (360 / 16 = 22.5 deg) repeats the whole pattern, so `turn`
    covers four of them. Returns rows of (knob angle, worst pair, overlap mm3)."""
    import numpy as np
    import trimesh
    sys.path.insert(0, str(v1.GH.parents[1] / "tools"))
    import part_mesh
    m = v1.meshes()
    G = v1.G
    base = {i: trimesh.load(m[i][0]) for i in range(len(G))}
    near = [(a, b) for a in range(len(G)) for b in range(a + 1, len(G))
            if math.dist(G[a]["at"], G[b]["at"]) < 1.5 * (G[a]["z"] + G[b]["z"]) / 2 + 3.0]
    rows = []
    for t in np.arange(0.0, turn + 1e-9, step_deg):
        posed = {}
        for i, g in enumerate(G):
            c = [g["at"][0], g["at"][1], 0]
            posed[i] = part_mesh.to_manifold(base[i].copy().apply_transform(
                trimesh.transformations.rotation_matrix(math.radians(v1.spin(i, t)), [0, 0, 1], c)), f"gear {i}")
        worst = max(((posed[a] ^ posed[b]).volume(), a, b) for a, b in near)
        rows.append((float(t), worst[1], worst[2], float(worst[0])))
    return near, rows


def motion():
    """The clip's movement as markdown: each gear's teeth, direction and speed, then every gear's
    angle at each second of the cut, read back from the animation (storyboard.positions) and
    compared with knob angle x knob teeth / its teeth on every frame of both shots."""
    from storyboard import positions
    sh = shots()
    order = v1.order()
    n_still = 1 + len(order)                       # the plate and the pins come first in parts
    pos = {k: positions(k, *sh[k][:1], SHOTS, sh[k][1]) for k in sh}
    worst = 0.0
    for k, start in (("h_wide2", 0.0), ("h_close2", knob(CUT))):
        for f, row in pos[k].items():
            assert all(abs(v) < 1e-6 for r in row for v in r[:3]), "a part moves off its pin"
            assert all(abs(r[3]) < 1e-6 for r in row[:n_still]), "the plate or a pin turns"
            for j, i in enumerate(order):
                worst = max(worst, abs(row[n_still + j][3] - v1.spin(i, knob(f, start))))
    kz = v1.G[v1.KNOB]["z"]
    out = ["| Gear | Teeth | Turns | Degrees a second | Turns in the 9 s clip |", "|---|---|---|---|---|"]
    for i in order:
        g = v1.G[i]
        same = v1.spin(i, 1.0) * v1.spin(v1.KNOB, 1.0) > 0
        rate = RATE * 30 * kz / g["z"]
        out.append(f"| {g['name']} | {g['z']} | {'the knob itself' if i == v1.KNOB else 'with the knob' if same else 'against the knob'} | {rate:.0f} | {rate * 9 / 360:.2f} |")
    out += ["", "| Time in the cut | Shot and frame | Knob | 16-tooth gears | 12-tooth gears | 20-tooth gear |", "|---|---|---|---|---|---|"]
    for sec in (0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 6.5, 7.0, 8.0, 8.97):
        fr = round(sec * 30) + 1                   # the frame of one unbroken take
        shot, f, start = ("h_close2", fr - CUT + 1, knob(CUT)) if CUT <= fr < CUT + N2 else ("h_wide2", fr, 0.0)
        row = pos[shot][f]
        ang = {v1.G[i]["z"]: abs(row[n_still + j][3]) for j, i in enumerate(order)}
        out.append(f"| {sec:.2f} s | {shot} {f} | {abs(row[n_still + order.index(v1.KNOB)][3]):.1f} deg | {ang[16]:.1f} deg | {ang[12]:.1f} deg | {ang[20]:.1f} deg |")
    out += ["", f"Every gear on every frame of both shots ({N1} + {N2} frames): the angle in the animation differs from "
            f"knob angle x {kz} / its teeth by {worst:.4f} deg at most. Nothing but the 15 gears moves: the plate and the 15 pins stay still."]
    return "\n".join(out)


if __name__ == "__main__":
    if "--motion" in sys.argv:
        print(motion())
        sys.exit()
    if "--check" in sys.argv:
        near, rows = meshing()
        print(f"{len(near)} meshing pairs: {near}")
        for t, a, b, v in rows:
            print(f"knob {t:5.1f} deg  worst pair {a:2d}-{b:2d}  overlap {v:.4f} mm3")
        print(f"MESHING {'OK' if max(r[3] for r in rows) < 0.01 else 'FAIL'}: worst overlap {max(r[3] for r in rows):.4f} mm3 over {len(rows)} poses")
        sys.exit()
    for name, (s, cam) in shots().items():
        render_shots({name: s}, SHOTS, cam)
    print(json.dumps({k: v[0]["frames"] for k, v in shots().items()}))
