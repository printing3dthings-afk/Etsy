#!/usr/bin/env python3
"""RENDER helper (Mitsuba 3 path tracer, smooth vertex normals). Usage in code: render(parts, views) -> list of PIL images.
parts: list of (stl_or_trimesh, rgb, roughness). Every image produced is a RENDER, not a photo."""
import os, tempfile, numpy as np, trimesh as tm, mitsuba as mi
from PIL import Image, ImageDraw, ImageFont
mi.set_variant('scalar_rgb')

def _ply(m, d, i):
    p = os.path.join(d, f'p{i}.ply'); m.export(p); return p

def render(parts, views, size=(640, 800), spp=96, bg=(0.93, 0.93, 0.94), fov=26, pad=0.98, target=None):
    d = tempfile.mkdtemp()
    ms = [(tm.load(p) if isinstance(p, str) else p, c, r) for p, c, r in parts]
    allv = np.vstack([m.vertices for m, _, _ in ms]); lo, hi = allv.min(0), allv.max(0)
    ctr = (lo + hi) / 2 if target is None else np.asarray(target)
    rad = np.linalg.norm(hi - lo) / 2
    out = []
    for az, el in views:
        a, e = np.radians(az), np.radians(el)
        dist = rad * pad / np.tan(np.radians(fov / 2))
        eye = ctr + dist * np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
        right = np.array([-np.sin(a), np.cos(a), 0.0])
        sc = {'type': 'scene', 'integrator': {'type': 'path', 'max_depth': 6, 'hide_emitters': True},
              'sensor': {'type': 'perspective', 'fov': fov, 'fov_axis': 'y',
                         'to_world': mi.ScalarTransform4f().look_at(origin=list(map(float, eye)), target=list(map(float, ctr)), up=[0, 0, 1]),
                         'film': {'type': 'hdrfilm', 'width': size[0], 'height': size[1], 'pixel_format': 'rgba', 'rfilter': {'type': 'gaussian'}},
                         'sampler': {'type': 'independent', 'sample_count': spp}},
              'env': {'type': 'constant', 'radiance': {'type': 'rgb', 'value': [0.32, 0.33, 0.36]}},
              }
        # key light from camera-left-above, rim light from behind
        key = ctr + dist * 1.2 * (np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), 0]) * 0.6 - right * 0.9 + np.array([0, 0, 1.0]))
        rim = ctr + dist * 1.2 * (-np.array([np.cos(a), np.sin(a), 0]) * 0.8 + right * 0.5 + np.array([0, 0, 0.9]))
        for n, pos, pw in (('key', key, 3.4), ('rim', rim, 1.2)):
            sc[n] = {'type': 'rectangle', 'to_world': mi.ScalarTransform4f().look_at(origin=list(map(float, pos)), target=list(map(float, ctr)), up=[0, 0, 1]).scale([rad * 0.9] * 3),
                     'emitter': {'type': 'area', 'radiance': {'type': 'rgb', 'value': [pw * (dist / rad) ** 2 / 9] * 3}}}
        for i, (m, c, r) in enumerate(ms):
            sc[f'm{i}'] = {'type': 'ply', 'filename': _ply(m, d, i),
                           'bsdf': {'type': 'principled', 'base_color': {'type': 'rgb', 'value': list(c)}, 'roughness': r, 'specular': 0.35}}
        img = mi.render(mi.load_dict(sc))
        a = np.asarray(img); rgb, al = a[..., :3], np.clip(a[..., 3:4], 0, 1)
        srgb = lambda x: np.where(x <= 0.0031308, 12.92 * x, 1.055 * np.power(np.clip(x, 0, None), 1 / 2.4) - 0.055)
        col = srgb(np.clip(rgb, 0, 1)) * al + np.array(bg) * (1 - al)      # film stores premultiplied colour
        out.append(Image.fromarray((np.clip(col, 0, 1) * 255).astype(np.uint8)))
    return out

def sheet(imgs, labels, title, path, foot=None):
    W, H = imgs[0].size; top = 70; bot = 72
    S = Image.new('RGB', (W * len(imgs), H + top + bot), (245, 245, 246)); D = ImageDraw.Draw(S)
    try:
        f1 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30); f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
    except Exception:
        f1 = f2 = ImageFont.load_default()
    while D.textlength(title, font=f1) > S.width - 30 and f1.size > 14:
        f1 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', f1.size - 2)
    D.text((S.width // 2, 34), title, font=f1, fill=(30, 30, 35), anchor='mm')
    for i, (im, lb) in enumerate(zip(imgs, labels)):
        S.paste(im, (i * W, top)); D.text((i * W + W // 2, top + H + 18), lb, font=f2, fill=(60, 60, 70), anchor='mm')
    if foot: D.text((S.width // 2, S.height - 14), foot, font=f2, fill=(110, 110, 120), anchor='mm')
    S.save(path); return path
