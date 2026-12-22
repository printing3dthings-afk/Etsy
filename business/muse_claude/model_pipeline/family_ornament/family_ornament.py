#!/usr/bin/env python3
"""OnBrandCraftz "Bundled Up" family ornament: parametric, multicolour, print-ready.

Scott, Dec 22 2026: "We need to have customizable family ornaments made ... customizable by
choosing how many adults and kids plus names." Original OBC design: a family in stocking caps,
names on the cap cuffs, standing behind a snowbank with a ribbon banner (family name + year),
a star hanger on top. Drawn in code; no shape taken from any other ornament.

    python3 family_ornament.py SPEC.json OUTDIR          # spec file (see EXAMPLE below)
    python3 family_ornament.py --example OUTDIR          # 2 adults, 3 kids

Spec:
  {"family": "The Jacksons", "year": "2026",
   "people": [{"name": "Owen", "role": "adult", "hair": "none|long", "hair_colour": "dark|white",
               "beard": "none|dark|white", "glasses": false}, ...]}
  adults 1..4, kids 0..6, names A-Z, space, hyphen, apostrophe, up to MAX_NAME letters.

Print: face down on textured PEI (front = bed face, so the model is mirrored in x).
Colour only in the first FACE mm (3 layers) -> few AMS swaps per ornament (colour_cost gate).
Slots: 1 white (body), 2 red, 3 skin, 4 navy. OBC cut 0.4 mm into the back.
Outputs: <slug>_<colour>.stl per colour, <slug>_one_colour.stl, <slug>_multicolour.3mf,
preview PNG (2D, front view), layout.json (sizes, name font and cap heights actually used).
"""
from __future__ import annotations
import json, math, re, sys
from pathlib import Path

import numpy as np
from shapely.geometry import Point, Polygon, LineString, MultiPolygon, box as sbox
from shapely.affinity import scale as sscale, translate as stranslate, rotate as srotate
from shapely.ops import unary_union

TOOLS = "/mnt/project-files/model_pipeline/tools"
sys.path.insert(0, TOOLS)
from manifold3d import Manifold, CrossSection
from models import profiled_extrude, MARK_FONT
import trimesh

def to_trimesh(m):
    # process=False: manifold3d output is already a valid closed mesh; trimesh's vertex merge
    # can join two near-touching corners and make a valid mesh read as open.
    mesh = m.to_mesh()
    return trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts), process=False)
from print_shapes import text_section, extrude, thin_report, _shapely_to_cs

# ----------------------------------------------------------------- constants
T = 3.4            # ornament thickness (village ornaments: 3.6 mm, printed clean Dec 20)
FACE = 0.6         # colour layers at the front (3 x 0.2 mm)
OL = 0.8           # navy outline width (2 lines at 0.4 mm)
BORDER = 2.2       # white sticker border round the whole ornament
HOLE_D = 4.0
COL = {"white": "#FFFFFF", "red": "#C8102E", "skin": "#E8B996", "navy": "#0C2340"}
SLOT = ["white", "red", "skin", "navy"]

NAME_FONT = "LilitaOne-Regular.ttf"        # friendly, heavy strokes; catalog min cap 2.6 (1 line)
BANNER_FONT = "LilitaOne-Regular.ttf"
# Dec 22 measurement: at 3.4 mm caps only 3 % of Lilita One's strokes are under 0.8 mm (2 lines,
# the pipeline's detail rule); at 3.0 mm it is 15 %. Condensed fonts (Bebas Neue, Anton) lose
# 60-98 % at 3-4 mm, so they cannot carry small names. 3.4 is the floor until the coupon print.
NAME_CAP_MAX = 3.8
NAME_CAP_MIN = 3.4
TRACK = 0.04         # extra letter spacing (em) so the gaps between letters stay printable
MAX_NAME = 10
MAX_WIDTH = 125.0    # widest ornament the generator will make (mm)
MARK_CAP = 3.4

R_ADULT, R_KID = 9.5, 7.6
TIP = 1.25          # cap height above the cuff, in head radii
SEG = 72


# ----------------------------------------------------------------- small shapes
def circ(x, y, r):
    return Point(x, y).buffer(r, SEG // 4 * 4)

def ell(x, y, rx, ry):
    return stranslate(sscale(Point(0, 0).buffer(1, SEG), rx, ry), x, y)

def stroke(pts, w):
    return LineString(pts).buffer(w / 2, cap_style=1, join_style=1)

def rrect(x0, y0, x1, y1, r):
    r = min(r, (x1 - x0) / 2 - 1e-3, (y1 - y0) / 2 - 1e-3)
    return sbox(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r, 16)

def bez(p0, p1, p2, n=24):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = map(np.array, (p0, p1, p2))
    return ((1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2).tolist()

def star(cx, cy, ro, ri, n=5, rot=90):
    pts = []
    for k in range(2 * n):
        a = math.radians(rot + k * 180 / n)
        r = ro if k % 2 == 0 else ri
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return Polygon(pts).buffer(0.6, 8).buffer(-0.6, 8)

def text_geom(text, font, cap, tracking=TRACK):
    """Text as shapely geometry: CCW rings are solid, CW rings are holes (manifold has
    already resolved overlapping contours)."""
    cs = text_section(text, font, cap=cap, tracking=tracking)
    solid, holes = [], []
    for ring in cs.to_polygons():
        if len(ring) < 3:
            continue
        p = Polygon(ring)
        a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ring, list(ring[1:]) + [ring[0]])) / 2
        (solid if a > 0 else holes).append(p.buffer(0))
    g = unary_union(solid)
    if holes:
        g = g.difference(unary_union(holes))
    return g


def centred(g, x, y):
    x0, y0, x1, y1 = g.bounds
    return stranslate(g, x - (x0 + x1) / 2, y - (y0 + y1) / 2)


# ----------------------------------------------------------------- painter
class Canvas:
    """Painter's algorithm over flat colour regions: later paint covers earlier."""
    def __init__(self):
        self.reg = {c: Polygon() for c in SLOT}

    def paint(self, g, colour, outline=True):
        if g.is_empty:
            return
        if outline:
            o = g.buffer(OL, 16)
            self._put(o, "navy")
        self._put(g, colour)

    def _put(self, g, colour):
        for c in SLOT:
            if c != colour:
                self.reg[c] = self.reg[c].difference(g)
        self.reg[colour] = self.reg[colour].union(g)

    def all(self):
        return unary_union(list(self.reg.values()))


# ----------------------------------------------------------------- names
def clean_name(s):
    s = s.strip().upper()
    if not re.fullmatch(r"[A-Z][A-Z '\-.]*", s or "?"):
        raise ValueError(f"name {s!r}: letters A-Z, space, hyphen, apostrophe and full stop only")
    if len(s) > MAX_NAME:
        raise ValueError(f"name {s!r} is {len(s)} characters; the most that prints legibly is {MAX_NAME}")
    return s

def width_at(text, font, cap):
    b = text_section(text, font, cap=cap, tracking=TRACK).bounds()
    return b[2] - b[0]

def fit_cap(names, font, room):
    """Largest cap (<= NAME_CAP_MAX) at which every name fits `room` mm; None if below the floor."""
    if not names:
        return NAME_CAP_MAX
    worst = max(width_at(n, font, 1.0) for n in names)   # width scales linearly with cap
    cap = min(NAME_CAP_MAX, room / worst)
    cap = math.floor(cap * 10) / 10
    return cap if cap >= NAME_CAP_MIN[font] else None


# ----------------------------------------------------------------- one figure
CUFF_PAD = 3.4          # text keeps 1.7 mm clear of each rounded cuff end
MAX_WIDEN = 7.0         # a cuff may grow this much wider than the head for a long name

def base_cuff(R):
    return 2 * R + 3.2

def plan_names(groups):
    """groups: {role: (R, [names])}. One cap height per role (largest that lets every name of that
    role fit its head-width cuff, not below NAME_CAP_MIN); a name still too long at the floor
    widens only its own cuff, by at most MAX_WIDEN. Returns (caps, {name_index: cuff})."""
    caps, cuffs = {}, {}
    for role, (R, names) in groups.items():
        room = base_cuff(R) - CUFF_PAD
        top = NAME_CAP_MAX if role == "adult" else NAME_CAP_MAX - 0.2
        if not names:
            caps[role] = top
            continue
        unit = max(width_at(n, NAME_FONT, 1.0) for n in names)
        cap = max(NAME_CAP_MIN, min(top, math.floor(room / unit * 10) / 10))
        caps[role] = cap
        for n in names:
            need = width_at(n, NAME_FONT, cap) + CUFF_PAD
            if need > base_cuff(R) + MAX_WIDEN + 1e-6:
                most = max_letters(R, cap)
                raise ValueError(f"{n}: too long to print legibly on a {'grown-up' if role == 'adult' else 'kid'}'s cap "
                                 f"(about {most} letters fit); use a shorter name or nickname")
            cuffs[(role, n)] = max(base_cuff(R), need)
    return caps, cuffs

def max_letters(R, cap):
    room = base_cuff(R) + MAX_WIDEN - CUFF_PAD
    for k in range(MAX_NAME, 0, -1):
        if width_at("O" * k, NAME_FONT, cap) <= room:   # O is a typical wide-ish capital
            return k
    return 0


# ----------------------------------------------------------------- one figure
CUFF_PAD = 3.4          # text keeps 1.7 mm clear of each rounded cuff end
MAX_WIDEN = 7.0         # a cuff may grow this much wider than the head for a long name

def base_cuff(R):
    return 2 * R + 3.2

def figure(cv, x, y, R, p, font, cap, lean, sweater, cw, ybot=None):
    """Paint one family member with head centre at (x, y); cw = cap cuff width."""
    ch = max(cap + 2.2, 0.48 * R)
    c0 = 0.10 * R                       # cuff bottom (above eyes)
    c1 = c0 + ch                        # cuff top
    # torso (sweater) with a white zigzag stripe
    yb = min(y - 4.0 * R, ybot if ybot is not None else y - 4.0 * R)
    torso = ell(x, y - 1.75 * R, 1.38 * R, 1.05 * R).union(sbox(x - 1.38 * R, yb, x + 1.38 * R, y - 1.75 * R))
    torso = torso.buffer(-1.0, 16).buffer(1.0, 16)
    # long hair goes behind the head and over the shoulders
    hair_c = "navy" if p.get("hair_colour", "dark") == "dark" else "white"
    if p.get("hair") == "long":
        hair = ell(x, y - 0.45 * R, 1.22 * R, 1.42 * R).union(ell(x, y + 0.15 * R, 1.12 * R, 1.0 * R))
        cv.paint(torso, sweater)
        cv.paint(hair, hair_c)
    else:
        cv.paint(torso, sweater)
    zig = []
    sy = y - 2.15 * R
    n = 7
    xs = np.linspace(x - 1.3 * R, x + 1.3 * R, 2 * n + 1)
    for i, xx in enumerate(xs):
        zig.append((xx, sy + (0.16 * R if i % 2 else -0.16 * R)))
    band = stroke(zig, 1.4).intersection(torso.buffer(-0.2))
    cv.paint(band, "white", outline=False)
    # head
    head = circ(x, y, R)
    cv.paint(head, "skin")
    # beard
    beard_c = {"dark": "navy", "white": "white"}.get(p.get("beard") or "none")
    if beard_c:
        b = head.intersection(sbox(x - 2 * R, y - 2 * R, x + 2 * R, y - 0.42 * R)).union(ell(x, y - 0.86 * R, 0.86 * R, 0.58 * R))
        b = b.difference(sbox(x - 0.42 * R, y - 0.54 * R, x + 0.42 * R, y - 0.42 * R))
        cv.paint(b, beard_c, outline=beard_c != "navy")
    # face
    ey = y - 0.19 * R
    for sx in (-1, 1):
        ex = x + sx * 0.36 * R
        cv.paint(ell(ex, ey, 0.12 * R, 0.16 * R), "navy", outline=False)
        cv.paint(circ(ex - 0.035 * R, ey + 0.06 * R, 0.5), "white", outline=False)   # 1.0 mm highlight
        if not beard_c:
            cv.paint(circ(x + sx * 0.60 * R, y - 0.52 * R, 0.13 * R), "red", outline=False)
    if p.get("glasses"):
        for sx in (-1, 1):
            ex = x + sx * 0.36 * R
            ring = circ(ex, ey, 0.27 * R).difference(circ(ex, ey, 0.27 * R - 0.85))
            cv.paint(ring, "navy", outline=False)
        cv.paint(stroke([(x - 0.09 * R, ey + 0.05 * R), (x + 0.09 * R, ey + 0.05 * R)], 0.85), "navy", outline=False)
    a = np.radians(np.linspace(205, 335, 20))
    sm = [(x + 0.27 * R * math.cos(t), y - 0.40 * R + 0.27 * R * math.sin(t)) for t in a]
    cv.paint(stroke(sm, 0.9), "red" if beard_c == "navy" else "navy", outline=False)
    # stocking cap: body, cuff, pompom
    w = cw / 2 - 0.6
    tip = (x + lean * 0.75 * R, y + c1 + TIP * R)
    left = bez((x - w, y + c1), (x - w * 0.95, y + c1 + 1.15 * R), tip)
    right = bez(tip, (x + w * 1.02, y + c1 + 0.75 * R), (x + w, y + c1))
    if lean < 0:
        left = bez((x - w, y + c1), (x - w * 1.02, y + c1 + 0.75 * R), tip)
        right = bez(tip, (x + w * 0.95, y + c1 + 1.15 * R), (x + w, y + c1))
    cap_body = Polygon(left + right[1:] + [(x, y + c1 - 1.0)]).buffer(0.8, 16).buffer(-0.8, 16)
    cv.paint(cap_body, "red")
    cv.paint(circ(*tip, 0.33 * R), "white")
    cuff = rrect(x - cw / 2, y + c0, x + cw / 2, y + c1, 1.8)
    cv.paint(cuff, "white")
    # name, centred on the cuff
    t = text_geom(p["name"], font, cap)
    cv.paint(centred(t, x, y + (c0 + c1) / 2), "navy", outline=False)
    return {"cuff_w": cw, "cuff_h": ch, "top": tip[1] + 0.33 * R}


# ----------------------------------------------------------------- layout
def rows_for(adults, kids):
    rows = [("adult", adults)]
    if kids:
        if kids <= max(4, adults + 1):
            rows.append(("kid", kids))
        else:
            back = kids // 2
            rows += [("kid", back), ("kid", kids - back)]
    return rows

def build(spec):
    people = spec["people"]
    for p in people:
        p["name"] = clean_name(p["name"])
        if p.get("role") not in ("adult", "kid"):
            raise ValueError(f"{p['name']}: role must be adult or kid")
    A = [p for p in people if p["role"] == "adult"]
    K = [p for p in people if p["role"] == "kid"]
    if not 1 <= len(A) <= 4 or not 0 <= len(K) <= 6:
        raise ValueError("adults 1 to 4, kids 0 to 6")

    font = NAME_FONT
    caps, cuffs = plan_names({"adult": (R_ADULT, [p["name"] for p in A]),
                              "kid": (R_KID, [p["name"] for p in K])})
    cw_of = lambda p: cuffs[(p["role"], p["name"])]
    GAP = 1.6
    def hat_top(R, cap):
        return 0.10 * R + max(cap + 2.2, 0.48 * R) + TIP * R + 0.33 * R
    rows = rows_for(len(A), len(K))
    cv = Canvas()
    placements = []
    ai, ki = iter(A), iter(K)
    y = 0.0
    prevR = R_ADULT
    for ri, (role, n) in enumerate(rows):
        R = R_ADULT if role == "adult" else R_KID
        members = [next(ai) for _ in range(n)] if role == "adult" else [next(ki) for _ in range(n)]
        ws = [cw_of(p) for p in members]
        stagger = 0.0
        if ri == 1:
            y -= prevR + hat_top(R, caps["kid"]) - 3.0      # pompoms may touch the chins behind
        elif ri == 2:
            y -= 0.80 * (prevR + hat_top(R, caps["kid"]))   # staggered: hats sit between the heads behind
        prevR = R
        tot = sum(ws) + GAP * (n - 1)
        xs, cur = [], -tot / 2
        for w_ in ws:
            xs.append(cur + w_ / 2); cur += w_ + GAP
        if ri == 2 and rows[1][1] == n:
            # front row shifted half a figure against the row behind, the pair centred as a whole
            back = [pl[1] for pl in placements if pl[0] == 1]
            xs = [v + (ws[0] + GAP) / 2 for v in xs]
            shift = -(min(xs + back) + max(xs + back)) / 2
            xs = [v + shift for v in xs]
            for k, pl in enumerate(placements):
                if pl[0] == 1:
                    placements[k] = (pl[0], pl[1] + shift, *pl[2:])
        for i, (xx, p) in enumerate(zip(xs, members)):
            mid = (n - 1) / 2
            lean = -1 if i < mid else 1 if i > mid else (1 if ri % 2 else -1)
            placements.append((ri, xx, y, R, p, lean))
    # paint back row first; within a row paint from the edges in, so the middle sits on top
    sweaters = ["navy", "red"]
    star_top = max(pl[2] + hat_top(pl[3], caps[pl[4]["role"]]) for pl in placements if pl[0] == 0)
    width = max(abs(pl[1]) + max(pl[3] * 1.38, cw_of(pl[4]) / 2) + 1.0 for pl in placements) * 2
    if width + 2 * BORDER > MAX_WIDTH:
        raise ValueError(f"names too long for this many people: ornament would be {width + 2 * BORDER:.0f} mm wide (max {MAX_WIDTH:.0f})")
    # star hanger behind the back row
    sx, sy = 0.0, star_top + 3.0
    cv.paint(star(sx, sy, 9.0, 4.3), "white")
    ylow = (min(pl[2] for pl in placements) - R_KID - 15.0) if K else -R_ADULT - 17.0
    info = []
    k = 0
    for ri in range(len(rows)):
        row = [pl for pl in placements if pl[0] == ri]
        order = sorted(row, key=lambda pl: -abs(pl[1]))
        for pl in order:
            _, xx, yy, R, p, lean = pl
            sw = sweaters[(row.index(pl) + ri) % 2]
            info.append(figure(cv, xx, yy, R, p, font, caps[p["role"]], lean, sw, cw_of(p), ylow + 2.0))
    # snowbank
    ylow = (min(pl[2] for pl in placements) - R_KID - 15.0) if K else -R_ADULT - 17.0
    half = width / 2
    bumps = [circ(xx, ylow + 4.0 + 1.5 * math.sin(i * 1.7), 6.0 + 1.2 * math.cos(i * 2.3))
             for i, xx in enumerate(np.linspace(-half + 6, half - 6, max(4, int(width / 11))))]
    bank = unary_union(bumps + [rrect(-half, ylow - 14, half, ylow + 4, 6)])
    cv.paint(bank, "white")
    # ribbon banner with the family name and year
    fam = (spec.get("family") or "").strip().upper()
    year = str(spec.get("year") or "").strip()
    lines = [l for l in (fam, year) if l]
    banner_info = None
    if lines:
        bw = min(width - 10, max(60.0, width * 0.86))
        bh = 13.5 if len(lines) == 2 else 9.0
        by = ylow - 3.0
        tail = 6.0
        for sgn in (-1, 1):
            xo = sgn * (bw / 2 - 1)
            tp = Polygon([(xo, by + bh / 2 - 2), (xo + sgn * tail * 1.6, by + bh / 2 - 2),
                          (xo + sgn * tail, by - 0.5), (xo + sgn * tail * 1.6, by - bh / 2 - 3), (xo, by - bh / 2 - 3)])
            cv.paint(tp, "red")
        ban = rrect(-bw / 2, by - bh / 2, bw / 2, by + bh / 2, 2.0)
        cv.paint(ban, "red")
        room = bw - 8
        if len(lines) == 2:
            c1 = min(5.0, room / max(width_at(fam, BANNER_FONT, 1.0) * (1 + 0.04 * len(fam) / max(len(fam), 1)), 1e-6))
            if c1 < 3.8:
                raise ValueError("family name too long for the banner")
            t1 = centred(text_geom(fam, BANNER_FONT, math.floor(c1 * 10) / 10, 0.08), 0, by + 2.9)
            t2 = centred(text_geom(year, BANNER_FONT, 3.8, 0.08), 0, by - 3.6)
            for tg in (t1, t2):
                cv.paint(tg, "white", outline=False)
            banner_info = {"family_cap": round(c1, 1), "year_cap": 3.6}
        else:
            c1 = min(5.0, room / width_at(lines[0], BANNER_FONT, 1.0))
            cv.paint(centred(text_geom(lines[0], BANNER_FONT, round(c1, 1)), 0, by), "white", outline=False)
            banner_info = {"cap": round(c1, 1)}
    # clean slivers thinner than 2 lines from the colour regions
    for c in ("red", "skin", "navy"):
        g = cv.reg[c].buffer(-0.3, 8).buffer(0.3, 8)
        cv.reg[c] = g.intersection(cv.reg[c].buffer(0.01))
    sil = cv.all().buffer(BORDER + 1.0, 16).buffer(-1.0, 16)
    sil = Polygon(sil.exterior) if sil.geom_type == "Polygon" else sil
    hole = circ(sx, sy + 0.6, HOLE_D / 2)
    sil = sil.difference(hole)
    for c in ("red", "skin", "navy"):
        cv.reg[c] = cv.reg[c].intersection(sil).difference(hole.buffer(1.0))
    x0, y0, x1, y1 = sil.bounds
    layout = {"font": font, "caps": caps, "cuff_w": {f"{k[0]}:{k[1]}": round(v, 1) for k, v in cuffs.items()}, "max_letters_at_floor": {"adult": max_letters(R_ADULT, NAME_CAP_MIN), "kid": max_letters(R_KID, NAME_CAP_MIN)}, "size_mm": [round(x1 - x0, 1), round(y1 - y0, 1), T],
              "rows": [[r, n] for r, n in rows], "banner": banner_info, "hole_d": HOLE_D,
              "hole_xy": [sx, sy + 0.6]}
    return cv, sil, layout


# ----------------------------------------------------------------- 3D
def g2cs(g):
    # drop near-duplicate points (buffers make many); 0.02 mm is far below a 0.4 mm nozzle
    g = g.simplify(0.02, preserve_topology=True).buffer(0)
    return _shapely_to_cs(g)

def _ev(m):
    """Evaluate a manifold now. manifold3d builds booleans lazily; letting one big lazy tree
    (body, three inlays, mirror, mark) evaluate at once ran this workspace out of memory."""
    m.num_tri()
    return m

def solids(cv, sil, layout):
    """Return dict colour -> Manifold in PRINT orientation (front on bed, mirrored in x)."""
    from print_shapes import fit
    body = _ev(profiled_extrude(g2cs(sil), T, bottom_chamfer=0.4, top_round=0.8))
    out = {c: _ev(_ev(extrude(g2cs(cv.reg[c]), FACE, 0.0)) ^ body) for c in ("red", "skin", "navy")}
    cut = _ev(_ev(out["red"] + out["skin"]) + out["navy"])
    white = _ev(body - cut)
    out = {c: _ev(m.mirror((1, 0, 0))) for c, m in out.items()}
    white = _ev(white.mirror((1, 0, 0)))
    # OBC on the back (top face when printing), low on the snowbank, reads right from behind
    x0, y0, x1, y1 = sil.bounds
    word = fit(text_section("OBC", MARK_FONT, cap=MARK_CAP)).translate((-(x0 + x1) / 2, y0 + 7.5))
    out["white"] = _ev(white - extrude(word, 0.41, T - 0.4))
    return out

def write_all(spec, outdir, slug):
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    cv, sil, layout = build(spec)
    sol = solids(cv, sil, layout)
    files = {}
    for c, m in sol.items():
        t = to_trimesh(m)
        assert t.is_watertight, c
        f = outdir / f"{slug}_{c}.stl"; t.export(f); files[c] = f
    one = sol["white"]
    for c in ("red", "skin", "navy"):
        one = _ev(one + sol[c])
    t1 = to_trimesh(one); t1.export(outdir / f"{slug}_one_colour.stl")
    vols = {c: round(to_trimesh(m).volume, 1) for c, m in sol.items()}
    layout["volumes_mm3"] = vols
    layout["one_colour_volume_mm3"] = round(t1.volume, 1)
    from bambu_slice import build_bambu_3mf
    build_bambu_3mf([[(files[c], COL[c]) for c in SLOT]], outdir / f"{slug}_multicolour.3mf")
    preview(cv, sil, outdir / f"PREVIEW_{slug}_front.png")
    # thin-feature report per colour (front face)
    layout["thin"] = {c: thin_report(g2cs(cv.reg[c]))["thin_area_pct"] for c in ("red", "skin", "navy")}
    layout["spec"] = spec
    (outdir / f"{slug}_layout.json").write_text(json.dumps(layout, indent=1))
    return layout

def preview(cv, sil, path, px=10):
    """Flat front-view picture of the colour regions (not a render)."""
    from PIL import Image, ImageDraw
    x0, y0, x1, y1 = sil.bounds
    W, H = int((x1 - x0 + 8) * px), int((y1 - y0 + 8) * px)
    im = Image.new("RGB", (W, H), (60, 70, 60))
    tf = lambda pts: [((a - x0 + 4) * px, (y1 + 4 - b) * px) for a, b in pts]
    def mask(g):
        m = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(m)
        for poly in getattr(g, "geoms", [g]):
            if poly.is_empty or poly.geom_type != "Polygon":
                continue
            d.polygon(tf(poly.exterior.coords), fill=255)
            for h in poly.interiors:
                d.polygon(tf(h.coords), fill=0)
        return m
    im.paste(COL["white"], (0, 0), mask(sil))
    for c in ("red", "skin", "navy"):
        im.paste(COL[c], (0, 0), mask(cv.reg[c]))
    im.save(path)


EXAMPLE = {"family": "The Jacksons", "year": "2026", "people": [
    {"name": "Owen", "role": "adult", "beard": "dark"},
    {"name": "Katie", "role": "adult", "hair": "long", "hair_colour": "dark"},
    {"name": "Aaron", "role": "kid"},
    {"name": "Logan", "role": "kid"},
    {"name": "Mia", "role": "kid", "hair": "long"},
]}

if __name__ == "__main__":
    if sys.argv[1] == "--example":
        spec, out = EXAMPLE, sys.argv[2]
    else:
        spec, out = json.loads(Path(sys.argv[1]).read_text()), sys.argv[2]
    slug = sys.argv[3] if len(sys.argv) > 3 else "family_ornament"
    print(json.dumps(write_all(spec, out, slug), indent=1))
