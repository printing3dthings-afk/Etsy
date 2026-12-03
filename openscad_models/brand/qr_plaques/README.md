# QR plaques: our shops and our socials (2026-12-02)

Scott liked the shop QR codes (`business/links/qr/`) and asked for them
printed for his private MakerWorld. He also wanted a plaque with our socials, each with its
logo "the correct way". Both are "as wide as you can to fill the plate ... rectangular not square."

| Plaque | Size | Codes | Print (Bambu Studio, P1S 0.4, PLA, 0.20 Standard) |
|---|---|---|---|
| Shops | 230 × 124 × 3 mm | Payhip Store, Patreon (72 mm codes) | `gcode/shops_qr_plaque.gcode.3mf`: 4 h 04 m, 70.0 g (64.7 white, 5.3 black) |
| Socials | 230 × 170 × 3 mm | YouTube, TikTok, Instagram, Facebook, Pinterest, X (40 mm codes) | `gcode/socials_qr_plaque.gcode.3mf`: 5 h 34 m, 95.1 g (89.5 white, 5.7 black) |

**What they are:**
- A white plate with everything black (the codes, logos and lettering) inlaid 0.6 mm flush into
  the top. The colour only changes in the top three layers.
- Two hang holes, one in each top corner.
- Our OBC mark engraved on the back.
- Supports off.

**Why 230 wide, not 250:** the plaque sits at x 13 on the bed, and it has to stay
- above the printer's front-left keep-out corner (y ≥ 30);
- below the prime tower in the back-right corner (y ≤ 203).

So 230 is as wide as fits, and the height is capped at 172. `tools/bambu_slice.py --at X,Y`
places it by hand and checks those limits (`tests/test_bambu_slice_place_at.py`). Shops slice at
`--at 13,60`, socials at `--at 13,31`.

**The logos:**
- Each is the platform's own mark, from Simple Icons 13.21.0 (CC0; the marks remain their
  owners' trademarks).
- They're imported unaltered: not stretched, rotated, outlined or redrawn. Each is upright, with
  clear space round it.
- They're black on white.
  - Pinterest's brand guidelines allow a black logo where colour is limited.
  - YouTube ships an official monochrome black icon with the play triangle knocked out, as here.
- **These plaques are for our own display. Don't sell them:** the logos are the platforms'
  trademarks.

**Checked:**
- `check_plaques.py`: every code reads back as its URL from the exported mesh.
- `toolpath_qr_check.py`: every code reads from the top layer of the Bambu slice itself, drawn
  bead by bead in its two filaments. This is the strongest check short of a phone. (Bambu's
  as-printed render draws top surfaces black, so it can't show a code.)
- Product gate PASS for both (`checks/gate_*.txt`): 0 supports, walls fine.
- Print fidelity: 0 flagged.
- **Not yet printed.** Scan the real print with a phone before putting it up.

Build: `python3 make_plaques.py`, then export `part=plate|inlay|union` with OpenSCAD
(`OPENSCADPATH=../../../assets/openscad_libs`), then run the two checks.
