"""Product silhouette masks and overlap checks for captions.

Masks: renders/<slug>/masks/mask_####.png, 360x480, white = product (parts + nozzle), one per rendered
frame. They come from pipeline/mask_probe.py, a fast object-index pass in Blender on the same job file,
so camera and animation match the picture. No re-render of the picture is needed.
"""
import os
import numpy as np
from PIL import Image, ImageFilter

# output crop of the 1440x1920 master (the render is 720x960, same proportions)
VERT_X = (0.125, 0.875)          # 180..1260 of 1440
SQ_Y = (230 / 1920, 1670 / 1920)  # y 230..1670 of 1920


def load_mask(mask_dir, f, fmt):
    p = os.path.join(mask_dir, f"mask_{f:04d}.png")
    if not os.path.exists(p):
        return None
    m = Image.open(p).convert("L").filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(5))
    a = np.asarray(m) > 127
    H, W = a.shape
    if fmt == "vertical":
        return a[:, int(round(W * VERT_X[0])):int(round(W * VERT_X[1]))]
    return a[int(round(H * SQ_Y[0])):int(round(H * SQ_Y[1])), :]


def row_extent(mask):
    """(top, bottom) fractions of the mask height that contain product pixels, or None."""
    rows = np.where(mask.sum(1) >= 2)[0]
    if not len(rows):
        return None
    return rows.min() / mask.shape[0], (rows.max() + 1) / mask.shape[0]


def overlap_frac(mask, box, W, H):
    """Share of the caption box area that is product. box = (x0, y0, x1, y1) in output pixels."""
    mh, mw = mask.shape
    x0, y0, x1, y1 = box
    a = int(max(0, x0) / W * mw); b = int(min(W, x1) / W * mw)
    c = int(max(0, y0) / H * mh); d = int(min(H, y1) / H * mh)
    if b <= a or d <= c:
        return 0.0
    return float(mask[c:d, a:b].mean())
