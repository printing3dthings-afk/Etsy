"""Contact sheet: python3 sheet.py out.jpg img1 img2 ... (for visual QA)."""
import sys
from PIL import Image
out, fs = sys.argv[1], sys.argv[2:]
ims = [Image.open(f).convert("RGB") for f in fs]
h = 768; ims = [im.resize((int(im.width * h / im.height), h)) for im in ims]
s = Image.new("RGB", (sum(i.width for i in ims), h)); x = 0
for im in ims:
    s.paste(im, (x, 0)); x += im.width
s.save(out, quality=90)
