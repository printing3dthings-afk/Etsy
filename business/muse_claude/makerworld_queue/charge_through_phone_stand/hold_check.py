#!/usr/bin/env python3
"""Load test for the Charge-Through stand: the real objects it holds, loaded, at every position.

For each groove angle and each phone (small, large, large in a thick case), upright and
on its side:
  1. pose: holder, base and strut placed by the hinge kinematics; the strut foot must sit in
     its groove without overlapping anything.
  2. hold by shape: frictionless statics. The phone rests on the prongs and the rails. It is
     held only if the rail reaction falls on the rails (0 < s_N < rail length above the shelf)
     and the shelf slopes up toward the front, so no friction is needed.
  3. no overlap: phone, plug and cable bend against every stand body (exact mesh booleans).
  4. tipping: stand + phone centre of mass inside the footprint; the backward push at the
     screen centre that would tip it (N); forward margin.
Writes sim_report.json. Exit code 1 if any position fails.
"""
import json, math, sys
from pathlib import Path
import numpy as np
from manifold3d import Manifold, OpType
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B

PLA = 1.24e-3 * 0.55          # g/mm3, about 55 percent solid for 3 walls / 15 percent infill on thin plates
PHONES = {   # name: (width, height, thickness, grams); sizes from Apple's published specifications
    'small (iPhone 13 mini size)': (64.2, 131.5, 7.65, 141),
    'large (iPhone 16 Pro Max size)': (77.6, 163.0, 8.25, 227),
    'large in a 13 mm case': (82.0, 167.0, 13.0, 300),
}
PLUG = dict(w=13.65, t=7.4, L=40.0)   # Lightning case-opening width (Apple ADG 5.1.2.4); 7.4 x ~34-40 mm body
CABLE_D, BEND_R = 4.0, 12.0
TAP_N = 0.5       # backward push at the screen centre the stand must take without tipping (a light tap)


def rotx(m, deg, about_y, about_z):
    return m.translate((0, -about_y, -about_z)).rotate((deg, 0, 0)).translate((0, about_y, about_z))


def pose(r, theta):
    """World frame: X width, Y backward along the table, Z up. Base hinge axis at Y=0, Z=T/2."""
    G, p = r['G'], B.P
    T = G['T']
    def holder_tf(m):
        return rotx(m.translate((0, -G['y_hb'], 0)), theta, 0, T / 2)
    holder = holder_tf(r['holder'])
    base = r['base'].translate((0, -G['y_hb'], 0))
    # strut: rotate about its own axis (holder frame) by -phi, then holder transform
    th = math.radians(theta)
    Hy = (G['y_hs'] - G['y_hb']) * math.cos(th); Hz = T / 2 + (G['y_hs'] - G['y_hb']) * math.sin(th)
    k = list(p['angles']).index(theta)
    Fy = r['grooves']['Y'][k] - G['y_hb']
    zf = T - p['groove_depth'] + p['groove_r'] - (p['groove_r'] - T / 2)
    strut_dir = math.degrees(math.atan2(zf - Hz, Fy - Hy))      # world angle of the strut, below horizontal
    phi = theta - strut_dir                                    # rotation relative to holder (toward -n)
    s = rotx(r['strut'], -phi, G['y_hs'], T / 2)
    strut = holder_tf(s)
    return dict(holder=holder, base=base, strut=strut, phi=phi, H=(Hy, Hz), F=(Fy, zf))


def phone_box(G, p, theta, w, h, t, landscape=False):
    if landscape:
        w, h = h, w
    T = G['T']
    m = Manifold.cube((w, h, t)).translate((-w / 2, p['d'] + 0.05, T + 0.05))   # bottom on the prong face, back on the rails
    m = rotx(m.translate((0, -G['y_hb'], 0)), theta, 0, T / 2)
    return m


def plug_and_cable(G, p, theta, t):
    """Plug straight out of the phone's port, then the cable bends back (12 mm radius) through the
    open window under the shelf until it runs level, then lies along the table toward the base's
    rear bar. Returns (plug, cable) in world coordinates."""
    T = G['T']
    zc = T + t / 2
    plug_h = Manifold.cube((PLUG['w'], PLUG['L'], PLUG['t'])).translate((-PLUG['w'] / 2, p['d'] - PLUG['L'], zc - PLUG['t'] / 2))
    plug = rotx(plug_h.translate((0, -G['y_hb'], 0)), theta, 0, T / 2)
    s = math.radians(theta)
    yh, zh = p['d'] - PLUG['L'] - G['y_hb'], zc - T / 2
    y0 = yh * math.cos(s) - zh * math.sin(s); z0 = yh * math.sin(s) + zh * math.cos(s) + T / 2
    phi0 = math.pi + s                                    # direction of the plug, pointing down and forward
    cy, cz = y0 - BEND_R * math.sin(phi0), z0 + BEND_R * math.cos(phi0)   # bend centre
    pts = [(cy + BEND_R * math.sin(a), cz - BEND_R * math.cos(a)) for a in np.linspace(phi0, 2 * math.pi, 18)]
    y1, z1 = pts[-1]
    rest = CABLE_D / 2 + 0.2                              # the cable then sags onto the table under its own weight
    if z1 > rest + 0.5:
        pts.append((y1 + 3.0 * (z1 - rest) + 6.0, rest))
    pts.append((G['B'] - G['y_hb'] - 14.0, rest))         # along the table, stopping before the rear bar's saddle
    segs = []
    for (ya, za), (yb, zb) in zip(pts[:-1], pts[1:]):
        L = math.hypot(yb - ya, zb - za)
        if L < 1e-6:
            continue
        ang = math.degrees(math.atan2(zb - za, yb - ya))
        c = Manifold.cylinder(L, CABLE_D / 2, CABLE_D / 2, 16).rotate((-90, 0, 0)).rotate((ang, 0, 0)).translate((0, ya, za))
        segs.append(c + Manifold.sphere(CABLE_D / 2, 16).translate((0, ya, za)))
    cable = Manifold.batch_boolean(segs, OpType.Add)
    return plug, cable


def overlap(a, b):
    v = (a ^ b).volume()
    return round(v, 3)


def com(m):
    import trimesh
    mm = m.to_mesh(); tm = trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts))
    return tm.center_mass, tm.volume


def main():
    r = B.build()
    G, p = r['G'], B.P
    T = G['T']
    rows, ok = [], True
    for theta in p['angles']:
        P = pose(r, theta)
        parts = [P['holder'], P['base'], P['strut']]
        # strut foot must not overlap base or holder; strut must reach its groove
        o_sb = overlap(P['strut'], P['base']); o_sh = overlap(P['strut'], P['holder']); o_bh = overlap(P['base'], P['holder'])
        stand_m, stand_c = 0.0, np.zeros(3)
        for m in parts:
            c, v = com(m); stand_m += v * PLA; stand_c += c * v * PLA
        stand_c /= stand_m
        lo = min(m.bounding_box()[1] for m in parts); hi = max(m.bounding_box()[4] for m in parts)
        zmin = min(m.bounding_box()[2] for m in parts)
        th = math.radians(theta)
        for name, (w, h, t, grams) in PHONES.items():
            for land in (False, True):
                ph = phone_box(G, p, theta, w, h, t, land)
                hh = w if land else h
                # 2. hold by shape (frictionless): rail reaction position above the shelf face
                s_com = hh / 2
                s_N = s_com - (t / 2) * math.tan(th)
                rail_len = G['L'] - p['d']
                shelf_slope = 90 - theta                       # degrees, rising toward the front
                hold = (0 < s_N < rail_len - 2) and shelf_slope > 0 and t <= p['prong_h'] - 1.0
                # 3. overlaps
                o_ph = sum(overlap(ph, m) for m in parts)
                o_pl = o_ca = 0.0
                if not land:
                    plug, cable = plug_and_cable(G, p, theta, t)
                    o_pl = sum(overlap(plug, m) for m in parts) + overlap(plug, ph) * 0
                    o_ca = sum(overlap(cable, m) for m in parts)
                    table = Manifold.cube((200, 400, 50)).translate((-100, -200, -50))
                    o_ca += overlap(cable, table) + overlap(plug, table)
                # 4. tipping (Y backward). Footprint: front = holder foot (Y about 0), back = base end
                pc, pv = com(ph)
                mtot = stand_m + grams
                cy = (stand_c[1] * stand_m + pc[1] * grams) / mtot
                y_front = 0.0; y_back = r['G']['B'] - G['y_hb'] - 2.0
                zc = pc[2]
                W = mtot * 9.81e-3   # N
                push_back_N = W * (y_back - cy) / zc       # backward push at the screen centre that tips it
                fwd_margin = cy - y_front
                row = dict(angle=theta, phone=name, orient='on its side' if land else 'upright',
                           rail_reaction_mm_above_shelf=round(s_N, 1), rail_length_above_shelf=round(rail_len, 1),
                           held_by_shape=hold, overlap_phone_mm3=o_ph, overlap_plug_mm3=round(o_pl, 3),
                           overlap_cable_mm3=round(o_ca, 3), com_behind_foot_mm=round(fwd_margin, 1),
                           com_ahead_of_base_end_mm=round(y_back - cy, 1), tip_push_N=round(push_back_N, 2))
                row['pass'] = bool(hold and o_ph < 0.5 and o_pl < 0.5 and o_ca < 0.5 and fwd_margin > 8 and push_back_N >= TAP_N)
                ok &= row['pass']
                rows.append(row)
        rows.append(dict(angle=theta, stand_overlaps=dict(strut_base=o_sb, strut_holder=o_sh, base_holder=o_bh),
                         strut_rotation_deg=round(P['phi'], 1), stand_grams=round(stand_m, 1), z_min=round(zmin, 2)))
        ok &= max(o_sb, o_sh, o_bh) < 0.5
    Path('sim_report.json').write_text(json.dumps(dict(PASS=bool(ok), rows=rows), indent=1))
    for rw in rows:
        print(rw)
    print('PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
