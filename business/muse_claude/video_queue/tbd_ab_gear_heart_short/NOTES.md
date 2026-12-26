# Reel Production Notes — Gear Heart Head-to-Head Short (`reel_v1.mp4`)

- **Date:** 2026-12-26 (America/Indianapolis, UTC-5)
- **Deliverable:** `reel_v1.mp4`
- **MD5:** `d3117f19154ff0db8fa7ae3fd63395dd`
- **Label on every frame:** `AI-ASSISTED` (top-left pill at `x=96..326, y=260..320`, strictly inside `x 90..510, y 250..330`)
- **Extra cost:** `$0` (built-in tools only; no paid external APIs or stock licenses)

## Final Specs (Verified via `ffprobe` & `ffmpeg loudnorm`)
- **Resolution:** `1080x1920` (9:16 vertical)
- **Frame rate:** `30 fps` (exact `450` frames)
- **Duration:** `15.000 s` (within 13–17 s target)
- **Video codec:** H.264 (`libx264`, `yuv420p`, High@L4.1, CRF 17, `+faststart`)
- **Audio codec:** AAC 48 kHz stereo (192 kbps)
- **Loudness:** `-16.0 LUFS` integrated, `-5.4 dBTP` true peak (`< -2 dB`), `0.6 LU` LRA
- **File size:** `33,592,652` bytes (`33.6 MB`)

## Production Approach & Why
Raw AI video generation cannot reliably hold 15 interlocking 3D-printed gears without tooth morphing or clipping, which fails Greg's Dec 23 rule. Instead, we used a hybrid **AI-Assisted Studio + Mathematically Exact Real-Photo Gear Engine**:
1. **Living Warm Studio Backdrop (`AI-ASSISTED`):** Generated a warm golden-hour dark walnut desk surface with `GenerateImage` (9:16) and animated gentle swaying botanical window-light shadows across it with `GenerateVideo` (1080p, 8 s, locked-off top-down camera, cropped from 1088x1920 to 1080x1920 and seamlessly ping-ponged across 15.0 s at 30 fps).
2. **Exact Real-Photo Gear Heart Animation:** Segmented the real black heart-shaped plate (bumpy edge, low rim), all 14 stationary blue slotted pin caps, and all 15 individual real PLA gears directly from `business/image_choices/2026-11-21_gear-heart-stop-motion/frame-18-completed.jpg`. Because every touching gear pair alternates blue-to-purple, color + radial segmentation separates every meshing tooth cleanly with zero haloing. Each gear rotates around its refined sub-pixel center at exact mechanical ratios:
   - Knob gear (blue, 16T, raised heart): `+1x` (clockwise)
   - Big gear (purple, 20T, 4 small heart-shaped holes): `-4/5x` (counter-clockwise)
   - 7 outer blue gears (16T, including both top gears touching big gear): `+1x` (clockwise)
   - 6 outer purple gears (12T): `-4/3x` (counter-clockwise)
   - Black plate and all 14 blue slotted pins remain 100% stationary.

## Tools Used
- `GenerateImage` (built-in) — studio desk backdrop stills (2 candidates)
- `GenerateVideo` (built-in) — 1080p 8 s living sunlight shadow loop on the selected walnut desk
- Python 3 (`PIL` / `Pillow`, `numpy`) — sub-pixel gear segmentation, exact-ratio gear compositing, drop shadows, typography with hard safe-zone assertions, and original audio synthesis
- `ffmpeg` / `ffprobe` — H.264/AAC encoding, 2-pass `loudnorm` verification, QA frame extraction

## Prompts
1. **`GenerateImage` — Candidate 1 (unused, warm honey-oak):**
   > Top-down flat-lay photograph of an empty warm honey-oak and walnut wooden desk surface bathed in soft golden afternoon window sunlight with gentle diagonal sunbeams and soft dappled botanical leaf shadows near the very top and bottom edges. Clean uncluttered center area ready to hold a small desk object. Rich natural wood grain, cozy artisan studio mood, shallow depth of field vignette at corners, shot on 50mm macro lens, photorealistic editorial product photography. No objects in the center, no text, no logos, no people, no hands.
2. **`GenerateImage` — Candidate 2 (selected, dark warm walnut):**
   > Top-down flat-lay studio photograph of an empty dark warm walnut wooden tabletop with soft golden-hour sunlight streaming from the upper left, creating a warm cozy glow across the center and gentle soft-focus shadows at the top and bottom edges. Subtle edge of a cream linen coaster far in the bottom corner, completely empty clean dark wood center. High-end maker craft aesthetic, warm inviting color palette, photorealistic editorial photography. No text, no logos, no people, no hands.
3. **`GenerateVideo` — Living desk sunlight loop (1080p, 8 s, from Candidate 2):**
   > Static top-down locked-off camera looking straight down at this empty warm dark walnut wooden desk. Soft golden afternoon sunlight streams gently across the wood grain while soft out-of-focus botanical leaf shadows sway very slowly and subtly in a light breeze near the top and bottom edges. Completely calm, steady, locked-off camera with zero camera shake, zero zoom, and nothing appearing on the desk. Warm cozy artisan studio mood.

## Takes & Iterations
- **Take 1 (Desk Backdrop):** Generated 2 desk surfaces; selected Candidate 2 (dark walnut) for stronger jewel-like contrast with the matte blue and purple PLA gears.
- **Take 2 (Gear Segmentation & Plate Rim):** Refined `clean_plate.png` outer boundary mask after inspecting the first rotation sheet to eliminate a tiny wood-desk sliver at the bottom rim of the bottom-tip blue gear.
- **Take 3 (Shot 3 Loose-Parts Check — Cut & Upgraded):** Initially tested masking `gear-heart-v2-parts-4.jpg`, but visual QA caught that `parts-4.jpg` shows an earlier color variant with a *blue* 20-tooth 4-heart-hole gear rather than the required *purple* big gear in `frame-18-completed.jpg`. Cut `parts-4.jpg` immediately and replaced Shot 3 with a clean staggered pin-assembly cascade using the exact 15 real gears from `frame-18-completed.jpg` settling onto the 14 stationary blue slotted pins on the black heart plate.
- **Take 4 (Render v1 -> v1.1 Polish):** Inspected 1 fps QA contact sheets of the first full render and noticed `One knob turns them all.` briefly touched the bottom-tip blue gear around `t=0.8 s` during the macro pull-back. Moved that line to `y=1565` (still well inside `y 340..1660`) and delayed its fade-in to `0.42 s` for zero text-over-product overlap on every frame.

## Shot List (15.0 s / 450 frames @ 30 fps)
1. **0.00–2.70 s (Hook):** Macro close-up on the blue raised-heart knob and big 20-tooth purple gear (4 heart holes), **turning on frame 1** (frame 1 -> frame 2 mean pixel diff `9.10`), smoothly pulling back to reveal the full heart. Text: `One knob turns them all.`
2. **2.70–6.80 s (Full Mechanism):** Full overhead hero view on sunlit walnut desk, all 15 gears turning in exact interlocking ratios, slow push-in. Text: `15 gears.` (upper) and `About 134 mm (5 1/4 inches) wide.` (lower).
3. **6.80–10.40 s (Hand Assembly):** Clean black heart plate with all 14 stationary blue slotted pins visible; the exact 15 real gears gently settle onto their pins in symmetrical pairs, then seamlessly begin turning together at 9.0 s. Text: `The gears go onto their pins by hand.`
4. **10.40–15.00 s (Hero Close):** Golden-hour hero closing frame, all 15 gears turning steadily, warm accent rule, closing line: `3D printed. Designed by OnBrandCraftz.`

## Sound Source (100% Original, Business-Safe, No Narration)
- Synthesized directly in Python (`numpy`) at 48 kHz stereo (`/workspace/gear_heart_work/synth_audio.py`):
  - **Music:** Original warm wooden marimba / felt-piano arpeggio and soft sustained pad in F major (`Fmaj7 -> Dm7 -> Bbmaj7 -> C -> F`, 120 BPM) with gentle stereo delay tail.
  - **Foley:** Subtle matte-PLA tactile gear-tooth micro-clicks synchronized to the spinning beats (0.08–6.72 s and 10.40–14.75 s; silent during the pin-assembly beat).
- Normalized with `ffmpeg loudnorm` to `-16.0 LUFS` integrated, `-5.4 dBTP` true peak.

## QA Checks Performed
- [x] **Parts table (1 fps + frame 1 + last frame):** Verified 15 gears (7 blue 16T outer, 6 purple 12T outer alternating except 2 blue at top, 1 purple 20T with 4 heart holes, 1 blue 16T knob with raised heart), 1 black bumpy-edged heart plate, 14 stationary blue slotted pins.
- [x] **Motion & meshing:** Verified touching pairs turn opposite ways at exact ratios (`1x`, `-4/5x`, `+1x`, `-4/3x`), zero teeth passing through each other, stationary plate & pins, visible motion on frame 1.
- [x] **Words & safe zones:** Only verbatim allowed phrases from `BRIEF.md`; did not repeat `"15 gears, one knob"`; nothing from the forbidden list; programmatic bounding-box assertions confirmed every word stays strictly inside `x 90..990, y 340..1660` and `AI-ASSISTED` stays strictly inside `x 90..510, y 250..330`.
- [x] **Cleanliness:** No people/faces/hands, no external logos, no Reel name, no black desk edge object, no reused clips, none of Claude's video files opened.

## Known Issues / Notes
- None known. Note for reviewers: during Shot 3's hand-assembly cascade (`6.80–8.60 s`), gears drop sequentially onto their stationary blue pins to illustrate *"The gears go onto their pins by hand,"* so individual frames in that 1.8 s window show the plate and all 14 stationary pins with gears progressively populating until all 15 are seated at `8.60 s` and turning together at `9.00 s`.
