"""Renders: display copies stood upright (front facing the camera, -y), in the file's own colours.
    python3 render_all.py DIR SLUG
Print files are face down and mirrored; here x -> -x, y_display = z_print, z_display = y_print."""
import sys, subprocess, numpy as np, trimesh
from pathlib import Path
T = "/mnt/project-files/model_pipeline/tools/blender_render.py"
RGB = {"white": "0.95,0.95,0.94", "red": "0.78,0.063,0.18", "skin": "0.91,0.725,0.588", "navy": "0.047,0.137,0.25"}
d, slug = Path(sys.argv[1]), sys.argv[2]
tmp = Path("/home/user/rend") / slug; tmp.mkdir(parents=True, exist_ok=True)
parts = []
for c in RGB:
    m = trimesh.load(d / f"{slug}_{c}.stl", force="mesh", process=False)
    v = m.vertices
    m.vertices = np.c_[-v[:, 0], v[:, 2], v[:, 1]]
    m.invert()  # mirror flips handedness; turn the faces back outward
    p = tmp / f"{c}.stl"; m.export(p); parts.append((p, RGB[c]))
def render(out, az, el, res="1000"):
    cmd = ["python3", T] + sum([["--part", f"{p}:{c}"] for p, c in parts], []) + \
          ["--samples", "48", "--azimuth", str(az), "--elevation", str(el), "--resolution", res, "-o", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(out.name, (r.stdout.strip().splitlines() or [r.stderr[-300:]])[-1])
render(d / f"RENDER_{slug}_front.png", 0, 6)
render(d / f"RENDER_{slug}_three_quarter.png", -28, 14)
render(d / f"RENDER_{slug}_back_obc.png", 180, 6)
