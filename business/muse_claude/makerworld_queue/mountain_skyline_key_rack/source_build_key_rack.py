"""Mountain Skyline Key Rack (Dec 19 2026, Claude). Back on the bed; front relief faces up.
4 colour bodies: navy plate, dark gray far ridge + pines + pegs, gray near ridge, white snow/moon/stars."""
import sys, math, random
from pathlib import Path
sys.path.insert(0, "/home/claude/etsy/business/muse_claude/model_pipeline/tools")
import numpy as np
from manifold3d import CrossSection, Manifold, JoinType, OpType
from models import brand_mark, off, profiled_extrude
import trimesh
def save(m, path):
    mm = m.to_mesh()
    t = trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=False)
    t.merge_vertices(digits_vertex=6)
    assert t.is_watertight, f"{path.name} not watertight"
    t.export(path)
    return t

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
L, W = 200.0, 80.0          # x width, y height (wall frame: +y is up)
T = 5.0                     # plate thickness
BORDER = 3.5                # raised frame width
Z_FAR, Z_NEAR, Z_FRAME, Z_TREE = T + 2.2, T + 5.2, T + 2.6, T + 6.4
Z_MOON, Z_STAR = T + 0.8, T + 0.6

def U(parts):
    return Manifold.batch_boolean([p for p in parts if not p.is_empty()], OpType.Add)

def rrect(l, w, r):
    return off(CrossSection.square((l - 2*r, w - 2*r), center=True), r)

def ext(cs, z0, z1, top_chamfer=0.0):
    if top_chamfer:
        return profiled_extrude(cs, z1 - z0, top_chamfer=top_chamfer).translate((0, 0, z0))
    return Manifold.extrude(cs, z1 - z0).translate((0, 0, z0))

def ridge(seed, base_y, peaks, rough):
    """Crisp mountain ridgeline: piecewise peaks plus midpoint-displacement detail."""
    rnd = random.Random(seed)
    xs = np.linspace(-L/2, L/2, 9)
    pts = [(-L/2, base_y)]
    for (px, py, hw) in peaks:
        pts += [(px - hw, base_y + rnd.uniform(-2, 2)), (px, py), (px + hw, base_y + rnd.uniform(-2, 2))]
    pts.append((L/2, base_y))
    pts.sort()
    # midpoint displacement
    for it in range(5):
        new = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            mx, my = (a[0]+b[0])/2, (a[1]+b[1])/2
            d = math.hypot(b[0]-a[0], b[1]-a[1])
            my += rnd.uniform(-1, 1) * rough * d * 0.18
            new += [(mx, my), b]
        pts = new
    return pts

def ridge_cs(pts, floor=-W):
    poly = [(-L/2 - 5, floor), (L/2 + 5, floor)] + [(x, y) for x, y in reversed(pts)]
    poly = [(-L/2 - 5, floor), (L/2 + 5, floor), (L/2 + 5, pts[-1][1])] + [(x, y) for x, y in reversed(pts)] + [(-L/2 - 5, pts[0][1])]
    cs = CrossSection([poly])
    assert cs.area() > 0
    return cs.simplify(0.03)

def snow_cs(pts, line_y, seed):
    rnd = random.Random(seed)
    xs = np.linspace(-L/2 - 5, L/2 + 5, 90)
    lower = [(x, line_y + rnd.uniform(-2.2, 2.2)) for x in xs]
    poly = lower + [(L/2 + 5, W), (-L/2 - 5, W)]
    return CrossSection([poly])

def pine(cx, by, h, w):
    """Stepped pine: three stacked tiers and a trunk."""
    tiers = []
    for i in range(3):
        y0 = by + 2.5 + i * h * 0.26
        tw = w * (1 - i * 0.27)
        tiers.append(CrossSection([[(cx - tw/2, y0), (cx + tw/2, y0), (cx, y0 + h * 0.42)]]))
    trunk = CrossSection.square((1.6, 3.0)).translate((cx - 0.8, by))
    return CrossSection.batch_boolean(tiers + [trunk], OpType.Add)

def build():
    outline = rrect(L, W, 8)
    inner = rrect(L - 2*BORDER, W - 2*BORDER, 8 - BORDER)
    # navy: back plate + raised frame
    plate = profiled_extrude(outline, T + 0.0, bottom_chamfer=0.8)
    frame = ext(outline - inner, T, Z_FRAME, top_chamfer=0.8)
    navy = plate + frame
    # ridges (y measured from centre; bottom edge is -W/2)
    yb = -W/2
    far_pts = ridge(7, yb + 30, [(-62, yb + 66, 30), (-8, yb + 58, 26), (48, yb + 70, 34), (88, yb + 52, 18)], 0.9)
    near_pts = ridge(11, yb + 22, [(-80, yb + 44, 26), (-30, yb + 52, 32), (24, yb + 40, 24), (70, yb + 47, 28)], 0.8)
    far_cs, near_cs = ridge_cs(far_pts) ^ inner, ridge_cs(near_pts) ^ inner
    far_vis = far_cs - near_cs
    snow_far = (far_vis ^ snow_cs(far_pts, yb + 53, 3))
    snow_near = (near_cs ^ snow_cs(near_pts, yb + 41, 5))
    # pines along the bottom, in front of the near ridge
    rnd = random.Random(21)
    trees = []
    x = -L/2 + BORDER + 6
    while x < L/2 - BORDER - 6:
        h = rnd.uniform(13, 21); w = h * 0.62
        trees.append(pine(x, yb + BORDER - 0.01, h, w))
        x += rnd.uniform(6.5, 10.5)
    xs = np.linspace(-L/2 - 5, L/2 + 5, 120)
    ground = CrossSection([[(-L/2 - 5, yb - 5), (L/2 + 5, yb - 5)] + [(x, yb + BORDER + 3.2 + 1.0 * math.sin(x / 9.0) + 0.6 * math.sin(x / 3.7)) for x in xs[::-1]]])
    assert ground.area() > 100
    tree_cs = (CrossSection.batch_boolean(trees, OpType.Add) + ground) ^ inner
    # moon (crescent) and stars in the sky
    moon_c = (-74, yb + 66)
    moon = CrossSection.circle(7.5, 96).translate(moon_c) - CrossSection.circle(6.4, 96).translate((moon_c[0] + 3.6, moon_c[1] + 1.6))
    sky = inner - far_cs - near_cs
    stars = []
    rnd = random.Random(4)
    tries = 0
    while len(stars) < 16 and tries < 4000:
        tries += 1
        p = (rnd.uniform(-L/2 + 8, L/2 - 8), rnd.uniform(yb + 40, W/2 - 7))
        s = CrossSection.circle(rnd.choice([0.8, 0.9, 1.1]), 32).translate(p)
        if (s - sky).area() > 1e-6: continue
        if math.hypot(p[0] - moon_c[0], p[1] - moon_c[1]) < 12: continue
        if any(math.hypot(p[0] - q[0], p[1] - q[1]) < 11 for q in [c[1] for c in stars]): continue
        stars.append((s, p))
    star_cs = CrossSection.batch_boolean([s for s, _ in stars], OpType.Add)

    # pegs: 5 along the bottom; hull of discs gives a 35-degree upturned lip (wall frame +y)
    peg_y = yb + 14
    peg_x = [-64, -32, 0, 32, 64]
    pegs = []
    for px in peg_x:
        base = Manifold.cylinder(2.4, 6.0, 4.2, 96).translate((px, peg_y, T - 0.01))  # flared root (widens downward)
        shaft = Manifold.cylinder(Z_TREE + 18.0 - T + 0.01, 4.2, 4.2, 96).translate((px, peg_y, T - 0.01))
        z1 = Z_TREE + 18.0
        lip = Manifold.hull(Manifold.batch_boolean([
            Manifold.cylinder(0.2, 4.2, 4.2, 96).translate((px, peg_y, z1 - 0.2)),
            Manifold.cylinder(0.2, 4.4, 4.4, 96).translate((px, peg_y + 2.8, z1 + 4.0))], OpType.Add))
        cap = Manifold.cylinder(1.2, 4.4, 3.2, 96).translate((px, peg_y + 2.8, z1 + 4.0))
        pegs += [base, shaft, lip, cap]
    peg_m = U(pegs)
    # trees cover the peg roots so pegs grow out of the pine band
    peg_pad = CrossSection.batch_boolean([CrossSection.circle(7.4, 96).translate((px, peg_y)) for px in peg_x], OpType.Add)

    # bodies, no overlaps; each colour region is exclusive in plan view above the plate
    white_cs = (snow_far + snow_near + moon + star_cs)
    tree_all = off(off(tree_cs, 0.7), -0.7) ^ inner     # close hairline gaps between tiers and ground
    near_body_cs = near_cs - tree_all - snow_near
    # slivers under 0.8 mm (two lines) become pine/ground instead of a hairline of gray
    sliver = near_body_cs - off(off(near_body_cs, -0.4), 0.4)
    tree_all = tree_all + sliver
    near_body_cs = near_body_cs - sliver
    far_body_cs = far_vis - tree_all - snow_far
    sliver = far_body_cs - off(off(far_body_cs, -0.4), 0.4)
    far_body_cs = far_body_cs - sliver
    white = (ext(snow_far - tree_all, T, Z_FAR) + ext(snow_near - tree_all, T, Z_NEAR)
             + ext(moon, T, Z_MOON) + ext(star_cs, T, Z_STAR))
    # colours: far ridge light gray, near ridge dark gray, pines and pegs navy (night silhouettes)
    gray = ext(far_body_cs, T, Z_FAR) - peg_m
    dgray = ext(near_body_cs, T, Z_NEAR) - peg_m
    white = white - peg_m
    trees_pegs = ext(tree_all, T, Z_TREE) + peg_m

    # keyhole hanging slots under the near ridge: shank slot 4.4 wide, head channel 8 wide,
    # sides widen at 40 deg from vertical, roof closes at 45 deg (no flat ceiling)
    def keyhole(cx, cy):
        # 35 deg from vertical on every sloped face (the slicer's support threshold is 45)
        hw, hs, t35 = 3.8, 2.2, math.tan(math.radians(35))
        LIP = 1.2                  # lip under the screw head: 6 layers
        zw = LIP + (hw - hs) / t35
        zt = zw + hw / t35
        prof = CrossSection([[(-hs, -0.01), (hs, -0.01), (hs, LIP), (hw, zw), (0.0, zt), (-hw, zw), (-hs, LIP)]])
        slot = Manifold.extrude(prof, 11.0).rotate((90, 0, 0)).translate((cx, cy + 11.0, 0))  # along +y
        # entry: 8 mm round at the slot's low end, cone roof at 45 deg
        entry = (Manifold.cylinder(zw + 0.01, hw, hw, 96).translate((cx, cy, -0.01))
                 + Manifold.cylinder(zt - zw, hw, 0.0, 96).translate((cx, cy, zw)))
        return slot + entry
    KY = yb + 23
    KX = (-26, 70)
    holes = keyhole(KX[0], KY) + keyhole(KX[1], KY)
    cover = off(near_cs + tree_all, -1.5)
    for cx in KX:
        foot = CrossSection.square((9.0, 16.5)).translate((cx - 4.5, KY - 4.5))
        assert (foot - cover).area() < 1e-6, f"keyhole at {cx} not under the near ridge"
    navy = navy + trees_pegs
    bodies = {"navy": navy - holes, "darkgray": dgray - holes, "gray": gray - holes, "white": white - holes}
    # OBC under the base, bottom centre, clear of slots and pegs' footprint irrelevant (bed face)
    bodies["navy"] = brand_mark(bodies["navy"], cap=9.0, at=(0, yb + 30))
    return bodies

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    b = build()
    names = list(b)
    for n in names:
        save(b[n], OUT / f"key_rack_{n}.stl")
    whole = U(list(b.values()))
    save(whole, OUT / "mountain_key_rack.stl")
    ov = max((b[i] ^ b[j]).volume() for k, i in enumerate(names) for j in names[k+1:])
    print({n: round(b[n].volume(), 1) for n in names}, "sum", round(sum(b[n].volume() for n in names), 1),
          "whole", round(whole.volume(), 1), "max overlap", round(ov, 4), "genus/bodies", len(whole.decompose()))
