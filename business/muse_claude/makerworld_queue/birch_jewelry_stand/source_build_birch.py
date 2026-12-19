#!/usr/bin/env python3
"""Birch Branch Jewelry Stand (Dec 19 2026, Claude). manifold3d CSG, printed upright, no supports.
A birch tree on a birch-log-slice dish. Colours: white (bark), black (birch marks),
tan (wood face of the log slice), green (leaves). Front = -y."""
import sys, math, numpy as np, trimesh
from pathlib import Path
from shapely.geometry import Polygon, Point
from shapely import affinity
from shapely.ops import unary_union
TOOLS = Path("/home/claude/etsy/business/muse_claude/model_pipeline/tools")
sys.path.insert(0, str(TOOLS))
from manifold3d import Manifold, CrossSection, OpType
from models import brand_mark

OUT = Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
SEG = 64
rng = np.random.default_rng(19)

def U(lst): return Manifold.batch_boolean([m for m in lst if not m.is_empty()], OpType.Add)
from shapely.geometry.polygon import orient
def cs_of(poly):
    if poly.geom_type in ("MultiPolygon", "GeometryCollection"):
        return CrossSection.batch_boolean([cs_of(p) for p in poly.geoms], OpType.Add)
    poly = orient(poly, 1.0)
    rings = [list(poly.exterior.coords)[:-1]] + [list(r.coords)[:-1] for r in poly.interiors]
    return CrossSection(rings)

# ---------------- log-slice dish
R_OUT, H, R_POCKET, FLOOR, BARK = 46.0, 12.0, 37.5, 3.6, 3.2
N_RIDGE = 60
ang = np.linspace(0, 2 * np.pi, 720, endpoint=False)
wob = 0.7 * np.abs(np.sin(ang * N_RIDGE / 2)) ** 0.6 + 0.35 * np.sin(ang * 3 + 0.7)   # bark ridges + a slightly irregular log
outer = Polygon(np.c_[(R_OUT + wob) * np.cos(ang), (R_OUT + wob) * np.sin(ang)])
# bottom 0.4 mm chamfer (elephant-foot relief), then full outline
base = U([Manifold.extrude(cs_of(outer.buffer(-0.4)), 0.2),
          Manifold.extrude(cs_of(outer.buffer(-0.2)), 0.2).translate((0, 0, 0.2)),
          Manifold.extrude(cs_of(outer), H - 0.8).translate((0, 0, 0.4))])
# rounded-ish top outer edge: two 0.2 mm steps in
base = U([base, Manifold.extrude(cs_of(outer.buffer(-0.25)), 0.2).translate((0, 0, H - 0.4)),
          Manifold.extrude(cs_of(outer.buffer(-0.55)), 0.2).translate((0, 0, H - 0.2))])
# pocket with a 1.2 mm chamfer on its rim (widens upward, prints)
pocket = U([Manifold.cylinder(H, R_POCKET, R_POCKET, SEG * 2).translate((0, 0, FLOOR)),
            Manifold.cylinder(1.2, R_POCKET, R_POCKET + 1.2, SEG * 2).translate((0, 0, H - 1.2 + 0.001))])
base = base - pocket
# tree rings: shallow grooves in the pocket floor and the rim top (upward faces only)
rings = []
for r in (13.0, 17.2, 21.0, 25.6, 30.2, 34.4):
    a = np.linspace(0, 2 * np.pi, 360, endpoint=False)
    rr = r + 0.45 * np.sin(a * 2 + r) + 0.25 * np.sin(a * 5 + 2 * r)
    ring = Polygon(np.c_[rr * np.cos(a), rr * np.sin(a)])
    rings.append(ring.buffer(0.45).difference(ring.buffer(-0.45)))
ringcut = Manifold.extrude(cs_of(unary_union(rings)), 0.6).translate((0, 0, FLOOR - 0.55))
rim_ring = Point(0, 0).buffer(R_POCKET + 1.2 + 2.6, 256).difference(Point(0, 0).buffer(R_POCKET + 1.2 + 1.8, 256))
rimcut = Manifold.extrude(cs_of(rim_ring), 0.6).translate((0, 0, H - 0.55))
base = base - ringcut - rimcut
# a radial drying crack in the rim (classic log-slice detail)
crack = Polygon([(R_POCKET + 1.5, -0.4), (R_OUT - BARK - 0.6, -0.15), (R_OUT - BARK - 0.6, 0.15), (R_POCKET + 1.5, 0.4)])
base = base - Manifold.extrude(cs_of(affinity.rotate(crack, 35, origin=(0, 0))), 0.8).translate((0, 0, H - 0.75))

# ---------------- trunk and branches (chains of hulled spheres)
def chain(pts, radii):
    pieces = []
    for (a, ra), (b, rb) in zip(zip(pts[:-1], radii[:-1]), zip(pts[1:], radii[1:])):
        pieces.append(Manifold.batch_hull([Manifold.sphere(ra, 48).translate(tuple(a)), Manifold.sphere(rb, 48).translate(tuple(b))]))
    return U(pieces)

def trunk_c(z):
    return np.array([2.2 * math.sin(z / 38.0), 1.4 * math.sin(z / 52.0 + 1.0), z])

def trunk_r(z):
    return 4.2 + (7.0 - 4.2) * max(0.0, (122.0 - z)) / 112.0

Z_TOP = 126.0
zs = np.arange(FLOOR, Z_TOP + 0.1, 4.0)
trunk = chain([trunk_c(z) for z in zs], [trunk_r(z) for z in zs])
# root flare where the trunk meets the floor (cone widening downward = a fillet that prints)
flare = Manifold.cylinder(9.0, 11.5, trunk_r(FLOOR + 9) - 0.2, SEG).translate((0, 0, FLOOR - 1.0))
roots = []
for k, az in enumerate((20, 115, 205, 290)):
    d = np.array([math.cos(math.radians(az)), math.sin(math.radians(az)), 0])
    up = np.array([0, 0, FLOOR + 7.0]) + d * 5.0; lo = np.array([0, 0, FLOOR + 1.0]) + d * 14.5
    # buttress root: hull of the two knuckles and their footprints on the floor, so it never overhangs
    roots.append(Manifold.batch_hull([Manifold.sphere(3.0, 24).translate(tuple(up)), Manifold.sphere(1.4, 24).translate(tuple(lo)),
                                     Manifold.cylinder(0.5, 3.0, 3.0, 24).translate((up[0], up[1], FLOOR - 1.0)),
                                     Manifold.cylinder(0.5, 1.4, 1.4, 24).translate((lo[0], lo[1], FLOOR - 1.0))]))
trunk = U([trunk, flare] + roots)

BR = [  # z on trunk, azimuth, seg-1 length, seg-2 length, leaf at tip
    (36.0, 20.0, 33.0, 14.0, False),
    (52.0, 150.0, 32.0, 14.0, False),
    (70.0, 262.0, 28.0, 13.0, True),
    (87.0, 75.0, 25.0, 11.0, True),
    (103.0, 198.0, 20.0, 10.0, True),
]
TILT1, TILT2 = 35.0, 16.0          # degrees from vertical: every branch underside prints without support
branches, tips = [], []
for (z0, az, l1, l2, leaf) in BR:
    d1 = np.array([math.sin(math.radians(TILT1)) * math.cos(math.radians(az)), math.sin(math.radians(TILT1)) * math.sin(math.radians(az)), math.cos(math.radians(TILT1))])
    d2 = np.array([math.sin(math.radians(TILT2)) * math.cos(math.radians(az)), math.sin(math.radians(TILT2)) * math.sin(math.radians(az)), math.cos(math.radians(TILT2))])
    p0 = trunk_c(z0); p1 = p0 + d1 * (l1 + trunk_r(z0) * 0.6); p2 = p1 + d2 * l2
    branches.append(chain([p0, p1, p2], [3.4, 2.9, 2.6]))
    tips.append((p2, az, leaf))
tips.append((trunk_c(Z_TOP), 135.0, True))

# ring stumps in the dish: short cut branches, tapered, domed top
stumps = []
for (r, az, h) in ((26.0, 52.0, 30.0), (27.0, 232.0, 24.0)):
    c = np.array([r * math.cos(math.radians(az)), r * math.sin(math.radians(az)), FLOOR - 1.0])
    stumps.append(U([Manifold.cylinder(h, 6.6, 4.4, SEG).translate(tuple(c)),
                     Manifold.sphere(4.4, 32).scale((1, 1, 0.55)).translate(tuple(c + [0, 0, h])),
                     Manifold.cylinder(2.4, 8.0, 6.4, SEG).translate(tuple(c))]))   # little flare at the foot

# ---------------- leaves: vertical, tip up, lower edges <= 38 deg from vertical, teeth point up
def leaf_outline(L=24.0, W=8.6):
    vs = np.linspace(0, L, 480)
    k = math.tan(math.radians(38.0))
    v_w = W / k
    t = np.clip((vs - v_w) / (L - v_w), 0, 1)
    w = np.where(vs < v_w, vs * k, W * np.cos(t * np.pi / 2) ** 0.75 * (1 - 0.25 * t))   # ovate blade with a pointed tip
    # up-pointing teeth: a sawtooth that creeps outward going up, then steps straight back in
    per = 2.3
    saw = np.where((vs > v_w + 0.5) & (vs < L - 2.0), ((vs - v_w - 0.5) % per) / per, 0.0)
    w = w + 0.6 * saw * np.clip((L - vs) / 4.0, 0, 1)
    right = list(zip(w, vs))
    right = [(max(x, 0.0), y) for x, y in right]
    left = [(-x, y) for x, y in right[::-1]]
    poly = Polygon(right + left).buffer(0)
    return poly, v_w

LEAF_T = 2.4
def teardrop(cx, cy, r=1.05):
    k = math.tan(math.radians(32.0))
    h = r / math.sin(math.radians(32.0))
    return Point(cx, cy).buffer(r, 32).union(Polygon([(cx - r * math.cos(math.radians(32)), cy + r * math.sin(math.radians(32))), (cx, cy + h), (cx + r * math.cos(math.radians(32)), cy + r * math.sin(math.radians(32)))]))

leaves = []
leaf_poly, v_w = leaf_outline()
holes = unary_union([teardrop(sx * 3.6, v) for sx in (-1, 1) for v in (8.5, 13.8)])
leaf2d = leaf_poly.difference(holes)
# veins: raised 0.5 mm strips on both faces; midrib vertical, side veins 28 deg from vertical
veins = [Polygon([(0.0, 0.6), (0.5, 1.6), (0.35, 21.5), (0.0, 22.2), (-0.35, 21.5), (-0.5, 1.6)])]   # midrib, pointed at both ends
vein2d = unary_union(veins).intersection(leaf_poly.buffer(-0.8))
for (p, az, has) in tips:
    if not has:
        continue
    blade = Manifold.extrude(cs_of(leaf2d), LEAF_T).translate((0, 0, -LEAF_T / 2))
    vein = U([Manifold.extrude(cs_of(vein2d), 0.5).translate((0, 0, LEAF_T / 2 - 0.01)),
              Manifold.extrude(cs_of(vein2d), 0.5).translate((0, 0, -LEAF_T / 2 - 0.49))])
    lf = U([blade, vein])
    # 2D (u, v) -> world: u along the branch azimuth, v up, thickness across
    lf = lf.rotate((90, 0, 0)).rotate((0, 0, az)).translate((p[0], p[1], p[2] - 1.0))
    stem = Manifold.cylinder(3.5, 1.5, 1.2, 24).translate((p[0], p[1], p[2] - 1.0))
    leaves.append(U([lf, stem]))

# ---------------- birch marks: raised wedge dashes with a printable underside
def dash(center_xy, r0, z0, a0, span, depth_out=0.45):
    prof = CrossSection([[(r0 - 0.35, 0.0), (r0 + depth_out, 1.25), (r0 + depth_out, 1.75), (r0 - 0.35, 1.75)]])   # underside 32 deg from vertical
    m = Manifold.revolve(prof, 96, span).rotate((0, 0, a0)).translate((center_xy[0], center_xy[1], z0))
    return m

marks = []
z = 16.0
while z < 118.0:
    c = trunk_c(z + 0.6)
    r0 = trunk_r(z + 0.6)
    for _ in range(rng.integers(1, 3)):
        marks.append(dash(c, r0 - 0.05, z, float(rng.uniform(0, 360)), float(rng.uniform(35, 85))))
    z += float(rng.uniform(4.5, 7.5))
for (r, az, h) in ((26.0, 52.0, 30.0), (27.0, 232.0, 24.0)):
    c = (r * math.cos(math.radians(az)), r * math.sin(math.radians(az)))
    for zz in np.arange(FLOOR + 6.0, FLOOR + h - 4.0, 5.5):
        rr = 6.6 + (4.4 - 6.6) * (zz + 0.6 - FLOOR) / h
        marks.append(dash(c, rr - 0.05, zz, float(rng.uniform(0, 360)), float(rng.uniform(60, 120))))
marks = U(marks)
# marks on the log's bark rim are colour only (flush), because the bark wall is ridged
rim_marks = []
for zz in (2.6, 6.4):
    for _ in range(6):
        prof = CrossSection([[(R_OUT - 0.9, 0.0), (R_OUT + 2.0, 0.0), (R_OUT + 2.0, 1.2), (R_OUT - 0.9, 1.2)]])
        rim_marks.append(Manifold.revolve(prof, 180, float(rng.uniform(10, 22))).rotate((0, 0, float(rng.uniform(0, 360)))).translate((0, 0, zz)))
rim_marks = U(rim_marks)

tree = U([trunk] + branches + stumps + leaves)
total = U([base, tree, marks]).trim_by_plane((0, 0, 1), 0.0)
total = brand_mark(total, cap=9.0, at=(0.0, -21.0))
_top = total.bounding_box()[5]
total = total.trim_by_plane((0, 0, -1), -math.floor(_top / 0.2 + 1e-6) * 0.2)   # top on a whole 0.2 mm layer
print("total vol", round(total.volume(), 1), "genus", total.genus(), "bbox", total.bounding_box(), "parts", len(total.decompose()))

# ---------------- colour bodies (cut from the one total, so volumes add up exactly)
wood_zone = U([Manifold.cylinder(FLOOR + 0.5, R_OUT - BARK, R_OUT - BARK, 256).translate((0, 0, -0.5)),
               Manifold.cylinder(H + 1 - FLOOR, R_OUT - BARK, R_OUT - BARK, 256).translate((0, 0, FLOOR)) - tree])
green_zone = U(leaves) - trunk - U(branches)
dark = total ^ (marks + rim_marks)
green = (total ^ green_zone) - dark
wood = (total ^ wood_zone) - dark - green
white = total - dark - green - wood

def save(m, path):
    mm = m.to_mesh(); t = trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=True)
    t.export(path); return t

save(total, OUT / "birch_jewelry_stand.stl")
for name, part in (("white", white), ("black", dark), ("tan", wood), ("green", green)):
    comps = [c for c in part.decompose() if c.volume() > 0.05]
    part = U(comps)
    save(part, OUT / f"birch_{name}.stl"); print(name, round(part.volume(), 1), len(comps))
print("sum", round(sum(v.volume() for v in (white, dark, wood, green)), 1), "total", round(total.volume(), 1))
if '--dbg' in sys.argv:
    print('leaf2d area', leaf2d.area, 'bounds', leaf2d.bounds, 'vein', vein2d.area)
    for lf in leaves: print('leaf bbox', lf.bounding_box(), lf.volume())
    print('base bbox', base.bounding_box()); print('marks bbox', marks.bounding_box()); print('stumps', [s.bounding_box() for s in stumps])
if '--parts' in sys.argv:
    for c in total.decompose(): print('comp', round(c.volume(), 2), c.bounding_box())
if '--leaf' in sys.argv:
    blade = Manifold.extrude(cs_of(leaf2d), LEAF_T).translate((0, 0, -LEAF_T / 2))
    vein = U([Manifold.extrude(cs_of(vein2d), 0.5).translate((0, 0, LEAF_T / 2 - 0.01)), Manifold.extrude(cs_of(vein2d), 0.5).translate((0, 0, -LEAF_T / 2 - 0.49))])
    for nm, m in (("leaf_full", U([blade, vein])), ("leaf_blade", blade), ("leaf_noholes", Manifold.extrude(cs_of(leaf_poly), LEAF_T))):
        m = m.rotate((90, 0, 0))
        bb = m.bounding_box(); m = m.translate((0, 0, -bb[2]))
        m = U([m, Manifold.cube((30, 10, 0.6), True).translate((0, 0, 0.3))])
        save(m, OUT / f"{nm}.stl")
