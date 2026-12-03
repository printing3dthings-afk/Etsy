#!/bin/bash
# Plush Polar Bear: export the four parts, drop zero-volume specks, report. Run from this folder.
set -e
export OPENSCADPATH=../../assets/openscad_libs
mkdir -p parts
# in parallel, but a failed export stops the build (2026-12-02: a parse error once left the
# old STLs in place and the slice ran on them)
pids=()
for p in fur muzzle eyes scarf; do
  openscad -o parts/$p.stl -D "part=\"$p\"" polar_bear.scad 2> parts/$p.log &
  pids+=($!)
done
for pid in "${pids[@]}"; do wait $pid || { echo "openscad failed:"; cat parts/*.log | grep -i error; exit 1; }; done
# OpenSCAD 2021's CGAL leaves zero-volume two-triangle specks where the arms
# meet the scarf (2026-12-02: 0.0 mm3 at x +-12.1, z 23.2). No material, but each
# counts as a body, so keep only bodies with volume.
python3 - <<'PY'
import trimesh
for p in ["fur", "muzzle", "eyes", "scarf"]:
    m = trimesh.load(f"parts/{p}.stl")
    bodies = [b for b in m.split(only_watertight=False) if abs(b.volume) > 1.0]
    out = trimesh.util.concatenate(bodies)
    out.export(f"parts/{p}.stl")
    print(p, len(bodies), "bodies", out.is_watertight, round(out.volume, 1), out.bounds.round(1).tolist())
PY
