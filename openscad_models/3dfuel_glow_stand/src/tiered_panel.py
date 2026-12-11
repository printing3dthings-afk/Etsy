"""Three-tier lithophane: each 3D-Fuel logo colour gets its own thickness.
usage: python3 tiered_panel.py LOGO.png OUTDIR"""
import sys, os, numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lithophane_kit as K

# colour -> thickness (mm). Thinner = brighter. Background stays T_MAX (dimmest).
TIERS = {"green": ((180, 212, 60), 0.8), "orange": ((245, 125, 32), 1.4), "blue": ((0, 140, 190), 2.0)}

def masks(path):
    a = np.asarray(Image.open(path).convert("RGBA")).astype(float)
    al = a[..., 3] / 255
    mag = (abs(a[..., 0] - 161) < 45) & (a[..., 1] < 70) & (abs(a[..., 2] - 108) < 55)
    al[mag] = 0; al[175:192, 385:] = 0; al[219:235, 100:] = 0   # tagline, (R) mark
    rgb = a[..., :3]
    names = list(TIERS)
    d = np.stack([((rgb - np.array(TIERS[n][0])) ** 2).sum(-1) for n in names], -1)
    lab = d.argmin(-1)
    ys, xs = np.where(al > 0.5)
    box = (ys.min(), ys.max() + 1, xs.min(), xs.max() + 1)
    return {n: (al * (lab == i))[box[0]:box[1], box[2]:box[3]] for i, n in enumerate(names)}

def main(path, outdir):
    ms = masks(path)
    lh, lw = next(iter(ms.values())).shape
    inner_w = K.PANEL_W_MAX - 2 * (K.FRAME + K.MARGIN)
    inner_h = K.PANEL_H_MAX - 2 * (K.FRAME + K.MARGIN) - K.SLOT_HIDDEN
    s = min(inner_w / lw, inner_h / lh)
    logo_w, logo_h = lw * s, lh * s
    panel_h = max(K.PANEL_H_MIN, logo_h + 2 * (K.FRAME + K.MARGIN) + K.SLOT_HIDDEN)
    nx, ny = int(round(K.PANEL_W_MAX / K.RES)) + 1, int(round(panel_h / K.RES)) + 1
    gw, gh = int(round(logo_w / K.RES)), int(round(logo_h / K.RES))
    sub = np.zeros((gh, gw))
    for n, m in ms.items():
        # upscale 4x, smooth, re-threshold -> clean edge, then down to the 0.2 mm grid
        up = Image.fromarray((m * 255).astype(np.uint8)).resize((lw * 4, lh * 4), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.5))
        u = np.clip((np.asarray(up) / 255.0 - 0.5) * 6 + 0.5, 0, 1)
        g = Image.fromarray((u * 255).astype(np.uint8)).resize((gw, gh), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
        sub += (np.asarray(g) / 255.0) * (K.T_MAX - TIERS[n][1])
    z = np.full((ny, nx), K.T_MAX)
    ox = (nx - gw) // 2
    oy = (ny - int(round(K.SLOT_HIDDEN / K.RES)) - gh) // 2
    z[oy:oy + gh, ox:ox + gw] = K.T_MAX - np.clip(sub, 0, K.T_MAX - K.T_MIN)
    np.save(os.path.join(outdir, "tiered_z.npy"), z)
    z = z[:, ::-1]
    mesh = K.heightmap_mesh(z, K.RES)
    out = os.path.join(outdir, "lithophane_panel_3dfuel_3tone")
    mesh.export(out + ".stl"); mesh.export(out + ".3mf")
    print(f"panel {K.PANEL_W_MAX} x {panel_h:.1f} mm, logo {logo_w:.1f} x {logo_h:.1f}, watertight={mesh.is_watertight}, "
          f"thickness {z.min():.2f}-{z.max():.2f}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
