#!/usr/bin/env python3
"""Greg's Polar Bear design-off entry, v1 (Form 1: Sitting Bear with a red knitted scarf).

Original code written for this design-off. No third-party model, no image-to-3D tool, no stock asset.
Units: mm. z up. Bear faces -y. Bed plane is z = 0.
Outputs (ASCII STL, one file per colour/body) + report.json next to this script:
  greg_bear_v1_fur_white.stl      fur body (fuzzy skin ON except the smooth-face modifier zone)
  greg_bear_v1_scarf_red.stl      scarf: neck ring, ribs, front tail, fringe (fuzzy skin OFF)
  greg_bear_v1_face_black.stl     nose + eyes (fuzzy skin OFF)
  greg_bear_v1_smooth_modifier.stl  slicer modifier volume: fuzzy skin OFF over muzzle/face
Fur has the scarf and face pieces subtracted, so the three coloured bodies butt together (no overlap).
Run:  python3 greg_bear_v1.py   (needs numpy, trimesh, manifold3d; about 3 s; deterministic)
Only this script, the report and the small modifier STL are committed: the three body STLs are 1-8 MB of ASCII each,
too big for the text-only repo connector, so regenerate them with this script (or ask Greg for the box copy).
Status: v1 blockout from primitives. Mesh checks are below in the report; it has NOT been sliced in Bambu Studio and NOT printed.
"""
import json, os
import numpy as np
import trimesh as tm
from trimesh.creation import icosphere, box, cylinder, capsule, torus
from trimesh.geometry import align_vectors

HERE = os.path.dirname(os.path.abspath(__file__))

def ell(c, r, sub=3):
    m = icosphere(subdivisions=sub)
    m.apply_scale(r)
    m.apply_translation(c)
    return m

def soled(c, r, k=0.78, sub=3):
    """Ellipsoid with a flat sole: convex hull of the ellipsoid and an ellipse disk on the bed (z=0).
    The wall between disk edge and equator leans out by < ~25 deg, so no >45 deg overhang near the bed."""
    e = ell(c, r, sub)
    t = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    disk = np.c_[c[0] + k * r[0] * np.cos(t), c[1] + k * r[1] * np.sin(t), np.zeros_like(t)]
    return tm.convex.convex_hull(np.vstack([e.vertices, disk]))

def cap_between(p, q, rad):
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    L = np.linalg.norm(d)
    m = capsule(height=L, radius=rad, count=[16, 16])   # along z, centred at origin
    T = align_vectors([0, 0, 1], d / L)
    m.apply_transform(T)
    m.apply_translation((p + q) / 2)
    return m

def union(ms):
    return tm.boolean.union(ms, engine="manifold")

def diff(a, bs):
    return tm.boolean.difference([a] + list(bs), engine="manifold")

# ---------------- fur ----------------
# Body: pear shape. Lower ellipsoid is cut flat at the bed, so the footprint is wide.
body_low = soled((0, 0, 11.5), (19.5, 17.5, 14.0))
body_up  = ell((0, -1, 24.0), (17.0, 15.0, 17.0))
shoulder = ell((0, -1.5, 31.0), (20.0, 17.0, 7.0))        # shoulders: the scarf sits on these, so its underside is supported
haunch_l = soled((11.5, -6, 9.5), (9.5, 13.0, 9.5))
haunch_r = soled((-11.5, -6, 9.5), (9.5, 13.0, 9.5))
foot_l   = soled((9.5, -21.5, 6.5), (8.0, 10.0, 5.5))      # feet forward = seated cub
foot_r   = soled((-9.5, -21.5, 6.5), (8.0, 10.0, 5.5))
foot_fill = soled((0, -17.0, 6.5), (11.0, 10.0, 5.5))      # fills the gap between the feet
neck_col = cylinder(radius=1.0, height=16.0, sections=48); neck_col.apply_scale([12.5, 11.0, 1.0]); neck_col.apply_translation((0, -2.0, 37.0))
head     = ell((0, -3, 52.0), (17.0, 15.0, 14.5))
ear_l    = ell((12.5, -1.0, 63.5), (5.6, 4.6, 5.4))
ear_r    = ell((-12.5, -1.0, 63.5), (5.6, 4.6, 5.4))
muzzle   = ell((0, -16.5, 48.0), (7.5, 6.2, 5.5))
arm_l    = cap_between((16.0, -3.5, 35.0), (12.0, -15.5, 26.0), 5.3)   # arms hug the belly
arm_r    = cap_between((-16.0, -3.5, 35.0), (-12.0, -15.5, 26.0), 5.3)

fur0 = union([body_low, body_up, shoulder, neck_col, haunch_l, haunch_r, foot_l, foot_r, foot_fill, head,
              ear_l, ear_r, muzzle, arm_l, arm_r])

# ---------------- scarf (red, smooth, modelled knit ribs) ----------------
NECK_Z = 38.5
R_X, R_Y, TUBE = 15.0, 13.0, 5.5
ring = torus(major_radius=1.0, minor_radius=TUBE / 15.0, major_sections=64, minor_sections=20)
# torus() has major radius 1; scale x/y to make an elliptical neck ring, z by 1 after
ring.apply_scale([R_X, R_Y, 15.0])  # unit minor radius TUBE/15, so vertical tube radius = TUBE; x/y tube radii are slightly elliptical
ring.apply_translation((0, -1.5, NECK_Z))

# knit ribs: 8 thin tori running along the ring at angles round the tube cross-section
ribs = []
for a in np.linspace(0, 2 * np.pi, 8, endpoint=False):
    maj = 1.0 + (TUBE / 15.0) * np.cos(a)         # in unit-torus space before scaling
    rb = torus(major_radius=maj, minor_radius=0.045, major_sections=64, minor_sections=8)
    rb.apply_scale([R_X, R_Y, 15.0])
    rb.apply_translation((0, -1.5, NECK_Z + TUBE * np.sin(a)))
    ribs.append(rb)

# front tail: strip following the belly (ellipsoid front), from the neck knot down to the fringe
def belly_y(z):
    # front surface y of body_up at height z (clamped), pushed out a little for the strip
    cz, rz, ry, cy = 24.0, 17.0, 15.0, -1.0
    t = np.clip((z - cz) / rz, -0.98, 0.98)
    return cy - ry * np.sqrt(1 - t * t)

tail_parts = []
zs = np.linspace(36.0, 14.0, 12)
for z0, z1 in zip(zs[:-1], zs[1:]):
    p = (0.0, belly_y(z0) - 1.2, z0)
    q = (0.0, belly_y(z1) - 1.2, z1)
    seg = cap_between(p, q, 1.0)  # placeholder used only for direction; replaced by a flat strip below
    d = np.array(q) - np.array(p); L = np.linalg.norm(d)
    strip = box(extents=(8.0, 3.2, L + 0.6))
    strip.apply_transform(align_vectors([0, 0, 1], d / L))
    strip.apply_translation((np.array(p) + np.array(q)) / 2)
    tail_parts.append(strip)
# tail ribs (lengthwise), 4 ridges 1.2 wide, proud 0.6, following the strip
for xo in (-2.7, -0.9, 0.9, 2.7):
    for z0, z1 in zip(zs[:-1], zs[1:]):
        p = (xo, belly_y(z0) - 2.7, z0)
        q = (xo, belly_y(z1) - 2.7, z1)
        tail_parts.append(cap_between(p, q, 0.6))
# fringe: 4 tabs, 1.9 wide with 1.2 gaps, 6 long, 1.8 thick  (>= 1.2 mm features)
for k in range(4):
    x = -4.65 + k * 3.1
    z_top = 15.0
    fr = box(extents=(1.9, 1.8, 6.5))
    fr.apply_translation((x, belly_y(z_top) - 1.2, z_top - 3.0))
    tail_parts.append(fr)

scarf = union([ring] + ribs + tail_parts)

# ---------------- face (black) ----------------
nose = ell((0, -22.2, 50.0), (3.4, 2.4, 2.5))
eye_l = ell((7.2, -16.4, 54.2), (1.9, 1.3, 1.9))
eye_r = ell((-7.2, -16.4, 54.2), (1.9, 1.3, 1.9))
face = union([nose, eye_l, eye_r])

# subtract so coloured bodies butt together; clip everything to the bed plane
fur = diff(fur0, [scarf, face])
bed_cut = box(extents=(400, 400, 100)); bed_cut.apply_translation((0, 0, -50))
fur = diff(fur, [bed_cut]); scarf = diff(scarf, [bed_cut])

# ---------------- hang loop (added to fur AFTER centre of mass is known so it hangs level) ----------------
com = fur.center_mass * fur.volume + scarf.center_mass * scarf.volume + face.center_mass * face.volume
com = com / (fur.volume + scarf.volume + face.volume)
loop_y = float(com[1])
head_top_z = 52.0 + 14.5 * np.sqrt(max(0.0, 1 - ((loop_y + 3.0) / 15.0) ** 2))
LOOP_MAJ, LOOP_MIN = 4.2, 1.5          # hole 5.4 mm clear, wall 3.0 mm
loop = torus(major_radius=LOOP_MAJ, minor_radius=LOOP_MIN, major_sections=40, minor_sections=16)
loop.apply_transform(tm.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))   # ring in the x-z plane
loop.apply_translation((0, loop_y, head_top_z + LOOP_MAJ - 0.6))
fur = union([fur, loop])

# ---------------- slicer modifier: fuzzy skin OFF over the face ----------------
mod = box(extents=(26.0, 14.0, 24.0))
mod.apply_translation((0, -20.0, 49.0))

parts = {"fur_white": fur, "scarf_red": scarf, "face_black": face, "smooth_modifier": mod}

def overhang(m, ang_deg=45.0, bed_tol=0.05):
    n = m.face_normals; a = m.area_faces
    low = m.triangles_center[:, 2] > bed_tol
    thr = -np.sin(np.radians(ang_deg))
    bad = (n[:, 2] < thr) & low
    return float(a[bad].sum()), float(a.sum()), m.triangles_center[bad]

whole = union([fur0, scarf, face, loop])
report = {"units": "mm", "parts": {}}
allm = tm.util.concatenate([fur, scarf, face])
b = allm.bounds
report["overall_bbox_mm"] = [round(float(x), 1) for x in (b[1] - b[0])]
report["p1s_fit_256"] = bool(np.all(b[1] - b[0] < 256))
report["centre_of_mass_mm"] = [round(float(x), 1) for x in com]
report["hang_loop_y_mm"] = round(loop_y, 1)
oa_all = 0; a_all = 0
for k, m in parts.items():
    if k == "smooth_modifier":
        continue
    bad, tot, pts = overhang(m)
    oa_all += bad; a_all += tot
    report["parts"][k] = {
        "watertight": bool(m.is_watertight), "volume_mm3": round(float(m.volume), 0),
        "bodies": int(len(m.split(only_watertight=False))), "faces": int(len(m.faces)),
        "overhang_gt45_area_pct": round(100 * bad / tot, 1),
        "overhang_gt45_z_range": ([round(float(pts[:, 2].min()), 1), round(float(pts[:, 2].max()), 1)] if len(pts) else None),
    }
wb, wt, wp = overhang(whole)
report["whole_model"] = {"watertight": bool(whole.is_watertight), "bodies": int(len(whole.split(only_watertight=False))), "overhang_gt45_area_pct": round(100*wb/wt,1), "overhang_gt45_area_mm2": round(wb,0), "overhang_gt60_area_mm2": round(float(whole.area_faces[(whole.face_normals[:,2] < -0.866) & (whole.triangles_center[:,2] > 0.05)].sum()),0)}
bands = {}
for lo in range(0, 80, 10):
    sel = (wp[:,2] >= lo) & (wp[:,2] < lo+10)
    if sel.any(): bands[f"z{lo}-{lo+10}"] = int(sel.sum())
report["whole_model"]["overhang_face_count_by_z"] = bands
report["footprint_on_bed_mm"] = [round(float(x), 1) for x in (fur.section(plane_origin=[0,0,0.1], plane_normal=[0,0,1]).bounds[1] - fur.section(plane_origin=[0,0,0.1], plane_normal=[0,0,1]).bounds[0])[:2]]

for k, m in parts.items():
    m.export(os.path.join(HERE, f"greg_bear_v1_{k}.stl"), file_type="stl_ascii")
json.dump(report, open(os.path.join(HERE, "greg_bear_v1_report.json"), "w"), indent=1)
print(json.dumps(report, indent=1))
