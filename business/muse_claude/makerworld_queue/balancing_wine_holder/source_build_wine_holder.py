#!/usr/bin/env python3
"""Balancing Wine Bottle Holder (Dec 19 second batch, UNIQUE).

One flat board printed face-down: the face the bottle sits over (the FRONT when standing) is on the bed
and carries a flush 2-colour grape-vine inlay; a grape cluster is cut through. The foot end is cut so
the board stands at ALPHA from the table. Print coords: x = u along the board (foot at x ~ 0),
y = w across, z = through the thickness; z = 0 is the front (bottle-side) face.
"""
import json, math, sys
from pathlib import Path
import numpy as np
TOOLS = Path("/home/claude/etsy/business/muse_claude/model_pipeline/tools")
sys.path.insert(0, str(TOOLS)); sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifold3d import CrossSection, Manifold, OpType
from models import brand_mark, save, off, profiled_extrude, MARK_FONT
from print_shapes import _shapely_to_cs, text_section, fit, extrude
from shapely.geometry import LineString, Polygon, Point
from shapely.ops import unary_union
from shapely import affinity
import bottle

OUT = Path(__file__).resolve().parent / "out"; OUT.mkdir(exist_ok=True)
ALPHA = math.radians(45.0)      # board angle from the table
T = 15.0                        # thickness
NECK_D = 30.0                   # neck width (Cary)
BETA = math.radians(8.0)        # target bottle angle above horizontal (base end up)
PHI = math.pi / 2 - ALPHA - BETA
D = NECK_D / math.cos(PHI) + T * math.tan(PHI)       # hole that jams the neck at BETA
C0 = 140.0                      # nominal hole-to-bottle-CG distance along the bottle (mm)
TIP = 24.0                      # board beyond the hole edge
PLA = 1.24

def board_outline(S):
    LB = S + D / 2 + TIP
    us = np.linspace(-T, LB, 400)
    def hw(u):     # half width
        foot, waist, head = 46.0, 31.0, D / 2 + 15.0
        uw = 0.42 * S
        if u <= uw:
            k = 0.5 * (1 - math.cos(math.pi * max(u, 0) / uw))
            return foot + (waist - foot) * k
        if u <= S:
            k = 0.5 * (1 - math.cos(math.pi * (u - uw) / (S - uw)))
            return waist + (head - waist) * k
        # round the tip: half circle of radius head about (S, 0) beyond the hole
        dx = u - S
        R2 = head
        return math.sqrt(max(R2 ** 2 - (dx * R2 / (LB - S)) ** 2, 0.0)) if dx < (LB - S) else 0.0
    up = [(u, hw(u)) for u in us]
    lo = [(u, -hw(u)) for u in us[::-1]]
    return Polygon(up + lo).buffer(0), LB

def stroke(line, w):
    return LineString(line).buffer(w / 2, cap_style=1, join_style=1)

def leaf(cx, cy, ang, L=21.0, W=13.5):
    """grape leaf: filled three-lobed shape with the midrib and two side veins left open (body colour)."""
    t = np.linspace(0, 2 * math.pi, 120)
    r = 1.0 + 0.18 * np.cos(3 * t)            # three lobes
    pts = [((L / 2) * r[i] * math.cos(t[i]), (W / 2) * r[i] * math.sin(t[i])) for i in range(len(t))]
    poly = Polygon(pts)
    veins = unary_union([stroke([(-L / 2 * 0.72, 0), (L / 2 * 0.72, 0)], 0.9),
                         stroke([(-L * 0.12, 0), (L * 0.16, W * 0.30)], 0.9),
                         stroke([(-L * 0.12, 0), (L * 0.16, -W * 0.30)], 0.9),
                         stroke([(L * 0.12, 0), (L * 0.32, W * 0.22)], 0.9),
                         stroke([(L * 0.12, 0), (L * 0.32, -W * 0.22)], 0.9)])
    g = poly.difference(veins)
    g = affinity.rotate(g, ang, origin=(0, 0))
    return affinity.translate(g, cx, cy)

def tendril(cx, cy, r0=4.5, turns=1.4, sign=1, w=1.0):
    th = np.linspace(0, turns * 2 * math.pi, 80)
    r = r0 * (1 - th / (turns * 2 * math.pi) * 0.75)
    pts = [(cx + r[i] * math.cos(sign * th[i]), cy + r[i] * math.sin(sign * th[i])) for i in range(len(th))]
    return stroke(pts, w)

def design(S):
    outline, LB = board_outline(S)
    hole = Point(S, 0).buffer(D / 2, 128)
    # grape cluster: through holes, hanging below the vine, in the lower-middle of the board
    gx0, gy0 = 0.30 * S, -2.0
    grapes = []
    rows = [(0, [-3, -1, 1, 3]), (1, [-2, 0, 2]), (2, [-1, 1]), (3, [0])]
    for k, cols in rows:
        for c in cols:
            grapes.append(Point(gx0 + k * 7.6 - 6, gy0 + c * 4.4).buffer(3.4, 48))
    grape_cut = unary_union(grapes)
    # vine stem: gentle S-curve from near the foot to just below the hole, offset to +w
    us = np.linspace(10.0, S - D / 2 - 9.0, 120)
    stem = [(u, 14.0 * math.sin((u - 10.0) / (S - D / 2 - 19.0) * 1.6 * math.pi) * (0.6 + 0.4 * (u / S))) for u in us]
    vine = [stroke(stem, 1.4)]
    # leaves along the stem, alternating sides, sized to the local board width
    for frac, side in ((0.10, 1), (0.50, -1), (0.66, 1), (0.82, -1), (0.97, 1)):
        u = 10.0 + frac * (S - D / 2 - 19.0)
        y = 14.0 * math.sin((u - 10.0) / (S - D / 2 - 19.0) * 1.6 * math.pi) * (0.6 + 0.4 * (u / S))
        cx, cy = u + 5.0, y + side * 12.5
        vine.append(leaf(cx, cy, side * 55.0))
        vine.append(stroke([(u, y), (cx - 4.0, cy - side * 4.0)], 1.0))
    vine.append(tendril(0.38 * S, 16.0, sign=1))
    vine.append(tendril(0.62 * S + 6, -15.0, sign=-1))
    # cluster stem from the vine down to the grapes
    vine.append(stroke([(gx0 - 9, 14.0 * math.sin(((gx0 - 9) - 10.0) / (S - D / 2 - 19.0) * 1.6 * math.pi) * (0.6 + 0.4 * ((gx0 - 9) / S))), (gx0 - 7.5, gy0 + 6)], 1.2))
    # border line inset from the outline, broken around the hole and the grapes
    border = outline.buffer(-4.0).exterior.buffer(0.55)
    inl = unary_union(vine + [border])
    keep_out = unary_union([hole.buffer(3.0), grape_cut.buffer(1.8), outline.buffer(-1.8).exterior.buffer(1.8)])
    inl = inl.difference(keep_out).intersection(outline.buffer(-2.0))
    return outline, LB, hole, grape_cut, inl

def foot_cut_keep(LB):
    """keep x >= (z - T/2) * cot(ALPHA): the face that stands on the table (upward-facing in print)."""
    # half-space as a big box rotated about y
    big = Manifold.cube((800, 400, 800), center=True).translate((400, 0, 0))     # x >= 0
    c, s = math.cos(ALPHA), math.sin(ALPHA)
    # plane through (0, *, T/2) with normal (sin a, 0, -cos a) pointing into the kept side
    ang = 90.0 - math.degrees(ALPHA)         # rotate the x>=0 half-space about y
    return big.rotate((0, ang, 0)).translate((0, 0, T / 2))

def build(S, write=False):
    outline, LB, hole, grape_cut, inl = design(S)
    body_cs = _shapely_to_cs(outline.difference(hole).difference(grape_cut).simplify(0.03))
    body = profiled_extrude(body_cs, T, bottom_chamfer=0.8, top_chamfer=1.2)
    body = body ^ foot_cut_keep(LB)
    # felt-pad recess in the foot face: 0.8 mm deep, walls vertical in print (no overhang)
    c, s = math.cos(ALPHA), math.sin(ALPHA)
    n = np.array([-s, 0.0, c])          # outward normal of the foot face (points up-back in print)
    face_pt = np.array([0.0, 0.0, T / 2])
    slab = Manifold.cube((800, 400, 0.8), center=True).translate((0, 0, -0.4))   # z in [-0.8, 0]
    slab = slab.rotate((0, math.degrees(ALPHA) - 90.0 + 180.0, 0))
    # place: we want the region between the face plane and 0.8 mm inside it
    # build it directly as keep(face) minus keep(face shifted inward by 0.8)
    kept = foot_cut_keep(LB)
    inner = kept.translate((float(0.8 * s), 0.0, float(-0.8 * c)))   # shift into the board along -n
    skin = kept - inner                                               # 0.8 mm slab under the face
    # lateral bounds: a vertical prism inset 4 mm from the foot face edges in plan
    x_lo, x_hi = -T / 2 * (c / s) - 1, T / 2 * (c / s) + 1
    prism = Manifold.extrude(CrossSection.square((x_hi - x_lo + 2 * T, 2 * (46.0 - 5.0))).translate((x_lo - T, -(46.0 - 5.0))), T)
    # restrict the recess to the middle of the face's height: z from 3.0 to T - 3.0
    xa, xb = (3.0 - T / 2) * c / s, (T - 3.0 - T / 2) * c / s       # face x at z = 3 and z = T - 3
    xband = Manifold.cube((xb - xa, 400, 800)).translate((xa, -200, -400))
    recess = skin ^ prism ^ xband
    body = body - recess
    # flush inlay on the bed face
    inl_cs = _shapely_to_cs(inl.simplify(0.03))
    inlay = Manifold.extrude(inl_cs, 0.6) ^ body
    body_only = body - inlay
    # brand mark on the bed face, beyond the hole toward the tip, text across the width
    mark_at = (S + D / 2 + TIP * 0.48, 0.0)
    word = fit(text_section("OBC", MARK_FONT, cap=6.0)).rotate(90).translate(mark_at)
    mark = extrude(word, 0.61, -0.01)
    body_one = (body - mark)
    body_only = body_only - mark
    # top chamfer on the hole (top side only; widens upward, no overhang)
    hc = Manifold.cylinder(1.0, D / 2, D / 2 + 1.0, 128).translate((S, 0, T - 1.0))
    body_one = body_one - hc; body_only = body_only - hc
    keep = lambda m: max(m.decompose(), key=lambda p: p.volume())
    body_one, body_only = keep(body_one), keep(body_only)
    if write:
        save(body_one, OUT / "balancing_wine_holder.stl")
        save(body_only, OUT / "wine_holder_body.stl")
        save(inlay, OUT / "wine_holder_inlay.stl")
    return body_one, inlay, body_only, LB

def standing_xy(u, v):
    """board coords (u along, v normal toward the bottle side, from the centre plane) -> side view."""
    return (u * math.cos(ALPHA) - v * math.sin(ALPHA), u * math.sin(ALPHA) + v * math.cos(ALPHA))

def holder_cg(m):
    """centroid of the solid, mapped to the standing side view (uniform density)."""
    mesh = m.to_mesh(); V = np.asarray(mesh.vert_properties)[:, :3]; F = np.asarray(mesh.tri_verts)
    import trimesh
    t = trimesh.Trimesh(V, F, process=False)
    cx, cy, cz = t.center_mass
    v = (T / 2 - cz)       # z = 0 is the front face (v = +T/2)
    return standing_xy(cx, v), t.volume

def balance(S, m_h_g, cg_h, c):
    b = bottle.bottle_cg(); M = b["mass_g"]
    hx, hy = standing_xy(S, 0.0)
    bx = hx - c * math.cos(BETA)
    x = (M * bx + m_h_g * cg_h[0]) / (M + m_h_g)
    return x, b

if __name__ == "__main__":
    b = bottle.bottle_cg()
    F = T / math.sin(ALPHA)
    # solve S for the nominal C0 with the holder's own mass (iterate)
    S = 180.0
    for it in range(6):
        m1, inl, mb, LB = build(S)
        cg, vol = holder_cg(m1)
        m_h = vol / 1000.0 * PLA * 0.45        # rough printed mass; checked against the slicer later
        # want combined x = 0 at c = C0
        M = b["mass_g"]
        S_new = (C0 * math.cos(BETA) - (m_h / M) * cg[0]) / math.cos(ALPHA)
        if abs(S_new - S) < 0.2:
            S = S_new; break
        S = S_new
    m1, inl, mb, LB = build(S, write=True)
    cg, vol = holder_cg(m1)
    info = dict(alpha_deg=math.degrees(ALPHA), T=T, hole_D=round(D, 2), beta_deg=math.degrees(BETA), phi_deg=round(math.degrees(PHI), 2),
                S=round(S, 2), LB=round(LB, 2), foot_len_mm=round(F, 2), holder_vol_cm3=round(vol / 1000, 2),
                holder_cg_side=[round(v, 2) for v in cg], bottle=b,
                bbox=[round(v, 2) for v in m1.bounding_box()])
    json.dump(info, open(OUT / "build_info.json", "w"), indent=1, default=float)
    print(json.dumps(info, indent=1, default=float))
