from coupon import build, P
import trimesh, numpy as np
h = P['T'] / 2
p = build()
def rot(m, yc, ang): return m.translate((0, -yc, -h)).rotate((ang, 0, 0)).translate((0, yc, h))
def save(m, f):
    mm = m.to_mesh(); trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts)).export(f)
save(p['frame'], 'out/pose_frame.stl')
save(p['kick'], 'out/pose_kick_folded.stl'); save(p['fork'], 'out/pose_fork_folded.stl')
save(rot(p['kick'], P['y_k'], P['beta']), 'out/pose_kick_open.stl')
save(rot(p['fork'], P['y_s'], 90.0), 'out/pose_fork_open.stl')
