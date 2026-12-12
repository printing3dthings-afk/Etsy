#!/usr/bin/env python3
"""First test batch for the weekly model pipeline (2026-12-11).

Three original models, built with manifold3d so every mesh is watertight by
construction. All dimensions in mm. Print orientation is the orientation written.

  heart_box     Heart keepsake box, base + lift-off lid  (gift / Valentine's)
  soap_dish     Self-draining ripple soap dish           (bath / kitchen)
  dice_tray     Hex dice tray with dice parking lane     (tabletop gaming)

    python3 models.py OUTDIR
"""
import math
import sys
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, JoinType

SEG = 96  # circle resolution

# Brand mark (Scott, standing rule Dec 11): "OBC" engraved into the bed face,
# mirrored so it reads right when the part is flipped over.
MARK_FONT = "RussoOne-Regular.ttf"   # catalog min_cap_mm_print 3.0
MARK_DEPTH = 0.6


def brand_mark(base: Manifold, cap: float, at=(0.0, 0.0)) -> Manifold:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from print_shapes import text_section, fit, extrude
    word = fit(text_section("OBC", MARK_FONT, cap=cap)).scale((-1, 1)).translate(at)
    # Not print_shapes.deboss(): that cuts DOWN from a top face, so at z=0 it
    # removes only 0.01 mm. The bed face needs a cut going UP from the plate.
    return base - extrude(word, MARK_DEPTH + 0.01, -0.01)


def to_trimesh(m: Manifold) -> trimesh.Trimesh:
    mesh = m.to_mesh()
    return trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3],
                           faces=np.asarray(mesh.tri_verts), process=True)


def save(m: Manifold, path: Path):
    t = to_trimesh(m)
    assert t.is_watertight, f"{path.name} not watertight"
    t.export(path)
    return t


def off(cs: CrossSection, d: float) -> CrossSection:
    return cs.offset(d, JoinType.Round, quality=SEG)


def profiled_extrude(cs, h, bottom_chamfer=0.0, top_round=0.0, top_chamfer=0.0, step=0.2):
    """Extrude cs to height h with a 45-degree bottom chamfer (elephant-foot relief,
    prints because it widens upward) and an optional rounded or chamfered top edge,
    built as 0.2 mm slices so each step is one layer and invisible when printed."""
    parts = []
    z = 0.0
    while z < h - 1e-6:
        dz = min(step, h - z)
        zc = z + dz / 2
        inset = 0.0
        if bottom_chamfer and zc < bottom_chamfer:
            # 30 degrees from vertical, not 45: the slicer's support threshold is
            # 45 degrees and a 45-degree chamfer sits right on it.
            inset = max(inset, (bottom_chamfer - zc) * 0.58)
        if top_round and zc > h - top_round:
            u = zc - (h - top_round)
            inset = max(inset, top_round - math.sqrt(max(top_round ** 2 - u ** 2, 0)))
        if top_chamfer and zc > h - top_chamfer:
            inset = max(inset, zc - (h - top_chamfer))
        layer = off(cs, -inset) if inset > 1e-4 else cs
        parts.append(Manifold.extrude(layer, dz).translate((0, 0, z)))
        z += dz
    return Manifold.batch_boolean(parts, __import__("manifold3d").OpType.Add)


# ---------------------------------------------------------------- heart box
def heart_cs(s: float) -> CrossSection:
    """Classic heart: a square of side s turned 45 degrees, plus two circles of
    diameter s on its two upper edges. Point at -y."""
    sq = CrossSection.square((s, s), center=True).rotate(45)
    c = CrossSection.circle(s / 2, SEG)
    k = s / (2 * math.sqrt(2))
    h = sq + c.translate((-k, k)) + c.translate((k, k))
    b = h.bounds()  # (xmin, ymin, xmax, ymax)
    return h.translate((-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2))


HB = dict(s=52.0, base_h=38.0, wall=2.2, floor=2.0, lid_t=3.2, plug_h=5.0,
          plug_wall=1.8, clearance=0.30)


def heart_box():
    p = HB
    outer = heart_cs(p["s"])
    base = profiled_extrude(outer, p["base_h"], bottom_chamfer=0.6, top_round=0.0)
    cavity = Manifold.extrude(off(outer, -p["wall"]), p["base_h"]).translate((0, 0, p["floor"]))
    base = base - cavity
    base = brand_mark(base, cap=8.0)
    # Lid, printed TOP-DOWN: the visible top face lies on the bed, so its outer
    # edge gets a 1.0 mm 45-degree chamfer (widens upward = no overhang).
    lid = profiled_extrude(outer, p["lid_t"], bottom_chamfer=1.0)
    # Inner heart outline as a FLUSH two-colour inlay in the first 3 layers of the
    # visible face (AMS). A debossed groove on the bed face would need a ceiling
    # printed over air; a flush inlay needs nothing. One colour: the lid is plain.
    ring = off(outer, -7.0) - off(outer, -8.6)
    inlay = Manifold.extrude(ring, 0.6)
    plug_out = off(outer, -(p["wall"] + p["clearance"]))
    plug = Manifold.extrude(plug_out - off(plug_out, -p["plug_wall"]), p["plug_h"]).translate((0, 0, p["lid_t"]))
    lid = lid + plug
    w = outer.bounds()[2] - outer.bounds()[0]
    t = (w + 8, 0, 0)
    return {"heart_box_base": base,
            "heart_box_lid": lid.translate(t),                    # one-colour lid (what the gate slices)
            "heart_box_lid_body": (lid - inlay).translate(t),     # two-colour: body ...
            "heart_box_lid_inlay": inlay.translate(t)}            # ... + inlay in a 2nd AMS slot


# ---------------------------------------------------------------- soap dish
SD = dict(L=112.0, W=78.0, r=16.0, wall=2.4, h=22.0, floor_back=6.0, floor_front=3.0,
          rib_h=3.2, rib_w=1.8, rib_pitch=7.0, amp=2.2, spout_w=28.0, spout_len=12.0)


def rounded_rect(L, W, r):
    return off(CrossSection.square((L - 2 * r, W - 2 * r), center=True), r)


def soap_dish():
    p = SD
    outer = rounded_rect(p["L"], p["W"], p["r"])
    inner = off(outer, -p["wall"])
    body = profiled_extrude(outer, p["h"], bottom_chamfer=0.6, top_round=1.6)
    # sloped floor: water runs to the front (-y). Cut the cavity above a plane.
    ymin, ymax = -p["W"] / 2, p["W"] / 2
    fb, ff = p["floor_back"], p["floor_front"]
    big = 400.0
    # half-space above the floor plane, as a convex hull of 8 points
    def zf(y):
        return ff + (fb - ff) * (y - ymin) / (ymax - ymin)
    pts = []
    for y in (ymin - 20, ymax + 20):
        for x in (-big, big):
            pts += [(x, y, zf(y)), (x, y, 100.0)]
    above = Manifold.hull_points(pts)
    cavity = Manifold.extrude(inner, 100.0) ^ above
    body = body - cavity
    # wavy ribs running front-to-back, topped parallel to the floor
    ribs = []
    n = int((p["L"] - 2 * p["wall"] - 8) // p["rib_pitch"])
    x0 = -(n - 1) * p["rib_pitch"] / 2
    for i in range(n):
        xc = x0 + i * p["rib_pitch"]
        ys = np.linspace(ymin - 5, ymax + 5, 80)
        left = [(xc - p["rib_w"] / 2 + p["amp"] * math.sin(2 * math.pi * y / 26.0), y) for y in ys]
        right = [(xc + p["rib_w"] / 2 + p["amp"] * math.sin(2 * math.pi * y / 26.0), y) for y in ys[::-1]]
        ribs.append(CrossSection([left + right]))
    rib_cs = CrossSection.batch_boolean(ribs, __import__("manifold3d").OpType.Add) ^ off(inner, -3.0)
    pts2 = []
    for y in (ymin - 20, ymax + 20):
        for x in (-big, big):
            pts2 += [(x, y, zf(y) - 1.0), (x, y, zf(y) + p["rib_h"])]
    rib_band = Manifold.hull_points(pts2)
    body = body + (Manifold.extrude(rib_cs, 60.0) ^ rib_band)
    # front spout: open the front wall down to the floor, add a lip that
    # reaches past the counter edge. Lip is solid to the bed (no overhang).
    sw = p["spout_w"]
    notch = Manifold.cube((sw, p["wall"] * 4, 100.0)).translate((-sw / 2, ymin - p["wall"] * 2, ff))
    body = body - notch
    lip_cs = off(CrossSection.square((sw + 2 * p["wall"] - 4, p["spout_len"] + 4), center=True), 2.0)
    lip = profiled_extrude(lip_cs, ff + 2.2, bottom_chamfer=0.6).translate((0, ymin - p["spout_len"] / 2 + 1, 0))
    channel = Manifold.cube((sw, p["spout_len"] + 6, 10)).translate((-sw / 2, ymin - p["spout_len"] - 4, ff))
    body = body + (lip - channel)
    return {"soap_dish": body}


# ---------------------------------------------------------------- dice tray
DT = dict(af=150.0, h=24.0, wall=3.0, floor=2.4, fillet=6.0, lane=34.0, div_h=12.0, div_w=2.0,
          hex_cell=11.0, hex_gap=2.2, emboss=0.8)


def hexagon(af):
    r = af / math.sqrt(3)  # circumradius from across-flats
    return CrossSection([[(r * math.cos(math.radians(60 * i)), r * math.sin(math.radians(60 * i))) for i in range(6)]])


def dice_tray():
    p = DT
    outer = hexagon(p["af"])
    body = profiled_extrude(outer, p["h"], bottom_chamfer=0.8, top_chamfer=1.2)
    inner = off(hexagon(p["af"] - 2 * p["wall"]), 0)
    # cavity with a rounded floor edge (dice roll up the fillet instead of hitting a corner)
    f = p["fillet"]
    slices = []
    z = p["floor"]
    while z < p["h"] + 1:
        u = z - p["floor"]
        inset = f - math.sqrt(max(f * f - (f - u) ** 2, 0)) if u < f else 0.0
        slices.append(Manifold.extrude(off(inner, -inset) if inset > 1e-4 else inner, 0.2).translate((0, 0, z)))
        z += 0.2
    cavity = Manifold.batch_boolean(slices, __import__("manifold3d").OpType.Add)
    body = body - cavity
    # dice parking lane: a low divider parallel to the flat side at -y
    af_in = p["af"] - 2 * p["wall"]
    y_div = -af_in / 2 + p["lane"]
    div_cs = CrossSection.square((p["af"], p["div_w"]), center=True).translate((0, y_div)) ^ off(inner, -0.01)
    div = profiled_extrude(div_cs, p["div_h"], top_round=p["div_w"] / 2 - 0.05)
    body = body + div.translate((0, 0, 0))
    # embossed "crystal" texture on the six outer faces: tall hex cells whose
    # slanted edges run 60 degrees from horizontal, so every underside is a
    # 30-degree-from-vertical overhang (a regular hex has 30-degree undersides
    # and needed supports: first slice of this tray showed 53k support moves).
    cells = []
    face_w = p["af"] / math.sqrt(3)
    c = p["hex_cell"]
    pitch_x = c * 0.72 + p["hex_gap"]
    rows = []
    zlo, zhi = 6.5, 17.5          # one band of cells, centred on the wall
    zr = zlo + c / 2
    row = 0
    while zr + c / 2 <= zhi:
        rows.append((zr, row))
        zr += c - (c * 0.72 / 2) * math.tan(math.radians(60)) + p["hex_gap"]
        row += 1
    cw = c * 0.72                       # cell width
    tip = (cw / 2) * math.tan(math.radians(60))
    cell2d = CrossSection([[(0, -c / 2), (cw / 2, -c / 2 + tip), (cw / 2, c / 2 - tip),
                            (0, c / 2), (-cw / 2, c / 2 - tip), (-cw / 2, -c / 2 + tip)]])
    for zr, row in rows:
        shift = (pitch_x / 2) if row % 2 else 0.0
        k = int((face_w - 2 * c) // pitch_x)
        for j in range(-k // 2, k // 2 + 1):
            x = j * pitch_x + shift
            if abs(x) + c / 2 > face_w / 2 - c * 0.7:
                continue
            # cell in the XZ plane, extruded outward along -y
            # The raised face is shifted 1.2 mm up from the cell's footprint, so the
            # underside ramps out of the wall (~56 degrees) instead of starting as a
            # 0.8 mm ledge over air at the cell's bottom tip.
            foot = Manifold.extrude(cell2d, 0.5).rotate((90, 0, 0)).translate((x, -p["af"] / 2 + 0.5, zr))
            face = Manifold.extrude(cell2d, 0.01).rotate((90, 0, 0)).translate((x, -p["af"] / 2 - p["emboss"] + 0.01, zr + 1.2))
            m = Manifold.batch_hull([foot, face])
            cells.append(m)
    face = Manifold.batch_boolean(cells, __import__("manifold3d").OpType.Add)
    tex = Manifold.batch_boolean([face.rotate((0, 0, 60 * i)) for i in range(6)], __import__("manifold3d").OpType.Add)
    body = body + tex
    body = brand_mark(body, cap=12.0)
    return {"dice_tray": body}


BUILDERS = {"heart_box": heart_box, "soap_dish": soap_dish, "dice_tray": dice_tray}

if __name__ == "__main__":
    out = Path(sys.argv[1])
    only = sys.argv[2:] or list(BUILDERS)
    for name in only:
        d = out / name
        d.mkdir(parents=True, exist_ok=True)
        for part, m in BUILDERS[name]().items():
            t = save(m, d / f"{part}.stl")
            print(f"{part}: {t.extents.round(1).tolist()} mm, {t.volume/1000:.1f} cm3, watertight={t.is_watertight}")
