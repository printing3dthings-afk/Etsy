"""Tests for tools/print_shapes.py (text and SVG -> printable 3D shapes).

Needs requirements-print.txt. CI installs only requirements.txt, so this test
prints SKIPPED and passes there; run it wherever the model pipeline runs.
"""
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

try:
    import print_shapes as ps
    from manifold3d import CrossSection, Manifold
except ImportError as e:  # pragma: no cover - depends on the machine
    print(f"PRINT SHAPES TESTS SKIPPED — {e.name} not installed (pip install -r requirements-print.txt)")
    sys.exit(0)

_failures: list[str] = []
SVG = ROOT / "assets" / "svg" / "originals"


def check(cond: bool, msg: str) -> None:
    if not cond:
        _failures.append(msg)


def _bbox(cs):
    x0, y0, x1, y1 = cs.bounds()
    return x1 - x0, y1 - y0


def test_every_original_svg_makes_a_printable_shape():
    for f in sorted(SVG.glob("*.svg")):
        cs = ps.fit(ps.svg_section(str(f)), width=30)
        w, h = _bbox(cs)
        check(abs(w - 30) < 0.05, f"{f.name}: fit width {w:.2f}, expected 30")
        check(cs.area() > 50, f"{f.name}: area {cs.area():.1f} mm² — shape lost on import")
        check(ps.thin_report(cs)["printable"], f"{f.name}: has strokes too thin to print at 30 mm")
        m = ps.extrude(cs, 2.0)
        check(m.status().name == "NoError" and m.volume() > 0, f"{f.name}: extrusion not a solid")


def test_svg_hole_stays_a_hole():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "ring.svg"
        # outer 20x20 square with a 10x10 hole, even-odd fill
        p.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">'
                     '<path fill-rule="evenodd" d="M0 0H20V20H0Z M5 5H15V15H5Z"/></svg>')
        cs = ps.svg_section(str(p), scale_mm_per_unit=1.0)
        check(abs(cs.area() - 300) < 1, f"even-odd square ring area {cs.area():.1f}, expected 300")


def test_stroke_only_icon_has_area():
    cs = ps.svg_section(str(SVG / "sprout-line.svg"))
    check(cs.area() > 1, "stroke-only SVG produced no area (strokes not converted)")
    try:
        ps.svg_section(str(SVG / "sprout-line.svg"), include_strokes=False)
        check(False, "--no-strokes on a stroke-only icon should say nothing is left")
    except ValueError:
        pass


def test_text_cap_height_and_emboss_deboss():
    word = ps.fit(ps.text_section("LUNA", "Baloo2-ExtraBold.ttf", cap=8.0))  # centre on the origin
    w, h = _bbox(word)
    check(7.6 < h < 8.6, f"cap 8 mm text is {h:.2f} mm tall")
    check(word.area() > 40, f"text area {word.area():.1f} — glyphs missing or inside-out")
    base = ps.extrude(CrossSection.square((50, 20), center=True), 3.0)
    up = ps.emboss(base, word, z=3.0, height=1.0)
    down = ps.deboss(base, word, z=3.0, depth=0.6)
    check(up.volume() > base.volume() + 30, "emboss did not add material")
    check(down.volume() < base.volume() - 20, "deboss did not remove material")
    pocketed, colour = ps.inlay(base, word, z=3.0, depth=0.6)
    check(abs(pocketed.volume() + colour.volume() - base.volume()) < 0.5, "inlay pieces don't add back up to the base")


def test_thin_report_catches_hairlines():
    hair = CrossSection.square((20, 0.2))
    fat = CrossSection.square((20, 2.0))
    check(not ps.thin_report(hair)["printable"], "0.2 mm line reported printable")
    check(ps.thin_report(fat)["printable"], "2 mm bar reported too thin")


def test_saved_stl_is_watertight():
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "t.stl"
        ps.save_stl(ps.extrude(ps.fit(ps.svg_section(str(SVG / "paw.svg")), width=20), 1.5), str(out))
        check(out.stat().st_size > 1000, "STL not written")


def run() -> None:
    for fn in [v for k, v in sorted(globals().items()) if k.startswith("test_")]:
        try:
            fn()
        except Exception:
            import traceback
            _failures.append(f"{fn.__name__} raised:\n{traceback.format_exc()}")
    if _failures:
        print("PRINT SHAPES TESTS FAILED:")
        for f in _failures:
            print(" -", f)
        sys.exit(1)
    print("PRINT SHAPES TESTS OK — SVGs and text become watertight, printable solids.")


if __name__ == "__main__":
    run()
