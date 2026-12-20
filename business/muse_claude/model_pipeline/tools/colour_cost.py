#!/usr/bin/env python3
"""Colour-change cost of a multicolour model, before it goes to Benson.

    python3 tools/colour_cost.py model_multicolour.3mf [--layer 0.2] [--json]
    python3 tools/colour_cost.py body.stl:1 face.stl:2 eyes.stl:3     # STL:slot pairs
    python3 tools/colour_cost.py model.3mf --one-colour-min 45 --one-colour-g 20   # budget gate

Why (Dec 20 2026): the AMS swaps filament once for every colour after the first on
every layer that holds more than one colour, and each swap costs about a minute and
a purge. MakerWorld's own profiles for the Dec 19 batch showed what that does:
Hedgehog Pen Holder 2.1 h / 77 g in one colour, 12.7 h / 230 g in four; Geneva
fidget 45 min / 20 g vs 6.2 h / 96 g. The sundial (colour by height) and the
coasters (face-down inlay) cost almost nothing extra. The difference is design:
WHERE the colours sit in Z. This tool counts it from the geometry alone.

How: every layer mid-height (first layer 0.2, then --layer steps) is tested against
each part's triangles; a closed mesh crosses a plane only if some triangle spans it,
so "a triangle of slot k spans z" == "slot k prints on that layer". Changes are then
counted greedily: a layer starts on the colour the last layer ended on when it can,
and ends on a colour the next layer needs. Pure numpy, no slicer.

Estimates: SEC_PER_CHANGE seconds and G_PER_CHANGE grams per change, fitted Dec 20
to MakerWorld cloud-slice deltas (multicolour minus one-colour profile) for four
Dec 19 models on Sjack7 (P1S, default flushing, prime tower included):
  model         changes  MW extra        this tool (105 s, 0.45 g)
  hedgehog        352    +636 min +153 g   +616 min +158 g
  geneva fidget   188    +327 min  +76 g   +329 min  +85 g
  key rack         63    +132 min  +32 g   +110 min  +28 g
  wallet stand     56     +91 min  +21 g    +98 min  +25 g
(MW times are rounded to 0.1 h.) Within about 20 %; Bambu Studio's slice is the
real number. Two-plate models and the prime tower on near-zero-change models
(coasters: 4 changes, MW +42 min over 2 plates) are not modelled.

Budget gate (only when --one-colour-min is given): FAIL if the multicolour version
is estimated at more than 1.5 x the one-colour time or adds more than 50 % grams.
Exit 0 = pass or report only, 1 = over budget.
"""
import argparse
import json
import re
import sys
import zipfile

import numpy as np

SEC_PER_CHANGE = 105.0  # fitted Dec 20, see docstring
G_PER_CHANGE = 0.45     # fitted Dec 20, see docstring

_V = re.compile(rb'<vertex x="([-\d.eE+]+)" y="([-\d.eE+]+)" z="([-\d.eE+]+)"\s*/>')
_T = re.compile(rb'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"')


def _tri_z_from_3mf(path):
    """{object_id: (zmin, zmax) arrays per triangle}, {part_id: slot}, {comp_obj: z offset}."""
    z = zipfile.ZipFile(path)
    model_name = [n for n in z.namelist() if n.endswith(".model")][0]
    data = z.read(model_name)
    meshes = {}
    for m in re.finditer(rb'<object id="(\d+)"[^>]*>\s*<mesh>(.*?)</mesh>', data, re.S):
        oid = int(m.group(1))
        body = m.group(2)
        vs = np.array(_V.findall(body), dtype=float)
        ts = np.array(_T.findall(body), dtype=np.int64)
        if len(vs) == 0 or len(ts) == 0:
            continue
        zz = vs[:, 2][ts]
        meshes[oid] = (zz.min(1), zz.max(1))
    # build item z offsets for component objects
    offs = {}
    for m in re.finditer(rb'<item objectid="(\d+)"[^>]*?transform="([^"]+)"', data):
        t = [float(x) for x in m.group(2).split()]
        offs[int(m.group(1))] = t[11] if len(t) == 12 else 0.0
    comps = {}
    for m in re.finditer(rb'<object id="(\d+)"[^>]*>\s*<components>(.*?)</components>', data, re.S):
        for c in re.findall(rb'objectid="(\d+)"', m.group(2)):
            comps[int(c)] = int(m.group(1))
    slots = {}
    cfg = [n for n in z.namelist() if n.endswith("model_settings.config")]
    if cfg:
        txt = z.read(cfg[0]).decode()
        for obj in re.finditer(r'<object id="(\d+)">(.*?)</object>', txt, re.S):
            obj_slot = re.search(r'key="extruder" value="(\d+)"', obj.group(2))
            for p in re.finditer(r'<part id="(\d+)"[^>]*>(.*?)</part>', obj.group(2), re.S):
                s = re.search(r'key="extruder" value="(\d+)"', p.group(2))
                slots[int(p.group(1))] = int((s or obj_slot).group(1)) if (s or obj_slot) else 1
    parts = []
    for oid, (lo, hi) in meshes.items():
        dz = offs.get(comps.get(oid, oid), offs.get(oid, 0.0))
        parts.append((slots.get(oid, 1), lo + dz, hi + dz, f"object {oid}"))
    return parts


def _tri_z_from_stl(path):
    import struct
    raw = open(path, "rb").read()
    if raw[:5].lower() == b"solid" and b"facet" in raw[:400]:
        vs = np.array(re.findall(rb"vertex\s+([-\d.eE+]+)\s+([-\d.eE+]+)\s+([-\d.eE+]+)", raw), dtype=float)
        zz = vs[:, 2].reshape(-1, 3)
    else:
        n = struct.unpack("<I", raw[80:84])[0]
        rec = np.frombuffer(raw[84:84 + 50 * n], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]))
        zz = rec["v"][:, [2, 5, 8]].astype(float)
    return zz.min(1), zz.max(1)


def layer_slots(parts, layer=0.2, first=0.2):
    top = max(hi.max() for _, _, hi, _ in parts)
    zs = np.array([first / 2] + [first + i * layer + layer / 2 for i in range(int(np.ceil((top - first) / layer)))])
    zs = zs[zs < top]
    occ = {}
    for slot, lo, hi, _ in parts:
        a = np.searchsorted(zs, lo, side="left")
        b = np.searchsorted(zs, hi, side="right")
        diff = np.zeros(len(zs) + 1, dtype=np.int64)
        np.add.at(diff, a, 1)
        np.add.at(diff, b, -1)
        hit = np.cumsum(diff)[:-1] > 0
        occ[slot] = occ.get(slot, np.zeros(len(zs), bool)) | hit
    return zs, occ


def count_changes(zs, occ):
    slots = sorted(occ)
    sets = [[s for s in slots if occ[s][i]] for i in range(len(zs))]
    changes, multi_layers, last = 0, 0, None
    for i, cur in enumerate(sets):
        if not cur:
            continue
        if len(cur) > 1:
            multi_layers += 1
        nxt = next((s for s in sets[i + 1:] if s), [])
        order = list(cur)
        if last in order:
            order.remove(last)
            order.insert(0, last)
        end = [s for s in order[1:] if s in nxt] if len(order) > 1 else []
        if end:
            order.remove(end[0])
            order.append(end[0])
        for s in order:
            if last is not None and s != last:
                changes += 1
            last = s
    return changes, multi_layers, len(sets)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+", help="a multicolour .3mf, or STL:slot pairs")
    ap.add_argument("--layer", type=float, default=0.2)
    ap.add_argument("--one-colour-min", type=float, help="one-colour print time in minutes (from the slice)")
    ap.add_argument("--one-colour-g", type=float, help="one-colour grams (from the slice)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    parts = []
    for item in a.inputs:
        if item.lower().endswith(".3mf"):
            parts += _tri_z_from_3mf(item)
        else:
            p, s = item.rsplit(":", 1)
            lo, hi = _tri_z_from_stl(p)
            parts.append((int(s), lo, hi, p))
    zs, occ = layer_slots(parts, a.layer)
    ch, multi, n = count_changes(zs, occ)
    est_min = ch * SEC_PER_CHANGE / 60.0
    est_g = ch * G_PER_CHANGE
    r = {"layers": n, "colours": len(occ), "multicolour_layers": multi,
         "multicolour_layer_share": round(multi / max(n, 1), 3), "changes": ch,
         "est_extra_minutes": round(est_min, 1), "est_extra_purge_g": round(est_g, 1),
         "verdict": "report"}
    ok = True
    if a.one_colour_min:
        r["est_time_ratio"] = round((a.one_colour_min + est_min) / a.one_colour_min, 2)
        ok = r["est_time_ratio"] <= 1.5
    if a.one_colour_g:
        r["est_gram_ratio"] = round((a.one_colour_g + est_g) / a.one_colour_g, 2)
        ok = ok and r["est_gram_ratio"] <= 1.5
    r.pop("verdict")
    r["verdict"] = "report"
    if a.one_colour_min or a.one_colour_g:
        r["verdict"] = "PASSED" if ok else "FAIL: over colour budget (1.5 x time or grams)"
    if a.json:
        print(json.dumps(r, indent=1))
    else:
        for k, v in r.items():
            print(f"{k}: {v}")
        if not ok:
            print("Fix: move colour into few layers (face-down inlay, top-face inlay, colour by height,"
                  " or a separate part printed in its own colour), or ship the one-colour profile only.")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
