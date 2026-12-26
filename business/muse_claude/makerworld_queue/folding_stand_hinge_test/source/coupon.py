"""TEST coupon for the top-hinged folding charge-through stand.
Kickstand (a U-shaped frame upside down: two legs + crossbar) hinged near the top, folding down;
fork shelf hinged low, folding up. All print in place, flat, folded. Units mm.
World: x across, y along the holder (up), z thickness, 0 = back (bed), T = face (phone side)."""
import math, sys, json
sys.path.insert(0, '/home/claude/etsy/business/muse_claude/model_pipeline/tools')
from manifold3d import Manifold, CrossSection, JoinType
SEG = 48
P = dict(T=5.2, g=0.45, W=72.0, y_s=12.0, y_k=55.0, beta=34.5, y_e=2.8,
         leg_x0=23.8, leg_x1=28.8, fork_w=17.0, slot_w=8.0, fork_L=20.0, tipbar=4.0,
         ear_x=3.6, ear_y0=2.6, ear_y1=6.6, pin_r=1.6,
         # spring catches
         shut_len=16.0, shut_tb=1.6, shut_y0=6.0, bump_out=1.0, bump_h=1.35, bump_clear=0.45,
         tip_len=13.5, tip_tb=1.4, top_len=13.5, top_tb=1.4, open_bump=0.45, open_bump_z=1.1,
         slot=0.8, nub_rho=4.6, nub_r=1.15, nub_H=0.9, nub_tb=1.4, nub_len=14.0, nub_clear=0.2)
CONE_K = 0.8

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))

def prism_x(cs, x0, x1):
    """CrossSection drawn in (y, z) -> solid spanning x0..x1."""
    return cs.extrude(x1 - x0).rotate((90, 0, 0)).rotate((0, 0, 90)).translate((x0, 0, 0))

def poly(pts):
    cs = CrossSection([pts])
    if cs.area() <= 1e-9:
        cs = CrossSection([pts[::-1]])
    return cs

def halfplane(n, d, big=400.0):
    """{p : n.p <= d} as a large polygon."""
    nx, ny = n; L = math.hypot(nx, ny); nx, ny, d = nx / L, ny / L, d / L
    tx, ty = -ny, nx
    cx, cy = nx * d, ny * d
    pts = [(cx + tx * big, cy + ty * big), (cx - tx * big, cy - ty * big),
           (cx - tx * big - nx * big, cy - ty * big - ny * big), (cx + tx * big - nx * big, cy + ty * big - ny * big)]
    return poly(pts)

def rect2(y0, y1, z0, z1):
    return poly([(y0, z0), (y1, z0), (y1, z1), (y0, z1)])

def disc2(r, c=(0, 0)):
    return CrossSection.circle(r, SEG).translate(c)

def sector2(r0, r1, a0, a1, n=40):
    a = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    pts = [(r1 * math.cos(t), r1 * math.sin(t)) for t in a] + [(r0 * math.cos(t), r0 * math.sin(t)) for t in a[::-1]]
    return poly(pts)

def cone_x(x_base, r0, direction, y, z):
    c = Manifold.cylinder(CONE_K * r0, r0, 0.0, SEG).rotate((0, 90 if direction > 0 else -90, 0))
    return c.translate((x_base, y, z))

def cone_socket(x_base, r0, direction, y, z, gap):
    psi = math.atan(1.0 / CONE_K); r1 = r0 + gap / math.cos(psi)
    c = Manifold.cylinder(CONE_K * r1, r1, 0.0, SEG).rotate((0, 90 if direction > 0 else -90, 0))
    return c.translate((x_base - direction * 0.01, y, z))

def ridge_y(x_face, direction, y0, y1, zc, out, h):
    """Triangular ridge running along y, on a face at x_face, sticking out in +/-x by `out`, half-height h."""
    tri = poly([(0, zc - h), (0, zc + h), (direction * out, zc)])   # (x, z) plane
    # extrude along y: CrossSection in (x, z) -> rotate so extrusion goes to +y
    m = tri.extrude(y1 - y0).rotate((-90, 0, 0))   # (a,b,c) -> (a, c, -b)?  fixed below
    return m

def tri_prism_y(pts_xz, y0, y1):
    """Polygon in (x, z) extruded along y from y0 to y1."""
    cs = poly(pts_xz)
    m = cs.extrude(y1 - y0)            # (x, z_cs, height)
    m = m.rotate((90, 0, 0))           # (a,b,c) -> (a, -c, b)
    return m.translate((0, y1, 0))     # y from -(y1-y0) .. 0  -> y0..y1

def grown(pts, d):
    return poly(pts).offset(d, JoinType.Miter, 4.0)

def grown_prism_y(pts_xz, y0, y1, d):
    m = grown(pts_xz, d).extrude(y1 - y0 + 2 * d).rotate((90, 0, 0))
    return m.translate((0, y1 + d, 0))

def tri_prism_x(pts_yz, x0, x1):
    return prism_x(poly(pts_yz), x0, x1)

def crossbar_profile(p):
    """Kickstand top end in local (y, z) about the hinge axis; the hinge swings it ccw by beta."""
    T, g, b, ye = p['T'], p['g'], math.radians(p['beta']), p['y_e']
    h = T / 2; c, s = math.cos(b), math.sin(b)
    R = rect2(-200, ye - g, -h, h)
    R = R ^ halfplane((s, c), h)          # front: no point rises above the face after swinging
    R = R ^ halfplane((c, -s), ye)        # back: the stop face, lands flat on the top band
    R = R - sector2(ye - g, 50, -p['beta'] - 0.5, 0.5)   # points that pass straight up must clear the band
    return R

def fork_profile_A(p):
    """Root that lets a frame tooth sit 2.6 below the axis: the fork's face lands flat on it at 90 deg."""
    T = p['T']; h = T / 2
    R = rect2(0, p['fork_L'], -h, h)
    r = 2.6 - p['g']
    R = R + (rect2(-r, 0.01, -h, 0.0) + (disc2(r) ^ rect2(-r, 0.01, 0.0, h)))
    return R

def fork_profile(p):
    T = p['T']; h = T / 2
    R = rect2(0, p['fork_L'], -h, h) + (disc2(2.8) ^ rect2(-10, 0.01, -h, h))
    # fill under the round end so it starts from the bed at 52 deg (no support)
    n = (-math.sin(math.radians(52)), -math.cos(math.radians(52)))
    fill = halfplane(n, 2.8) ^ rect2(-2.4, 0.01, -h, 0)   # inside the tangent line, below the axis
    R = R + fill
    return R

def build(p=P):
    T, g, W = p['T'], p['g'], p['W']; h = T / 2
    ys, yk, ye = p['y_s'], p['y_k'], p['y_e']
    lx0, lx1 = p['leg_x0'], p['leg_x1']
    fw, sw, fL = p['fork_w'], p['slot_w'], p['fork_L']
    L = yk + ye + 6.0
    xr = lx1 + g                     # rail inner face
    xs = fw + g                      # strip inner face (beside the fork)
    xA = fw - 2.4

    # ---------------- kickstand ----------------
    cb = prism_x(crossbar_profile(p), -lx1, lx1).translate((0, yk, h))
    cb = cb ^ box(-lx1, lx1, yk - 6.0, yk + 10, 0, T)
    legs = box(lx0, lx1, 4.4, yk - 5.9, 0, T) + box(-lx1, -lx0, 4.4, yk - 5.9, 0, T)
    kick = cb + legs
    for sgn in (1, -1):
        kick = kick + cone_x(sgn * lx1, p['pin_r'], sgn, yk, h)
    # grooves for the shut catches (along y, on the leg outer faces)
    bo, bh, bc = p['bump_out'], p['bump_h'], p['bump_clear']
    yb0 = p['shut_y0'] + p['shut_len'] - 6.5; yb1 = yb0 + 5.0
    for sgn in (1, -1):
        tri = [(sgn * (xr + 0.6), h - bh - 0.6), (sgn * (xr + 0.6), h + bh + 0.6), (sgn * (xr - bo), h)]
        kick = kick - grown_prism_y(tri, yb0, yb1, bc)
    rho = p['nub_rho']; b2 = math.radians(p['beta'])
    # folded dimple: the nub is printed inside it, so it keeps the full 0.4 print gap;
    # open dimple: never printed engaged, so it is a snug 0.3 bigger than the nub
    k_ = math.sqrt(1 + (p['nub_r'] / p['nub_H']) ** 2)
    for ang, dd in ((math.pi + b2 / 2, g), (math.pi - b2 / 2, p['nub_clear'])):
        qy, qz = rho * math.cos(ang), rho * math.sin(ang)
        nr = p['nub_r'] + dd * k_; nH = nr * p['nub_H'] / p['nub_r']
        for sgn in (1, -1):
            d = Manifold.cylinder(nH, nr, 0.0, SEG).rotate((0, -90 if sgn > 0 else 90, 0))
            kick = kick - d.translate((sgn * xr, yk + qy, h + qz))

    # ---------------- fork shelf ----------------
    xA = fw - 2.4                      # tooth zone |x| < xA, round root outside it (pin socket)
    fk = prism_x(fork_profile_A(p), -xA, xA)
    for sgn in (1, -1):
        x0, x1 = sorted((sgn * xA, sgn * fw))
        fk = fk + prism_x(fork_profile(p), x0, x1)
    fk = fk.translate((0, ys, h))
    fk = fk - box(-sw, sw, ys - 5, ys + fL - p['tipbar'], -1, T + 1)
    for sgn in (1, -1):
        fk = fk - cone_socket(sgn * xs, p['pin_r'], -sgn, ys, h, g)
    # groove in the tip bar end face for the tip catches (ridge along x)
    ytop = ys + fL + g
    for sgn in (1, -1):
        xa, xb = sorted((sgn * 1.5, sgn * 5.5))
        tri = [(ytop + 0.6, h - bh - 0.6), (ytop + 0.6, h + bh + 0.6), (ytop - bo, h)]
        fk = fk - prism_x(grown(tri, bc), xa - bc, xb + bc)

    # ---------------- holder frame ----------------
    fr = box(-W / 2, W / 2, 0, L, 0, T)
    # kickstand window
    fr = fr - box(-xr, xr, yk - 7.0, yk + ye, -1, T + 1)
    for sgn in (1, -1):
        x0, x1 = sorted((sgn * (lx0 - g), sgn * xr))
        fr = fr - box(x0, x1, 4.4 - g, yk, -1, T + 1)
    # fork window + ear notches
    fr = fr - box(-xs, xs, ys - 3.2, ys + fL + g, -1, T + 1)
    for sgn in (1, -1):                       # stop teeth: the fork's face lands on these at 90 deg
        x0, x1 = sorted((sgn * (sw + g), sgn * (xA - g)))
        fr = fr + box(x0, x1, ys - 3.25, ys - 2.6, 0, T)
    # hinge pins and sockets
    for sgn in (1, -1):
        fr = fr - cone_socket(sgn * lx1, p['pin_r'], sgn, yk, h, g)
        fr = fr + cone_x(sgn * xs, p['pin_r'], -sgn, ys, h)
    # shut catches: cantilever beams in the rails, anchored low, bump near the free end
    tb, sl = p['shut_tb'], p['slot']
    y0, y1 = p['shut_y0'], p['shut_y0'] + p['shut_len']
    for sgn in (1, -1):
        xa, xb = sorted((sgn * (xr + tb), sgn * (xr + tb + sl)))
        fr = fr - box(xa, xb, y0, y1 + sl, -1, T + 1)
        xa, xb = sorted((sgn * xr, sgn * (xr + tb + sl)))
        fr = fr - box(xa, xb, y1, y1 + sl, -1, T + 1)
        tri = [(sgn * (xr + 0.01), h - bh), (sgn * (xr + 0.01), h + bh), (sgn * (xr - bo), h)]
        fr = fr + tri_prism_y(tri, yb0, yb1)
    # tip catches: two cantilevers in the window's top edge, bump ridges along x
    ytop = ys + fL + g
    tb2 = p['tip_tb']
    fr = fr - box(-14.0, 14.0, ytop + tb2, ytop + tb2 + sl, -1, T + 1)
    fr = fr - box(-0.5, 0.5, ytop - 0.01, ytop + tb2 + sl, -1, T + 1)
    for sgn in (1, -1):
        xa, xb = sorted((sgn * 1.5, sgn * 5.5))
        tri = [(ytop + 0.01, h - bh), (ytop + 0.01, h + bh), (ytop - bo, h)]
        fr = fr + tri_prism_x(tri, xa, xb)
    # open catch: a spring beam in each rail beside the hinge with a cone nub; the leg has two
    # dimples on the same 5 mm circle, one for folded, one for open (34.5 deg apart)
    rho = p['nub_rho']; nb = p['nub_r']; b2 = math.radians(p['beta'])
    qy = rho * math.cos(math.pi + b2 / 2); qz = rho * math.sin(math.pi + b2 / 2)
    tb4 = p['nub_tb']; ya, yb_ = yk - 4.0 - p['nub_len'], yk - 4.0
    for sgn in (1, -1):
        xa, xb = sorted((sgn * (xr + tb4), sgn * (xr + tb4 + sl)))
        fr = fr - box(xa, xb, ya, yb_ + sl, -1, T + 1)
        xa, xb = sorted((sgn * xr, sgn * (xr + tb4 + sl)))
        fr = fr - box(xa, xb, yb_, yb_ + sl, -1, T + 1)
        nub = Manifold.cylinder(p['nub_H'], nb, 0.0, SEG).rotate((0, -90 if sgn > 0 else 90, 0))
        fr = fr + nub.translate((sgn * (xr + 0.01), yk + qy, h + qz))
    # brand mark under the inner panel
    from models import brand_mark
    fr = brand_mark(fr, 4.0, at=(0.0, 40.5))
    return dict(frame=fr, kick=kick, fork=fk, L=L)

if __name__ == '__main__':
    import trimesh, numpy as np
    parts = build()
    for k in ('frame', 'kick', 'fork'):
        m = parts[k]; mm = m.to_mesh()
        t = trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts))
        print(k, 'vol %.0f' % m.volume(), 'bodies', len(m.decompose()), 'watertight', t.is_watertight, 'bounds', np.round(t.bounds, 2).tolist())
        t.export(f'out/{k}.stl')
    a = parts['frame'] ^ parts['kick']; b = parts['frame'] ^ parts['fork']; c = parts['kick'] ^ parts['fork']
    print('overlap frame/kick %.3f frame/fork %.3f kick/fork %.3f' % (a.volume(), b.volume(), c.volume()))
    print('coupon length', parts['L'])
