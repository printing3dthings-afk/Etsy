#!/usr/bin/env python3
"""Mesh steps a multi-part model needs that OpenSCAD 2021 does badly (2026-10-13;
moved here from christmas_lanterns/lantern_mesh.py when the village
accessories became its second user).

    part_mesh.py check part.stl ...              each part closed; every pair disjoint
    part_mesh.py union out.stl part.stl ...      one body, for product_gate
    part_mesh.py wrap flat.stl out.stl --radius R --z Z [--minus m.stl ...]

check and union use manifold3d. CGAL took 3.5 hours to union Santa's
workshop's four parts and would not union imported STLs at all; manifold
does both in seconds and refuses an open mesh rather than guessing. Parts that
only touch do not weld: export them sunk a hair into each other for the union.

wrap bends a relief built flat (x along a face, y up, z out of it) round a
cylinder: x becomes the angle x / radius, y height above --z, z the distance
out from --radius. The flat mesh is subdivided first so its long triangles
follow the curve, and anything named by --minus is cut from the result, so a
relief wrapped a hair into its glass comes out touching it, not inside it.
"""
import argparse, itertools, math, sys
import numpy as np
import trimesh
import manifold3d as mf


def to_manifold(m: trimesh.Trimesh, name: str) -> mf.Manifold:
    # From the raw triangle soup, merged by manifold itself: CGAL writes two
    # solids that touch along a line as one edge shared by four faces, which
    # trimesh's own vertex merge turns into a non-manifold mesh manifold refuses.
    tri = np.asarray(m.vertices, np.float64)[np.asarray(m.faces)].reshape(-1, 3)
    mesh = mf.Mesh(vert_properties=tri.astype(np.float32), tri_verts=np.arange(len(tri), dtype=np.uint32).reshape(-1, 3))
    # 2026-12-21: manifold3d 4.0 returns the merged Mesh and leaves this one as it was (3.5.5,
    # which requirements-cad.txt pins, merged in place and returned a bool). Unmerged, every
    # part is a triangle soup and the constructor refuses it as "Not manifold", so union failed
    # on parts that were closed. Take the returned mesh when there is one.
    merged = mesh.merge()
    if isinstance(merged, mf.Mesh):
        mesh = merged
    out = mf.Manifold(mesh)
    if out.status() != mf.Error.NoError:
        sys.exit(f"{name}: manifold3d refuses it ({out.status()}) -- not a closed mesh")
    return out


def to_trimesh(m: mf.Manifold) -> trimesh.Trimesh:
    g = m.to_mesh()
    t = trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=True)
    # Drop sheets that enclose nothing. The drum's welded union came back with
    # thirteen two-triangle back-to-back slivers beside its one real body, each
    # sharing an edge with it, so the body read as open (2026-10-13).
    cc = trimesh.graph.connected_components(t.face_adjacency, nodes=np.arange(len(t.faces)), min_len=1)
    keep = [c for c in cc if len(c) > 4 or abs(t.submesh([c], append=True).volume) > 1e-6]
    if len(keep) < len(cc):
        t = t.submesh(keep, append=True)
    return t


def load(path: str) -> mf.Manifold:
    return to_manifold(trimesh.load(path, force="mesh"), path)


def check(paths):
    ok = True
    ms = {}
    for p in paths:
        t = trimesh.load(p, force="mesh")
        ms[p] = to_manifold(t, p)
        print(f"  {'ok  ' if t.is_watertight else 'OPEN'}  {p}: {ms[p].volume():.1f} mm3, {len(t.faces)} faces")
        ok &= t.is_watertight
    for a, b in itertools.combinations(paths, 2):
        # parts that only touch come back with float32 noise: the hex lantern's
        # art, built on its glass's face, read 0.06 mm3 over ~1500 mm2 of contact
        v = (ms[a] ^ ms[b]).volume()
        if v > 0.1:
            ok = False
            print(f"  OVERLAP {a} / {b}: {v:.3f} mm3")
    print("PARTS OK: closed, no two overlap" if ok else "PARTS FAIL")
    return ok


def union(out, paths):
    u = mf.Manifold.batch_boolean([load(p) for p in paths], mf.OpType.Add)
    # Shells with no volume are leftovers of the weld, where two parts' faces
    # only touched (the Victorian Bay shop's arrows at their panes' edges,
    # 2026-10-26): they hold no plastic, but the gate counted each as a
    # floating body. Dropped, and said so.
    pieces = u.decompose()
    keep = [p for p in pieces if p.volume() > 1e-3]
    if len(keep) < len(pieces):
        print(f"  dropped {len(pieces) - len(keep)} empty shell(s) left by the weld "
              f"({sum(p.volume() for p in pieces if p.volume() <= 1e-3):.2e} mm3)")
        u = mf.Manifold.batch_boolean(keep, mf.OpType.Add)
    t = to_trimesh(u)
    t.export(out)
    print(f"{out}: {u.volume():.1f} mm3, {len(t.faces)} faces, watertight {t.is_watertight}, bodies {len(t.split(only_watertight=False))}")


def wrap(flat, out, radius, z, minus, step):
    # Weld first: where two pieces of the stepped relief touch along a line (the
    # drum's snowman, at its waist), the line stays a four-face edge through any
    # boolean, and trimesh -- and so product_gate -- reads the part as open. A
    # copy shifted 0.003 mm across the face turns each such line into a sliver
    # of overlap, and the union closes it (2026-10-13).
    m0 = to_manifold(trimesh.load(flat, force="mesh"), flat)
    m0 = mf.Manifold.batch_boolean([m0, m0.translate([0.003, 0, 0]), m0.translate([0, 0.003, 0])], mf.OpType.Add)
    t = to_trimesh(m0)
    v, f = trimesh.remesh.subdivide_to_size(t.vertices, t.faces, max_edge=step)
    x, y, d = v[:, 0], v[:, 1], v[:, 2]
    a, r = x / radius, radius + d
    w = np.column_stack([r * np.cos(a), r * np.sin(a), y + z])
    m = to_manifold(trimesh.Trimesh(w, f, process=False), flat)
    for p in minus:
        m = m - load(p)
    t = to_trimesh(m)
    t.export(out)
    print(f"{out}: {m.volume():.1f} mm3, {len(t.faces)} faces, watertight {t.is_watertight}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("parts", nargs="+")
    u = sub.add_parser("union"); u.add_argument("out"); u.add_argument("parts", nargs="+")
    w = sub.add_parser("wrap"); w.add_argument("flat"); w.add_argument("out")
    w.add_argument("--radius", type=float, required=True); w.add_argument("--z", type=float, default=0)
    w.add_argument("--minus", action="append", default=[]); w.add_argument("--step", type=float, default=1.0)
    a = ap.parse_args()
    if a.cmd == "check":
        sys.exit(0 if check(a.parts) else 1)
    if a.cmd == "union":
        union(a.out, a.parts)
    if a.cmd == "wrap":
        wrap(a.flat, a.out, a.radius, a.z, a.minus, a.step)


if __name__ == "__main__":
    main()
