#!/usr/bin/env python3
"""Read the QR codes off the print path itself (2026-12-02).

The as-printed render draws Bambu's top surfaces black (its known fault), so it can't show a QR
code. This draws the top layer's real extrusions instead, each in its own filament (T0 white,
T1 black) at the bead width, and reads each code from its own square (code_boxes.json, from
make_plaques.py). The prime tower is left out: its purge lines threw the plate's position off.

    python3 toolpath_qr_check.py <plaque: shops|socials> <translated.gcode>
"""
import json
import re
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw

name, src = sys.argv[1], sys.argv[2]
boxes = json.load(open("code_boxes.json"))[name]
PX = 12
tool, z, x, y, feat = 0, 0.0, 0.0, 0.0, ""
segs = []
for line in open(src):
    if line.startswith(";Z:"):
        z = float(line[3:])
    elif line.startswith(";TYPE:"):
        feat = line[6:].strip()
    elif re.match(r"^T[01]\s*$", line):
        tool = int(line[1])
    elif line.startswith(("G1", "G0")):
        mx, my, me = re.search(r"X([-\d.]+)", line), re.search(r"Y([-\d.]+)", line), re.search(r"E([-\d.]+)", line)
        nx = float(mx.group(1)) if mx else x
        ny = float(my.group(1)) if my else y
        if me and float(me.group(1)) > 0 and line.startswith("G1") and feat != "Wipe tower":
            segs.append((z, tool, x, y, nx, ny))
        x, y = nx, ny
ztop = max(s[0] for s in segs if s[0] < 10)
layer = [s for s in segs if abs(s[0] - ztop) < 1e-3]
# the plate's outer wall is its outline: its min corner is the plate's (0, 0)
gx0 = min(min(s[2], s[4]) for s in layer); gy0 = min(min(s[3], s[5]) for s in layer)
gx1 = max(max(s[2], s[4]) for s in layer); gy1 = max(max(s[3], s[5]) for s in layer)
W, H = int((gx1 - gx0) * PX) + 1, int((gy1 - gy0) * PX) + 1
im = Image.new("L", (W, H), 255)
d = ImageDraw.Draw(im)
for t in (0, 1):
    for _, tl, a, b, c, e in layer:
        if tl == t:
            d.line([((a - gx0) * PX, H - (b - gy0) * PX), ((c - gx0) * PX, H - (e - gy0) * PX)],
                   fill=255 if t == 0 else 0, width=int(0.42 * PX))
im.save(f"images/{name}_plaque_toolpath_top.png")
a = np.array(im)
det, bad = cv2.QRCodeDetector(), 0
for url, x0, y0, x1, y1 in boxes:
    q = 6   # the quiet zone round each code
    crop = a[max(0, int(H - (y1 + q) * PX)):int(H - (y0 - q) * PX), max(0, int((x0 - q) * PX)):int((x1 + q) * PX)]
    got = ""
    for s in (0.5, 0.35, 0.25, 0.2, 1.0):
        for blur in (0, 3, 5):
            b = cv2.resize(crop, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
            if blur:
                b = cv2.GaussianBlur(b, (blur, blur), 0)
            got, _, _ = det.detectAndDecode(cv2.cvtColor(b, cv2.COLOR_GRAY2BGR))
            if got:
                break
        if got:
            break
    print(f"{'ok  ' if got == url else 'FAIL'}  {url}" + ("" if got == url else f"  (read {got!r})"))
    bad += got != url
print(f"{name}: top layer z {ztop}, {len(layer)} extrusions;", "ALL CODES READ FROM THE TOOLPATH" if not bad else f"{bad} did not read")
sys.exit(1 if bad else 0)
