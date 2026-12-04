#!/usr/bin/env python3
"""Urban Kid v4: the shoes rebuilt (2026-12-04). v3 (../v3_hunyuan/) is kept as it was.

    python3 build_v4.py            # writes out/urban_kid_v4_one_piece.stl (+ shoe parts for checks)

Greg's QA of v3 (MakerWorld 3688123, GREG_BRIEF_2026-12-01.md section 2): the upper half passes,
the shoes fail. His nine fixes, and what this does about each:

1. Sole buried 3 mm in the base. The figure stays exactly where v3 put it (so the face, cap badge,
   nameplate and chain from v3's build.py land where they did), and the base is 2.5 mm thinner
   instead: the feet now go 0.5 mm into it. The cupsole stands 3.25 mm above the base.
2. A hard sole line. Each shoe stands on a cupsole whose outline is 0.6 mm outside the upper: a
   ledge 0.6 deep all the way round, its top edge cut by a 0.25 mm chamfer, the sole's side wall
   standing 2.2 mm above that. No fillet.
3. A toe-cap seam: a ridge 1.0 wide and 0.6 proud over the toe box.
4. Laces: four bars across the tongue, 0.9 wide and 0.7 proud, with an eyelet dimple 0.8 across
   and 0.5 deep at each end.
5. Refine: v3's face stage already splits the whole figure to 0.35 mm edges; the new sole, toe
   box and laces are built as clean solids, so there is nothing coarse left to subdivide.
6. No unsharp mask on the shoes: the seams are real geometry, not sharpened relief.
7. One piece. The sole's bottom 0.8 mm steps in at 45 degrees (a reveal), so the union can't
   round the sole into the disc.
8. Slicer settings: in the slice, not here (README).
9. Left and right match. v3's footprints were about 38 x 18 mm and 29 x 17 mm. Both feet now
   stand on the same sole and toe box, mirrored, each laid along its own foot's direction with
   its heel where v3's heel was.
"""
import sys
from pathlib import Path

import manifold3d as mf
import numpy as np
import shapely
import trimesh
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "v3_hunyuan"))
import build as B  # noqa: E402  v3's stages, unchanged

OUT = HERE / "out"

BASE_H = 7.5          # v3's 10 less 2.5: v3 sank the feet 3.0 into it, now 0.5
Z_B = BASE_H          # base top: the sole stands on it
SOLE_L = 38.5         # heel to toe
HEEL_R, TOE_R = 7.6, 9.8   # the sole's outline: the hull of a heel circle and a toe circle
REVEAL = 0.8          # the sole's bottom steps in this far, at 45 degrees
SOLE_TOP = 3.0        # side wall to here (above the base)
CHAMFER = 0.25        # then cut in at 45 degrees
LEDGE = 0.6           # the upper sits this far inside the sole's outline
SOLE_H = SOLE_TOP + CHAMFER     # 3.25: the cupsole above the base

# each foot: the direction its toe points (unit, plan view), measured on v3's footprints
# (min-area rectangle of the feet below z 12 above the base, toe = the end toward the front, -y)
FEET = {"left": np.array([-0.719, -0.695]), "right": np.array([0.292, -0.956])}

# the toe box and vamp: (u along the sole from its centre, height above the base) stations;
# the half-width at each is the sole's less the ledge
VAMP = [(-6.0, 16.5), (-2.0, 15.5), (2.0, 14.0), (6.0, 12.2), (10.0, 10.6), (13.5, 9.2),
        (16.0, 7.6), (17.8, 5.6), (18.6, 3.8)]
LACES_U = [-3.0, 0.4, 3.8, 7.2]      # four bars across the tongue
LACE_R = 0.45                        # bar radius: 0.9 wide
LACE_PROUD = 0.7
LACE_SPAN = 0.42                     # each bar spans this fraction of the half-width either side
EYELET_D, EYELET_DEPTH = 0.8, 0.5
SEAM_U = 11.8                        # the toe-cap seam, across the toe box
SEAM_R, SEAM_PROUD = 0.5, 0.6
# a rolled collar along the line where the toe box meets the boot: needed with the first cut
# (envelope), whose edge was ragged; with the planar front cut it ran up the cut's sides as
# stray rods, so it is off (2026-12-04)
COLLAR = False


def man(m):
    return B.to_manifold(m)


def half_width(u):
    """The sole's half-width at u (the hull of the heel and toe circles)."""
    hc, tc = -SOLE_L / 2 + HEEL_R, SOLE_L / 2 - TOE_R
    if u <= hc:
        return np.sqrt(max(HEEL_R ** 2 - (u - hc) ** 2, 0))
    if u >= tc:
        return np.sqrt(max(TOE_R ** 2 - (u - tc) ** 2, 0))
    return HEEL_R + (TOE_R - HEEL_R) * (u - hc) / (tc - hc)


def outline(off=0.0, n=96):
    """The sole outline in foot coordinates (u, v), grown by `off`."""
    p = shapely.Point(-SOLE_L / 2 + HEEL_R, 0).buffer(HEEL_R, quad_segs=n // 4).union(
        shapely.Point(SOLE_L / 2 - TOE_R, 0).buffer(TOE_R, quad_segs=n // 4)).convex_hull
    return np.array(p.buffer(off, quad_segs=n // 4).exterior.coords)[:-1]


class Foot:
    def __init__(self, fig, name):
        toe = FEET[name]
        self.ex = np.array([toe[0], toe[1], 0.0])
        self.ey = np.array([-toe[1], toe[0], 0.0])
        self.ez = np.array([0.0, 0.0, 1.0])
        # the heel: the farthest point of v3's footprint behind the toe
        polys = []
        for dz in np.arange(0.3, 12, 0.5):
            s = fig.section(plane_origin=[0, 0, 7.0 + dz], plane_normal=[0, 0, 1])
            p, _ = s.to_2D(to_2D=np.eye(4))
            polys += [q for q in p.polygons_full if q.area > 2 and (q.centroid.x < 0) == (name == "left")]
        fp = unary_union(polys)
        xy = np.array(fp.exterior.coords) if fp.geom_type == "Polygon" else np.vstack(
            [np.array(g.exterior.coords) for g in fp.geoms])
        s = xy @ toe
        heel = xy[np.argmin(s)]
        mid = xy[:, :2].mean(0)
        lat = (mid - heel) @ np.array([-toe[1], toe[0]])
        heel_on_axis = heel + lat * np.array([-toe[1], toe[0]])        # on the foot's centreline
        self.o = np.array([*(heel_on_axis + toe * SOLE_L / 2), Z_B])
        self.name, self.footprint = name, fp

    def to_world(self, uvw):
        uvw = np.atleast_2d(uvw)
        return self.o + uvw[:, :1] * self.ex + uvw[:, 1:2] * self.ey + uvw[:, 2:3] * self.ez

    def sole(self):
        pts = []
        for off, w in ((-REVEAL, 0.0), (0.0, REVEAL), (0.0, SOLE_TOP), (-CHAMFER, SOLE_H)):
            o = outline(off)
            pts.append(np.c_[o, np.full(len(o), w)])
        return mf.Manifold.hull_points(self.to_world(np.vstack(pts)).astype(np.float32))

    def vamp_surface(self, u, v):
        """Top of the toe box at (u, v): a half-ellipse across, a = half-width less the ledge."""
        us = np.array([s[0] for s in VAMP])
        hs = np.array([s[1] for s in VAMP])
        h = np.interp(u, us, hs)
        a = half_width(u) - LEDGE
        t = np.clip(v / a, -1, 1)
        w = SOLE_H + (h - SOLE_H) * np.sqrt(1 - t * t)
        # the normal of the ellipse (v/a)^2 + ((w-SOLE_H)/(h-SOLE_H))^2 = 1, in (v, w), u ignored
        n = np.array([0.0, t / a, np.sqrt(1 - t * t) / (h - SOLE_H)])
        return np.array([u, v, w]), n / np.linalg.norm(n)

    def vamp(self):
        pts = []
        for u, h in VAMP:
            a = half_width(u) - LEDGE
            for k in np.linspace(0, np.pi, 33):
                pts.append([u, a * np.cos(k), SOLE_H + (h - SOLE_H) * np.sin(k)])
                pts.append([u, a * np.cos(k), SOLE_H - 1.0])          # down into the sole
        return mf.Manifold.hull_points(self.to_world(np.array(pts)).astype(np.float32))

    def _bar(self, centres, r):
        """Spheres along `centres` (foot coords), hulled in pairs: a rod lying on the surface."""
        ball = mf.Manifold.sphere(r, 16)
        w = self.to_world(np.array(centres))
        rods = [mf.Manifold.batch_hull([ball.translate(w[i].tolist()), ball.translate(w[i + 1].tolist())])
                for i in range(len(w) - 1)]
        return mf.Manifold.batch_boolean(rods, mf.OpType.Add)

    def laces(self):
        bars = []
        for u in LACES_U:
            a = half_width(u) - LEDGE
            cs = []
            for v in np.linspace(-LACE_SPAN * a, LACE_SPAN * a, 9):
                p, n = self.vamp_surface(u, v)
                cs.append(p + n * (LACE_PROUD - LACE_R))
            bars.append(self._bar(cs, LACE_R))
        return mf.Manifold.batch_boolean(bars, mf.OpType.Add)

    def eyelets(self):
        cut = []
        for u in LACES_U:
            a = half_width(u) - LEDGE
            for s in (-1, 1):
                p, n = self.vamp_surface(u, s * (LACE_SPAN * a + 1.3))
                c = mf.Manifold.cylinder(EYELET_DEPTH + 1.0, EYELET_D / 2, EYELET_D / 2, 24)
                # a cylinder along +z, turned to point along -n, its mouth 1.0 above the surface
                z = np.array([0, 0, 1.0])
                nn = -n
                ax = np.cross(z, nn)
                ang = np.degrees(np.arccos(np.clip(np.dot(z, nn), -1, 1)))
                if np.linalg.norm(ax) > 1e-6:
                    c = c.rotate(self._euler_from_axis_angle(ax / np.linalg.norm(ax), ang))
                start = self.to_world(p + n * 1.0)[0]
                cut.append(c.translate(start.tolist()))
        return mf.Manifold.batch_boolean(cut, mf.OpType.Add)

    def _euler_from_axis_angle(self, axis, ang):
        R = trimesh.transformations.rotation_matrix(np.radians(ang), axis)
        # foot-local -> world: rotate the axis too
        M = np.c_[self.ex, self.ey, self.ez]
        R3 = M @ R[:3, :3] @ M.T
        sy = np.hypot(R3[0, 0], R3[1, 0])
        x = np.degrees(np.arctan2(R3[2, 1], R3[2, 2]))
        y = np.degrees(np.arctan2(-R3[2, 0], sy))
        z = np.degrees(np.arctan2(R3[1, 0], R3[0, 0]))
        return [x, y, z]

    def seam(self):
        a = half_width(SEAM_U) - LEDGE
        cs = []
        for v in np.linspace(-a * 0.97, a * 0.97, 25):
            p, n = self.vamp_surface(SEAM_U, v)
            cs.append(p + n * (SEAM_PROUD - SEAM_R))
        return self._bar(cs, SEAM_R)

    def envelope(self, grow=4.0, grow_h=4.0, u_from=-7.0):
        """The toe box grown out and up: v3's boot inside this, in front of the ankle, is cut
        away so the new toe box, laces and seam are the surface (2026-12-04: on the left foot
        v3's bulkier boot covered all of them)."""
        pts = []
        for u, h in VAMP:
            if u < u_from:
                continue
            # toward the ankle the envelope comes down onto the toe box itself, so the cut
            # slopes back into the boot instead of leaving an upright face (first try did)
            t = np.clip((u - u_from) / 8.0, 0, 1)
            a = half_width(u) - LEDGE + 0.6 + (grow - 0.6) * t
            gh = 0.6 + (grow_h - 0.6) * t
            for k in np.linspace(0, np.pi, 33):
                pts.append([u, a * np.cos(k), SOLE_H + (h - SOLE_H + gh) * np.sin(k)])
                pts.append([u, a * np.cos(k), -1.0])
            if u == VAMP[-1][0]:
                for k in np.linspace(0, np.pi, 33):
                    pts.append([u + grow, a * np.cos(k), -1.0])
        return mf.Manifold.hull_points(self.to_world(np.array(pts)).astype(np.float32))

    def collar(self, body_tm, r=1.1):
        """A rolled edge where the toe box disappears under v3's trouser hem, so the line the cut
        leaves reads as a collar, not a torn edge (2026-12-04, from the first v4 renders)."""
        from trimesh.proximity import ProximityQuery
        pts = []
        for k in np.linspace(0.08, np.pi - 0.08, 31):
            prev = None
            for u in np.arange(VAMP[0][0], 8.0, 0.25):
                h = np.interp(u, [q[0] for q in VAMP], [q[1] for q in VAMP])
                a = half_width(u) - LEDGE
                q = np.array([u, a * np.cos(k), SOLE_H + (h - SOLE_H) * np.sin(k)])
                inside = body_tm.contains(self.to_world(q + np.array([0, 0, 0.4]) * 0 +
                                                        self._out(u, k) * 0.4))[0]
                if prev and not inside:
                    pts.append(self.to_world(q + self._out(u, k) * (r * 0.6))[0])
                    break
                prev = inside
        if len(pts) < 2:
            return None
        ball = mf.Manifold.sphere(r, 16)
        rods = [mf.Manifold.batch_hull([ball.translate(pts[i].tolist()), ball.translate(pts[i + 1].tolist())])
                for i in range(len(pts) - 1)
                if np.linalg.norm(pts[i + 1] - pts[i]) < 6.0]
        return mf.Manifold.batch_boolean(rods, mf.OpType.Add) if rods else None

    def _out(self, u, k):
        """The toe box's outward normal at station u, angle k round its cross-section (foot coords)."""
        h = np.interp(u, [q[0] for q in VAMP], [q[1] for q in VAMP])
        a = half_width(u) - LEDGE
        n = np.array([0.0, np.cos(k) / a, np.sin(k) / (h - SOLE_H)])
        return n / np.linalg.norm(n)

    def front_cut(self, u_top=-6.5, w_top=16.5, lean=20.0, top=30.0):
        """Everything of v3's boot in front of a plane leaning back `lean` degrees, through
        the toe box's back top (u_top, w_top): cut away so the new toe box is the surface.
        It replaced envelope() (2026-12-04): that cut ran almost along the boot's surface and
        left flaps 0.25 mm thick standing out beside the toe box (print_fidelity flagged five)."""
        t = np.tan(np.radians(lean))
        u_at = lambda w: u_top - (w - w_top) * t
        pts = []
        for w in (-1.0, top):
            for v in (-25.0, 25.0):
                pts.append([u_at(w), v, w])
                pts.append([40.0, v, w])
        return mf.Manifold.hull_points(self.to_world(np.array(pts)).astype(np.float32))

    def prism(self, off, z0, z1):
        """The sole outline (grown by off) as a prism from z0 to z1 above the base."""
        o = outline(off)
        pts = np.vstack([np.c_[o, np.full(len(o), z0)], np.c_[o, np.full(len(o), z1)]])
        return mf.Manifold.hull_points(self.to_world(pts).astype(np.float32))


def base_disc():
    r = B.BASE_D / 2
    prof = [(0, 0), (r, 0), (r, BASE_H - B.BASE_CH), (r - B.BASE_CH, BASE_H), (0, BASE_H)]
    disc = mf.Manifold.revolve(mf.CrossSection([prof]), circular_segments=180)
    return disc.translate([B.BASE_CENTRE[0], B.BASE_CENTRE[1], 0])


def build():
    OUT.mkdir(exist_ok=True)
    fig = B.sharpen_face(B.load_figure())          # v3's figure and face, same frame
    feet = [Foot(fig, n) for n in FEET]
    body = man(fig)
    # v3's feet below the cupsole's top are cut away: the cupsole takes their place
    clip = mf.Manifold.cube([200, 200, Z_B + SOLE_H + 50], True).translate([0, 0, (Z_B + SOLE_H + 50) / 2 - 50])
    for f in feet:
        clip = clip - f.prism(0.0, -60, SOLE_H + 0.01)
    body = body - clip
    for f in feet:
        body = body - f.front_cut()
    body_tm = B.to_trimesh(body)
    parts = [body]
    for name in B.PLATES:                          # v3's OBC nameplate and cap badge, and the chain
        T = B.place_plate(fig, name)
        pl = B.plate_mesh(name)
        pl.apply_transform(T)
        parts.append(man(pl))
    parts += [man(l) for l in B.chain_links(fig)]
    shoes, cut = [], []
    for f in feet:
        s = f.sole() + f.vamp() + f.laces() + f.seam()
        if COLLAR:
            c = f.collar(body_tm)
            if c is not None:
                s = s + c
        shoes.append(s)
        cut.append(f.eyelets())
    parts += shoes
    whole = mf.Manifold.batch_boolean(parts, mf.OpType.Add) + base_disc()
    whole = whole - mf.Manifold.batch_boolean(cut, mf.OpType.Add)
    if whole.status() != mf.Error.NoError:
        raise SystemExit(f"v4: not a manifold ({whole.status()})")

    m = B.to_trimesh(whole)
    # written to STL (float32), vertices a micron apart landed on one point and 12 edges came
    # back open (2026-12-04): merge them first, drop the faces that collapse, and check it
    # reloads closed
    m.merge_vertices(digits_vertex=4)
    m.update_faces(m.nondegenerate_faces())
    m.remove_unreferenced_vertices()
    # the merge can leave flat slivers (two faces back to back, no volume) where the collar
    # meets the cut boot: drop them, and stop if anything with volume would be dropped
    comps = m.split(only_watertight=False)
    keep = [c for c in comps if abs(c.volume) > 1.0]
    lost = sum(abs(c.volume) for c in comps if abs(c.volume) <= 1.0)
    if len(keep) != 1:
        raise SystemExit(f"v4: {len(keep)} bodies with volume after the merge")
    m = keep[0]
    print(f"dropped {len(comps) - 1} flat slivers ({lost:.3f} mm3 in all)")
    m.export(OUT / "urban_kid_v4_one_piece.stl")
    chk = trimesh.load(OUT / "urban_kid_v4_one_piece.stl")
    print(f"reloaded from STL: watertight {chk.is_watertight}, {len(chk.split(only_watertight=False))} body")
    # the shoes alone (with the base) for close-up renders and checks
    sh = B.to_trimesh(mf.Manifold.batch_boolean(shoes, mf.OpType.Add) - mf.Manifold.batch_boolean(cut, mf.OpType.Add))
    sh.export(OUT / "v4_shoes_only.stl")
    for f in feet:
        print(f"{f.name}: sole centre ({f.o[0]:.1f}, {f.o[1]:.1f}), toe {FEET[f.name].round(3)}")
    print(f"v4: {len(m.split())} body, watertight {m.is_watertight}, {len(m.faces)} faces, "
          f"extents {m.extents.round(1)}, {m.volume / 1000:.1f} cm3")
    return m, feet


if __name__ == "__main__":
    build()
