"""Add the OBC brand mark under the 3D-Fuel glow stand's base (Scott's standing rule).
python3 add_obc_to_stand.py IN.stl OUT_PREFIX"""
import sys
from pathlib import Path
import numpy as np, trimesh
from manifold3d import Manifold, Mesh
sys.path.insert(0, "/mnt/project-files/model_pipeline/tools")
from models import brand_mark, to_trimesh
src, out = sys.argv[1], sys.argv[2]
t = trimesh.load(src, force="mesh")
m = Manifold(Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))
# base 112 x 80; push-out hole r=7 centred (56, 43.4). Mark centred at (56, 20): >2 mm from hole and edges.
marked = brand_mark(m, cap=9.0, at=(56.0, 20.0))
r = to_trimesh(marked)
assert r.is_watertight
print("volume before", round(t.volume,1), "after", round(r.volume,1), "removed mm3", round(t.volume-r.volume,1))
print("extents", np.round(r.extents,2), "bounds", np.round(r.bounds,2).tolist())
r.export(out + ".stl"); r.export(out + ".3mf")
