#!/usr/bin/env python3
"""Greg's Polar Bear design-off entry, v2 (Form 1: Sitting Bear with a red knitted scarf).

v2 is a SCULPT IN CODE, not a primitive blockout: the whole bear is one signed distance field (SDF)
built with smooth unions/carves, then meshed with marching cubes. Lessons taken from Benson's Urban Kid
(designer-toy head ratio, one continuous organic surface, features cut into the form, a flat stable base).

Original code written for this design-off. No third-party model, no image-to-3D tool, no stock asset.
Units: mm. z up. Bear faces -y. Bed plane is z = 0.
Outputs (binary STL, next to this script):
  greg_bear_v2_fur_white.stl        fur body incl. hang loop and eye highlights (fuzzy skin ON except the modifier zone)
  greg_bear_v2_scarf_red.stl        knitted scarf: double wrap with lengthwise ribs, knot, hanging tail with fringe
  greg_bear_v2_face_black.stl       eyes, nose, paw pads + toe beans
  greg_bear_v2_smooth_modifier.stl  slicer modifier volume: fuzzy skin OFF over the face
  greg_bear_v2_report.json          size, watertight, bodies, overhang, centre of mass
The three colour bodies share exact interface surfaces (same grid, same iso level): they butt, no overlap.
Run: python3 greg_bear_v2.py [--res 0.25]   needs numpy, scikit-image, trimesh.  Deterministic.
Status: model only. NOT sliced in Bambu Studio, NOT printed. Every image of it is a RENDER.
"""
import json, os, sys
import numpy as np
import trimesh as tm
from skimage.measure import marching_cubes

HERE = os.path.dirname(os.path.abspath(__file__))
RES = float(sys.argv[sys.argv.index('--res') + 1]) if '--res' in sys.argv else 0.25
F = np.float32

# ---------------------------------------------------------------- SDF toolkit
def ellipsoid(P, c, r):
    X = [(P[i] - c[i]) / r[i] for i in range(3)]
    k0 = np.sqrt(X[0] ** 2 + X[1] ** 2 + X[2] ** 2)
    k1 = np.sqrt((X[0] / r[0]) ** 2 + (X[1] / r[1]) ** 2 + (X[2] / r[2]) ** 2)
    return (k0 * (k0 - 1.0) / np.maximum(k1, 1e-6)).astype(F)

def sphere(P, c, r):
    return (np.sqrt((P[0] - c[0]) ** 2 + (P[1] - c[1]) ** 2 + (P[2] - c[2]) ** 2) - r).astype(F)

def seg_t(P, a, b):
    a = np.asarray(a, float); b = np.asarray(b, float); ba = b - a
    t = ((P[0] - a[0]) * ba[0] + (P[1] - a[1]) * ba[1] + (P[2] - a[2]) * ba[2]) / ba.dot(ba)
    t = np.clip(t, 0, 1)
    d = np.sqrt((P[0] - a[0] - t * ba[0]) ** 2 + (P[1] - a[1] - t * ba[1]) ** 2 + (P[2] - a[2] - t * ba[2]) ** 2)
    return d, t

def capsule(P, a, b, ra, rb=None):
    rb = ra if rb is None else rb
    d, t = seg_t(P, a, b)
    return (d - (ra + (rb - ra) * t)).astype(F)

def polyline(P, pts, ra, rb=None):
    """Tapered tube along a polyline (radius ra at start -> rb at end)."""
    rb = ra if rb is None else rb
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    out = None
    for i in range(len(pts) - 1):
        r0 = ra + (rb - ra) * L[i] / L[-1]; r1 = ra + (rb - ra) * L[i + 1] / L[-1]
        d = capsule(P, pts[i], pts[i + 1], r0, r1)
        out = d if out is None else np.minimum(out, d)
    return out

def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return (b + (a - b) * h - k * h * (1 - h)).astype(F)

def smax(a, b, k):
    return -smin(-a, -b, k)

def rot_x(P, c, ang):
    """Rotate points about an x-axis through c (returns rotated coords, for tilting a primitive)."""
    ca, sa = np.cos(ang), np.sin(ang)
    y, z = P[1] - c[1], P[2] - c[2]
    return [P[0], c[1] + ca * y - sa * z, c[2] + sa * y + ca * z]

def ribbed_torus(P, c, R, r, tilt, ribs, rib_h):
    """Elliptical torus (major radii R=(Rx,Ry), tube r) round z, tilted about x; lengthwise knit ribs."""
    Q = rot_x(P, c, tilt)
    x, y, z = Q[0] - c[0], Q[1] - c[1], Q[2] - c[2]
    th = np.arctan2(y / R[1], x / R[0])
    cx, cy = R[0] * np.cos(th), R[1] * np.sin(th)
    rad = np.sqrt((x - cx) ** 2 + (y - cy) ** 2)
    outward = (x * np.cos(th) + y * np.sin(th)) - (cx * np.cos(th) + cy * np.sin(th))
    phi = np.arctan2(z, outward)
    rr = r + rib_h * np.cos(ribs * phi)
    return (np.sqrt(rad ** 2 + z ** 2) - rr).astype(F)

def teardrop2d(u, v, r):
    circ = np.sqrt(u ** 2 + v ** 2) - r
    diamond = (np.abs(u) + np.abs(v)) / np.sqrt(2) - r
    return np.minimum(circ, np.maximum(diamond, -v))

def project(f, p, d, lo=-6.0, hi=6.0, off=0.0):
    """Point on the iso surface f=off along p + t*d (bisection). f takes a 3-list of arrays."""
    p = np.asarray(p, float); d = np.asarray(d, float) / np.linalg.norm(d)
    g = lambda t: float(f([np.array([p[0] + t * d[0]]), np.array([p[1] + t * d[1]]), np.array([p[2] + t * d[2]])])[0]) - off
    # march from lo in 0.1 mm steps to the FIRST crossing, then bisect (front-most surface, not one behind it)
    a = lo; ga = g(a)
    for t in np.arange(lo + 0.1, hi + 1e-9, 0.1):
        if (g(t) > 0) != (ga > 0):
            b = t; break
        a, ga = t, g(t)
    else:
        b = hi
    for _ in range(60):
        m = 0.5 * (a + b); gm = g(m)
        if (gm > 0) == (ga > 0): a, ga = m, gm
        else: b = m
    return p + 0.5 * (a + b) * d

# ---------------------------------------------------------------- the bear
def body(P):
    """White fur mass without the face carving, loop or black parts."""
    torso = ellipsoid(P, (0, 1.5, 17.0), (15.0, 13.5, 16.0))
    hips = ellipsoid(P, (0, 2.5, 9.0), (16.5, 14.5, 10.5))
    s = smin(torso, hips, 5.0)
    for sx in (1, -1):
        thigh = ellipsoid(P, (sx * 9.0, -5.5, 7.0), (7.8, 10.5, 7.0))
        foot = ellipsoid(P, (sx * 10.0, -16.5, 6.2), (6.4, 5.2, 6.6))
        s = smin(s, thigh, 3.5); s = smin(s, foot, 2.5)
        # arm: shoulder -> elbow -> paw, hugging the belly (tapered, smooth-blended into the body)
        arm = polyline(P, np.array([[sx * 12.0, 0.5, 30.0], [sx * 15.6, -6.0, 23.5], [sx * 13.0, -12.0, 18.0], [sx * 5.2, -15.0, 15.6]]), 4.7, 4.0)
        paw = ellipsoid(P, (sx * 4.9, -15.9, 15.4), (4.4, 3.9, 4.0))
        s = smin(s, smin(arm, paw, 1.2), 1.1)
    tail = sphere(P, (0, 15.0, 7.0), 3.6)
    s = smin(s, tail, 1.6)
    # head: big designer-toy head (~45% of the figure), cheeks fuller low, muzzle
    head = ellipsoid(P, (0, -1.0, 47.0), (18.6, 16.2, 15.8))
    for sx in (1, -1):
        head = smin(head, ellipsoid(P, (sx * 8.5, -6.5, 42.0), (8.0, 7.5, 6.5)), 3.0)
    muzzle = ellipsoid(P, (0, -14.1, 41.8), (7.6, 5.8, 5.3))
    head = smin(head, muzzle, 2.6)
    for sx in (1, -1):
        ear = ellipsoid(P, (sx * 12.6, 0.5, 60.0), (5.6, 3.9, 5.3))
        head = smin(head, ear, 2.2)
    s = smin(s, head, 2.0)
    s = smin(s, z_plane(P), 2.8)              # small fillet flare into the bed: no overhang at the foot of the walls
    return s

def z_plane(P):
    return P[2].astype(F)

def build(P, loop_y=None, parts=False):
    s = body(P)
    # ---- face carving (into fur) ----
    for sx in (1, -1):   # ear inner dishes
        s = smax(s, -sphere(P, (sx * 12.4, -4.6, 60.6), 3.1), 0.8)
    s = smax(s, -GROOVE(P), 0.35)              # mouth groove
    # ---- black parts ----
    eyes = np.minimum(sphere(P, EYE[0], 2.75), sphere(P, EYE[1], 2.75))
    hl = np.minimum(sphere(P, HL[0], 0.85), sphere(P, HL[1], 0.85))          # white catch-lights (1.7 mm)
    nose = smin(capsule(P, NOSE_A, NOSE_B, 1.75), sphere(P, NOSE_C, 1.55), 1.3)
    pads = None
    for c, r in PADS:
        d = ellipsoid(P, c, r)
        pads = d if pads is None else np.minimum(pads, d)
    black_full = np.minimum(np.minimum(eyes, nose), pads)
    black = np.maximum(black_full, -hl)
    # ---- scarf ----
    scarf = SCARF(P, s)
    s = smin(s, scarf + 0.6, 1.6)      # white fillet tucks the fur up under the scarf rim (less overhang, scarf looks worn, not floating)
    # ---- loop ----
    allfur = s
    if loop_y is not None:
        u, v = P[0], P[2] - LOOP_ZC
        ring = np.maximum(np.sqrt(u ** 2 + v ** 2) - 5.6, -teardrop2d(u, v, 2.8))
        w = np.abs(P[1] - loop_y) - 1.7
        ring3 = np.minimum(np.maximum(ring, w), 0) + np.sqrt(np.maximum(ring, 0) ** 2 + np.maximum(w, 0) ** 2) - 0.0
        ring3 = (ring3 - 0.5).astype(F)
        allfur = smin(allfur, ring3, 1.2)
    total = np.minimum(np.minimum(allfur, scarf), black_full)
    total = np.maximum(total, -P[2] + 0.0).astype(F)           # flat bed at z = 0
    if not parts:
        return total
    return total, scarf, black

# feature placement: projected onto the sculpted surface so they sit ON the face, not floating
_f = lambda Q: body(Q)
_eye_s = [project(_f, (sx * 7.4, -30, 46.2), (0, 1, 0), 0, 30) for sx in (1, -1)]
EYE = [p + np.array([0, 1.25, 0]) for p in _eye_s]                     # 2.75 r sphere, ~1.5 mm proud
HL = [EYE[i] + np.array([(1 if i == 0 else -1) * -0.0 + 0.9 * (1 if i == 0 else 1), -2.35, 1.1]) for i in range(2)]
_ns = project(_f, (0, -30, 44.2), (0, 1, 0), 0, 30)
NOSE_A = _ns + np.array([-1.9, 0.9, 0.6]); NOSE_B = _ns + np.array([1.9, 0.9, 0.6]); NOSE_C = _ns + np.array([0, 0.7, -1.3])
_m0 = project(_f, (0, -30, 41.7), (0, 1, 0), 0, 30)
_m1 = project(_f, (0, -30, 39.9), (0, 1, 0), 0, 30)
_ml = [project(_f, (sx * 1.6, -30, 39.2), (0, 1, 0), 0, 30) for sx in (1, -1)]
_me = [project(_f, (sx * 3.4, -30, 39.9), (0, 1, 0), 0, 30) for sx in (1, -1)]
def GROOVE(P):
    inset = np.array([0, 0.15, 0])
    g = capsule(P, _m0 + inset, _m1 + inset, 0.62)
    for i in range(2):
        g = np.minimum(g, polyline(P, np.array([_m1 + inset, _ml[i] + inset, _me[i] + inset]), 0.62))
    return g
PADS = []
for sx in (1, -1):
    pc = project(_f, (sx * 10.0, -30, 5.0), (0, 1, 0), 0, 30)
    PADS.append((tuple(pc + np.array([0, 0.75, 0])), (3.3, 1.4, 2.7)))
    for dx, dz in ((-2.9, 4.0), (0, 4.9), (2.9, 4.0)):
        tc = project(_f, (sx * 10.0 + dx, -30, 5.0 + dz), (0, 1, 0), 0, 30)
        PADS.append((tuple(tc + np.array([0, 0.55, 0])), (1.25, 1.0, 1.15)))

NECK_C = (0, -1.0, 33.2)
_k = np.array([6.6, -14.6, 30.2])
TAIL_PATH = np.array([project(_f, (x, -30, z), (0, 1, 0), 0, 30) + np.array([0, -1.5, 0]) for x, z in ((7.2, 29.0), (9.0, 25.0), (10.6, 20.5), (11.2, 16.8))])
KNOT = np.array([6.6, -14.6, 30.2])
def SCARF(P, fur):
    a = ribbed_torus(P, NECK_C, (11.4, 10.8), 4.3, np.radians(9), 6, 0.55)
    b = ribbed_torus(P, (0, -0.2, 36.8), (10.6, 10.0), 3.6, np.radians(-5), 6, 0.5)   # second turn, higher at front
    sc = smin(a, b, 0.35)
    knot = ellipsoid(P, tuple(KNOT), (4.8, 2.4, 3.0))
    sc = smin(sc, knot, 1.0)
    # hanging tail: a strip lying ON the fur (0.2..3.0 mm off the surface), following its curve over the arm
    tail_path = TAIL_PATH
    band = polyline(P, tail_path, 3.6, 4.2)
    shell = np.abs(fur - 1.4) - 1.6            # from 0.2 mm inside the fur to 3.0 mm out: no gap under the tail
    tail = np.maximum(band, shell)
    rib = 0.38 * np.cos(2 * np.pi * (P[0] - 11.2) / 2.6)
    tail = tail - rib * (tail_path[-1][2] - 0.6 < P[2])                 # lengthwise knit ribs above the fringe
    fr = P[2] < tail_path[-1][2] + 1.2                                  # fringe: slots cut into the bottom 3 mm
    slot = np.abs(((P[0] - 11.2 + 1.3) % 2.6) - 1.3) - 0.55
    tail = np.where(fr, np.maximum(tail, -slot), tail)
    tail = np.maximum(tail, tail_path[-1][2] - 2.2 - P[2])
    sc = smin(sc, tail.astype(F), 0.8)
    return sc.astype(F)

LOOP_ZC = None
FILL = '--fill' in sys.argv      # experimental 45-deg wedge fill; off by default (it barely changed the overhang)
SCALE = 1.04                      # sculpted at ~72.6 mm, printed at ~75.5 mm to match v1's size

def fill45(T, res, kmax_mm=14.0):
    Fz = T.copy()
    for k in range(1, int(kmax_mm / res) + 1):
        Fz[:, :, :-k] = np.minimum(Fz[:, :, :-k], T[:, :, k:] + k * res)
    return Fz.astype(F)

def grid(res):
    xs = np.arange(-24, 24 + res, res, dtype=F); ys = np.arange(-24, 22 + res, res, dtype=F); zs = np.arange(-1.0 + 0.37 * res, 79 + res, res, dtype=F)   # bed plane falls between grid layers (no degenerate faces at z=0)
    return xs, ys, zs

def field(fn, xs, ys, zs, chunk=40):
    outs = None
    for k0 in range(0, len(zs), chunk):
        Z = zs[k0:k0 + chunk]
        X, Y, ZZ = np.meshgrid(xs, ys, Z, indexing='ij')
        r = fn([X, Y, ZZ])
        r = r if isinstance(r, tuple) else (r,)
        if outs is None: outs = [[] for _ in r]
        for o, a in zip(outs, r): o.append(a)
    return [np.concatenate(o, axis=2) for o in outs]

def mesh_of(vol, xs, ys, zs, res):
    v = np.pad(vol, 1, constant_values=1.0)
    verts, faces, normals, _ = marching_cubes(v, 0.0, spacing=(res, res, res))
    verts += np.array([xs[0], ys[0], zs[0]]) - res
    verts *= SCALE
    m = tm.Trimesh(verts, faces[:, ::-1], process=True)
    if m.volume < 0: m.invert()
    # marching-cubes saddle specks (8-face, zero-volume bubbles at 3-way colour junctions) are dropped
    comps = m.split(only_watertight=False)
    keep = [c for c in comps if abs(c.volume) > 0.5]
    m = tm.util.concatenate(keep) if len(keep) > 1 else keep[0]
    return m

def overhang(m, ang=45.0, bed=0.3):
    n = m.face_normals; a = m.area_faces; zc = m.triangles_center[:, 2]
    keep = zc > bed
    oh = (n[:, 2] < -np.sin(np.radians(ang))) & keep   # face tilted more than `ang` past vertical
    return 100.0 * a[oh].sum() / a[keep].sum(), float(a[oh].sum()), oh

if __name__ == '__main__':
    xs, ys, zs = grid(RES)
    # pass 1: centre of mass without the loop (voxel count, uniform density)
    (tot0,) = field(lambda P: build(P), xs, ys, zs)
    inside = tot0 < 0
    idx = np.argwhere(inside)
    com = np.array([xs[idx[:, 0]].mean(), ys[idx[:, 1]].mean(), zs[idx[:, 2]].mean()])
    loop_y = float(com[1])
    top = project(_f, (0, loop_y, 80), (0, 0, -1), 0, 30)
    LOOP_ZC = float(top[2]) + 2.8 + 0.9       # hole bottom 0.9 mm clear of the head
    tot_raw, scarf, black = field(lambda P: build(P, loop_y, parts=True), xs, ys, zs)
    # 45-degree self-support fill (white): wherever the form overhangs more than 45 deg past vertical, add the
    # smallest downward-shrinking 45-deg wedge under it (layer z-1 must hold layer z eroded by one layer height).
    tot = fill45(tot_raw, RES) if FILL else tot_raw
    blk = np.maximum(tot, black)
    red = np.maximum(np.maximum(tot, scarf), -black)
    wht = np.maximum(np.maximum(tot, -scarf), -black)
    added = int(((tot < 0) & (tot_raw >= 0)).sum())
    meshes = {'fur_white': mesh_of(wht, xs, ys, zs, RES), 'scarf_red': mesh_of(red, xs, ys, zs, RES),
              'face_black': mesh_of(blk, xs, ys, zs, RES)}
    whole = mesh_of(tot, xs, ys, zs, RES)
    # smooth (fuzzy-skin OFF) modifier over the face
    mod = tm.creation.box(extents=(30, 14, 22)); mod.apply_translation((0, -16.5 * SCALE, 45.5 * SCALE))
    meshes['smooth_modifier'] = mod
    rep = {'support_fill_45': FILL, 'support_fill_added_mm3': round(added * RES ** 3, 0) if FILL else 0, 'units': 'mm', 'grid_res_mm': RES, 'label': 'MODEL (not sliced, not printed); images are RENDERS', 'parts': {}}
    for k, m in meshes.items():
        m.export(os.path.join(HERE, f'greg_bear_v2_{k}.stl'), file_type='stl_ascii' if k == 'smooth_modifier' else 'stl')
        if k == 'smooth_modifier': continue
        rep['parts'][k] = {'watertight': bool(m.is_watertight), 'bodies': len(m.split(only_watertight=False)),
                           'faces': int(len(m.faces)), 'volume_mm3': round(float(m.volume), 0)}
    pct, area, _ = overhang(whole)
    _, _, ohm = overhang(whole)
    zc = whole.triangles_center[ohm, 2]
    hist = {f'z{int(a)}-{int(a)+10}': round(float(whole.area_faces[ohm][(zc >= a) & (zc < a + 10)].sum()), 0) for a in range(0, 80, 10)}
    p60, a60, _ = overhang(whole, 60)
    bb = whole.bounds
    rep['whole_model'] = {'watertight': bool(whole.is_watertight), 'bodies': len(whole.split(only_watertight=False)),
                          'faces': int(len(whole.faces)), 'overhang_gt45_area_pct': round(pct, 2), 'overhang_gt45_area_mm2': round(area, 0),
                          'overhang_gt60_area_pct': round(p60, 2), 'overhang_gt45_area_mm2_by_z': hist}
    rep['overall_bbox_mm'] = [round(float(x), 1) for x in (bb[1] - bb[0])]
    rep['bounds_mm'] = [[round(float(x), 1) for x in b] for b in bb]
    rep['p1s_fit_256'] = bool(((bb[1] - bb[0]) < 256).all())
    rep['centre_of_mass_mm'] = [round(float(x), 1) for x in whole.center_mass]
    rep['hang_loop_y_mm'] = round(loop_y * SCALE, 2)
    sec = whole.section((0, 0, 1), (0, 0, 0.05))
    rep['footprint_on_bed_mm'] = [round(float(x), 1) for x in (sec.bounds[1] - sec.bounds[0])[:2]] if sec is not None else None
    rep['min_feature_notes'] = {'mouth_groove_width_mm': 1.24, 'eye_dia_mm': 5.5, 'eye_highlight_dia_mm': 1.7,
                                'toe_bean_mm': [2.5, 2.3], 'scarf_rib_pitch_mm': 'about 3.6 (wrap) / 2.6 (tail)',
                                'fringe_slot_mm': 1.1, 'fringe_tab_mm': 1.5, 'loop_hole_mm': 5.6, 'loop_wall_mm': 2.6}
    json.dump(rep, open(os.path.join(HERE, 'greg_bear_v2_report.json'), 'w'), indent=1)
    whole.export(os.path.join(HERE, 'greg_bear_v2_whole_check.stl'))
    print(json.dumps(rep, indent=1))
