#!/usr/bin/env python3
"""Final RENDER sheets for Greg's Polar Bear v2 + side-by-side with Urban Kid v3 (Benson's mesh, RENDER)."""
import sys, numpy as np, trimesh as tm
sys.path.insert(0, '.')
from render_v2 import render, sheet
from PIL import Image, ImageDraw, ImageFont
P = 'greg_bear_v2_'
WHITE, RED, BLACK = ((0.9, 0.9, 0.92), 0.75), ((0.62, 0.04, 0.05), 0.6), ((0.02, 0.02, 0.02), 0.25)
parts = [(P + 'fur_white.stl',) + WHITE, (P + 'scarf_red.stl',) + RED, (P + 'face_black.stl',) + BLACK]
spp = int(sys.argv[1]) if len(sys.argv) > 1 else 128
ims = render(parts, [(-62, 14), (-90, 8), (90, 14)], spp=spp)
sheet(ims, ['Front 3/4', 'Front', 'Back'], "Greg's Polar Bear v2 (RENDER, not printed)", 'greg_bear_v2_RENDER_views.png',
      foot='RENDER of a code-sculpted model. 75.5 mm tall. Not sliced, not printed.')
for im, n in zip(ims, ['front34', 'front', 'back']):
    im.save(f'greg_bear_v2_RENDER_{n}.png')
# side by side with Urban Kid (scaled to the same frame height; real sizes differ)
uk = tm.load('../../urban_kid_ref/hunyuan-white-mesh.glb').to_geometry()
uk.apply_transform(tm.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
uk.apply_scale(190.0 / uk.extents[2]); uk.apply_translation(-uk.bounds[0] * [0, 0, 1] - [uk.centroid[0], uk.centroid[1], 0])
uki = render([(uk, (0.88, 0.88, 0.9), 0.7)], [(-62, 14)], spp=spp)[0]
b = Image.open('greg_bear_v2_RENDER_front34.png')
sheet([uki, b], ["Urban Kid v3 (Benson's mesh as sent, ~190 mm)", "Greg's Polar Bear v2 (75.5 mm)"],
      "Urban Kid vs Greg's Polar Bear v2 (both RENDERS, scaled to the same frame)", 'urban_kid_vs_greg_bear_v2_RENDER.png',
      foot='RENDERS only. Neither image is a photo of a print.')
