"""bambu_slice --part-set: a setting reaches exactly the part it names (2026-12-02).

The Plush Polar Bear needs fuzzy skin on its fur and not on its face, scarf or eyes. Bambu
Studio stores that as metadata on each <part> in Metadata/model_settings.config. This checks
the 3MF we hand Bambu Studio carries the override on the named part only, and that a part
with no override carries none (so the object's setting applies to it).
"""
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import trimesh  # noqa: E402

import bambu_slice  # noqa: E402

_failures: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        _failures.append(msg)


def _config(parts_settings):
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        fur, muzzle = td / "fur.stl", td / "muzzle.stl"
        trimesh.creation.box(extents=[10, 10, 10]).export(fur)
        trimesh.creation.box(extents=[4, 4, 4]).export(muzzle)
        out = td / "m.3mf"
        bambu_slice.build_bambu_3mf([[(fur, "#F4F1EA"), (muzzle, "#F4F1EA")]], out,
                                    object_settings={1: {"fuzzy_skin": "external"}},
                                    part_settings=parts_settings)
        with zipfile.ZipFile(out) as z:
            return z.read("Metadata/model_settings.config").decode()


def _part_block(cfg, name):
    # only <part> blocks: the object itself is named after its first part ("fur") too
    import re
    for block in re.findall(r"<part .*?</part>", cfg):
        if f'<metadata key="name" value="{name}"/>' in block:
            return block
    raise AssertionError(f"no <part> named {name}")


def test_override_lands_on_named_part_only():
    cfg = _config({"muzzle": {"fuzzy_skin": "none"}})
    check('key="fuzzy_skin" value="none"' in _part_block(cfg, "muzzle"), "muzzle part lost its fuzzy_skin=none")
    check("fuzzy_skin" not in _part_block(cfg, "fur"), "fur part got a part-level fuzzy_skin it wasn't given")
    check('<metadata key="fuzzy_skin" value="external"/>' in cfg, "the object-level fuzzy_skin=external went missing")


def test_no_part_settings_writes_none():
    cfg = _config(None)
    check("fuzzy_skin\" value=\"none\"" not in cfg, "a part override appeared with no --part-set given")


def test_cli_parser():
    got = bambu_slice._part_sets(["muzzle:fuzzy_skin=none", "scarf:fuzzy_skin=none", "muzzle:wall_loops=4"])
    check(got == {"muzzle": {"fuzzy_skin": "none", "wall_loops": "4"}, "scarf": {"fuzzy_skin": "none"}},
          f"--part-set parsed wrong: {got!r}")


def run() -> None:
    for fn in [v for k, v in sorted(globals().items()) if k.startswith("test_")]:
        try:
            fn()
        except Exception:
            import traceback
            _failures.append(f"{fn.__name__} raised:\n{traceback.format_exc()}")
    if _failures:
        print("BAMBU SLICE PART-SET TESTS FAILED:")
        for f in _failures:
            print(" -", f)
        sys.exit(1)
    print("BAMBU SLICE PART-SET TESTS OK -- a per-part setting lands on the part it names and nowhere else.")


if __name__ == "__main__":
    run()
