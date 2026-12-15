#!/usr/bin/env python3
"""Weekly new models, run of 2026-12-14 (Monday): originals built in two batches.

  click_counter   MECHANICAL  print-in-place 0-99 tally counter: two thumb wheels,
                              each held in a V socket, each with a sprung finger
                              that clicks at every digit
  (more builders are added below as each one is designed)

Every shape is built with manifold3d (watertight by construction). mm throughout.
Files are written in PRINT orientation.

    python3 models_wk3.py OUTDIR [names...]
"""
import math
import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold, OpType

sys.path.insert(0, str(Path(__file__).resolve().parent))
import models  # noqa: E402
from manifold3d import JoinType  # noqa: E402
from models import SEG, brand_mark, save, profiled_extrude  # noqa: E402


def off(cs: CrossSection, d: float) -> CrossSection:
    """Round offset. manifold3d renamed this argument (quality -> circular_segments) between
    versions, and tools/models.py was written for the older name; try both."""
    try:
        return cs.offset(d, JoinType.Round, circular_segments=SEG)
    except TypeError:
        return cs.offset(d, JoinType.Round, quality=SEG)


models.off = off        # profiled_extrude() and friends pick up the tolerant version


def poly(pts):
    return CrossSection([list(map(tuple, pts))])


def revolve(pts, segs=180):
    return Manifold.revolve(poly(pts), segs)


def rect(x0, y0, x1, y1, r=0.0):
    cs = CrossSection.square((x1 - x0 - 2 * r, y1 - y0 - 2 * r)).translate((x0 + r, y0 + r))
    return off(cs, r) if r > 0 else cs


def add(parts):
    return Manifold.batch_boolean(list(parts), OpType.Add)


def cs_add(parts):
    return CrossSection.batch_boolean(list(parts), OpType.Add)


# ------------------------------------------------------------ click counter
CC = dict(H=6.0,            # base thickness = height of the V bearing
          Rw=17.0,          # wheel radius at mid height (its widest)
          dv=1.5,           # how much narrower the wheel is at top and bottom
          g=0.45,           # radial gap wheel-socket (0.40 mm measured square to the face)
          cx=19.5,          # wheel centres at x = -cx and +cx
          half_l=41.0, half_w=24.0, corner=10.0,
          rim_h=2.5, rim_r=15.2, knurls=40, knurl_d=0.6,
          digit_w=3.0, digit_h=4.8, stroke=0.9, digit_r=11.7, relief=0.6,
          groove_r=2.4, groove_c=17.6,      # 10 detent grooves, floor at r 15.2 (1.8 mm deep at mid height)
          nub_r=1.5, finger_y=18.6, finger_t=1.4, finger_L=15.0, slot_out=2.0)

SEGMENTS = {0: "abcdef", 1: "bc", 2: "abged", 3: "abgcd", 4: "fgbc",
            5: "afgcd", 6: "afgedc", 7: "abc", 8: "abcdefg", 9: "abcdfg"}


def seven_seg(d, w, h, s):
    """One digit as a seven-segment figure drawn in code (no font needed)."""
    x0, x1, y0, y1 = -w / 2, w / 2, -h / 2, h / 2
    seg = {"a": rect(x0, y1 - s, x1, y1), "g": rect(x0, -s / 2, x1, s / 2), "d": rect(x0, y0, x1, y0 + s),
           "f": rect(x0, 0, x0 + s, y1), "b": rect(x1 - s, 0, x1, y1),
           "e": rect(x0, y0, x0 + s, 0), "c": rect(x1 - s, y0, x1, 0)}
    return cs_add([seg[k] for k in SEGMENTS[d]])


def click_counter():
    p = CC
    H, Rw, dv, g, cx = p["H"], p["Rw"], p["dv"], p["g"], p["cx"]
    r_end = Rw - dv                      # wheel radius at z = 0 and z = H (before the bed chamfer)
    r06 = Rw - dv * (H / 2 - 0.6) / (H / 2)

    # ---- wheel: double-cone rim (26.6 deg from vertical), knurled rim above the base, digits on top
    body = revolve([(0, 0), (r_end - 0.35, 0), (r06, 0.6), (Rw, H / 2), (r_end, H), (0, H)])
    n = p["knurls"]
    star = poly([((p["rim_r"] - (p["knurl_d"] if i % 2 else 0.0)) * math.cos(math.pi * i / n),
                  (p["rim_r"] - (p["knurl_d"] if i % 2 else 0.0)) * math.sin(math.pi * i / n))
                 for i in range(2 * n)])
    rim = profiled_extrude(star, p["rim_h"], top_chamfer=0.4).translate((0, 0, H))
    ztop = H + p["rim_h"]
    dish = revolve([(0, ztop - 1.0), (5.5, ztop + 0.01), (0, ztop + 0.01)])      # thumb dimple
    ring = Manifold.extrude(CrossSection.circle(8.3, SEG) - CrossSection.circle(7.4, SEG), 0.4).translate((0, 0, ztop))
    grooves = add([Manifold.cylinder(H + 1, p["groove_r"], p["groove_r"], 48)
                   .translate((p["groove_c"] * math.cos(math.radians(90 + 36 * k)),
                               p["groove_c"] * math.sin(math.radians(90 + 36 * k)), -1)) for k in range(10)])
    wheel_plain = body + rim - dish + ring - grooves

    def digits(read_at_deg):
        out = []
        for k in range(10):
            d = seven_seg(k, p["digit_w"], p["digit_h"], p["stroke"])
            # upright (up = +y) when it sits at the reading position, then stepped round the wheel
            if read_at_deg == 0:
                d = d.translate((p["digit_r"], 0))
            else:
                d = d.translate((-p["digit_r"], 0))
            out.append(d.rotate(36 * k))
        return Manifold.extrude(cs_add(out), p["relief"]).translate((0, 0, ztop))

    wheel_l, dig_l = wheel_plain.translate((-cx, 0, 0)), digits(0).translate((-cx, 0, 0))
    wheel_r, dig_r = wheel_plain.translate((cx, 0, 0)), digits(180).translate((cx, 0, 0))

    # ---- base: plate, two V sockets, two sprung fingers, lanyard lug, reading arrows
    outline = rect(-p["half_l"], -p["half_w"], p["half_l"], p["half_w"], p["corner"])
    lug = CrossSection.circle(6.0, SEG).translate((-p["half_l"] - 3.0, 0))
    plate = profiled_extrude(outline + lug, H, bottom_chamfer=0.5, top_chamfer=0.8)
    plate = plate - Manifold.cylinder(H + 2, 2.6, 2.6, 48).translate((-p["half_l"] - 4.0, 0, -1))
    rs = lambda r: r + g
    socket = revolve([(0, -0.1), (rs(r_end) + 0.35, -0.1), (rs(r_end) + 0.35, 0), (rs(r06), 0.6),
                      (rs(Rw), H / 2), (rs(r_end), H), (rs(r_end), H + 0.1), (0, H + 0.1)])
    base = plate
    nubs = []
    for sx in (-1, 1):
        base = base - socket.translate((sx * cx, 0, 0))
        # finger: a beam 1.4 mm thick, fixed at its outer end, free at its inner end, nub facing the wheel
        yi = p["finger_y"]                        # inner face of the finger
        yo = yi + p["finger_t"]                   # 20.0: outer face
        L = p["finger_L"]
        cuts = [rect(-L, yi - 0.8, -5.0, yi, 0.39),            # inner slot
                rect(-5.4, 14.0, 3.3, yi, 0.0),                 # window where the nub meets the wheel
                rect(2.5, yi - 0.1, 3.3, yo + p["slot_out"], 0.0),        # free end
                rect(-L, yo, 3.3, yo + p["slot_out"], 0.5)]               # outer slot, room for the finger to move
        cut2d = cs_add(cuts)
        if sx > 0:
            cut2d = cut2d.mirror((1, 0))
        base = base - Manifold.extrude(cut2d.translate((sx * cx, 0)), H + 2).translate((0, 0, -1))
        tip_r = p["groove_c"] - p["groove_r"] + g      # groove floor + gap: the nub rests clear of the wheel
        ny = tip_r + p["nub_r"]
        nub2d = CrossSection.circle(p["nub_r"], 48).translate((0, ny)) + rect(-p["nub_r"], ny, p["nub_r"], yi + 0.2)
        nubs.append(Manifold.extrude(nub2d.translate((sx * cx, 0)), H))
    base = base + add(nubs)
    # a low bezel round each socket (cut away over the finger window, so nothing bridges air)
    bez2d = CrossSection.circle(18.0, SEG) - CrossSection.circle(rs(r_end) + 0.05, SEG)
    for sx in (-1, 1):
        win = cs_add([rect(-p["finger_L"], p["finger_y"] - 0.9, 3.3, 23.0), rect(-5.4, 14.0, 3.3, 19.0)])
        if sx > 0:
            win = win.mirror((1, 0))
        base = base + profiled_extrude((bez2d - win).translate((sx * cx, 0)), 1.2, top_chamfer=0.5).translate((0, 0, H))
    # reading arrows on the bridge between the wheels, as tall as the wheel tops
    tri = poly([(0, -3.6), (2.6, 0), (-2.6, 0)])
    arrows = add([profiled_extrude(tri.translate((0, 9.0)), p["rim_h"], top_chamfer=0.3),
                  profiled_extrude(tri.rotate(180).translate((0, -9.0)), p["rim_h"], top_chamfer=0.3)]).translate((0, 0, H))
    base = base + arrows
    base = brand_mark(base, cap=3.4, at=(0.0, -19.6))

    wheels = wheel_l + wheel_r
    digs = dig_l + dig_r
    return {"click_counter": base + wheels + digs,          # what prints: 3 bodies, in place
            "click_counter_base": base,                     # the three files below are for colour renders
            "click_counter_wheels": wheels,
            "click_counter_digits": digs}


# ------------------------------------------------------------ knit yarn bowl
YB = dict(H=72.0, R0=51.0, Rb=55.0, Rt=51.0, zb=28.0,     # foot, belly and rim radius; belly height
          wall=2.0, floor=4.0, fillet=8.0,
          cols=50, pts_per_col=12, dz=0.5,
          hem_top=8.0, knit_z0=9.0, row=5.0, rows=11, v_h=5.5, bar_w=1.5, bar_h=0.95,
          rim_h=8.0, rim_bulge=1.4,
          slot_w=7.0, slot_angle=60.0)


def _to_manifold(verts, faces) -> Manifold:
    from manifold3d import Mesh
    return Manifold(Mesh(vert_properties=np.asarray(verts, dtype=np.float32),
                         tri_verts=np.asarray(faces, dtype=np.uint32)))


def yarn_bowl():
    p = YB
    H, N = p["H"], p["cols"]
    M = N * p["pts_per_col"]
    zs = np.arange(0.0, H + 1e-6, p["dz"])
    th = np.linspace(0, 2 * math.pi, M, endpoint=False)

    def R(z):                      # plain body: foot -> belly -> rim, never more than 28 deg off vertical
        z = np.asarray(z, dtype=float)
        up = p["R0"] + (p["Rb"] - p["R0"]) * np.sin(np.clip(z / p["zb"], 0, 1) * math.pi / 2)
        dn = p["Rb"] - (p["Rb"] - p["Rt"]) * (1 - np.cos(np.clip((z - p["zb"]) / (H - p["zb"]), 0, 1) * math.pi / 2))
        return np.where(z < p["zb"], up, dn)

    # where the yarn slot and the two needle holes will be cut: the knit stops short of them, so no
    # stitch is left hanging over an opening (the first slice put supports under every cut stitch)
    ang = math.radians(p["slot_angle"])
    Rm = p["Rb"]
    zA, zB, zC = H - 2.0, 46.0, 25.0
    sB = (zA - zB) / math.tan(ang)
    sC = sB - (zB - zC) / math.tan(ang)
    path = [(0.0, H + 6.0), (0.0, zA)]
    path += [(sB * i / 8, zA + (zB - zA) * i / 8) for i in range(1, 9)]
    path += [(sB + (sC - sB) * i / 8, zB + (zC - zB) * i / 8) for i in range(1, 9)]
    hole_deg, hole_z = (125.0, 235.0), 40.0
    keep_clear = [(path[i], path[i + 1], p["slot_w"] / 2) for i in range(len(path) - 1)]
    keep_clear += [((math.radians(d if d < 180 else d - 360) * Rm, hole_z), (math.radians(d if d < 180 else d - 360) * Rm, hole_z + 6.5), 4.5)
                   for d in hole_deg]
    s_all = np.where(th > math.pi, th - 2 * math.pi, th) * Rm

    def mask(z):
        m = np.ones(M)
        for (s0, z0), (s1, z1), rad in keep_clear:
            ds, dzz = s1 - s0, z1 - z0
            tt = np.clip(((s_all - s0) * ds + (z - z0) * dzz) / (ds * ds + dzz * dzz), 0, 1)
            dist = np.hypot(s_all - (s0 + tt * ds), z - (z0 + tt * dzz))
            m = np.minimum(m, np.clip((dist - rad - 1.6) / 2.4, 0, 1))
        return m

    bump = lambda d, w: 0.5 * (1 + np.cos(math.pi * np.clip(d / w, 0, 1)))     # soft-edged rib section
    col = th / (2 * math.pi / N)
    u = col - np.floor(col) - 0.5                     # -0.5 .. 0.5 across one knit column
    rows = []
    for z in zs:
        r0 = float(R(z))
        px = 2 * math.pi * r0 / N
        rel = np.zeros(M)
        if 0.6 <= z <= p["hem_top"]:                  # ribbed hem: one upright rib per column
            ramp = min(1.0, (z - 0.6) / 2.4, (p["hem_top"] - z) / 1.0)
            rel = np.maximum(rel, p["bar_h"] * ramp * bump(np.abs(u) * px, 1.7))
        for k in range(p["rows"]):                    # stocking stitch: a V per column, row after row
            za = p["knit_z0"] + k * p["row"]
            t_ = (z - za) / p["v_h"]
            if not 0 <= t_ <= 1:
                continue
            fade = min(1.0, (z - za) / 2.6, (za + p["v_h"] - z) / 0.8 + 0.2)   # grows out of the wall, no ledge
            cosang = math.cos(math.atan2(0.40 * px, p["v_h"]))
            for sgn in (-1, 1):
                d = np.abs(u - sgn * 0.40 * t_) * px * cosang
                rel = np.maximum(rel, p["bar_h"] * fade * bump(d, p["bar_w"]))
        rel = rel * mask(z)
        if z > H - p["rim_h"]:                        # rolled rim
            rel = rel + p["rim_bulge"] * math.sin(math.pi * (z - (H - p["rim_h"])) / p["rim_h"]) ** 2
        if z < 0.6:                                   # foot chamfer, 30 deg
            rel = rel - (0.6 - z) * 0.58
        rows.append(r0 + rel)
    rr = np.array(rows)                               # (rows, M)
    J = len(zs)
    verts = [(0.0, 0.0, 0.0)]
    for j in range(J):
        verts += list(zip(rr[j] * np.cos(th), rr[j] * np.sin(th), np.full(M, zs[j])))
    verts.append((0.0, 0.0, float(zs[-1])))
    top_c = len(verts) - 1
    faces = []
    ring = lambda j, i: 1 + j * M + (i % M)
    for i in range(M):
        faces.append((0, ring(0, i + 1), ring(0, i)))
        faces.append((top_c, ring(J - 1, i), ring(J - 1, i + 1)))
        for j in range(J - 1):
            a, b, c, d = ring(j, i), ring(j, i + 1), ring(j + 1, i + 1), ring(j + 1, i)
            faces += [(a, b, c), (a, c, d)]
    solid = _to_manifold(verts, faces)

    # cavity: smooth revolve with a rounded floor edge so the ball turns freely
    f, fl, w = p["fillet"], p["floor"], p["wall"]
    prof = [(0.0, fl)]
    for z in np.arange(fl, H + 0.51, 0.5):
        uu = z - fl
        inset = f - math.sqrt(max(f * f - (f - uu) ** 2, 0)) if uu < f else 0.0
        flare = max(0.0, (z - (H - 1.2))) * 0.6                  # eased inner rim edge
        prof.append((float(R(min(z, H))) - w - inset + flare, float(z)))
    prof.append((float(R(H)) - w + 1.2, H + 1.0))
    prof.append((0.0, H + 1.0))
    body = solid - revolve(prof, 240)

    # zig-zag yarn slot: both runs lie 30 deg from vertical, so every edge prints without supports
    def cutter(s, z, r):
        c = Manifold.cylinder(30.0, r, r, 32).rotate((0, 90, 0)).translate((Rm - 15.0, 0, z))
        return c.rotate((0, 0, math.degrees(s / Rm)))
    cyl = [cutter(s, z, p["slot_w"] / 2) for s, z in path]
    slot = add([Manifold.batch_hull([cyl[i], cyl[i + 1]]) for i in range(len(cyl) - 1)])
    mouth = cutter(0.0, H + 2.5, 7.5)                 # blunt the slot's corners at the rim
    body = body - slot - mouth

    # two needle holes with pointed tops (a round hole in a wall needs a bridge; a teardrop does not)
    tear = CrossSection.circle(4.5, 48) + poly([(-3.90, 2.25), (3.90, 2.25), (0, 9.0)])    # roof 60 deg from flat
    for deg in hole_deg:
        hole = Manifold.extrude(tear, 30.0).rotate((90, 0, 0)).rotate((0, 0, 90)).translate((Rm - 15.0, 0, hole_z))
        body = body - hole.rotate((0, 0, deg))
    body = brand_mark(body, cap=10.0)
    return {"yarn_bowl": body}


# ------------------------------------------------------------ contour island tile
CI = dict(size=150.0, corner=12.0, frame=3.0, base=2.0, sea_step=0.5, sea_top=3.0, step=1.0,
          grid=0.25, seed=20261214, peak=13.2, coast=47.0, centre=(5.0, -5.0),
          bands=((0.0, 3.0), (3.0, 5.0), (5.0, 9.0), (9.0, 12.0), (12.0, 40.0)))   # colour change heights


def _fbm(n, seed, octaves=5, base=4):
    """Smooth fractal noise on an n x n grid, 0..1, same every run (fixed seed)."""
    from scipy.ndimage import zoom
    rng = np.random.default_rng(seed)
    out, amp, tot = np.zeros((n, n)), 1.0, 0.0
    for o in range(octaves):
        k = base * 2 ** o
        g = rng.random((k + 3, k + 3))
        z = zoom(g, (n + 2 * n // k) / (k + 3), order=3)[:n, :n]
        out += amp * z
        tot += amp
        amp *= 0.5
    out /= tot
    return (out - out.min()) / (out.max() - out.min())


def island_heights():
    p = CI
    half = p["size"] / 2
    n = int(p["size"] / p["grid"]) + 1
    ax = np.linspace(-half, half, n)
    X, Y = np.meshgrid(ax, ax, indexing="xy")
    warp_x, warp_y = _fbm(n, p["seed"] + 1, 3, 2), _fbm(n, p["seed"] + 2, 3, 2)
    xs = X - p["centre"][0] + 34.0 * (warp_x - 0.5)
    ys = Y - p["centre"][1] + 34.0 * (warp_y - 0.5)

    def hill(cx_, cy_, rx, ry, rot):                                     # one rounded landmass, 1 at its top
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        u_, v_ = (xs - cx_) * c + (ys - cy_) * s, -(xs - cx_) * s + (ys - cy_) * c
        return np.clip(1 - (u_ / rx) ** 2 - (v_ / ry) ** 2, -2, 1)
    # a long main island with a high northern massif, a lower southern arm and a hooked peninsula
    land = np.maximum.reduce([hill(-6, 14, 44, 30, 20), 0.72 * hill(18, -16, 30, 34, -25) + 0.05,
                              0.50 * hill(-34, -14, 20, 12, 60), 0.42 * hill(40, 22, 16, 10, -10)])
    bay = np.maximum(0, 1 - ((xs - 2) / 15) ** 2 - ((ys + 46) / 22) ** 2)     # a deep southern bay
    bay2 = np.maximum(0, 1 - ((xs + 40) / 12) ** 2 - ((ys - 10) / 9) ** 2)     # a cove on the west side
    land = land - 0.9 * bay - 0.6 * bay2
    rough = _fbm(n, p["seed"], 5, 3)
    ridge = 1 - np.abs(2 * _fbm(n, p["seed"] + 3, 4, 3) - 1)            # sharp ridgelines
    h = p["peak"] * (land * (0.55 + 0.45 * ridge ** 1.4) + 0.42 * (rough - 0.5)) * 1.18 - 1.2
    for (ix, iy, hh, rr) in ((-48.0, 30.0, 3.4, 7.0), (50.0, -44.0, 2.6, 5.5), (-30.0, -50.0, 1.4, 4.0)):   # islets
        h = np.maximum(h, hh - ((X - ix) ** 2 + (Y - iy) ** 2) / rr ** 2 * (hh + 3.0))
    edge = np.minimum(half - np.abs(X), half - np.abs(Y))               # keep the land off the frame
    h = np.minimum(h, (edge - p["frame"] - 5.0) * 0.8 - 3.0)
    return ax, h


def _level_section(ax, h, level, clean=0.4):
    """Everything at or above `level`, as smooth outlines (no pixel steps), slivers under 0.8 mm removed."""
    from skimage.measure import find_contours
    loops = []
    padded = np.pad(h, 1, constant_values=-99.0)
    step = ax[1] - ax[0]
    for c in find_contours(padded, level):
        if len(c) < 8:
            continue
        pts = [(ax[0] + (col - 1) * step, ax[0] + (row - 1) * step) for row, col in c[::2]]
        loops.append(pts)
    if not loops:
        return None
    # the constructor fills by winding: outlines one way round, holes the other. Which way round
    # find_contours runs depends on the axes, so build both and keep the real one (the larger).
    a_, b_ = CrossSection(loops), CrossSection([l[::-1] for l in loops])
    cs = a_ if a_.area() >= b_.area() else b_
    cs = off(off(off(cs, -clean), 2 * clean), -clean)
    return cs if cs.area() > 1.0 else None


def compass_rose():
    pts = []
    for k in range(16):
        a = math.radians(90 - 22.5 * k)
        rad = (11.0 if k == 0 else 8.5) if k % 4 == 0 else (5.2 if k % 2 == 0 else 2.3)
        pts.append((rad * math.cos(a), rad * math.sin(a)))
    star = off(off(poly(pts[::-1]), -0.4), 0.4)
    ring = CrossSection.circle(13.0, SEG) - CrossSection.circle(11.9, SEG)
    return star + ring


def contour_island():
    p = CI
    ax, h = island_heights()
    half = p["size"] / 2
    outline = rect(-half, -half, half, half, p["corner"])
    inner = off(outline, -p["frame"])
    parts = [profiled_extrude(outline, p["base"], bottom_chamfer=0.5)]
    z = p["base"]
    for lv in (-2.0, -1.0):                                  # two shelves of shallower water round the coast
        cs = _level_section(ax, h, lv)
        if cs is not None:
            parts.append(Manifold.extrude(cs ^ inner, p["sea_step"] + 0.01).translate((0, 0, z - 0.01)))
        z += p["sea_step"]
    top = float(h.max())
    lv = 0.0
    while lv < top:
        cs = _level_section(ax, h, lv)
        if cs is None:
            break
        parts.append(Manifold.extrude(cs ^ inner, p["step"] + 0.01).translate((0, 0, z - 0.01)))
        z += p["step"]
        lv += p["step"]
    frame = profiled_extrude(outline - inner, p["sea_top"] + 1.0 - p["base"], top_chamfer=0.5).translate((0, 0, p["base"] - 0.01))
    rose = Manifold.extrude(compass_rose(), p["sea_top"] + 0.6).translate((-51.0, -49.0, 0))
    body = add(parts + [frame, rose])
    body = brand_mark(body, cap=12.0)
    out = {"contour_island": body}
    names = ("sea", "shore", "forest", "rock", "snow")
    for name, (z0, z1) in zip(names, p["bands"]):            # one file per colour band, for renders only
        slab = Manifold.cube((p["size"] + 2, p["size"] + 2, z1 - z0)).translate((-half - 1, -half - 1, z0))
        piece = body ^ slab
        if piece.volume() > 1.0:
            out[f"contour_island_band_{name}"] = piece
    return out


# ------------------------------------------------------------ leaf cookie cutters + vein stamps
LC = dict(blade_h=12.0, blade_root=1.6, blade_edge=0.8, flange_w=5.0, flange_t=1.6,
          stamp_t=4.0, stamp_fit=0.8, vein_w=1.3, vein_h=1.4, vein_margin=2.2)


def disc(r, x=0.0, y=0.0):
    return CrossSection.circle(r, 48).translate((x, y))


def stroke(a, b, w):
    return (disc(w / 2, *a) + disc(w / 2, *b)).hull()


def smooth(cs, r):
    """Round every outward and inward corner to about r."""
    return off(off(off(cs, r), -2 * r), r)


def leaf_oak():
    lobes = [(-24.0, 15.0, 6.0), (-10.0, 19.0, 6.5), (5.0, 18.0, 6.5), (19.0, 13.0, 5.5)]     # y, reach, radius
    parts = [(disc(8.5, 0, -22) + disc(8.0, 0, 26)).hull(), (disc(6.0, 0, 28) + disc(4.5, 0, 36)).hull(),
             (disc(5.0, 0, -28) + disc(3.6, 0, -40)).hull()]
    veins = [stroke((0, -39), (0, 35), LC["vein_w"] + 0.4)]
    for y, reach, rad in lobes:
        for s in (-1, 1):
            parts.append((disc(7.0, 0, y - 3) + disc(rad, s * reach, y + 4)).hull())
            veins.append(stroke((0, y - 5), (s * (reach + 1.5), y + 4.5), LC["vein_w"]))
    return smooth(cs_add(parts), 1.6), cs_add(veins)


def leaf_ginkgo():
    P = (0.0, -26.0)
    pts = [P]
    for i in range(0, 121):
        phi = math.radians(90 - 64 + 128 * i / 120)
        dphi = math.degrees(phi) - 90
        r = 56.0 * (1 - 0.035 * math.cos(math.radians(dphi * 9))) * (1 - 0.30 * math.exp(-(dphi / 5.5) ** 2))
        r *= 1 - 0.10 * (abs(dphi) / 64) ** 3
        pts.append((P[0] + r * math.cos(phi), P[1] + r * math.sin(phi)))
    fan = poly(pts)
    stem = (disc(4.2, 0, -24) + disc(3.6, 0, -40)).hull()
    veins = [stroke((0, -39), (0, -20), LC["vein_w"] + 0.4)]
    for k in range(-5, 6):
        if k == 0:
            continue
        dphi = k * 11.0
        phi = math.radians(90 + dphi)
        veins.append(stroke((P[0] + 9 * math.cos(phi), P[1] + 9 * math.sin(phi)),
                            (P[0] + 60 * math.cos(phi), P[1] + 60 * math.sin(phi)), LC["vein_w"]))
    return smooth(fan + stem, 1.6), cs_add(veins)


def leaf_birch():
    """A pointed, toothed leaf with straight side veins. (A monstera was tried twice and read as a tree.)"""
    y0, y1, wmax, teeth = -30.0, 40.0, 23.0, 9
    right = []
    n = 180
    for i in range(n + 1):
        t_ = i / n
        w = wmax * math.sin(math.pi * t_ ** 0.62) ** 0.85          # widest a third of the way up, long pointed tip
        saw = (t_ * teeth) % 1.0
        w *= 1 - 0.085 * saw * (1 if 0.06 < t_ < 0.94 else 0)       # each tooth points toward the tip
        right.append((w, y0 + (y1 - y0) * t_))
    blade = poly(right + [(-x, y) for x, y in right[::-1]])
    stem = (disc(4.2, 0, y0 + 3) + disc(3.6, 0, y0 - 13)).hull()
    veins = [stroke((0, y0 - 12), (0, y1 - 4), LC["vein_w"] + 0.4)]
    for k in range(1, teeth):
        t_ = (k - 0.35) / teeth
        yy = y0 + (y1 - y0) * t_
        w = wmax * math.sin(math.pi * t_ ** 0.62) ** 0.85
        for s in (-1, 1):
            veins.append(stroke((0, yy - 5.5), (s * w, yy + 3.0), LC["vein_w"]))
    return smooth(blade + stem, 0.7), cs_add(veins)


def lean(cs, eps=0.03):
    """Drop points that move the outline by less than eps mm (the round offsets make thousands)."""
    return cs.simplify(eps)


def cookie_cutter(outline):
    p = LC
    outline = lean(outline)
    parts = [Manifold.extrude(lean(off(outline, p["flange_w"])) - outline, p["flange_t"])]
    z = p["flange_t"]
    n = 10
    for i in range(n):                                       # blade tapers from 1.6 mm at the rim to 0.8 mm at the edge
        t0 = p["blade_root"] + (p["blade_edge"] - p["blade_root"]) * (i + 0.5) / n
        dz = (p["blade_h"] - p["flange_t"]) / n
        parts.append(Manifold.extrude(lean(off(outline, t0)) - outline, dz + 0.005).translate((0, 0, z - 0.005)))
        z += dz
    return add(parts)


def cookie_stamp(outline, veins):
    p = LC
    plate2d = lean(off(outline, -p["stamp_fit"]))
    parts, z = [], 0.0
    for i in range(8):                                       # beveled underside, 30 deg, one print layer per step
        inset = (1.6 - (i + 0.5) * 0.2) * 0.58               # (0.4 mm steps made 0.23 mm ledges and drew supports)
        parts.append(Manifold.extrude(lean(off(plate2d, -inset)), 0.205).translate((0, 0, z)))
        z += 0.2
    parts.append(Manifold.extrude(plate2d, p["stamp_t"] - 0.4 - z + 0.005).translate((0, 0, z)))
    parts.append(Manifold.extrude(lean(off(plate2d, -0.3)), 0.4).translate((0, 0, p["stamp_t"] - 0.4)))
    relief = veins ^ off(outline, -p["vein_margin"])
    relief = lean(off(off(relief, -0.3), 0.3))
    parts.append(Manifold.extrude(relief, p["vein_h"] - 0.3 + 0.005).translate((0, 0, p["stamp_t"] - 0.005)))
    parts.append(Manifold.extrude(lean(off(relief, -0.25)), 0.3).translate((0, 0, p["stamp_t"] + p["vein_h"] - 0.3)))
    return brand_mark(add(parts), cap=4.0, at=(0.0, -8.0))


def leaf_cookie_set():
    leaves = {"oak": leaf_oak(), "ginkgo": leaf_ginkgo(), "birch": leaf_birch()}
    out, plate = {}, []
    x = 0.0
    for name, (outline, veins) in leaves.items():
        cut = cookie_cutter(outline)
        stp = cookie_stamp(outline, veins)
        out[f"leaf_{name}_cutter"] = cut
        out[f"leaf_{name}_stamp"] = stp
        turn = 90 if name == "ginkgo" else 0                 # the wide fan goes on its side so the plate fits the bed
        cut_p, stp_p = cut.rotate((0, 0, turn)), stp.rotate((0, 0, turn))
        bb = cut_p.bounding_box()
        w = bb[3] - bb[0] + 4.0
        cy_ = -(bb[1] + bb[4]) / 2
        plate.append(cut_p.translate((x + w / 2 - (bb[0] + bb[3]) / 2, 54.0 + cy_, 0)))
        plate.append(stp_p.translate((x + w / 2 - (bb[0] + bb[3]) / 2, -52.0 + cy_, 0)))
        x += w
    whole = add(plate)
    bb = whole.bounding_box()
    out["leaf_cookie_set_plate"] = whole.translate((-(bb[0] + bb[3]) / 2, -(bb[1] + bb[4]) / 2, 0))
    return out


# ------------------------------------------------------------ vine trellis for small pots
VT = dict(half_w=40.0, rail_top=95.0, arch_r=80.0, stake=70.0, rail_w=4.6, rail_h=3.6,
          vine_w=3.4, vine_h=3.0, leaf_len=30.0, leaf_w=16.0, leaf_h=2.2, vein_w=0.9, vein_h=0.7)


def polyline(pts, w):
    return cs_add([stroke(pts[i], pts[i + 1], w) for i in range(len(pts) - 1)])


def small_leaf(L, Wd):
    """Leaf with its base at the origin and its tip at (0, L); returns (outline, veins)."""
    right = []
    for i in range(41):
        t_ = i / 40
        right.append((Wd / 2 * math.sin(math.pi * t_ ** 0.62) ** 0.85, L * 0.12 + L * 0.88 * t_))
    blade = poly(right + [(-x, y) for x, y in right[::-1]])
    outline = smooth(blade + stroke((0, -1.0), (0, L * 0.2), 2.6), 0.5)
    veins = [stroke((0, 0.5), (0, L - 2.2), VT["vein_w"] + 0.2)]
    for f in (0.34, 0.52, 0.70):
        w = Wd / 2 * math.sin(math.pi * ((f - 0.12) / 0.88) ** 0.62) ** 0.85
        for s in (-1, 1):
            veins.append(stroke((0, L * f - 2.0), (s * (w - 1.4), L * f + 1.6), VT["vein_w"]))
    return outline, cs_add(veins) ^ off(outline, -0.9)


def vine_trellis():
    """A pointed-arch frame on two stakes, with a stem up the middle and four pairs of branches that
    curve out to the rails. (The first draft ran one sine-wave vine across the frame; it read as a
    ladder with diagonals, not a plant.)"""
    p = VT
    hw, rt, ar = p["half_w"], p["rail_top"], p["arch_r"]
    apex = rt + math.sqrt(ar * ar - hw * hw)
    frame = []
    for s in (-1, 1):                                        # side rails, pointed arch, stakes with pointed tips
        arc = [(s * (-hw + ar * math.cos(a)), rt + ar * math.sin(a)) for a in np.linspace(0, math.acos(hw / ar), 40)]
        frame.append(polyline([(s * hw, -p["stake"] + 16.0), (s * hw, rt)] + arc, p["rail_w"]))
        frame.append((disc(p["rail_w"] / 2, s * hw, -p["stake"] + 16.0) + disc(0.9, s * hw, -p["stake"])).hull())
    plaque = rect(-hw, -2.0, hw, 6.0, 2.0)                   # tie bar at soil level; the mark goes under it
    trunk = polyline([(0.0, 2.0), (0.0, apex)], 4.0)
    frame2d = cs_add(frame) + plaque + trunk

    def half_width(y):                                       # inside half-width of the frame at height y
        return hw if y <= rt else -hw + math.sqrt(max(ar * ar - (y - rt) ** 2, 0.0))

    branches, buds, leaves2d, veins2d = [], [], [], []
    lo, lv = small_leaf(p["leaf_len"], p["leaf_w"])
    for k, yk in enumerate((16.0, 48.0, 80.0, 112.0)):
        rise = 26.0 if k < 3 else 20.0
        reach = half_width(yk + rise)
        buds.append(disc(3.0, 0.0, yk))
        for s in (-1, 1):                                    # quarter-ellipse: leaves the stem level, meets the rail upright
            pts = [(s * reach * math.sin(a), yk + rise * (1 - math.cos(a))) for a in np.linspace(0, math.pi / 2, 28)]
            branches.append(polyline(pts, p["vine_w"]))
            a_leaf = math.radians(52.0)
            bx, by = s * reach * math.sin(a_leaf), yk + rise * (1 - math.cos(a_leaf))
            leaves2d.append(lo.rotate(s * 24.0).translate((bx, by)))          # one leaf standing on each branch
            veins2d.append(lv.rotate(s * 24.0).translate((bx, by)))
    branch2d, bud2d = cs_add(branches), cs_add(buds)
    leaves2d, veins2d = cs_add(leaves2d), cs_add(veins2d)
    border = off(plaque, -1.3) - off(plaque, -2.2)           # a raised line round the tie bar

    body = add([profiled_extrude(frame2d, p["rail_h"], bottom_chamfer=0.4, top_round=1.2),
                profiled_extrude(branch2d, p["vine_h"], bottom_chamfer=0.4, top_round=1.1),
                profiled_extrude(bud2d, 4.6, bottom_chamfer=0.4, top_round=2.4),
                profiled_extrude(leaves2d, p["leaf_h"], bottom_chamfer=0.4, top_round=0.5),
                Manifold.extrude(veins2d, p["leaf_h"] + p["vein_h"]),
                Manifold.extrude(border - trunk, p["rail_h"] + 0.5)])
    body = brand_mark(body, cap=3.4, at=(14.0, 2.0))
    body = max(body.decompose(), key=lambda m: m.volume())      # drop a zero-volume sliver the union leaves behind
    return {"vine_trellis": body}


BUILDERS = {"click_counter": click_counter, "yarn_bowl": yarn_bowl, "contour_island": contour_island,
            "leaf_cookie_set": leaf_cookie_set, "vine_trellis": vine_trellis}

if __name__ == "__main__":
    out = Path(sys.argv[1])
    only = sys.argv[2:] or list(BUILDERS)
    for name in only:
        d = out / name
        d.mkdir(parents=True, exist_ok=True)
        for part, m in BUILDERS[name]().items():
            t = save(m, d / f"{part}.stl")
            print(f"{part}: {t.extents.round(1).tolist()} mm, {t.volume/1000:.1f} cm3, "
                  f"bodies={len(t.split(only_watertight=False))}, watertight={t.is_watertight}")
