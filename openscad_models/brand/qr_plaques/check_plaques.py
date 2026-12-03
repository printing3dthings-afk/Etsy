#!/usr/bin/env python3
"""Every QR code on the plaques reads back as its URL, from the exported mesh (2026-12-02).

The black inlay is cut at mid-depth, drawn black on white at 12 px/mm, and each code is read
with OpenCV. This checks the geometry that prints, not the drawing it came from."""
import json
import sys

import cv2
import numpy as np
import trimesh
from PIL import Image, ImageDraw


PX = 12


def raster(name):
    plate, inlay = trimesh.load(f"parts/{name}_plate.stl"), trimesh.load(f"parts/{name}_inlay.stl")
    w, h = plate.bounds[1][:2]
    im = Image.new("L", (int(w * PX), int(h * PX)), 255)
    d = ImageDraw.Draw(im)
    sec = inlay.section(plane_origin=[0, 0, 2.7], plane_normal=[0, 0, 1])
    pl, _ = sec.to_2D(to_2D=np.eye(4))
    for poly in pl.polygons_full:
        d.polygon([(x * PX, (h - y) * PX) for x, y in poly.exterior.coords], fill=0)
        for hole in poly.interiors:
            d.polygon([(x * PX, (h - y) * PX) for x, y in hole.coords], fill=255)
    return im


def read_one(a, H, box):
    """One code, from its own square plus its quiet zone, tried at a few scales: reading all
    the codes at once from the whole plaque missed some (2026-12-02)."""
    url, x0, y0, x1, y1 = box
    q = 6
    crop = a[max(0, int(H - (y1 + q) * PX)):int(H - (y0 - q) * PX), max(0, int((x0 - q) * PX)):int((x1 + q) * PX)]
    det = cv2.QRCodeDetector()
    for s in (0.5, 0.35, 0.25, 1.0):
        b = cv2.resize(crop, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        got, _, _ = det.detectAndDecode(cv2.cvtColor(b, cv2.COLOR_GRAY2BGR))
        if got:
            return got
    return ""


boxes = json.load(open("code_boxes.json"))
bad = 0
for name in ("shops", "socials"):
    im = raster(name)
    im.save(f"images/{name}_plaque_inlay_top.png")
    a = np.array(im)
    for box in boxes[name]:
        got = read_one(a, a.shape[0], box)
        print(f"{'ok  ' if got == box[0] else 'FAIL'}  {name}: {box[0]}")
        bad += got != box[0]
print("ALL CODES READ" if not bad else f"{bad} CODE(S) DID NOT READ")
sys.exit(1 if bad else 0)
