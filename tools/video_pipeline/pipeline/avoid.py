"""Caption placement that avoids protected regions (e.g. the personalized name), and the check for it.

Per on-screen text item (hook, each caption, end-card lines), over the frames it is on screen:
  1. union of the product silhouette masks (product_mask.py, from mask_probe.py);
  2. candidates inside the item's search band: vertical = the full 15-65% safe band;
  3. pick the candidate with the least overlap with the protected region, then the least overlap
     with the product, then the one nearest the default position.
Protected regions (spec `protect_regions`) are boxes given as fractions of the product's bounding
box in each frame, so they follow the product. They apply to the turntable, lightup/reveal and end
phases only (not the flat build pose).
Check: FAIL if a text box overlaps a protected region by more than 3%. Overlap with the plain
product body is a WARNING only.
"""
import os
import numpy as np
from PIL import Image, ImageDraw

import product_mask as pm

MARGIN_PX = 6
PROTECTED_FAIL = 0.03


def caption_box(layout, W):
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    sizes = [d.textbbox((0, 0), ln, font=layout["fnt"]) for ln in layout["lines"]]
    pad = layout.get("box_pad", 0)
    bw = max(b[2] - b[0] for b in sizes) + pad * 2
    th = int(layout["fnt"].size * 1.12) * len(layout["lines"])
    top = th / 2 + (pad * 0.6 if pad else 0) + 8
    bot = th / 2 + (pad * 0.4 if pad else 0) + 10
    return dict(x0=(W - bw) / 2, x1=(W + bw) / 2, top=top, bot=bot)


def union_masks(mask_dir, frames, fmt):
    u = None
    for f in frames:
        m = pm.load_mask(mask_dir, f, fmt)
        if m is None:
            continue
        u = m if u is None else (u | m)
    return u


def product_bbox(mask):
    rows = np.where(mask.sum(1) >= 2)[0]; cols = np.where(mask.sum(0) >= 2)[0]
    if not len(rows) or not len(cols):
        return None
    H, W = mask.shape
    return (cols.min() / W, rows.min() / H, (cols.max() + 1) / W, (rows.max() + 1) / H)


def region_masks(mask_dir, frames, fmt, regions):
    u = None
    for f in frames:
        m = pm.load_mask(mask_dir, f, fmt)
        if m is None:
            continue
        bb = product_bbox(m)
        if bb is None:
            continue
        H, W = m.shape
        r = np.zeros_like(m)
        for rg in regions:
            fx0, fy0, fx1, fy1 = rg["box"]
            x0 = bb[0] + fx0 * (bb[2] - bb[0]); x1 = bb[0] + fx1 * (bb[2] - bb[0])
            y0 = bb[1] + fy0 * (bb[3] - bb[1]); y1 = bb[1] + fy1 * (bb[3] - bb[1])
            r[int(y0 * H):int(np.ceil(y1 * H)), int(x0 * W):int(np.ceil(x1 * W))] = True
        u = r if u is None else (u | r)
    return u


def overlap(mask, box, cy, W, H, margin=MARGIN_PX):
    if mask is None:
        return 0.0
    x0, x1 = box["x0"] - margin, box["x1"] + margin
    y0, y1 = cy - box["top"] - margin, cy + box["bot"] + margin
    return pm.overlap_frac(mask, (x0, y0, x1, y1), W, H)


def choose(layout, default_cy, band, H, W, prod, prot, step=4):
    """Move only to clear a protected region. Without one (or if the default is already clear) keep the default."""
    box = caption_box(layout, W)
    if prot is None:
        return int(default_cy), dict(note="no protected region in this phase")
    if overlap(prot, box, default_cy, W, H) <= PROTECTED_FAIL:
        return int(default_cy), dict(note="default already clear")
    lo = band[0] * H + box["top"]
    hi = band[1] * H - box["bot"]
    if hi < lo:
        return int(default_cy), dict(note="band too small")
    scored = []
    for cy in range(int(lo), int(hi) + 1, step):
        ro = overlap(prot, box, cy, W, H)
        po = overlap(prod, box, cy, W, H)
        scored.append((round(ro, 3), abs(cy - default_cy), round(po, 3), cy))
    scored.sort()
    ro, _, po, cy = scored[0]
    return cy, dict(protected_overlap=ro, product_overlap=po)


def segments(spec, ph):
    """[(phase, key, text, frames)] for hook and every caption, matching caption_at()."""
    out = [("hook", "hook", spec["hook"], list(range(ph["hook"], ph["build"])))]
    caps = spec.get("captions", {})
    order = ["build", "turntable", "lightup"]
    for i, k in enumerate(order):
        a, b = ph[k], ph[order[i + 1]] if i + 1 < len(order) else ph["end"]
        items = caps.get(k) or []
        items = items if isinstance(items, list) else [items]
        n = max(1, len(items))
        for j, it in enumerate(items):
            s0 = a + (b - a) * j / n; s1 = a + (b - a) * (j + 1) / n
            out.append((k, ("cap", it), it, list(range(int(s0), int(np.ceil(s1))))))
    return out


def place_all(spec, ph, L, fmt, W, H, mask_dir, search_band, tag_bottom_px=None):
    """Move hook/caption layouts in L to avoid protected regions. Returns a report list."""
    report = []
    have_masks = os.path.isdir(mask_dir) and any(n.startswith("mask_") for n in os.listdir(mask_dir))
    regions = spec.get("protect_regions") or []
    for phase, key, text, frames in segments(spec, ph):
        lay = L[key]
        prod = union_masks(mask_dir, frames, fmt) if have_masks else None
        use_prot = regions and phase in ("turntable", "lightup", "end")
        prot = region_masks(mask_dir, frames, fmt, regions) if (use_prot and have_masks) else None
        default = lay["cy"]
        if prod is None:
            cy, info = default, dict(note="no masks")
        else:
            cy, info = choose(lay, default, search_band, H, W, prod, prot)
        lay["cy"] = int(cy)
        box = caption_box(lay, W)
        po = overlap(prod, box, cy, W, H)
        ro = overlap(prot, box, cy, W, H) if prot is not None else 0.0
        status = "FAIL" if ro > PROTECTED_FAIL else ("WARN product" if po > 0.03 else "OK")
        report.append(dict(fmt=fmt, phase=phase, text=text, cy_frac=round(cy / H, 3), default_frac=round(default / H, 3),
                           product_overlap=round(po, 3), protected_overlap=round(ro, 3), protected_checked=prot is not None,
                           status=status, masks=have_masks))
    # end card: the picture is the last rendered frame, blurred and darkened. If a line overlaps a protected
    # region, move the failing lines (and only those) up, keeping order q > cta > cut with a small gap,
    # staying below the RENDER/brand tags and inside the search band.
    keys = [k for k in ("q", "cta", "cut") if k in L]
    if keys:
        last = [ph["end"] - 1]
        prod = union_masks(mask_dir, last, fmt) if have_masks else None
        prot = region_masks(mask_dir, last, fmt, regions) if (regions and have_masks) else None
        boxes = {k: caption_box(L[k], W) for k in keys}
        defaults = {k: L[k]["cy"] for k in keys}
        chosen = dict(defaults)
        if prot is not None and any(overlap(prot, boxes[k], defaults[k], W, H) > PROTECTED_FAIL for k in keys):
            top_limit = tag_bottom_px if tag_bottom_px is not None else search_band[0] * H
            gap = 0.008 * H
            # bottom-up: the lowest line gets the lowest clear slot, then each line above it
            lower_top = search_band[1] * H
            for k in reversed(keys):
                b = boxes[k]
                hi = lower_top - gap - b["bot"]
                lo = top_limit + b["top"]
                best = None
                for cy in range(int(lo), int(hi) + 1, 2):
                    ro = overlap(prot, boxes[k], cy, W, H)
                    c = (round(ro, 3) if ro > PROTECTED_FAIL else 0.0, abs(cy - defaults[k]), -cy)
                    if best is None or c < best[0]:
                        best = (c, cy)
                if best is not None:
                    chosen[k] = best[1]
                lower_top = chosen[k] - b["top"]
        for k in keys:
            cy = chosen[k]
            L[k]["cy"] = int(cy)
            po = overlap(prod, boxes[k], cy, W, H)
            ro = overlap(prot, boxes[k], cy, W, H) if prot is not None else 0.0
            status = "FAIL" if ro > PROTECTED_FAIL else ("WARN product" if po > 0.03 else "OK")
            report.append(dict(fmt=fmt, phase="end", text=k, cy_frac=round(cy / H, 3), default_frac=round(defaults[k] / H, 3),
                               product_overlap=round(po, 3), protected_overlap=round(ro, 3), protected_checked=prot is not None,
                               status=status, masks=have_masks))
    return report


def tag_bottom(fmt, H, sc=1.0):
    """Lowest y (px) a centered text may start without touching the RENDER / OnBrandCraftz corner tags.
    Vertical: tags sit at ~15.5-17.8%, so keep below them plus a small gap; never above the 15% safe line."""
    frac = 0.190 if fmt == "vertical" else 0.15
    return frac * H
