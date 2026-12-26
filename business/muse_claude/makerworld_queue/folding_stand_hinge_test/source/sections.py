import trimesh, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from coupon import P
from matplotlib.path import Path
from matplotlib.patches import PathPatch
def sec(path, x):
    m = trimesh.load(path); s = m.section(plane_origin=[x,0,0], plane_normal=[1,0,0])
    if s is None: return []
    loops = [np.asarray(e)[:, 1:] for e in s.discrete]
    return [loops]
fig, ax = plt.subplots(1, 3, figsize=(15, 5.6))
cols = {'frame': '#0C2340', 'kick': '#6f8fb5', 'fork': '#6f8fb5'}
def draw(a, items, x, title, xl, yl):
    for path, key in items:
        for loops in sec(path, x):
            verts = []; codes = []
            for L in loops:
                verts += L.tolist() + [L[0].tolist()]; codes += [Path.MOVETO] + [Path.LINETO] * (len(L) - 1) + [Path.CLOSEPOLY]
            a.add_patch(PathPatch(Path(verts, codes), fc=cols[key], ec='k', lw=0.6, alpha=0.9))
    a.set_aspect('equal'); a.set_xlim(*xl); a.set_ylim(*yl); a.set_title(title, fontsize=11)
    a.set_xlabel('along the holder, mm'); a.set_ylabel('thickness, mm (face up)')
yk, ys = P['y_k'], P['y_s']
draw(ax[0], [('out/pose_kick_folded.stl','kick'), ('out/pose_frame.stl','frame')], 28.55,
     'Hinge catch, folded (as printed)\nnub sits in the folded dimple', (yk-12, yk+6), (-9, 8))
draw(ax[1], [('out/pose_kick_open.stl','kick'), ('out/pose_frame.stl','frame')], 28.55,
     'Hinge catch, open and locked at 34.5 deg\nnub clicks into the open dimple; top end on the stop', (yk-12, yk+6), (-9, 8))
draw(ax[2], [('out/pose_frame.stl','frame'), ('out/pose_fork_open.stl','fork')], 11.0,
     'Shelf open at 90 deg\nface of the shelf rests flat on the stop tooth', (ys-8, ys+8), (-4, 24))
plt.tight_layout(); plt.savefig('out/SECTIONS_locked.png', dpi=130)
print('ok')
