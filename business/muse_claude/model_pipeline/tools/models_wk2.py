#!/usr/bin/env python3
"""Weekly new models, run of 2026-12-11 (evening): three originals.

  spin_plate         MECHANICAL  one-piece print-in-place turntable, no bearing,
                                 no BBs, no assembly; prints face-down
  bubble_seahorse    FLEXI       desk-size flexi seahorse on swivel "diamond" pins
  honeycomb_lantern  THERMOFORM  flat honeycomb mesh in its own base ring, pressed
                     (UNIQUE)    into a dome over a printed form; for a battery
                                 LED tea light only

Every shape is built with manifold3d (watertight by construction). mm throughout.
Files are written in PRINT orientation; *_as_used.stl copies are for renders only.

    python3 models_wk2.py OUTDIR [names...]
"""
import math
import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold, OpType

sys.path.insert(0, str(Path(__file__).resolve().parent))
from models import SEG, MARK_FONT, MARK_DEPTH, brand_mark, save, off, profiled_extrude  # noqa: E402

TAN30 = math.tan(math.radians(30))   # every sloped face here is 30 deg from vertical


def poly(pts):
    return CrossSection([list(map(tuple, pts))])


def revolve(pts, segs=180):
    return Manifold.revolve(poly(pts), segs)


def mark_top(base: Manifold, cap: float, z_top: float, at=(0.0, 0.0), angle=0.0) -> Manifold:
    """OBC cut DOWN from a face that prints facing up but is the underside in use.
    Not mirrored: you read that face from the same side before and after the flip."""
    from print_shapes import text_section, fit, extrude
    word = fit(text_section("OBC", MARK_FONT, cap=cap)).rotate(angle).translate(at)
    return base - extrude(word, MARK_DEPTH + 0.01, z_top - MARK_DEPTH)


def flip(m: Manifold) -> Manifold:
    """Turn a part over (rotate 180 about X) and set it back on z=0."""
    f = m.rotate((180, 0, 0))
    return f.translate((0, 0, -f.bounding_box()[2]))


# =============================================================== spin_plate
SP = dict(Rp=50.0, T=7.0, land=0.6, g=0.5, first_gap=0.5, Ro=64.0, H=11.0,
          skin=2.4, rim=5.0, rib_w=2.4, hub_r=8.0)


def spin_plate():
    p = SP
    Rp, T, g, Ro, H = p["Rp"], p["T"], p["g"], p["Ro"], p["H"]
    h2 = T / 2 - p["land"] / 2
    d = h2 * TAN30                                  # knife-edge reach, 30 deg cones
    # Plate: the display face lies on the bed. Its rim is a revolved diamond that
    # rides in a matching V-groove inside the ring.
    plate = revolve([(0, 0), (Rp, 0), (Rp + d, h2), (Rp + d, T - h2), (Rp, T), (0, T)])
    pocket = Manifold.cylinder(T, Rp - p["rim"], Rp - p["rim"], SEG * 2).translate((0, 0, p["skin"]))
    ribs = [Manifold.cube((Rp - p["rim"], p["rib_w"], T - p["skin"])).translate((0, -p["rib_w"] / 2, p["skin"])).rotate((0, 0, a))
            for a in range(0, 360, 60)]
    hub = Manifold.cylinder(T - p["skin"], p["hub_r"], p["hub_r"], SEG).translate((0, 0, p["skin"]))
    plate = plate - pocket + Manifold.batch_boolean(ribs + [hub], OpType.Add)
    # Ring: inner wall is the plate profile pushed out by g, widened by another
    # first_gap at the bed so elephant foot cannot weld the first layers together.
    ri = Rp + g
    rw = ri + p["first_gap"]
    zw = p["first_gap"] / TAN30
    ring = revolve([(rw, 0), (Ro - 0.5, 0), (Ro, 0.5 / TAN30), (Ro, H - 1.0), (Ro - 1.0, H),
                    (ri, H), (ri, T), (ri + d, T - h2), (ri + d, h2), (rw, zw)])
    ring = mark_top(ring, cap=4.5, z_top=H, at=(0.0, (ri + d + Ro) / 2 + 0.5), angle=0.0)
    both = plate + ring
    return {"spin_plate": both, "spin_plate_as_used": flip(both)}


# ========================================================== bubble_seahorse
SH = dict(H=8.0, r0=1.6, g=0.5, first_gap=0.4, neck_w=2.4, swing=14.0, bead_g=0.6)


def diamond_r(z, H, r0):
    return r0 + min(z, H - z) * TAN30


def knob(c, p):
    H, r0 = p["H"], p["r0"]
    pts = [(0, 0), (r0, 0), (diamond_r(H / 2, H, r0), H / 2), (r0, H), (0, H)]
    return revolve(pts, 64).translate((c[0], c[1], 0))


def cavity(c, p):
    H, r0, g = p["H"], p["r0"], p["g"]
    rb = r0 + g + p["first_gap"]
    zb = p["first_gap"] / TAN30
    pts = [(0, -0.01), (rb, -0.01), (rb, zb), (diamond_r(H / 2, H, r0) + g, H / 2),
           (r0 + g, H + 0.01), (0, H + 0.01)]
    return revolve(pts, 64).translate((c[0], c[1], 0))


def wedge(c, toward, length, p):
    """Slot the incoming neck swings in: +-swing degrees, neck width + 2 gaps."""
    ang = math.degrees(math.atan2(toward[1] - c[1], toward[0] - c[0]))
    w = p["neck_w"] + 2 * p["g"]
    bars = []
    for a in np.linspace(-p["swing"], p["swing"], 13):
        bars.append(CrossSection.square((length, w)).translate((0, -w / 2)).rotate(ang + a))
    cs = CrossSection.batch_boolean(bars, OpType.Add).translate(c)
    return Manifold.extrude(cs, p["H"] + 0.02).translate((0, 0, -0.01))


def neck(a, b, w, H):
    """Bar from point a to point b (centres), full height."""
    L = math.dist(a, b)
    ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    cs = CrossSection.square((L, w)).translate((0, -w / 2)).rotate(ang).translate(a)
    return Manifold.extrude(cs, H)


def seahorse_layout(p):
    radii = [9.5, 10.5, 11.0, 10.8, 10.0, 9.0, 8.2, 7.6, 7.1, 6.8, 6.6, 6.5]
    turns = [-96, -80, -66, -74, -92, -116, -144, -175, -208, -242, -276, -310]
    cs = [(0.0, 0.0)]
    for k in range(1, len(radii)):
        s = radii[k - 1] + radii[k] + p["bead_g"]
        a = math.radians(turns[k])
        x, y = cs[-1]
        cs.append((x + s * math.cos(a), y + s * math.sin(a)))
    return cs, radii


def head_cs():
    from manifold3d import JoinType
    skull = CrossSection.circle(11.5, SEG)
    u = (math.cos(math.radians(-20)), math.sin(math.radians(-20)))
    v = (-u[1], u[0])
    def at(t, w):
        return (u[0] * t + v[0] * w, u[1] * t + v[1] * w)
    snout = poly([at(6, -4.0), at(26, -2.4), at(26, 2.4), at(6, 4.5)])
    tip = CrossSection.circle(2.9, 48).translate(at(26.5, 0.0))
    # crown: three rounded points standing straight up out of the top of the head
    coronet = poly([(6.5, 7.5), (5.0, 17.0), (2.2, 12.5), (-0.5, 19.0), (-3.2, 12.5), (-6.0, 17.0), (-7.5, 7.5)])
    coronet = coronet.offset(-1.0, JoinType.Round, quality=32).offset(1.6, JoinType.Round, quality=32)
    return skull + snout + tip + coronet


def fin_cs(c, r, a0, a1, reach):
    """Fan-shaped dorsal fin on one bead, between angles a0..a1 (deg)."""
    pts = [c]
    for a in np.linspace(a0, a1, 24):
        pts.append((c[0] + (r + reach) * math.cos(math.radians(a)), c[1] + (r + reach) * math.sin(math.radians(a))))
    from manifold3d import JoinType
    return poly(pts).offset(-0.8, JoinType.Round, quality=32).offset(0.8, JoinType.Round, quality=32)


FIN = dict(bead=3, a0=160.0, a1=205.0, reach=5.5)


def bubble_seahorse():
    p = SH
    H, g = p["H"], p["g"]
    centers, radii = seahorse_layout(p)
    # Head sits up-and-back of bead 1, snout pointing +x.
    head_c = (centers[0][0] - 2.0, centers[0][1] + radii[0] + 11.5 + p["bead_g"] + 0.3)
    hd = head_cs().translate(head_c)
    # No bottom chamfer on the head: the inset made the crest spike tips start
    # above the bed, and the slicer wanted support under them (19 moves).
    head = profiled_extrude(hd, H, top_round=1.5)
    eye = Manifold.cylinder(1.3, 2.4, 2.4, 48).translate((head_c[0] + 3.0, head_c[1] + 2.5, H - 1.2))
    head = head - eye
    head = brand_mark(head, cap=4.0, at=(head_c[0] - 1.0, head_c[1] + 0.5))
    parts = [head]
    prev_body_c, prev = head_c, None
    for k, (c, r) in enumerate(zip(centers, radii)):
        outline = CrossSection.circle(r, SEG).translate(c)
        if k == FIN["bead"]:
            outline = outline + fin_cs(c, r, FIN["a0"], FIN["a1"], FIN["reach"])
        bead = profiled_extrude(outline, H, bottom_chamfer=0.5, top_round=1.5)
        groove = Manifold.extrude(CrossSection.circle(r - 1.8, SEG) - CrossSection.circle(r - 2.6, SEG), 0.61).translate((c[0], c[1], H - 0.6))
        bead = bead - groove
        if k == FIN["bead"]:      # three fin rays, engraved 0.6 deep from the top
            for a in np.linspace(FIN["a0"] + 9, FIN["a1"] - 9, 3):
                ray = neck(tuple(np.add(c, (r * math.cos(math.radians(a)), r * math.sin(math.radians(a))))),
                           tuple(np.add(c, ((r + FIN["reach"] - 1.8) * math.cos(math.radians(a)), (r + FIN["reach"] - 1.8) * math.sin(math.radians(a))))), 0.8, 0.61)
                bead = bead - ray.translate((0, 0, H - 0.6))
        bead = bead - cavity(c, p) - wedge(c, prev_body_c, r + 2.0, p)
        parts.append(bead)
        # Neck + knob from the previous body (head for k == 0) into this bead.
        # The neck starts inside the previous body's solid wall, clear of that
        # body's own cavity, and ends at this bead's centre on the knob.
        u = np.subtract(c, prev_body_c) / math.dist(c, prev_body_c)
        back = 11.5 - 1.5 if k == 0 else radii[k - 1] - 1.5   # head skull radius is 11.5
        start = tuple(np.add(prev_body_c, u * back))
        parts[-2] = parts[-2] + neck(start, c, p["neck_w"], H) + knob(c, p)
        prev_body_c = c
    out = Manifold.batch_boolean(parts, OpType.Add)
    return {"bubble_seahorse": out}


# ========================================================= honeycomb_lantern
# Sized so a standard battery LED tea light (about 38 mm across, flame tip under
# about 38 mm tall) fits under the dome: 42 mm at the centre, 39 mm at r=19.
HL = dict(ring_od=142.0, ring_id=130.0, ring_h=6.0, mesh_t=0.6, mesh_d=132.0,
          cell=7.0, strut=1.2, form_r=60.0, form_h=42.0, flange_r=77.0, flange_h=3.0)


def hex_cs(flat):
    r = flat / math.sqrt(3)
    return poly([(r * math.cos(math.radians(60 * i)), r * math.sin(math.radians(60 * i))) for i in range(6)])


def honeycomb_lantern():
    p = HL
    R = p["mesh_d"] / 2
    hole = hex_cs(p["cell"] - p["strut"])
    holes = []
    # flat-to-flat "cell": hex centres on a triangular lattice with spacing = cell
    a1 = np.array([p["cell"], 0.0])
    a2 = np.array([p["cell"] / 2, p["cell"] * math.sqrt(3) / 2])
    n = int(R / p["cell"]) + 3
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            c = i * a1 + j * a2
            if np.hypot(*c) < R - 2.0:   # keep a solid 2 mm band at the edge
                holes.append(hole.rotate(30).translate(tuple(c)))
    sheet = CrossSection.circle(R, SEG * 2) - CrossSection.batch_boolean(holes, OpType.Add)
    mesh = Manifold.extrude(sheet, p["mesh_t"])
    ring_cs = CrossSection.circle(p["ring_od"] / 2, SEG * 2) - CrossSection.circle(p["ring_id"] / 2, SEG * 2)
    ring = profiled_extrude(ring_cs, p["ring_h"], bottom_chamfer=0.5, top_round=1.0)
    lantern = ring + mesh
    rmid = (p["ring_od"] + p["ring_id"]) / 4
    lantern = brand_mark(lantern, cap=3.6, at=(0.0, -rmid))
    # Press form: a spherical cap on a flange, printed dome-up (every face of a
    # cap faces up, so it needs nothing under it).
    fr, fh = p["form_r"], p["form_h"]
    rs = (fr ** 2 + fh ** 2) / (2 * fh)            # sphere radius of the cap
    zc = fh - rs
    cap = []
    for t in np.linspace(0, 1, 60)[:-1]:
        z = t * fh
        cap.append((math.sqrt(max(rs ** 2 - (z - zc) ** 2, 0.0)), p["flange_h"] + z))
    pts = [(0, 0), (p["flange_r"] - 0.5, 0), (p["flange_r"], 0.5 / TAN30), (p["flange_r"], p["flange_h"])] + \
          cap + [(0, p["flange_h"] + fh)]
    form = revolve(pts, 180)
    form = brand_mark(form, cap=8.0)
    return {"honeycomb_lantern_sheet": lantern, "honeycomb_lantern_form": form.translate((p["ring_od"] / 2 + p["flange_r"] + 8, 0, 0))}


BUILDERS = {"spin_plate": spin_plate, "bubble_seahorse": bubble_seahorse,
            "honeycomb_lantern": honeycomb_lantern}

if __name__ == "__main__":
    out = Path(sys.argv[1])
    names = sys.argv[2:] or list(BUILDERS)
    for n in names:
        d = out / n
        d.mkdir(parents=True, exist_ok=True)
        for part, m in BUILDERS[n]().items():
            t = save(m, d / f"{part}.stl")
            bb = t.bounds
            print(f"{part}: {np.round(bb[1] - bb[0], 1)} mm, vol {t.volume / 1000:.1f} cm3, bodies {len(t.split(only_watertight=False))}")
