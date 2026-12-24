"""The long video's list (business/social/longform/first_five_settings.py) agrees with itself and
with the test packs: voice windows hold their words, it runs six minutes or more, every shot has
an allowed chip, and the chart figures are the packs' figures. No rendering."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "business" / "social" / "longform"))

import first_five_settings as spec  # noqa: E402

WPS, PAD = 2.3, 1.5          # longform.py's allowance for Benson's voice
_failures: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        _failures.append(msg)


def shots():
    return [s for line in spec.LINES for s in line["shots"]]


def chart(title):
    return next(s for s in shots() if s["kind"] == "bars" and s["title"] == title)


def test_every_line_has_room_for_its_words():
    for n, line in enumerate(spec.LINES, 1):
        window = sum(s["dur"] for s in line["shots"])
        need = len(line["say"].split()) / WPS + PAD
        check(window + 1e-6 >= need, f"line {n}: window {window:.1f} s, its words need {need:.1f} s")


def test_six_minutes_or_more_and_chapters_start_at_zero():
    total = sum(s["dur"] for s in shots())
    check(total >= 360, f"the video is {total:.1f} s; the brief asks for 6 minutes or more")
    check(bool(spec.LINES[0].get("chapter")), "the first line must open a chapter, so chapters start at 0:00")
    check(sum(1 for line in spec.LINES if line.get("chapter")) >= 3, "YouTube needs at least three chapters")


def test_every_shot_has_an_allowed_chip():
    for s in shots():
        check(s.get("label") in ("REAL", "RENDER", "DIAGRAM"), f"shot {s.get('what')}: chip {s.get('label')!r}")
        if s["kind"] == "bars":
            check(s["label"] == "DIAGRAM", f"chart {s['title']}: a chart is a DIAGRAM")
        if "RENDER" in str(s.get("src", "")):
            check(s["label"] == "RENDER", f"{s['src']} is a render and is labeled {s['label']}")


def test_a_clip_is_never_asked_for_more_than_it_has():
    # lengths read off the clips on 2026-12-23 (ffprobe); a clip is never looped or frozen
    have = {spec.BOXES: 14.8, spec.CUPS: 11.6, spec.TILES: 7.6, spec.STAND_TL: 5.0, spec.CUPS_TL: 8.7, spec.BOXES_TL: 2.45,
            spec.TILES_TL: 1.25, spec.BRIDGE_BUILD: 5.87, spec.BRIDGE_DONE: 2.79, spec.BRIDGE_TL: 3.5}
    for s in shots():
        uses = [(s["src"], s.get("start", 0))] if "src" in s else list(s.get("srcs", []))
        for src, start in uses:
            if src in have:
                check(start + s["dur"] <= have[src] + 0.02, f"{src}: {start} + {s['dur']} s is past its {have[src]} s")


def test_chart_figures_are_the_packs_figures():
    # test_prints/infill-sampler/PACK.md, extrusion length in the z 5-7 mm band
    mm = {"Gyroid 5%": 7054, "Gyroid 10%": 8422, "Gyroid 15%": 10460, "Gyroid 20%": 11950, "Gyroid 40%": 18077}
    for name, value, frac, note in chart("What infill percent costs")["rows"]:
        check(note == f"{mm[name]:,} mm", f"{name}: note {note!r}")
        check(abs(frac - mm[name] / 18077) < 0.006, f"{name}: bar {frac} is not {mm[name] / 18077:.3f}")
        check(value == f"{mm[name] / 7054:.1f}x".replace("1.0x", "1x"), f"{name}: {value} is not {mm[name] / 7054:.2f} times")
    pat = {r[0]: r for r in chart("Same 15%, three patterns")["rows"]}
    check(pat["Grid"][1] == "11,417 mm" and pat["Gyroid"][1] == "10,460 mm" and pat["Lightning"][1] == "6,714 mm", "pattern lengths")
    check(round((1 - 6714 / 11417) * 100) == 41 and "41% less" in pat["Lightning"][3], "lightning is 41% less than grid")
    check(round((11417 / 10460 - 1) * 100) == 9 and "9% more" in pat["Grid"][3], "grid is 9% more than gyroid")
    # test_prints/layer-height-comparison/PACK.md, verified slices, in seconds
    sec = {"0.08 mm": 38 * 60 + 14, "0.12 mm": 27 * 60 + 22, "0.16 mm": 22 * 60 + 13, "0.20 mm": 18 * 60 + 38, "0.28 mm": 16 * 60 + 49}
    for name, value, frac, _ in chart("One part, five layer heights")["rows"]:
        check(value == f"{round(sec[name] / 60)} min", f"{name}: {value} is not {sec[name] / 60:.1f} min")
        check(abs(frac - sec[name] / sec["0.08 mm"]) < 0.006, f"{name}: bar {frac}")
    # test_prints/fuzzy-skin-sampler/PACK.md, z 20-21 mm band
    fz = {r[0]: r for r in chart("Fuzzy skin at 0.18 mm")["rows"]}
    check(fz["Moves, off"][1] == "890" and fz["Moves, 0.18"][1] == "4,676" and abs(fz["Moves, off"][2] - 890 / 4676) < 0.006, "fuzzy moves")
    check(fz["Path, off"][1] == "2,624 mm" and fz["Path, 0.18"][1] == "3,895 mm" and abs(fz["Path, off"][2] - 2624 / 3895) < 0.006, "fuzzy path")
    check(round((3895 / 2624 - 1) * 100) == 48 and round(4676 / 890) == 5, "48% more path, about 5 times the moves")


def test_only_the_public_test_files_are_offered():
    said = " ".join(line["say"] for line in spec.LINES)
    check("Two of the test files are free" in said, "the open says two files are free")
    on_screen = " ".join(str(f) for s in shots() for f in s.get("facts", []))
    check("Ironing Test Coupon" in on_screen and "Fuzzy Skin Sampler" in on_screen, "the two public files are named on screen")
    for word in ("Infill Sampler", "Bridging Span", "Layer Height Comparison"):
        check(word not in on_screen and word not in said, f"{word} is not public and must not be offered")


def run() -> None:
    for fn in [v for k, v in sorted(globals().items()) if k.startswith("test_")]:
        try:
            fn()
        except Exception:
            import traceback
            _failures.append(f"{fn.__name__} raised:\n{traceback.format_exc()}")
    if _failures:
        print("LONGFORM FIRST FIVE SETTINGS TESTS FAILED:")
        for f in _failures:
            print(" -", f)
        sys.exit(1)
    print("LONGFORM FIRST FIVE SETTINGS TESTS OK — windows hold the words, 6 minutes or more, chips allowed, chart figures match the packs.")


if __name__ == "__main__":
    run()
