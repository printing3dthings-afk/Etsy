# OnBrandCraftz video pipeline (Greg, Dec 7, 2026)

Turns our own design files (STL/3MF) and our own REAL photos or clips into short vertical videos with no new footage from Scott.
Render videos carry a **RENDER** label on every frame. Photo and clip videos carry a **REAL** label. Nothing here posts anything.

## Render Shorts (Blender, about 21 s)

1. Hook: the finished, lit model first.
2. Build: layer-by-layer "printing" (RENDER).
3. Turntable: teaching captions from the model's FACTS/PRINTING notes.
4. Light-up: a battery LED tea light or a warm backlight. No flame, ever.
5. End card: the question, "OnBrandCraftz on Payhip", and the cutoff line last.

Sound is an original music-box arrangement of a public-domain carol, synthesized in `pipeline/music.py`. `MUSIC_LICENSE.txt` is written next to each video.

```
./setup_models.sh
python3 obc_video.py make specs/clock_tower_lightup.yaml --preview   # 5 stills, about 1 min
python3 obc_video.py make specs/clock_tower_lightup.yaml             # full video, about 30 min
python3 obc_video.py batch queue.yaml                                # every item with status: todo
```

Outputs: `finished/<slug>/final.mp4`, `square_1080.mp4`, `MUSIC_LICENSE.txt`.

## Photo and clip Shorts (no Blender)

```
nice -n 19 python3 photo_cut.py photo_specs/v04_name_snow_globe.yaml
nice -n 19 python3 clip_cut.py photo_specs/v01_spaghetti_fail.yaml
```

Outputs: `finished/<slug>/final.mp4` and `MUSIC_LICENSE.txt`.

## Add a queue item

1. **Render:** copy a file in `specs/`. Point `model.files` at the STL/3MF, set colors, `hook`, `captions`, `question`, `cutoff`, and `music` (`jingle_bells`, `deck_the_halls`, or `silent_night`). Village houses use `glow: interior`.
2. Add this block to `queue.yaml`:
   ```
   - spec: specs/<file>.yaml
     status: todo
   ```
3. Run `--preview` and check the stills before a full render. Copy with "link in bio", "colour", or "real flame" is refused.
4. **Photo Short:** add a yaml in `photo_specs/` (see `v04_name_snow_globe.yaml`) and run `photo_cut.py`. **Clip Short:** add a yaml with a `clip:` path (see `v01_spaghetti_fail.yaml`) and run `clip_cut.py`.
5. Mark the finished file `QA: pending (Greg)`. Benson posts only from a row that shows `QA: passed (Greg)`.
- Captions and hooks sit in the **15–65% safe zone** from the top (never the top 10% or the bottom 20%). The builder fails the build if a text box lands outside those limits. Hooks are large so they read in under 2 seconds.
- Photo specs may set `rules.no_white_test_prints: true` to refuse white test-print filenames.

Facts on screen come from FACTS.md / PRINTING.md or from the REAL clip itself. A RENDER is never called a photo. End cards and captions only claim Payhip listings that have been opened live.
