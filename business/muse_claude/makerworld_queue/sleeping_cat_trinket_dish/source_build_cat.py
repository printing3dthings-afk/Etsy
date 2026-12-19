#!/usr/bin/env python3
"""Sleeping Cat Trinket Dish (Dec 19 2026, Claude).
SDF sculpt -> overhang fill (OH deg from vertical) -> marching cubes -> manifold3d.
Cat curled round a dish; head at the front (-y), face looking -y. Colour zones:
ginger (body), cream (dish floor, muzzle, chin, paws, tail tip), dark (tabby stripes,
eyes, mouth, whisker dots), pink (nose, inner ears)."""
import sys, os, math, numpy as np, trimesh
from pathlib import Path
from skimage import measure
TOOLS = Path("/home/claude/etsy/business/muse_claude/model_pipeline/tools")
sys.path.insert(0, str(TOOLS))
from manifold3d import Manifold, Mesh, OpType
from models import brand_mark

OUT = Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
P = 0.3
OH = 32.0
xs = np.arange(-66, 66 + P, P, dtype=np.float32)
ys = np.arange(-74, 64 + P, P, dtype=np.float32)
zs = np.arange(-0.6, 40 + P, P, dtype=np.float32)
X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
X = X.astype(np.float32); Y = Y.astype(np.float32); Z = Z.astype(np.float32)
RHO = np.sqrt(X * X + Y * Y)
TH = np.degrees(np.arctan2(Y, X))
PHI = np.mod(TH + 100.0, 360.0)          # 0 at the head (theta=-100), increasing CCW


def ell(c, r):
    px, py, pz = (X - c[0]) / r[0], (Y - c[1]) / r[1], (Z - c[2]) / r[2]
    k0 = np.sqrt(px * px + py * py + pz * pz)
    k1 = np.sqrt((px / r[0]) ** 2 + (py / r[1]) ** 2 + (pz / r[2]) ** 2)
    return (k0 * (k0 - 1.0) / np.maximum(k1, 1e-6)).astype(np.float32)


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return (b * (1 - h) + a * h - k * h * (1 - h)).astype(np.float32)


def interp(phi, table):
    a = np.array(table, np.float32)
    return np.interp(phi, a[:, 0], a[:, 1]).astype(np.float32)


def arc_tube(phi0, phi1, Rc, zc, a, b, c_cap):
    """Swept ellipse (radial a, vertical b, both functions of phi) along a circle, with
    ellipsoidal end caps of tangential radius c_cap."""
    rc = interp(PHI, Rc); zz = interp(PHI, zc); aa = interp(PHI, a); bb = interp(PHI, b)
    dr = RHO - rc; dz = Z - zz
    exc = np.maximum(np.maximum(phi0 - PHI, PHI - phi1), 0.0)
    dt = np.radians(exc) * rc
    q = np.sqrt((dr / aa) ** 2 + (dz / bb) ** 2 + (dt / c_cap) ** 2)
    return ((q - 1.0) * np.minimum(aa, bb)).astype(np.float32), dz / bb


# ---------- body: an arc from the neck (phi 22) round the back to the hips (phi 292)
body, bdz = arc_tube(22, 292,
                     Rc=[(0, 44), (60, 44), (200, 45), (260, 46.5), (292, 46), (360, 46)],
                     zc=[(0, 12), (60, 11.5), (200, 12.5), (292, 13.0), (360, 13.0)],
                     a=[(0, 10.5), (60, 11.0), (150, 12.5), (230, 15.0), (265, 15.5), (292, 14.0), (360, 13)],
                     b=[(0, 11.0), (60, 11.0), (150, 12.0), (230, 14.0), (265, 14.5), (292, 13.0), (360, 12)],
                     c_cap=14.0)
# ---------- tail: from the hips along the outside, round the front to the cheek
tail, tdz = arc_tube(280, 346,
                     Rc=[(0, 51), (280, 47), (310, 51), (346, 53), (360, 53)],
                     zc=[(0, 5.5), (280, 8), (310, 5.8), (346, 5.6), (360, 5.6)],
                     a=[(0, 4.5), (280, 6.2), (346, 4.6), (360, 4.6)],
                     b=[(0, 4.5), (280, 6.2), (346, 4.8), (360, 4.8)],
                     c_cap=5.0)
# tabby stripes: raised bands across the top of the body and rings on the tail
band_b = np.cos(2 * np.pi * (PHI - 30.0 + 4.0 * np.clip(bdz, 0, 1)) / 21.0)   # curved, tapered tabby bands
u_b = np.clip(bdz, 0, 1)
thr = 0.88 - 0.55 * u_b
stripe_b = np.clip((band_b - thr) / 0.12, 0, 1) * np.clip((bdz - 0.12) / 0.15, 0, 1) * ((PHI > 44) & (PHI < 240))
band_t = np.cos(2 * np.pi * (PHI - 286.0) / 11.0)
up_t = np.clip((tdz + 0.2) / 0.3, 0, 1)
stripe_t = np.clip((band_t - 0.45) / 0.25, 0, 1) * up_t * ((PHI > 292) & (PHI < 330))
body = body - (0.7 * stripe_b).astype(np.float32)
tail = tail - (0.6 * stripe_t).astype(np.float32)

# ---------- head, muzzle, chin, paws, ears
HC, HR = (0.0, -48.0, 16.0), (17.5, 14.5, 13.0)
head = ell(HC, HR)
muzL = ell((-3.5, -60.6, 13.0), (4.8, 4.0, 3.6)); muzR = ell((3.5, -60.6, 13.0), (4.8, 4.0, 3.6))
chin = ell((0.0, -58.5, 9.6), (6.0, 5.0, 4.0))
pawL = ell((-8.0, -61.5, 4.6), (5.8, 8.5, 5.2)); pawR = ell((8.0, -61.5, 4.6), (5.8, 8.5, 5.2))
# forehead "M": three short raised bars on top of the head
mband = np.zeros_like(X)
for bx in (-5.0, 0.0, 5.0):
    mband = np.maximum(mband, np.clip(1 - np.abs(X - bx) / 1.3, 0, 1) * np.clip((Y + 52.0) / 2.0, 0, 1) * np.clip((-40.0 - Y) / 2.0, 0, 1))
mband = (mband * np.clip((Z - 25.5) / 1.5, 0, 1)).astype(np.float32)
head = head - 0.6 * mband


def cone(a, b, ra, rb):
    """Rounded cone between points a,b with radii ra, rb (Quilez sdRoundCone)."""
    a = np.array(a, np.float32); b = np.array(b, np.float32)
    ba = b - a; l2 = float(ba @ ba); rr = ra - rb; a2 = l2 - rr * rr; il2 = 1.0 / l2
    pax, pay, paz = X - a[0], Y - a[1], Z - a[2]
    y = pax * ba[0] + pay * ba[1] + paz * ba[2]
    z = y - l2
    x2v = (pax * l2 - ba[0] * y) ** 2 + (pay * l2 - ba[1] * y) ** 2 + (paz * l2 - ba[2] * y) ** 2
    y2 = y * y * l2; z2 = z * z * l2
    k = np.sign(rr) * rr * rr * x2v
    out = np.where(np.sign(z) * a2 * z2 > k, np.sqrt(x2v + z2) * il2 - rb,
                   np.where(np.sign(y) * a2 * y2 < k, np.sqrt(x2v + y2) * il2 - ra,
                            (np.sqrt(x2v * a2 * il2) + y * rr) * il2 - ra))
    return out.astype(np.float32)


earL = cone((-9.6, -45.5, 25.5), (-13.8, -44.0, 35.6), 5.9, 1.1)
earR = cone((9.6, -45.5, 25.5), (13.8, -44.0, 35.6), 5.9, 1.1)
# inner ear: a shallow pocket on the front face of each ear
innL = cone((-9.9, -50.5, 27.0), (-13.6, -48.6, 33.8), 3.4, 0.6)
innR = cone((9.9, -50.5, 27.0), (13.6, -48.6, 33.8), 3.4, 0.6)

# ---------- dish floor (inside the ring) and the base skirt
floor = np.maximum(RHO - 40.0, Z - 5.1).astype(np.float32)      # ~3 mm floor after the bed trim and fillet
floor = smin(floor, np.maximum(RHO - 48.0, Z - 1.6), 1.0)

f = smin(body, tail, 4.0)
f = smin(f, head, 6.0)
f = smin(f, np.minimum(muzL, muzR), 2.0)
f = smin(f, chin, 2.5)
f = smin(f, np.minimum(pawL, pawR), 2.5)
f = smin(f, np.minimum(earL, earR), 2.0)
# hip haunch on the outside, a tucked back paw and a shoulder
haunch = ell((-45.3, 21.1, 13.5), (12.5, 14.0, 12.0))
bpaw = ell((-48.5, -12.0, 4.0), (6.0, 8.5, 4.2))
shoulder = ell((19.9, -42.6, 12.0), (11.0, 10.0, 11.0))
f = smin(f, haunch, 4.0); f = smin(f, bpaw, 2.5); f = smin(f, shoulder, 4.0)
# chest under the chin (so the face rests on something that reaches the bed) and a filler
# that joins the tail tip to the cheek and left paw
chest = ell((0.0, -58.5, 4.5), (6.5, 5.0, 6.0))
tailjoin = ell((-14.0, -48.5, 3.5), (5.5, 6.5, 4.5))
f = smin(f, chest, 2.5); f = smin(f, tailjoin, 2.5)
underhead = ell((0.0, -44.5, 3.0), (15.0, 7.5, 4.5))
f = smin(f, underhead, 2.5); del underhead
# toe lines: two shallow grooves across the front of each front paw
for px_ in ((-8.0, 8.0) if os.environ.get('GROOVE') else ()):
    for gx in (px_ - 1.9, px_ + 1.9):
        paw_ = pawL if px_ < 0 else pawR
        groove = np.maximum.reduce([np.abs(X - gx) - 0.45, -(paw_ + 0.6), Y + 64.5, 2.4 - Z])
        f = np.maximum(f, -groove.astype(np.float32))

f = smin(f, floor, 3.0)
f = np.maximum(f, -np.minimum(innL, innR) - 0.0)                # pocket ~0.8 mm deep
# dish bowl: keep the inside of the ring clear above the floor (smooth fillet into the body)
bowl = np.maximum(RHO - 33.5, 5.1 - Z).astype(np.float32)
f = -smin(-f, bowl, 3.0)
del muzL, muzR, chin

# colour zone fields (negative = inside the zone)
z_cream = np.minimum.reduce([
    np.maximum(RHO - 38.0, Z - 5.3),                              # dish floor
    ell((-3.5, -60.6, 13.0), (6.2, 5.4, 5.0)), ell((3.5, -60.6, 13.0), (6.2, 5.4, 5.0)),
    ell((0.0, -58.5, 9.6), (7.4, 6.4, 5.4)),
    pawL - 1.2, pawR - 1.2, bpaw - 1.2, chest - 1.0,
]).astype(np.float32)
tip = np.where(PHI > 333, -1.0, 1.0).astype(np.float32) + np.where(RHO > 45, 0.0, 2.0)
z_cream = np.minimum(z_cream, np.maximum(tip, tail - 1.5))
z_pink = (np.minimum(innL, innR) - 1.6).astype(np.float32)
stripes = np.maximum(np.maximum(stripe_b, stripe_t), mband / 0.6)
z_dark = (0.5 - stripes).astype(np.float32)                       # zone where stripe mask > 0.5
del chest, tailjoin, haunch, bpaw, shoulder, pawL, pawR, earL, earR, body, tail, head, floor, bowl, band_b, band_t, u_b, thr, up_t, stripe_b, stripe_t, bdz, tdz, mband, tip


def to_manifold(field):
    vv, ff, _, _ = measure.marching_cubes(field, 0.0, spacing=(P, P, P))
    vv += np.array([xs[0], ys[0], zs[0]])
    t = trimesh.Trimesh(vv, ff[:, ::-1], process=True)
    if t.volume < 0: t.invert()
    return Manifold(Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32))), t


# ---------- face features: find surface points by ray casting a first pass of the body
f[:, :, zs < 0] = np.maximum(f[:, :, zs < 0], 0.3)
f = np.maximum(f, (-zs)[None, None, :])
_, T0 = to_manifold(f)


def surf_y(x, z):
    loc, _, _ = T0.ray.intersects_location([[x, -120.0, z]], [[0, 1.0, 0]])
    return float(loc[:, 1].min())


def polyline(pts2d, lift):
    return [(x, surf_y(x, z) - lift, z) for (x, z) in pts2d]


feat_lines = []
# closed sleepy eyes: downward arcs (a "u" shape) with a small lash flick at each outer end
for sx in (-1, 1):
    cx, cz, R = sx * 7.2, 20.4, 3.6
    arc = [(cx + R * math.cos(a), cz + 0.85 * R * math.sin(a)) for a in np.linspace(math.radians(200), math.radians(340), 11)]
    feat_lines.append(polyline(arc, 0.1))
    end = arc[-1] if sx > 0 else arc[0]
    feat_lines.append(polyline([end, (end[0] + sx * 1.6, end[1] - 1.3)], 0.1))
# mouth: a small "w" under the nose
mouth = []
for sx in (-1, 1):
    mouth.append([(sx * 1.7 + 1.7 * math.cos(a), 11.2 + 1.5 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 9)])
feat_lines += [polyline(m_, 0.1) for m_ in mouth]
feat_lines.append(polyline([(0.0, 11.2), (0.0, 12.8)], 0.1))
dots = [polyline([(sx * dx, dz)], 0.1)[0] for sx in (-1, 1) for (dx, dz) in ((6.2, 13.6), (6.9, 11.6))]
nose_pts = [(0.0, surf_y(0.0, 13.7) - 0.3, 13.7)]

TR = 0.62                                                           # line radius: 1.24 mm wide
ix0, ix1 = np.searchsorted(xs, -16), np.searchsorted(xs, 16)
iy0, iy1 = np.searchsorted(ys, -70), np.searchsorted(ys, -50)
iz0, iz1 = np.searchsorted(zs, 5), np.searchsorted(zs, 26)
sx_, sy_, sz_ = np.meshgrid(xs[ix0:ix1], ys[iy0:iy1], zs[iz0:iz1], indexing="ij")
tube = np.full(sx_.shape, 9.0, np.float32)


def rcone_sub(a, b, ra, rb):
    """sdRoundCone on the face sub-grid."""
    a = np.array(a, np.float32); b = np.array(b, np.float32)
    ba = b - a; l2 = float(ba @ ba); rr = ra - rb; a2 = l2 - rr * rr; il2 = 1.0 / l2
    pax, pay, paz = sx_ - a[0], sy_ - a[1], sz_ - a[2]
    y = pax * ba[0] + pay * ba[1] + paz * ba[2]; z = y - l2
    x2v = (pax * l2 - ba[0] * y) ** 2 + (pay * l2 - ba[1] * y) ** 2 + (paz * l2 - ba[2] * y) ** 2
    y2 = y * y * l2; z2 = z * z * l2; k = np.sign(rr) * rr * rr * x2v
    return np.where(np.sign(z) * a2 * z2 > k, np.sqrt(x2v + z2) * il2 - rb,
                    np.where(np.sign(y) * a2 * y2 < k, np.sqrt(x2v + y2) * il2 - ra,
                             (np.sqrt(x2v * a2 * il2) + y * rr) * il2 - ra)).astype(np.float32)


def bead(p, r):
    """A raised bead with a printable underside: a sphere plus a cone that runs down and back
    into the face at about 35 degrees from vertical, so nothing hangs over air."""
    return rcone_sub(p, (p[0], p[1] + 2.6, p[2] - 3.6), r, 0.15)


def dense(line, step=0.35):
    out = []
    for a, b in zip(line[:-1], line[1:]):
        a = np.array(a); b = np.array(b); n = max(1, int(np.linalg.norm(b - a) / step))
        out += [a + (b - a) * i / n for i in range(n)]
    out.append(np.array(line[-1]))
    return out


tube_col = np.full(sx_.shape, 9.0, np.float32)     # colour follows the bead itself, not its support cone
for line in feat_lines:
    for p in dense(line):
        tube = np.minimum(tube, bead(p, TR))
        tube_col = np.minimum(tube_col, (np.sqrt((sx_ - p[0]) ** 2 + (sy_ - p[1]) ** 2 + (sz_ - p[2]) ** 2) - TR).astype(np.float32))
for p in (dots if not os.environ.get('NODOTS') else []):
    tube = np.minimum(tube, bead(p, 0.6))
    tube_col = np.minimum(tube_col, (np.sqrt((sx_ - p[0]) ** 2 + (sy_ - p[1]) ** 2 + (sz_ - p[2]) ** 2) - 0.6).astype(np.float32))
nose = np.full(sx_.shape, 9.0, np.float32)
for p in nose_pts:   # a rounded triangle nose: flattened ellipsoid, wider at the top
    px, py, pz = (sx_ - p[0]), (sy_ - p[1]), (sz_ - p[2])
    w = 2.2 + 0.55 * np.clip(pz, -1.5, 1.5)
    nose_el = ((np.sqrt((px / w) ** 2 + (py / 1.6) ** 2 + (pz / 1.5) ** 2) - 1.0) * 1.5).astype(np.float32)
    nose = np.minimum(nose, nose_el)
    nose = np.minimum(nose, rcone_sub((p[0], p[1] + 0.3, p[2] - 0.6), (p[0], p[1] + 2.0, p[2] - 3.2), 1.6, 0.2))
sub = f[ix0:ix1, iy0:iy1, iz0:iz1]
sub = smin(sub, tube, 0.35)
sub = smin(sub, nose, 0.5)
f[ix0:ix1, iy0:iy1, iz0:iz1] = sub
zd = z_dark[ix0:ix1, iy0:iy1, iz0:iz1]; z_dark[ix0:ix1, iy0:iy1, iz0:iz1] = np.minimum(zd, tube_col - 0.35)
zp = z_pink[ix0:ix1, iy0:iy1, iz0:iz1]; z_pink[ix0:ix1, iy0:iy1, iz0:iz1] = np.minimum(zp, nose_el - 0.3)
del sx_, sy_, sz_, tube, tube_col, nose, sub, T0

# ---------- normalise to a distance and fill every overhang to OH degrees from vertical
gm = np.empty_like(f)
for i0 in range(0, f.shape[0], 40):
    a0, a1 = max(i0 - 1, 0), min(i0 + 41, f.shape[0])
    gx, gy, gz = np.gradient(f[a0:a1], P)
    mag = np.sqrt(gx * gx + gy * gy + gz * gz).astype(np.float32)
    n_ = min(40, f.shape[0] - i0)
    gm[i0:i0 + n_] = mag[i0 - a0: i0 - a0 + n_]
    del gx, gy, gz, mag
f = (f / np.clip(gm, 0.5, 8.0)).astype(np.float32); del gm
reach = P * math.tan(math.radians(OH))
from scipy.ndimage import distance_transform_edt as edt
# fill: for each layer, the union of every higher layer shrunk sideways by reach per layer.
# Lateral distances come from each ORIGINAL layer (EDT, half-pixel corrected) and are carried as
# floats, so the shrink never gets rounded to whole pixels.
g = f.copy()
carry = None
for k in range(len(zs) - 1, -1, -1):
    sol = f[:, :, k] < 0
    if carry is not None:
        g[:, :, k] = np.minimum(f[:, :, k], carry)
    if sol.any():
        sd = (np.where(sol, -(edt(sol) - 0.5), edt(~sol) - 0.5) * P).astype(np.float32)
        carry = sd + reach if carry is None else np.minimum(sd, carry) + reach
    elif carry is not None:
        carry = carry + reach
from scipy.ndimage import binary_fill_holes
holes_ = binary_fill_holes(g < 0) & ~(g < 0)
print("sealed voids filled:", int(holes_.sum()), "voxels")
g[holes_] = -0.3; del holes_
from scipy.ndimage import gaussian_filter
filled = (f - g) > 0.02
gs = gaussian_filter(g, 1.2)
w = gaussian_filter(filled.astype(np.float32), 1.5)
g = (g * (1 - w) + np.minimum(gs, g + 0.05) * w).astype(np.float32)   # smooth the filled skirts (never thinner than before by >0.05)
del gs, w, filled
g = np.maximum(g, (-zs)[None, None, :]); g[:, :, zs < -0.01] = np.maximum(g[:, :, zs < -0.01], 0.3)
import os
if os.environ.get('DBG'):
    ix = int(np.argmin(np.abs(xs - float(os.environ.get('DBGX', '8')))))
    np.save('dbg_f.npy', f[ix]); np.save('dbg_g.npy', g[ix])
for edge in (g[0], g[-1], g[:, 0], g[:, -1], g[:, :, -1]):
    assert not (edge < 0).any(), "touches grid edge"
del f, X, Y, Z, RHO, TH, PHI

m, _ = to_manifold(g)
ZC = 1.33
m = m.trim_by_plane((0, 0, 1), ZC)
print("raw vol", round(m.volume(), 1), "genus", m.genus(), "bbox", m.bounding_box())
m = brand_mark(m.translate((0, 0, -ZC)), cap=9.0, at=(0.0, 0.0)).translate((0, 0, ZC))
m = m.simplify(0.02)      # 0.02 mm tolerance keeps the file small; parts are cut from this same mesh
print("simplified tris", m.num_tri())


def zone(zf):
    zz = zf.copy()
    zz[:, :, 0] = 0.3; zz[0] = 0.3; zz[-1] = 0.3; zz[:, 0] = 0.3; zz[:, -1] = 0.3; zz[:, :, -1] = 0.3
    mm, _ = to_manifold(zz)
    return mm


Zcream, Zpink, Zdark = zone(z_cream), zone(z_pink), zone(z_dark)
dark = m ^ Zdark
pink = (m ^ Zpink) - dark
cream = (m ^ Zcream) - dark - pink
ginger = m - dark - pink - cream
m = m.translate((0, 0, -ZC))
parts = {}
for name, part in (("ginger", ginger), ("cream", cream), ("dark", dark), ("pink", pink)):
    comps = [c for c in part.decompose() if c.volume() > 0.3]
    part = Manifold.batch_boolean(comps, OpType.Add).translate((0, 0, -ZC))
    parts[name] = part
    tmp = part.to_mesh(); t = trimesh.Trimesh(np.asarray(tmp.vert_properties)[:, :3], np.asarray(tmp.tri_verts), process=True)
    t.export(OUT / f"cat_{name}.stl"); print(name, round(part.volume(), 1), len(comps))
tmp = m.to_mesh(); t = trimesh.Trimesh(np.asarray(tmp.vert_properties)[:, :3], np.asarray(tmp.tri_verts), process=True)
t.export(OUT / "sleeping_cat_trinket_dish.stl")
print("one-colour", round(m.volume(), 1), t.is_watertight, t.bounds.round(2).tolist(),
      "sum parts", round(sum(p.volume() for p in parts.values()), 1))
