#!/usr/bin/env python3
"""Hinged Ring Box (Dec 19 second batch, MECHANICAL).

Clamshell ring box with a print-in-place cone hinge, printed OPEN (lid turned 180 degrees,
lying flat behind the base, both cavities facing up). Closed: 50 x 50 x 38 mm plus the hinge spine.

Print coordinates (what the STL holds): bed z = 0, base front at y = -25, hinge axis along x at
(y = YA, z = H). Closed lid = print lid turned 180 degrees about that axis: (y, z) -> (2YA - y, 2H - z).
"""
import json, math, sys
from pathlib import Path
TOOLS = Path("/home/claude/etsy/business/muse_claude/model_pipeline/tools")
sys.path.insert(0, str(TOOLS))
from manifold3d import CrossSection, Manifold, OpType
from models import brand_mark, save, off, profiled_extrude, rounded_rect

OUT = Path(__file__).resolve().parent / "out"
OUT.mkdir(exist_ok=True)

W, R = 50.0, 6.0          # footprint and corner radius
H = 19.0                  # each half
WALL, FLOOR = 2.6, 2.4
LIP_O, LIP_I, LIP_H = 1.4, 2.6, 2.0   # base lip between these insets, LIP_H above the rim
SKIRT = 1.0               # lid skirt keeps the outer 1.0 mm at its rim
REB_H = LIP_H + 0.3       # lid rebate height
G = 0.4                   # moving gap
KR = 3.0                  # knuckle radius = keel half-width
YA = W / 2 + 0.8 + KR     # hinge axis y (28.8)
XS = 18.0                 # hinge spans x in [-XS, XS] (flat back wall)
NSEG = 5
SEG_L = (2 * XS - (NSEG - 1) * G) / NSEG
CONE_R, CONE_B = 2.0, math.radians(50)
CONE_H = CONE_R / math.tan(CONE_B)

outer = rounded_rect(W, W, R)


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def flutes(shell, z0, z1, yc=0.0, front_sign=-1):
    """vertical semicircular flutes on the front and both sides, flat parts only, run full height."""
    cuts = []
    pitch, rr = 3.2, 0.8
    n = int((2 * (W / 2 - R) - 2) // pitch)
    span = (n - 1) * pitch
    for i in range(n):
        u = -span / 2 + i * pitch
        cyl = Manifold.cylinder(z1 - z0 + 2, rr, rr, 24).translate((0, 0, z0 - 1))
        cuts.append(cyl.translate((u, yc + front_sign * W / 2, 0)))   # front face
        cuts.append(cyl.translate((-W / 2, yc + u, 0)))         # left
        cuts.append(cyl.translate((W / 2, yc + u, 0)))          # right
    return shell - Manifold.batch_boolean(cuts, OpType.Add)


def knuckle_yz(z_top_round=True):
    """keel section in (y,z) about the axis: |dy| <= KR from the bed to the axis, half circle above."""
    rect = CrossSection.square((2 * KR, H)).translate((YA - KR, 0))
    circ = CrossSection.circle(KR, 64).translate((YA, H))
    return rect + circ


def along_x(cs_yz, x0, x1):
    """extrude a (y,z) section along x from x0 to x1."""
    m = Manifold.extrude(cs_yz, x1 - x0)            # section in xy-plane as (y,z), extruded along z
    # map (u=y, v=z, w=x) -> (x=w+x0, y=u, z=v)
    return m.transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])


def cone(x_face, sign, r, h, shift=0.0):
    """cone on the hinge axis, base at x_face, apex at x_face + sign*h (shift moves it along sign)."""
    c = Manifold.cylinder(h, r, 0.0, 64)
    if sign < 0:
        c = c.mirror((0, 0, 1))
    return c.transform([[0, 0, 1, x_face + sign * shift], [1, 0, 0, YA], [0, 1, 0, H]])


segs = []
x = -XS
for i in range(NSEG):
    segs.append((x, x + SEG_L, "B" if i % 2 == 0 else "L"))
    x += SEG_L + G

# ------------------------------------------------------------------ base
base = profiled_extrude(outer, H, bottom_chamfer=0.8, top_chamfer=0.4)
base = flutes(base, 0, H)
lip = Manifold.extrude(off(outer, -LIP_O) - off(outer, -LIP_I), LIP_H + 0.01).translate((0, 0, H - 0.01))
base = base + lip
# closing detent: two short ridges on the FRONT of the lip, 0.55 mm proud; the lid skirt's inner face
# passes 0.40 mm from the lip, so it rides 0.15 mm over each ridge when closed (a light friction catch).
# Underside rises 0.55 mm out over 0.7 mm height (38 deg from vertical) so it prints without support.
ry = -(W / 2 - LIP_O)
rid = CrossSection([[(0.0, H + 1.65), (-0.55, H + 1.15), (-0.55, H + 1.0), (0.0, H + 0.3)]])
for xc in (-10.0, 10.0):
    base = base + along_x(rid.translate((ry + 0.01, 0)), xc - 4.0, xc + 4.0)
base = base - Manifold.extrude(off(outer, -WALL), H + LIP_H + 2).translate((0, 0, FLOOR))
base_parts, lid_parts, socket_cuts = [], [], []
def keel(x0, x1, who):
    """keel of one segment: (y,z) knuckle section along x, trimmed by a plan-view outline whose
    back corners are rounded (r 1.6) and whose bed edge has the house 30-degree chamfer."""
    k = along_x(knuckle_yz(), x0, x1)
    rr = rounded_rect(x1 - x0, 2 * KR, 1.6).translate(((x0 + x1) / 2, YA))
    if who == "B":   # base keel: outer (closed back) side is +y; web side -y stays square
        plan = rr + CrossSection.square((x1 - x0, KR)).translate((x0, YA - KR))
    else:            # lid keel: print y = YA - KR is the closed back; web side +y stays square
        plan = rr + CrossSection.square((x1 - x0, KR)).translate((x0, YA))
    return k ^ profiled_extrude(plan, H + KR + 1.0, bottom_chamfer=0.8)

for (x0, x1, who) in segs:
    k = keel(x0, x1, who)
    if who == "B":
        web = box(x0, x1, W / 2 - 0.6, YA - KR + 0.01, 0, H)
        base_parts += [k, web]
    else:
        web = box(x0, x1, YA + KR - 0.01, 2 * YA - W / 2 + 0.6, 0, H)
        lid_parts += [k, web]
# cones: male on base faces that touch a lid segment, sockets in that lid segment
for i, (x0, x1, who) in enumerate(segs):
    if who != "B":
        continue
    if i + 1 < NSEG:        # lid segment on the +x side
        base_parts.append(cone(x1 - 0.01, +1, CONE_R + 0.01 * math.tan(CONE_B), CONE_H + 0.01))
        socket_cuts.append(cone(x1 - 0.01, +1, CONE_R + 0.01 * math.tan(CONE_B), CONE_H + 0.01,
                                shift=0.0).scale((1, 1, 1)))
    if i - 1 >= 0:
        base_parts.append(cone(x0 + 0.01, -1, CONE_R + 0.01 * math.tan(CONE_B), CONE_H + 0.01))
# socket = male cone grown by G normal to its surface: same angle, apex moved out by G/sin(b),
# base radius grown so it still covers the lid face.
socket_cuts = []
for i, (x0, x1, who) in enumerate(segs):
    if who != "B":
        continue
    d = G / math.sin(CONE_B)
    if i + 1 < NSEG:
        apex = x1 + CONE_H + d
        hh = apex - (x1 - 0.5)
        socket_cuts.append(cone(x1 - 0.5, +1, hh * math.tan(CONE_B), hh))
    if i - 1 >= 0:
        apex = x0 - CONE_H - d
        hh = (x0 + 0.5) - apex
        socket_cuts.append(cone(x0 + 0.5, -1, hh * math.tan(CONE_B), hh))
base = base + Manifold.batch_boolean(base_parts, OpType.Add)
base = brand_mark(base, cap=9.0, at=(0.0, -2.0))

# ------------------------------------------------------------------ lid (built in print coords)
YC = 2 * YA                       # lid centre y in print (closed centre 0 maps here)
lo = outer.translate((0, YC))
lid = profiled_extrude(lo, H, bottom_chamfer=1.0, top_chamfer=0.4)
lid = flutes(lid, 0, H, yc=YC, front_sign=+1)
lid = lid - Manifold.extrude(off(lo, -WALL), H + 2).translate((0, 0, FLOOR))
lid = lid - Manifold.extrude(off(lo, -SKIRT), REB_H + 1).translate((0, 0, H - REB_H))

# faceted gem relief on the lid ceiling (inside, faces up in print): octagonal crown frustum
def gem_relief(cx, cy, r0=11.5, r1=5.0, h=2.4, z0=FLOOR):
    oct0 = CrossSection.circle(r0, 8).rotate(22.5)
    pieces = []
    steps = int(round(h / 0.2))
    for s in range(steps):
        t = (s + 0.5) / steps
        rr = r0 + (r1 - r0) * t
        pieces.append(Manifold.extrude(CrossSection.circle(rr, 8).rotate(22.5), 0.2).translate((cx, cy, z0 + s * 0.2)))
    crown = Manifold.batch_boolean(pieces, OpType.Add)
    # eight crown ridges: thin raised spokes from table to girdle
    return crown
relief = gem_relief(0.0, YC)
# sun rays around the gem: 16 tapered spokes, 0.8 mm tall, 1.0 mm wide
rays = []
for k in range(16):
    a = k * 22.5 + 11.25
    sp = CrossSection.square((6.0, 1.0)).translate((13.5, -0.5)).rotate(a)
    rays.append(Manifold.extrude(sp, 0.8).translate((0, YC, FLOOR)))
relief = relief + Manifold.batch_boolean(rays, OpType.Add)
lid = lid + relief

# flush 2-colour inlay on the lid top (bed face in print): gem outline + double border.
# Drawn in CLOSED top-view coords (x right, y back), mapped to print by y -> YC - y? closed (x,y) -> print (x, 2YA - y)
def stroke(pts, w=1.0):
    from shapely.geometry import LineString
    from print_shapes import _shapely_to_cs
    g = LineString(pts).buffer(w / 2, cap_style=1, join_style=1)
    return _shapely_to_cs(g)

gem_pts_c = []
# gem icon in closed coords, centred at (0, 0), table at back (+y), point at front (-y)
cw, tw, ch, ph = 22.0, 11.0, 5.5, 14.0      # girdle width, table width, crown height, pavilion depth
gy = 3.0                                    # girdle line y
outline = [(-tw / 2, gy + ch), (tw / 2, gy + ch), (cw / 2, gy), (0.0, gy - ph), (-cw / 2, gy), (-tw / 2, gy + ch)]
lines = [outline,
         [(-cw / 2, gy), (cw / 2, gy)],
         [(-tw / 2, gy + ch), (-cw / 4, gy), (0.0, gy + ch), (cw / 4, gy), (tw / 2, gy + ch)],
         [(-cw / 4, gy), (0.0, gy - ph), (cw / 4, gy)]]
inl = None
for ln in lines:
    s = stroke(ln, 1.0)
    inl = s if inl is None else inl + s
border = off(outer, -3.4) - off(outer, -4.4)
inl = inl + border
# map closed (x,y) -> print (x, 2YA - y)
inl_p = inl.scale((1, -1)).translate((0, 2 * YA))
INL_D = 0.6
inlay = Manifold.extrude(inl_p, INL_D)
lid_body = lid - inlay
lid = lid_body + inlay        # one-colour lid includes the inlay volume

lid = lid + Manifold.batch_boolean(lid_parts, OpType.Add)
lid_body = lid_body + Manifold.batch_boolean(lid_parts, OpType.Add)
sock = Manifold.batch_boolean(socket_cuts, OpType.Add)
lid = lid - sock
lid_body = lid_body - sock
inlay = inlay - sock

def keep_largest(m):
    return max(m.decompose(), key=lambda p: p.volume())
base, lid, lid_body = keep_largest(base), keep_largest(lid), keep_largest(lid_body)

# ------------------------------------------------------------------ ring insert (separate part)
INS_H = 12.0
ins_o = off(outer, -(WALL + 0.4))
blk = profiled_extrude(ins_o, INS_H - 4.0, bottom_chamfer=0.6)
# two cushion rolls along x with a ring slot between (y in closed = print for the insert)
SLOT = 3.0
roll_r = 4.0
def roll_yz(y0, y1):
    w = y1 - y0
    rect = CrossSection.square((w, INS_H - 4.0)).translate((y0, 0))
    top = CrossSection.square((w - 2 * roll_r, roll_r)).translate((y0 + roll_r, INS_H - 4.0))
    c1 = CrossSection.circle(roll_r, 64).translate((y0 + roll_r, INS_H - 4.0))
    c2 = CrossSection.circle(roll_r, 64).translate((y1 - roll_r, INS_H - 4.0))
    return rect + top + c1 + c2
b = ins_o.bounds()
rolls = along_x(roll_yz(b[1], -SLOT / 2), b[0] - 1, b[2] + 1) + along_x(roll_yz(SLOT / 2, b[3]), b[0] - 1, b[2] + 1)
insert = (rolls ^ Manifold.extrude(ins_o, INS_H + 1)) + blk
insert = insert - box(b[0] - 2, b[2] + 2, -SLOT / 2, SLOT / 2, INS_H - 8.0, INS_H + 2)
insert = keep_largest(insert)
# place the insert beside the box on the plate
insert_p = insert.translate((W + 6.0, 0.0, 0.0))

save(base, OUT / "ring_box_base.stl")
save(lid, OUT / "ring_box_lid.stl")
save(lid_body, OUT / "ring_box_lid_body.stl")
save(inlay, OUT / "ring_box_lid_inlay.stl")
save(base + lid, OUT / "hinged_ring_box.stl")
save(insert_p, OUT / "ring_insert.stl")
save(base + lid + insert_p, OUT / "plate_one_colour.stl")
info = dict(H=H, YA=YA, SEG_L=SEG_L, segs=segs, cone_h=CONE_H,
            vol={n: round(m.volume(), 1) for n, m in (("base", base), ("lid", lid), ("lid_body", lid_body), ("inlay", inlay), ("insert", insert))},
            bbox={n: [round(v, 2) for v in m.bounding_box()] for n, m in (("base", base), ("lid", lid), ("insert", insert_p))})
json.dump(info, open(OUT / "build_info.json", "w"), indent=1)
print(json.dumps(info, indent=1))
