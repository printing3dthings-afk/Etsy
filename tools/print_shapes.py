#!/usr/bin/env python3
"""Turn SVG artwork and font text into printable 3D shapes (manifold3d).

Everything is in millimetres, Z up, and every result is a watertight Manifold.

Library use (from a model builder such as model_pipeline/tools/models.py):

    from print_shapes import svg_section, text_section, fit, emboss, deboss, inlay
    logo = fit(svg_section("assets/svg/originals/heart.svg"), width=30)
    word = fit(text_section("HELLO", "Bungee-Regular.ttf"), width=50)
    part = emboss(base, word.translate((0, -8)), z=3.0, height=0.8)   # raised
    part = deboss(base, logo, z=3.0, depth=0.6)                      # cut in
    pocketed, colour = inlay(base, logo, z=3.0, depth=0.6)           # flush 2-colour

CLI:

    python3 print_shapes.py svg IN.svg --width 60 --height 2 -o OUT.stl
    python3 print_shapes.py text "Scott" --font Pacifico-Regular.ttf --width 60 --height 1.2 -o OUT.stl
    python3 print_shapes.py check-svg IN.svg --width 40          # thin-stroke report
    python3 print_shapes.py check-text "ABC" --font Anton-Regular.ttf --cap 6

Thin-feature check: a stroke narrower than one extrusion line (0.42 mm on a
0.4 mm nozzle) is dropped or broken by the slicer. `thin_report` erodes the
shape by half a line width and grows it back; whatever does not come back is
too thin to print, so the lost-area percentage is the share of the design
that will not print as drawn.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, JoinType, Manifold

HERE = Path(__file__).resolve().parent
# Font search order: explicit path, $OBC_FONTS_DIR, the repo's fonts/ and
# assets/fonts/, then the project shared folder copy.
FONT_DIRS = [p for p in [os.environ.get("OBC_FONTS_DIR"),
                         str(HERE.parent / "fonts"), str(HERE.parent / "assets" / "fonts"),
                         "/mnt/project-files/assets/fonts"] if p]
LINE_WIDTH = 0.42      # Bambu 0.4 mm nozzle default line width
CURVE_TOL = 0.02       # max chord error in mm when flattening curves
PX_TO_MM = 25.4 / 96.0  # SVG user units are CSS px when the file gives no physical size


# ---------------------------------------------------------------- fonts / text

def find_font(name: str) -> str:
    p = Path(name)
    if p.is_file():
        return str(p)
    for d in FONT_DIRS:
        q = Path(d) / name
        if q.is_file():
            return str(q)
    raise FileNotFoundError(f"font {name!r} not found in {FONT_DIRS}")


def _flatten_pen_ops(ops, tol_units):
    """RecordingPen ops -> list of closed point lists (font units)."""
    rings, cur = [], []
    for op, args in ops:
        if op == "moveTo":
            cur = [args[0]]
        elif op == "lineTo":
            cur.append(args[0])
        elif op == "qCurveTo":
            # TrueType quadratic spline with implied on-curve points
            pts = list(args)
            start = cur[-1] if cur else None
            if pts[-1] is None:          # all off-curve closed contour
                pts = pts[:-1]
                on = ((pts[-1][0] + pts[0][0]) / 2, (pts[-1][1] + pts[0][1]) / 2)
                cur = [on]
                start = on
                pts = pts + [on]
            offs, end = pts[:-1], pts[-1]
            for i, c in enumerate(offs):
                e = end if i == len(offs) - 1 else ((c[0] + offs[i + 1][0]) / 2, (c[1] + offs[i + 1][1]) / 2)
                n = _segs(start, c, e, tol_units)
                for k in range(1, n + 1):
                    t = k / n
                    cur.append(((1 - t) ** 2 * start[0] + 2 * (1 - t) * t * c[0] + t * t * e[0],
                                (1 - t) ** 2 * start[1] + 2 * (1 - t) * t * c[1] + t * t * e[1]))
                start = e
        elif op == "curveTo":
            p0 = cur[-1]
            p1, p2, p3 = args
            n = _segs(p0, p1, p3, tol_units, p2)
            for k in range(1, n + 1):
                t = k / n
                a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
                cur.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0],
                            a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
        elif op in ("closePath", "endPath"):
            if len(cur) >= 3:
                rings.append(cur)
            cur = []
    if len(cur) >= 3:
        rings.append(cur)
    return rings


def _segs(p0, p1, p2, tol, p3=None):
    pts = [p0, p1, p2] + ([p3] if p3 else [])
    length = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
    return max(2, min(64, int(math.ceil(math.sqrt(length / max(tol, 1e-9)) * 0.5))))


def text_rings(text: str, font: str, size_mm: float = 10.0, tracking: float = 0.0,
               line_gap: float = 1.25, align: str = "center"):
    """Shape `text` with HarfBuzz (kerning, script joins, ligatures) and return
    closed outlines in mm. size_mm is the font's em size; use `fit` or `cap=`
    in text_section to size by cap height. Multi-line text uses '\n'."""
    import uharfbuzz as hb
    from fontTools.pens.recordingPen import RecordingPen
    from fontTools.ttLib import TTFont

    path = find_font(font)
    blob = hb.Blob.from_file_path(path)
    face = hb.Face(blob)
    hbfont = hb.Font(face)
    tt = TTFont(path)
    upem = tt["head"].unitsPerEm
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    s = size_mm / upem
    tol_units = CURVE_TOL / s
    lines = text.split("\n")
    all_rings, widths = [], []
    for li, line in enumerate(lines):
        buf = hb.Buffer()
        buf.add_str(line)
        buf.guess_segment_properties()
        hb.shape(hbfont, buf, {})
        x = 0.0
        line_rings = []
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            pen = RecordingPen()
            gs[order[info.codepoint]].draw(pen)
            for r in _flatten_pen_ops(pen.value, tol_units):
                line_rings.append([((x + pos.x_offset + px) * s, (py + pos.y_offset) * s - li * size_mm * line_gap)
                                   for px, py in r])
            x += pos.x_advance + tracking * upem
        widths.append(x * s)
        all_rings.append(line_rings)
    out = []
    wmax = max(widths) if widths else 0
    for w, rings in zip(widths, all_rings):
        dx = {"left": 0.0, "right": wmax - w}.get(align, (wmax - w) / 2)
        out += [[(px + dx, py) for px, py in r] for r in rings]
    return out


def cap_height_mm(font: str, size_mm: float) -> float:
    from fontTools.ttLib import TTFont
    tt = TTFont(find_font(font))
    cap = getattr(tt["OS/2"], "sCapHeight", 0) or int(tt["head"].unitsPerEm * 0.7)
    return cap / tt["head"].unitsPerEm * size_mm


def text_section(text: str, font: str, cap: float | None = None, size_mm: float = 10.0,
                 tracking: float = 0.0, align: str = "center") -> CrossSection:
    """Text as a CrossSection. cap= sets the capital-letter height in mm."""
    if cap is not None:
        size_mm = size_mm * cap / cap_height_mm(font, size_mm)
    # nonzero: TrueType draws outer contours clockwise, CFF counter-clockwise
    return CrossSection.non_zero(text_rings(text, font, size_mm, tracking, align=align))


# ---------------------------------------------------------------- SVG

def _flatten_svg_path(path, tol):
    """svgelements Path (already reified) -> list of (points, closed)."""
    from svgelements import Move, Close, Line
    out = []
    for sub in path.as_subpaths():
        pts, closed = [], False
        for seg in sub:
            if isinstance(seg, Move):
                pts = [(seg.end.x, seg.end.y)]
                continue
            if isinstance(seg, Close):
                closed = True
                continue
            if isinstance(seg, Line):
                pts.append((seg.end.x, seg.end.y))
                continue
            try:
                ln = seg.length(error=1e-3)
            except Exception:
                ln = math.dist((seg.start.x, seg.start.y), (seg.end.x, seg.end.y))
            n = max(2, min(256, int(math.ceil(math.sqrt(max(ln, 1e-9) / tol) * 0.6))))
            for k in range(1, n + 1):
                p = seg.point(k / n)
                pts.append((p.x, p.y))
        if len(pts) >= 2:
            out.append((pts, closed))
    return out


def svg_section(svg_path: str, include_strokes: bool = True, scale_mm_per_unit: float | None = None,
                ids: list[str] | None = None, fill_color: str | None = None) -> CrossSection:
    """Every filled shape in an SVG (and, optionally, every stroke turned into
    its outline) as one CrossSection in mm, Y flipped so the drawing reads the
    same way up when you look down on the print.

    - Honours transforms, viewBox, fill-rule (nonzero / evenodd) per shape.
    - Strokes become outlines with the drawn stroke width, joins and caps, so
      line icons (Tabler, Lucide, etc.) work.
    - ids: only shapes whose id (or an ancestor group id) is listed.
    - fill_color: only shapes whose fill matches (e.g. '#c9a227'), for picking
      one colour layer out of a multi-colour design.
    - scale: default is 96 user units per inch (the SVG standard). Usually you
      then call fit(..., width=) to set the real size.
    Clip paths, masks, gradients, images and <text> are ignored; convert text
    to paths in the editor (Inkscape: Path > Object to Path) or use text_section.
    """
    import svgelements as se
    from shapely.geometry import LineString, Polygon
    from shapely.ops import unary_union

    svg = se.SVG.parse(svg_path, reify=True)
    k = scale_mm_per_unit if scale_mm_per_unit is not None else PX_TO_MM
    tol = CURVE_TOL / k
    want_fill = se.Color(fill_color) if fill_color else None
    sections = []
    if ids:
        elements = []
        for i in ids:
            node = svg.get_element_by_id(i)
            if node is None:
                raise ValueError(f"{svg_path}: no element with id {i!r}")
            elements += list(node.select()) if isinstance(node, se.Group) else [node]
    else:
        elements = list(svg.elements())
    for el in elements:
        if not isinstance(el, se.Shape) or isinstance(el, se.SVGText):
            continue
        vals = getattr(el, "values", {}) or {}
        if str(vals.get("visibility", "")).lower() == "hidden" or str(vals.get("display", "")).lower() == "none":
            continue
        p = se.Path(el)
        p.reify()          # bake the shape transform (rotate etc.) into the points
        if len(p) == 0:
            continue
        parts = _flatten_svg_path(p, tol)
        fill = el.fill
        has_fill = fill is not None and fill.value is not None and fill.alpha != 0
        if has_fill and (want_fill is None or fill == want_fill):
            rings = [[(x * k, -y * k) for x, y in pts] for pts, _c in parts if len(pts) >= 3]
            if rings:
                rule = str(vals.get("fill-rule", vals.get("fill_rule", "nonzero"))).lower()
                cs = CrossSection.even_odd(rings) if rule == "evenodd" else CrossSection.non_zero(rings)
                sections.append(cs)
        stroke = el.stroke
        has_stroke = (include_strokes and stroke is not None and stroke.value is not None and stroke.alpha != 0
                      and (want_fill is None or stroke == want_fill))
        if has_stroke:
            w = float(getattr(el, "implicit_stroke_width", None) or el.stroke_width or 0) * k
            if w > 0:
                cap = {"round": 1, "square": 3}.get(str(vals.get("stroke-linecap", "butt")).lower(), 2)
                join = {"round": 1, "bevel": 3}.get(str(vals.get("stroke-linejoin", "miter")).lower(), 2)
                geoms = []
                for pts, closed in parts:
                    q = [(x * k, -y * k) for x, y in pts]
                    if closed and len(q) >= 3:
                        poly = Polygon(q)
                        g = poly.exterior.buffer(w / 2, cap_style=cap, join_style=join, mitre_limit=4)
                    else:
                        g = LineString(q).buffer(w / 2, cap_style=cap, join_style=join, mitre_limit=4)
                    geoms.append(g)
                u = unary_union(geoms)
                sections.append(_shapely_to_cs(u))
    if not sections:
        raise ValueError(f"{svg_path}: no filled or stroked shapes found (text not converted to paths?)")
    out = sections[0]
    for s in sections[1:]:
        out = out + s
    return out


def _shapely_to_cs(g) -> CrossSection:
    rings = []
    geoms = getattr(g, "geoms", [g])
    for poly in geoms:
        if poly.is_empty:
            continue
        rings.append(list(poly.exterior.coords)[:-1])
        for h in poly.interiors:
            rings.append(list(h.coords)[:-1])
    return CrossSection.even_odd(rings) if rings else CrossSection()


# ---------------------------------------------------------------- placing

def fit(cs: CrossSection, width: float | None = None, height: float | None = None,
        center: bool = True) -> CrossSection:
    """Scale uniformly so the shape is `width` wide or `height` tall (or fits
    inside both), then centre it on the origin."""
    (x0, y0, x1, y1) = cs.bounds()
    w, h = x1 - x0, y1 - y0
    f = []
    if width:
        f.append(width / w)
    if height:
        f.append(height / h)
    s = min(f) if f else 1.0
    out = cs.scale((s, s))
    if center:
        (x0, y0, x1, y1) = out.bounds()
        out = out.translate((-(x0 + x1) / 2, -(y0 + y1) / 2))
    return out


def extrude(cs: CrossSection, height: float, z: float = 0.0) -> Manifold:
    return cs.extrude(height).translate((0, 0, z))


def emboss(base: Manifold, cs: CrossSection, z: float, height: float) -> Manifold:
    """Raised artwork standing on a flat top face at height z. Prints with no
    supports on a top face; on a side wall it needs a different approach."""
    return base + extrude(cs, height, z)


def deboss(base: Manifold, cs: CrossSection, z: float, depth: float) -> Manifold:
    """Artwork cut `depth` mm down into a flat top face at height z."""
    return base - extrude(cs, depth + 0.01, z - depth)


def inlay(base: Manifold, cs: CrossSection, z: float, depth: float, gap: float = 0.0):
    """Flush two-colour inlay: returns (base with pocket, inlay body). Put z=0
    to inlay on the bed face (the house style for text on the bottom). Load
    both bodies as parts of one object in Bambu Studio and give the inlay its
    own filament. gap shrinks the inlay so a separately printed insert fits."""
    pocketed = base - extrude(cs, depth + 0.01, z - depth if z > 0 else -0.01)
    ins = cs.offset(-gap, JoinType.Round) if gap else cs
    body = extrude(ins, depth, z - depth if z > 0 else 0.0)
    return pocketed, body


# ---------------------------------------------------------------- checks

def thin_report(cs: CrossSection, line_width: float = LINE_WIDTH) -> dict:
    """Share of the artwork thinner than one extrusion line (will not print)."""
    a = cs.area()
    if a <= 0:
        return {"area_mm2": 0, "thin_area_pct": 100.0, "printable": False}
    opened = cs.offset(-line_width / 2, JoinType.Round).offset(line_width / 2, JoinType.Round)
    lost = max(0.0, a - opened.area())
    pct = 100.0 * lost / a
    x0, y0, x1, y1 = cs.bounds()
    return {"width_mm": round(x1 - x0, 2), "height_mm": round(y1 - y0, 2), "area_mm2": round(a, 1),
            "thin_area_pct": round(pct, 2), "printable": pct < 2.0, "line_width_mm": line_width}


def min_cap_for_print(font: str, sample: str = "OnBrandCraftz 2026", line_width: float = LINE_WIDTH,
                      max_loss_pct: float = 2.0) -> float:
    """Smallest capital-letter height (mm) at which less than max_loss_pct of
    the sample text is thinner than one line width."""
    lo, hi = 1.0, 40.0
    if thin_report(text_section(sample, font, cap=hi), line_width)["thin_area_pct"] > max_loss_pct:
        return float("inf")
    for _ in range(18):
        mid = (lo + hi) / 2
        if thin_report(text_section(sample, font, cap=mid), line_width)["thin_area_pct"] <= max_loss_pct:
            hi = mid
        else:
            lo = mid
    return round(hi, 1)


def preview_png(cs: CrossSection, path: str, px_per_mm: float = 12.0, margin_mm: float = 2.0):
    """Top-down picture of a CrossSection (black = solid), for checking an
    import by eye before building a model."""
    from PIL import Image, ImageDraw
    x0, y0, x1, y1 = cs.bounds()
    W = int((x1 - x0 + 2 * margin_mm) * px_per_mm) + 1
    H = int((y1 - y0 + 2 * margin_mm) * px_per_mm) + 1
    img = Image.new("L", (W, H), 255)
    d = ImageDraw.Draw(img)
    tx = lambda x, y: ((x - x0 + margin_mm) * px_per_mm, (y1 - y + margin_mm) * px_per_mm)
    for poly in cs.to_polygons():           # even-odd paint reproduces holes
        mask = Image.new("1", (W, H), 0)
        ImageDraw.Draw(mask).polygon([tx(x, y) for x, y in poly], fill=1)
        img.paste(Image.eval(img, lambda v: 255 - v), mask=mask)
    img.save(path)
    return path


def save_stl(m: Manifold, path: str):
    import trimesh
    mesh = m.to_mesh()
    t = trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3], faces=np.asarray(mesh.tri_verts),
                        process=True)
    assert t.is_watertight, f"{path} not watertight"
    t.export(path)
    return t


# ---------------------------------------------------------------- CLI

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("svg", "check-svg"):
        p = sub.add_parser(name)
        p.add_argument("svg")
        p.add_argument("--width", type=float)
        p.add_argument("--fit-height", type=float, dest="fit_height")
        p.add_argument("--fill", help="only this fill colour, e.g. #c9a227")
        p.add_argument("--no-strokes", action="store_true")
        p.add_argument("--png", help="also save a top-down preview PNG")
        if name == "svg":
            p.add_argument("--height", type=float, default=2.0, help="extrusion height mm")
            p.add_argument("-o", "--out", required=True)
    for name in ("text", "check-text"):
        p = sub.add_parser(name)
        p.add_argument("text")
        p.add_argument("--font", required=True)
        p.add_argument("--cap", type=float, help="capital height mm")
        p.add_argument("--width", type=float)
        p.add_argument("--tracking", type=float, default=0.0)
        p.add_argument("--png", help="also save a top-down preview PNG")
        if name == "text":
            p.add_argument("--height", type=float, default=1.2)
            p.add_argument("-o", "--out", required=True)
    p = sub.add_parser("min-cap")
    p.add_argument("--font", required=True)
    a = ap.parse_args(argv)

    if a.cmd == "min-cap":
        print(json.dumps({"font": a.font, "min_cap_mm": min_cap_for_print(a.font)}))
        return
    if a.cmd in ("svg", "check-svg"):
        cs = svg_section(a.svg, include_strokes=not a.no_strokes, fill_color=a.fill)
        if a.width or a.fit_height:
            cs = fit(cs, width=a.width, height=a.fit_height)
    else:
        cs = text_section(a.text.replace("\\n", "\n"), a.font, cap=a.cap, tracking=a.tracking)
        if a.width:
            cs = fit(cs, width=a.width)
        else:
            cs = fit(cs)
    rep = thin_report(cs)
    if a.png:
        rep["png"] = preview_png(cs, a.png)
    if a.cmd.startswith("check"):
        print(json.dumps(rep))
        return
    t = save_stl(extrude(cs, a.height), a.out)
    rep.update({"stl": a.out, "extrude_mm": a.height, "watertight": bool(t.is_watertight)})
    print(json.dumps(rep))


if __name__ == "__main__":
    main()
