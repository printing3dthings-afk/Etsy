#!/usr/bin/env python3
"""Charge-Through Folding Phone Stand (OnBrandCraftz), v2 of the Wallet-Flat stand.

Three print-in-place bodies printed flat in one plate, all 4.6 mm thick:
  holder  outer frame: two side rails with fixed shelf prongs, a mid bar and a top bar
  base    U-shape nested in the holder's lower window, hinged at the holder's foot
  strut   U-shape nested in the holder's upper window, hinged at the mid bar
Hinges are cone pins across a 0.40 mm side gap (bodies sit side by side, never end to end
at a hinge, so rotation is free). The strut's rounded foot drops into one of three grooves
on the base: gravity and the groove's back wall hold the angle, not friction.
The phone stands on two prongs 55 mm up the rails, so a straight plug hangs down through
the open lower window and the cable leaves through the base's centre slot.

Print frame: X = width, Y = along the holder (0 = foot), Z = up from the bed.
    python3 build.py OUTDIR
"""
import json, math, sys
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, OpType

TOOLS = Path('/home/claude/etsy/business/muse_claude/model_pipeline/tools')
sys.path.insert(0, str(TOOLS))
from models import brand_mark, profiled_extrude, to_trimesh  # noqa: E402

SEG = 72
P = dict(
    T=5.2,          # plate thickness
    W=72.0,         # holder outer width
    rail=10.0,      # holder rail width
    g=0.40,         # print-in-place gap (p1s_fits pip_gap_mm)
    leg=9.0, base_nose=2.0,        # base and strut leg width
    B=82.0,         # base length (sets the footprint behind the foot)
    mid=6.0,        # mid bar
    top=8.0,        # top bar
    d=60.0,         # shelf face, along the holder from the foot
    prong_h=15.0,   # shelf depth (phone + case up to 13 mm)
    prong_t=5.0,    # prong thickness along Y at the top
    slot=18.0,      # gap between prong tips at their top (plug passes here)
    Lf=None,          # strut: hinge axis to foot-centre distance
    pin_r=1.6,      # cone pin base radius
    groove_r=2.9, groove_depth=2.0,
    angles=(68.0, 72.0, 76.0),
)


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def rrect(x0, y0, x1, y1, r):
    cs = CrossSection.square((x1 - x0 - 2 * r, y1 - y0 - 2 * r)).translate((x0 + r, y0 + r))
    from manifold3d import JoinType
    return cs.offset(r, JoinType.Round, quality=SEG) if r > 0 else cs


def plate(cs, T):
    # 30-degree bottom chamfer (elephant-foot relief) and a soft 1.0 mm top edge
    return profiled_extrude(cs, T, bottom_chamfer=0.4, top_round=1.0)


def cyl_x(x0, x1, y, z, r):
    return Manifold.cylinder(x1 - x0, r, r, SEG).rotate((0, 90, 0)).translate((x0, y, z))


def round_end(part, y_axis, T, keep_side):
    """Round the end of a part into a half-cylinder about an X axis at (y_axis, T/2).
    keep_side=+1 keeps Y >= y_axis plus the half-round beyond it (end at y_axis - T/2)."""
    big = 400
    if keep_side > 0:
        keep = box(-big, big, y_axis, big, -1, T + 30)
    else:
        keep = box(-big, big, -big, y_axis, -1, T + 30)
    keep = keep + cyl_x(-big, big, y_axis, T / 2, T / 2)
    return part ^ keep


def chord_cut(part, y_axis, T, end_dir, slope_deg, x_keep=None):
    """Cut away the lower outer quarter of a round end along a straight chord from the bottom
    tangent point, so the end prints without support (a straight face at slope_deg from the bed in
    place of the down-facing arc). Only removes material, so the end still fits inside its circle.
    end_dir=-1: the end is at Y < y_axis; +1: at Y > y_axis. x_keep: |x| band left untouched."""
    R = T / 2
    run = (T + 2) / math.tan(math.radians(slope_deg))
    pts = [(0.0, -1.0), (-(run + 1 / math.tan(math.radians(slope_deg))) , T + 1.0), (-40.0, T + 1.0), (-40.0, -1.0)]
    # line through (0, 0) rising toward the end side; shift so it passes the bottom tangent point
    cs = CrossSection([[(y, z) for (y, z) in [(0.0, 0.0), (-run, T + 2.0), (-40.0, T + 2.0), (-40.0, -1.0), (0.0, -1.0)]]])
    cut = Manifold.extrude(cs, 400.0).translate((0, 0, -200.0))   # (y, z, x)
    cut = cut.rotate((0, 90, 0))                                   # extrude axis -> X ...
    b = cut.bounding_box()
    # after rotate((0,90,0)): (a, b, c) -> (c, b, -a): x = c, y = b(z_profile), z = -a(y_profile)
    cut = cut.rotate((90, 0, 0))                                   # (x, y, z) -> (x, -z, y)
    if end_dir < 0:
        cut = cut.translate((0, y_axis, 0))
    else:
        cut = cut.mirror((0, 1, 0)).translate((0, y_axis, 0))
    if x_keep is not None:
        cut = cut - box(-x_keep[1], -x_keep[0], -500, 500, -5, 50) - box(x_keep[0], x_keep[1], -500, 500, -5, 50)
    return part - cut


CONE_K = 0.8      # cone length / base radius: generatrix at 51 degrees to the axis, so the pin's
                  # underside and the socket's ceiling lean 39 degrees from vertical and print unsupported


def cone_x(x_base, r0, direction, y, z, extra=0.0):
    """Cone along X with base radius r0 at x_base pointing in +/-X (length CONE_K * r0)."""
    c = Manifold.cylinder(CONE_K * (r0 + extra), r0 + extra, 0.0, SEG).rotate((0, 90 if direction > 0 else -90, 0))
    return c.translate((x_base, y, z))


def cone_socket(x_base, r0, direction, y, z, gap):
    """Socket for cone_x(x_base, r0, ...): the same cone grown by `gap` normal to its surface."""
    psi = math.atan(1.0 / CONE_K)                      # generatrix angle to the axis
    r1 = r0 + gap / math.cos(psi)                      # base radius at x_base
    c = Manifold.cylinder(CONE_K * r1, r1, 0.0, SEG).rotate((0, 90 if direction > 0 else -90, 0))
    return c.translate((x_base, y, z))


def strut_length(p, y_hs, y_hb, T):
    th = math.radians(min(p['angles']))
    Hy = (y_hs - y_hb) * math.cos(th); Hz = T / 2 + (y_hs - y_hb) * math.sin(th)
    zf = T - p['groove_depth'] + p['groove_r'] - (p['groove_r'] - T / 2)
    Fy = p['B'] - 12.0 - y_hb
    return math.hypot(Fy - Hy, Hz - zf)


def geometry(p=P):
    T, W, rail, g, leg = p['T'], p['W'], p['rail'], p['g'], p['leg']
    xo, xi = W / 2, W / 2 - rail                 # rail outer / inner edge
    xb = xi - g                                  # base & strut outer edge
    B = p['B']
    y_hb = T / 2                                 # base hinge axis
    ym0 = ym1 = B                                # no mid bar: base end and strut root face each other
    ys0 = B + g                                  # strut root end
    y_hs = ys0 + T / 2                           # strut hinge axis
    if p.get('Lf') is None:
        p['Lf'] = round(strut_length(p, y_hs, y_hb, T), 2)
    ys1 = y_hs + p['Lf'] + T / 2                 # strut foot end
    L = ys1 + g + p['top']                       # holder length
    return dict(T=T, xo=xo, xi=xi, xb=xb, B=B, y_hb=y_hb, ym0=ym0, ym1=ym1, ys0=ys0,
                y_hs=y_hs, ys1=ys1, L=L)


def build(p=P):
    G = geometry(p)
    T, xo, xi, xb = G['T'], G['xo'], G['xi'], G['xb']
    g, leg, d = p['g'], p['leg'], p['d']
    L = G['L']

    # ---------------- holder: rails + mid bar + top bar
    outline = (rrect(-xo, 0, xo, L, 3.0)
               - CrossSection.square((2 * xi, G['ys1'] + g + 50)).translate((-xi, -50)))   # one window, open at the foot
    holder = plate(outline, T)
    holder = round_end(holder, G['y_hb'], T, +1)      # rail feet: round about the base hinge axis (table contact)
    holder = chord_cut(holder, G['y_hb'], T, -1, 52.0)  # ...with the down-facing quarter cut flat, so it prints unsupported
    # thumb scoop in the top bar, over the strut foot, so a fingertip can lift the strut out
    holder = holder - Manifold.sphere(9.0, SEG).scale((1.0, 0.6, 0.35)).translate((0, G['ys1'] + g + 1.0, T + 1.6))   # shallow thumb dish, top face only
    # shelf prongs: one on each rail, rising prong_h; the inside face leans in at 45 degrees
    # from the rail's inner edge, so it never prints over air and clears the base by 0.4 mm
    ph, pt = p['prong_h'], p['prong_t']
    top_z = T + ph
    tip_in = xi - (top_z - 1.0 - T) * math.tan(math.radians(38.0))   # inside face 38 degrees from vertical
    G['tip_in'] = tip_in
    prof = CrossSection([[(xo, 0.0), (xo, top_z - 1.0), (xo - 1.0, top_z), (tip_in + 1.0, top_z),
                          (tip_in, top_z - 1.0), (xi, T), (xi, 0.0)]])
    for s in (-1, 1):
        pr = prof if s > 0 else prof.mirror((1, 0))
        prong = Manifold.extrude(pr, pt)              # (x, z_profile, extrude)
        # map (a, b, c) -> (a, d - pt + c, b): rotate +90 about X sends b->z? check by bounds below
        prong = prong.rotate((90, 0, 0))              # (a, b, c) -> (a, -c, b)
        prong = prong.translate((0, d, 0))            # Y from d - pt to d
        # gusset: triangle in the Y-Z plane under the rail part, 45 degrees
        tri = CrossSection([[(0.0, 0.0), (ph - 1.0, 0.0), (0.0, ph - 1.0)]])   # (y_back, z)
        gus = Manifold.extrude(tri, xo - xi - 1.0)    # (yb, z, x)
        gus = gus.rotate((90, 0, 90))                 # check by bounds
        gus = gus.mirror((0, 1, 0))                    # tall edge at max Y
        gb = gus.bounding_box()
        gus = gus.translate((xi + 0.5 - gb[0], 0, T - gb[2]))
        gb = gus.bounding_box()
        # put its tall edge against the prong's back face (Y = d - pt), sloping down toward the foot
        gus = gus.translate((0, (d - pt) - gb[4], 0))
        if s < 0:
            gus = gus.mirror((1, 0, 0))
        holder = holder + prong + gus
    # strut hinge: cone sockets in the rails
    for s in (-1, 1):
        holder = holder - cone_socket(s * xb, p['pin_r'], s, G['y_hs'], T / 2, g)
    # base hinge: cone pins on the rails' inner faces, pointing in (added after the foot chord)
    for s in (-1, 1):
        holder = holder + cone_x(s * xi, p['pin_r'], -s, G['y_hb'], T / 2)

    # ---------------- base: U in the lower window, open toward the foot for the cable
    B = G['B']
    y_bf = -p['base_nose']                               # base legs reach past the holder foot so the socket has a wall
    base_cs = (rrect(-xb, y_bf, xb, B, 2.0)
               - CrossSection.square((2 * (xb - leg), B - 8.0 + 40)).translate((-(xb - leg), -40)))
    base = plate(base_cs, T)
    for s in (-1, 1):   # sockets for the holder's pins
        base = base - cone_socket(s * xi, p['pin_r'], -s, G['y_hb'], T / 2, g)
    grooves = groove_positions(p, G)
    for yg in grooves['Y']:
        base = base - cyl_x(-xb - 1, xb + 1, yg, T - p['groove_depth'] + p['groove_r'], p['groove_r'])
    # angle marks: 1, 2, 3 engraved dots on the leg tops, on the hinge side of each groove
    for k, yg in enumerate(grooves['Y']):
        for j in range(k + 1):
            for s in (-1, 1):
                cx = s * (xb - leg / 2) + (j - k / 2) * 2.4 * (1 if s > 0 else -1)
                base = base - Manifold.cylinder(0.8, 0.7, 0.7, 24).translate((cx, yg - p['groove_r'] - 2.6, T - 0.6))
    # cable notch in the rear bar keeps the cable centred where it leaves
    base = base - Manifold.cylinder(10.0, 2.6, 2.6, SEG).rotate((-90, 0, 0)).translate((0, B - 9.0, T + 0.6))   # shallow cable saddle in the rear bar
    base = brand_mark(base, cap=3.6, at=(-14.0, B - 4.0))

    # ---------------- strut: U in the upper window, hinged at its root
    ys0, ys1 = G['ys0'], G['ys1']
    strut_cs = (rrect(-xb, ys0, xb, ys1, 2.0)
                - CrossSection.square((2 * (xb - leg), (ys1 - 12.0) - ys0 + 40)).translate((-(xb - leg), ys0 - 40)))
    strut = plate(strut_cs, T)
    strut = round_end(strut, G['y_hs'], T, +1)          # root: round, so it never rises above the holder face as it swings
    strut = chord_cut(strut, G['y_hs'], T, -1, 52.0)     # ...with the down-facing quarter cut flat
    strut = round_end(strut, ys1 - T / 2, T, -1)       # rounded foot sits in the base grooves
    strut = chord_cut(strut, ys1 - T / 2, T, +1, 52.0)  # down-facing quarter cut flat (prints unsupported); seats on two edges
    for s in (-1, 1):
        strut = strut + cone_x(s * xb, p['pin_r'], s, G['y_hs'], T / 2)
    # cable arch: the foot bar's middle is cut back so the charging cable passes under it
    strut = strut - box(-7.5, 7.5, ys1 - 6.5, ys1 + 1, -1, T + 1)
    # grip ridges on the foot bar either side of the arch (a fingertip lifts the strut out by them)
    for xr in (-18.0, -13.5, 13.5, 18.0):
        strut = strut + box(xr - 1.0, xr + 1.0, ys1 - 10.5, ys1 - 2.5, T - 0.01, T + 0.5)

    return dict(holder=holder, base=base, strut=strut, G=G, grooves=grooves)


def groove_positions(p, G):
    """Groove Y (base frame) for each panel angle, so the strut foot lands there."""
    T = G['T']
    Ys, phis = [], []
    for th in p['angles']:
        t = math.radians(th)
        Hy = (G['y_hs'] - G['y_hb']) * math.cos(t)
        Hz = T / 2 + (G['y_hs'] - G['y_hb']) * math.sin(t)
        zf = T - p['groove_depth'] + p['groove_r'] - (p['groove_r'] - T / 2)   # foot centre resting at groove bottom
        dy = math.sqrt(p['Lf'] ** 2 - (Hz - zf) ** 2)
        Fy = Hy + dy
        Ys.append(Fy + G['y_hb'])
        phis.append(th - math.degrees(math.atan2(zf - Hz, dy)) * -1 * -1)
    return dict(Y=Ys, angles=list(p['angles']))


if __name__ == '__main__':
    out = Path(sys.argv[1] if len(sys.argv) > 1 else 'out'); out.mkdir(parents=True, exist_ok=True)
    r = build()
    G = r['G']
    print(json.dumps({k: round(v, 2) for k, v in G.items()}, indent=1))
    print('grooves', [round(y, 1) for y in r['grooves']['Y']])
    for name in ('holder', 'base', 'strut'):
        t = to_trimesh(r[name]); print(name, t.is_watertight, t.bounds.round(2).tolist(), round(t.volume / 1000, 2), 'cm3')
        t.export(out / f'part_{name}.stl')
    allp = Manifold.batch_boolean([r['holder'], r['base'], r['strut']], OpType.Add)
    t = to_trimesh(allp); t.export(out / 'charge_through_phone_stand.stl')
    print('combined bodies', len(t.split(only_watertight=False)), 'watertight', t.is_watertight)
