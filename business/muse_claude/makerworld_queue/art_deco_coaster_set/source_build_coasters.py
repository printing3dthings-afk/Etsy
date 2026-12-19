"""Art Deco Coaster Set with Holder (Dec 19 2026, Claude).
Coasters print face down: z=0 is the drinking face, with a 0.6 mm flush inlay (3 layers)
in a second colour. Felt-pad pockets and OBC are on the underside (print top).
Holder: octagonal caddy, fluted walls, stepped ziggurat front notch, OBC under the floor."""
import sys, math
from pathlib import Path
sys.path.insert(0, "/home/claude/etsy/business/muse_claude/model_pipeline/tools")
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, OpType
from models import brand_mark, off, profiled_extrude
from print_shapes import text_section, fit, extrude

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
S, CH, TH = 95.0, 11.0, 5.0       # coaster size, corner chamfer, thickness
INLAY = 0.6
LW = 1.3                          # pattern line width (3 lines of a 0.4 nozzle)

def save(m, path):
    mm = m.to_mesh()
    t = trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=False)
    assert t.is_watertight, f"{path.name} not watertight"
    t.export(path); return t

def U(cs_list):
    cs_list = [c for c in cs_list if not c.is_empty()]
    return CrossSection.batch_boolean(cs_list, OpType.Add)

def octagon(s, ch):
    h = s / 2
    return CrossSection([[(-h + ch, -h), (h - ch, -h), (h, -h + ch), (h, h - ch), (h - ch, h), (-h + ch, h), (-h, h - ch), (-h, -h + ch)]])

def ring(r_out, w, n=192):
    return CrossSection.circle(r_out, n) - CrossSection.circle(r_out - w, n)

def bar(p0, p1, w):
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); nx, ny = -dy / L * w / 2, dx / L * w / 2
    return CrossSection([[(x0 + nx, y0 + ny), (x0 - nx, y0 - ny), (x1 - nx, y1 - ny), (x1 + nx, y1 + ny)]])

def sector(r0, r1, a0, a1, n=64):
    a = np.linspace(math.radians(a0), math.radians(a1), n)
    pts = [(r1 * math.cos(t), r1 * math.sin(t)) for t in a] + [(r0 * math.cos(t), r0 * math.sin(t)) for t in a[::-1]]
    return CrossSection([pts])

# --- shared frame: octagon line + stepped corner brackets
FIELD = octagon(S - 2 * 5.0, CH - 2.0)              # inside the 5 mm plain rim
def frame():
    line = octagon(S - 10.0, CH - 2.0) - octagon(S - 10.0 - 2 * LW, CH - 2.0 - 0.8)
    inner = octagon(S - 18.0, CH - 4.0)
    inner_line = inner - off(inner, -LW)
    return line + inner_line, off(inner, -LW - 1.2)   # (frame lines, pattern area with a clear gap)

def pat_fan(area):
    """Deco fan: seven petals of alternating length rising from a half-sun, with two echo arcs."""
    c = (0.0, -32.0)
    parts = [sector(0.0, 7.0, 0, 180, 48).translate(c), sector(9.0, 9.0 + LW, 0, 180, 64).translate(c)]
    n = 7; span = 170.0 / n; a0 = 5.0
    for i in range(n):
        R = 50.0 if i % 2 == 0 else 41.0
        lo, hi = a0 + i * span + 1.6, a0 + (i + 1) * span - 1.6
        parts.append(sector(15.0, R, lo, hi, 24).translate(c))
        # a thin line down the middle of each petal (cut back out)
    petals = U(parts)
    veins = U([bar(c, (c[0] + 60 * math.cos(math.radians(a0 + (i + .5) * span)), c[1] + 60 * math.sin(math.radians(a0 + (i + .5) * span))), 1.0) for i in range(n)])
    petals = petals - (veins - CrossSection.circle(16.0, 64).translate(c))
    arcs = U([sector(r, r + LW, 2, 178, 96).translate(c) for r in (54.5, 59.0)])
    base_band = bar((-40, c[1] - 1.0), (40, c[1] - 1.0), LW)
    return (petals + arcs + base_band) ^ area

def pat_sunburst(area):
    parts = [CrossSection.circle(6.0, 96), ring(10.5, LW)]
    for i in range(24):
        a0 = i * 15
        if i % 2 == 0:
            parts.append(sector(12.5, 70, a0 + 1.2, a0 + 15 - 1.2, 8))
        else:
            parts.append(bar((14.5 * math.cos(math.radians(a0 + 7.5)), 14.5 * math.sin(math.radians(a0 + 7.5))),
                             (70 * math.cos(math.radians(a0 + 7.5)), 70 * math.sin(math.radians(a0 + 7.5))), LW))
    return U(parts) ^ area

def pat_diamond(area):
    """Nested diamonds (only whole ones), tip lines out to the frame and stepped corner fans."""
    parts = []
    k = 0
    while True:
        a = 6.0 + k * 4.6
        outer = CrossSection([[(0, -a), (a, 0), (0, a), (-a, 0)]])
        if (outer - off(area, -0.5)).area() > 1e-6:
            break
        parts.append(outer - off(outer, -LW)); k += 1
    amax = 6.0 + (k - 1) * 4.6
    parts.append(CrossSection([[(0, -3.6), (3.6, 0), (0, 3.6), (-3.6, 0)]]))
    for (dx, dy) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        parts.append(bar((dx * amax, dy * amax), (dx * 60, dy * 60), LW))
    # corner fans: three quarter-rings centred on each corner of the field
    q = 40.0
    for sx in (-1, 1):
        for sy in (-1, 1):
            a0 = {(1, 1): 180, (-1, 1): 270, (-1, -1): 0, (1, -1): 90}[(sx, sy)]
            for r in (7.0, 11.0, 15.0):
                parts.append(sector(r - LW, r, a0, a0 + 90, 32).translate((sx * q, sy * q)))
    return U(parts) ^ area

def pat_chevron(area):
    parts = []
    for k, y0 in enumerate(np.arange(-60.0, 60.0, 6.0)):
        pts = [(-60, y0 - 30), (0, y0 + 30), (60, y0 - 30)]
        parts += [bar(pts[0], pts[1], LW), bar(pts[1], pts[2], LW)]
    # stepped ziggurat side panels
    for sx in (-1, 1):
        for i, (w, h) in enumerate([(5, 40), (5, 30), (5, 20)]):
            x = sx * (24.5 + i * 0.0)
    pat = U(parts)
    # cap the chevrons with solid diamond at the apex column for a centre spine
    spine = CrossSection([[(0, -40), (5, 0), (0, 40), (-5, 0)]])
    pat = (pat - off(spine, 1.2)) + spine
    return pat ^ area

def pat_arches(area):
    """Deco clamshell scales: whole arches only, each with an inner echo arc, on a centred grid."""
    parts = []
    r = 7.5
    dy = r * 0.95
    ys = [k * dy - r / 2 for k in range(-6, 7)]
    for j, y in enumerate(ys):
        shift = 0.0 if j % 2 == 0 else r
        for x in [shift + k * 2 * r for k in range(-6, 7)]:
            full = sector(0.0, r + 0.1, 0, 180, 48).translate((x, y - 0.3))
            if (full - area).area() > 1e-6:
                continue
            parts.append(sector(r - LW, r, 0, 180, 48).translate((x, y)))
            parts.append(sector(r - 3.6 - LW, r - 3.6, 15, 165, 32).translate((x, y)))
    return U(parts) ^ area

PATTERNS = [("fan", pat_fan), ("sunburst", pat_sunburst), ("diamond", pat_diamond), ("arches", pat_arches)]

def coaster(pattern_fn):
    oc = octagon(S, CH)
    body = profiled_extrude(oc, TH, bottom_chamfer=0.9, top_round=1.0)
    lines, area = frame()
    art = (lines + pattern_fn(area)) ^ FIELD
    art = art.simplify(0.02)
    inlay = Manifold.extrude(art, INLAY).translate((0, 0, -0.001)) ^ body
    base = body - inlay
    # underside (print top): 4 felt pockets 10.6 mm, 1.0 mm deep, and OBC engraved 0.6 mm
    pockets = Manifold.batch_boolean([Manifold.cylinder(1.01, 5.3, 5.3, 96).translate((sx * 33.0, sy * 33.0, TH - 1.0))
                                      for sx in (-1, 1) for sy in (-1, 1)], OpType.Add)
    word = fit(text_section("OBC", "RussoOne-Regular.ttf", cap=8.0))      # read from above in print = from below in use
    mark = extrude(word, 0.61, TH - 0.6)
    base = base - pockets - mark
    return base, inlay

def holder():
    inner = off(octagon(S, CH), 0.8)
    outer = off(inner, 3.0)
    floor = profiled_extrude(outer, 3.0, bottom_chamfer=0.8)
    H = 17.0
    wall = profiled_extrude(outer - inner, H - 3.0 + 0.01, top_round=1.0).translate((0, 0, 2.99))
    # stepped ziggurat front notch (open-top, so every step faces up)
    steps = [(30.0, 6.0), (22.0, 9.0), (14.0, 12.0)]      # (half width, notch bottom z)
    notch = Manifold.batch_boolean([Manifold.cube((2 * hw, 20, H)).translate((-hw, -S / 2 - 10, z)) for hw, z in steps], OpType.Add)
    # matching stepped notch at the back (lighter, shows the deco from both sides)
    notch_b = Manifold.batch_boolean([Manifold.cube((2 * hw, 20, H)).translate((-hw, S / 2 - 6, z + 3.0)) for hw, z in steps[1:]], OpType.Add)
    h = floor + wall - notch
    # stepped deco crest on the back wall (ziggurat silhouette, every step faces up),
    # with open-topped grooves on its inner face and a raised centre spine
    yb_in = S / 2 + 0.8            # inner face of back wall
    tiers = [(36.0, 28.0), (25.0, 34.0), (14.0, 40.0)]   # (half width, top z)
    crest = Manifold.batch_boolean([Manifold.cube((2 * hw, 3.0, z - 2.0)).translate((-hw, yb_in, 2.0)) for hw, z in tiers], OpType.Add)
    crest = crest - Manifold.batch_boolean([Manifold.cube((1.2, 0.7, 50.0)).translate((x - 0.6, yb_in - 0.01, H)) for x in np.arange(-30.0, 31.0, 4.0) if abs(x) > 1], OpType.Add)
    h = h + crest

    # vertical fluting on the two side walls and the four angled walls: 1.2 mm wide, 0.6 deep, from z 4 to 15
    flutes = []
    half = S / 2 + 0.8 + 3.0
    for sx in (-1, 1):
        for y in np.arange(-26.0, 27.0, 4.0):
            flutes.append(Manifold.cube((1.2, 1.2, 20.0)).translate((sx * half - 0.6, y - 0.6, 4.0)))  # open at the top: no ceiling
    fl = Manifold.batch_boolean(flutes, OpType.Add)
    # position flutes so they cut 0.6 into the outer face
    fl_l = Manifold.batch_boolean([f for f in flutes], OpType.Add)
    h = h - fl_l
    h = brand_mark(h, cap=10.0, at=(0, 0))
    return h

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    report = {}
    for name, fn in PATTERNS:
        b, i = coaster(fn)
        save(b, OUT / f"coaster_{name}_base.stl"); save(i, OUT / f"coaster_{name}_inlay.stl")
        save(b + i, OUT / f"coaster_{name}.stl")
        report[name] = (round(b.volume(), 1), round(i.volume(), 1), round((b ^ i).volume(), 4), len((b + i).decompose()))
    h = holder(); save(h, OUT / "coaster_holder.stl")
    print(report, "holder", round(h.volume(), 1), len(h.decompose()))
