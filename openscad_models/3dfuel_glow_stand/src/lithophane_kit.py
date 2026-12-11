#!/usr/bin/env python3
"""Logo lithophane panel + LED tea-light stand for the 3D-Fuel Versus Reel.

  python3 lithophane_kit.py stand OUTDIR
  python3 lithophane_kit.py panel LOGO.png OUTDIR [--invert]

Units: mm. Every file is exported in print orientation.

Panel: front face flat on the bed (smooth plate side faces the viewer), relief on
top. The image is mirrored so it reads correctly from the front. Logo pixels are
thin (bright when lit); background is thick (dim). --invert swaps that.

Tea light: a common tea light is about 38 mm wide by 16 mm high (Wikipedia,
"Tealight"); LED tea lights are sold at about 1.4-1.5 in (36-38 mm) wide. The
pocket is 41 mm wide so either fits loosely.
"""
import sys, os
import numpy as np
import trimesh
from PIL import Image, ImageFilter

# ---- shared dimensions -------------------------------------------------------
PANEL_W_MAX, PANEL_H_MAX = 100.0, 75.0
T_MIN, T_MAX = 0.8, 3.0          # lithophane thickness range
FRAME = 4.0                      # full-thickness border
MARGIN = 3.0                     # gap between frame and logo
SLOT_HIDDEN = 5.0                # bottom strip that sits in the stand's slot
RES = 0.2                        # mm per heightmap cell
PANEL_H_MIN = 60.0               # keeps a wide logo's panel tall enough to glow

SLOT_W = PANEL_W_MAX + 1.0       # 101 mm
SLOT_T = T_MAX + 0.4             # 3.4 mm
SLOT_DEPTH = 5.0
BASE_W, BASE_D, BASE_H = 112.0, 80.0, 8.0
SLOT_Y0 = 10.0                   # front face of the slot
POCKET_D, POCKET_DEPTH = 41.0, 4.0
POCKET_GAP = 30.0                # slot back face to tea-light centre
PUSH_HOLE_D = 14.0
REFL_R_IN, REFL_WALL, REFL_H = 30.6, 2.4, 55.0


def heightmap_mesh(z, res):
    """Watertight solid: flat bottom at z=0, top surface from the height grid z[row, col]."""
    ny, nx = z.shape
    xs = np.arange(nx) * res
    ys = (ny - 1 - np.arange(ny)) * res          # row 0 = top of panel = max Y
    X, Y = np.meshgrid(xs, ys)
    top = np.column_stack([X.ravel(), Y.ravel(), z.ravel()])
    idx = np.arange(nx * ny).reshape(ny, nx)
    a, b, c, d = idx[:-1, :-1], idx[:-1, 1:], idx[1:, :-1], idx[1:, 1:]
    # top faces, normals +Z (rows go downward in Y, so wind accordingly)
    f_top = np.concatenate([np.column_stack([a.ravel(), c.ravel(), b.ravel()]),
                            np.column_stack([b.ravel(), c.ravel(), d.ravel()])])
    # boundary loop (counter-clockwise seen from above)
    loop = np.concatenate([idx[-1, :], idx[::-1, -1][1:], idx[0, ::-1][1:], idx[:, 0][1:-1]])
    n_top = len(top)
    bot = top[loop].copy(); bot[:, 2] = 0.0
    centre = np.array([[xs[-1] / 2, ys[0] / 2, 0.0]])
    verts = np.vstack([top, bot, centre])
    nb = len(loop); bi = n_top + np.arange(nb); ci = n_top + nb
    nxt = np.roll(np.arange(nb), -1)
    # side walls
    f_side = np.concatenate([np.column_stack([loop, bi, loop[nxt]]),
                             np.column_stack([loop[nxt], bi, bi[nxt]])])
    # bottom fan, normals -Z
    f_bot = np.column_stack([np.full(nb, ci), bi[nxt], bi])
    m = trimesh.Trimesh(verts, np.vstack([f_top, f_side, f_bot]), process=True)
    trimesh.repair.fix_normals(m)
    return m


def make_panel(logo_path, outdir, invert=False):
    im = Image.open(logo_path).convert("RGBA")
    arr = np.asarray(im).astype(float)
    alpha = arr[..., 3] / 255.0
    lum = (0.299 * arr[..., 0] + 0.587 * arr[..., 1] + 0.114 * arr[..., 2]) / 255.0
    if alpha.min() < 0.5:            # transparent PNG: logo = opaque pixels
        mask = alpha
    else:                            # flat image: logo = anything not near-white
        mask = np.clip((0.92 - lum) / 0.25, 0, 1)
    ys, xs = np.where(mask > 0.5)
    mask = mask[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    lh, lw = mask.shape

    inner_w = PANEL_W_MAX - 2 * (FRAME + MARGIN)
    inner_h_max = PANEL_H_MAX - 2 * (FRAME + MARGIN) - SLOT_HIDDEN
    scale = min(inner_w / lw, inner_h_max / lh)       # mm per source pixel
    logo_w, logo_h = lw * scale, lh * scale
    panel_w = PANEL_W_MAX
    panel_h = max(PANEL_H_MIN, logo_h + 2 * (FRAME + MARGIN) + SLOT_HIDDEN)
    nx, ny = int(round(panel_w / RES)) + 1, int(round(panel_h / RES)) + 1

    m_img = Image.fromarray((mask * 255).astype(np.uint8)).resize(
        (int(round(logo_w / RES)), int(round(logo_h / RES))), Image.LANCZOS)
    m_img = m_img.filter(ImageFilter.GaussianBlur(0.6))   # soft 0.1 mm edge, no stair-steps
    lm = np.asarray(m_img).astype(float) / 255.0
    if invert:
        lm = 1.0 - lm

    z = np.full((ny, nx), T_MAX)
    # logo centred in the visible window (above the strip hidden in the slot)
    ox = (nx - lm.shape[1]) // 2
    visible = ny - int(round(SLOT_HIDDEN / RES))
    oy = (visible - lm.shape[0]) // 2
    z[oy:oy + lm.shape[0], ox:ox + lm.shape[1]] = T_MAX - (T_MAX - T_MIN) * lm
    z = z[:, ::-1]                       # mirror: reads correctly from the bed side
    mesh = heightmap_mesh(z, RES)
    base = os.path.splitext(os.path.basename(logo_path))[0]
    out = os.path.join(outdir, f"lithophane_panel_{base}")
    mesh.export(out + ".stl"); mesh.export(out + ".3mf")
    print(f"panel {panel_w:.1f} x {panel_h:.1f} mm, logo {logo_w:.1f} x {logo_h:.1f} mm, "
          f"watertight={mesh.is_watertight}, faces={len(mesh.faces)}")
    return mesh


def make_stand(outdir):
    from trimesh.creation import box, cylinder
    def bx(x0, x1, y0, y1, z0, z1):
        b = box(extents=[x1 - x0, y1 - y0, z1 - z0])
        b.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]); return b
    def cyl(cx, cy, r, z0, z1, sections=128):
        c = cylinder(radius=r, height=z1 - z0, sections=sections)
        c.apply_translation([cx, cy, (z0 + z1) / 2]); return c

    hw = BASE_W / 2
    base = bx(-hw, hw, 0, BASE_D, 0, BASE_H)
    slot = bx(-SLOT_W / 2, SLOT_W / 2, SLOT_Y0, SLOT_Y0 + SLOT_T, BASE_H - SLOT_DEPTH, BASE_H + 1)
    cy = SLOT_Y0 + SLOT_T + POCKET_GAP
    pocket = cyl(0, cy, POCKET_D / 2, BASE_H - POCKET_DEPTH, BASE_H + 1)
    push = cyl(0, cy, PUSH_HOLE_D / 2, -1, BASE_H + 1, 64)
    ro = REFL_R_IN + REFL_WALL
    ring = trimesh.boolean.difference([cyl(0, cy, ro, BASE_H - 0.01, BASE_H + REFL_H),
                                       cyl(0, cy, REFL_R_IN, BASE_H - 1, BASE_H + REFL_H + 1)], engine="manifold")
    back_half = bx(-ro - 1, ro + 1, cy + 6, cy + ro + 1, BASE_H - 1, BASE_H + REFL_H + 1)
    refl = trimesh.boolean.intersection([ring, back_half], engine="manifold")
    stand = trimesh.boolean.union([base, refl], engine="manifold")
    stand = trimesh.boolean.difference([stand, slot, pocket, push], engine="manifold")
    stand.apply_translation([hw, 0, 0])
    out = os.path.join(outdir, "tealight_stand")
    stand.export(out + ".stl"); stand.export(out + ".3mf")
    print(f"stand {BASE_W} x {BASE_D} x {BASE_H + REFL_H} mm, watertight={stand.is_watertight}, "
          f"volume={stand.volume / 1000:.1f} cm3, tea-light centre {POCKET_GAP + SLOT_T / 2:.1f} mm behind panel")
    return stand


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "stand":
        make_stand(sys.argv[2])
    elif cmd == "panel":
        make_panel(sys.argv[2], sys.argv[3], invert="--invert" in sys.argv)
