# Benchmark reel: @makeatoyofficial, six infill patterns

Scott sent this reel on 1 Dec 2026 as the quality level OnBrandCraftz posts need to reach. This file is the video counterpart to `business/muse_claude/quality-bar-examples.md` (which covers carousels and posters). Steal the craft. Do not copy the topic, the Thai copy, or the account's look.

- **Source:** https://www.instagram.com/reel/Df_N9wjge6d/
- **Account:** Make A Toy, [@makeatoyofficial](https://www.instagram.com/makeatoyofficial/)
- **Posted:** 21 Nov 2026, 3:03 AM ET (America/Indianapolis)
- **Subject:** A CGI comparison of six 3D-print infill patterns. Same outer cube, different interiors, crushed or loaded to show what each pattern is good at.
- **Fetched:** 1 Dec 2026. Video, caption, like and comment counts came from the public page and yt-dlp. No login was used. View count was not in the public metadata. Instagram's oembed endpoint returned 429; the `?__a=1` JSON endpoint returned 404. Those were the only blocks.
- **Public stats at fetch:** 84,755 likes, 42 comments. View count unknown.
- **The video itself is not stored in this repo** (third-party content). Claude can open the Instagram URL above.

This is 100% animation, not live-action. If we work in this style, every frame must carry a **RENDER** (or animation) label. Never pass a render off as a finished print.

---

## Specs

| | Benchmark (@makeatoyofficial) | Our latest product cut (`tbd_christmas_cutoff_reel/final_v2.mp4`) |
|---|---|---|
| Duration | 84.1 s | 13.2 s |
| Frame | 1080 × 1920 (9:16), 30 fps | 1080 × 1920 (9:16), 30 fps |
| Picture | VP9, ~1.75 Mbps | H.264, ~6.2 Mbps |
| Audio | Stereo AAC, continuous voiceover + music. Mean −16.9 dB, peak −2.0 dB. No silence until the last 0.1 s. | None. The file has no audio track. Caption says Benson adds sound after QA. |
| World | Clean white studio, grid floor, soft studio light, satin metal press, layer-lined grey walls, one signature colour per pattern | Real printer timelapse + product photos, workshop lighting, text overlays and crossfades |
| Labels | None (the whole piece is obviously CGI) | `REAL` + `ONBRANDCRAFTZ` on every frame |

Cut pace: about 15–16 distinct scene changes in 84 s, roughly **one cut every 5–5.5 s** (0.19 cuts/s). Scene-detect clusters (slow-mo debris, flashes) are not extra shots. Within a shot the camera almost always moves.

Our v2 cut is five shots in 13.2 s (about 2.6 s each) joined by crossfades, mostly locked-off stills plus one timelapse.

---

## Hook (first 1–2 s, payoff by ~4–5 s)

**0.00–1.00 — picture only, no text.** Two identical grey cubes sit on a white grid. Their tops are already cut open, so you can see two different interiors (yellow Lightning vs orange Honeycomb). Two metal press plates are already entering from the top of the frame, coming down. The premise is readable in a single still: same shells, different insides, something is about to hit them.

**~1.2–2.0 — one setup line,** centred in the upper third, black, medium weight: `ขนาดเท่ากัน · วัสดุเดียวกัน` ("Same size · same material"). The presses keep descending. Still one continuous shot.

**~3.5–5.0 — payoff.** A small pill, top-left: `0.25× SLOW-MO`. A large orange outlined headline lands as the left cube explodes: `แต่ก้อนนี้เละ` ("But this one is mush"). The right cube holds. Camera has pushed in. This is the first hard visual reward, still inside the opening shot.

What to copy: the hook is an event, not a headline. Text arrives after the picture has already asked the question. The payoff comes before the five-second mark.

---

## Shot list

Times are approximate to the nearest half second, from 2 fps frames plus scene cuts.

| Time | Shot | Camera | On-screen text (English sense) |
|---|---|---|---|
| 0.0–5.0 | Hook crush, two cubes | Slow crane / push-in with the presses. One continuous shot, then 0.25× slow-mo on the break. | Setup line, then "But this one is mush" |
| 5.0–8.7 | Lightning beauty | Orbit around a floating yellow Lightning tree, then a macro fly-through of the branches | Title `Lightning` / "Only supports the top surface" |
| 8.7–12.5 | Lightning cutaway crush | Press comes down on a cutaway cube; the sparse tree collapses | White pill: "Least filament · fastest print". Red pill: "Strength: very low" |
| 12.5–14.4 | Menu teaser | Top-down; the five remaining cubes animate in | `อีก 5 ลาย?` ("Five more patterns?"). "Which pattern is good at what" |
| 14.4–17.4 | Honeycomb hero | Orbit of the orange hex block | `Honeycomb` / `ลายรังผึ้ง` |
| 17.4–22.5 | Honeycomb tunnel | Impossible fly-through down a single hex cell, light at the far end | Title held |
| 22.5–25.3 | Honeycomb cutaway | Press on a ¾-cut cube; walls bulge | Filament icon `เส้น +25%`. Verdict: `สวยแต่เปลือง` ("Pretty but wasteful") |
| 25.3–28.5 | Grid intro / macro | Push into the blue lattice | `Grid` / "Grid pattern · tensile strength" |
| 28.5–38.5 | Grid tensile test | A dog-bone bar is pulled; orange arrows | Chip "Pull and it stretches". Hero number `21.9 MPa`. Fine print compares Honeycomb 18.4 and Rectilinear 16.7 (PLA, 60% infill). Pill: "≈ 2.2 kg per 1 mm²" |
| 38.5–41.5 | Triangles macro | Low orbit / fly-over of the green lattice | `Triangles` / "Triangles, don't deform easily" |
| 41.5–44.2 | Grid vs Triangles beam | Side-by-side: Grid bar sags, Triangles bar stays flatter, red arrows | `แอ่นน้อยกว่า ≈4.6 เท่า` ("Sags ≈4.6× less"). Fine print: deflection 0.0066 vs 0.0303, beam test |
| 44.2–50.0 | Cubic beauty / fly-through | Orbit, then a macro fly-through of the purple 3D lattice | `Cubic` / "Tilted cubes · truly 3D" |
| 50.0–57.3 | Cubic cutaway | Press on a cutaway cube; purple arrows along X, Y, Z | Pill: "Distributes force X · Y · Z" |
| 57.3–62.0 | Gyroid beauty / macro | Orbit of the terracotta wave, then a tight surface macro | `Gyroid` / "Wave pattern from a surface equation" |
| 62.0–68.6 | Gyroid cutaway | Cutaway cube, yellow arrows from every side | Yellow pill: "Isotropic · equally strong in every direction". Print-time bar: Gyroid ×1.25 |
| 68.6–84.1 | Summary grid | Slow push or slight orbit on a 3×2 grid of all six cubes. Holds a long time. Question fades in ~82 s. | Title `สรุป` ("Summary"). One-line verdict under each cube. Final CTA: `ทุกคนชอบใช้ลายไหน?` ("Which pattern do you all like to use?") |

Summary verdicts, one short line each:

- Lightning — most economical
- Grid — tensile strength
- Triangles — doesn't sag
- Cubic — handles compression
- Honeycomb — pretty but wasteful
- Gyroid — all-around

The end card is a question, not a logo, not a follow prompt, and not a URL. It matches the caption question word for word in spirit, which is why the comments are people naming a favourite pattern.

The first frame and the last frame do not match, so this is not a seamless loop. The long summary hold is for reading and commenting, not for a loop-back.

---

## Craft notes

**Camera.** Smooth CGI moves only: crane with the press, orbit, dolly, and "impossible" macros (the honeycomb tunnel is the standout). No handheld, no shake, no static lock-off. Even the summary has a little drift.

**Lighting.** Bright white cyclorama, soft key from above-front, gentle contact shadows, no crushed blacks, no blown highlights. Layer lines on the grey walls are a nice honesty detail even in a render. Each pattern keeps one colour for the whole chapter (yellow, orange, blue, green, purple, terracotta), and that colour is reused in the title fill.

**Text.** A tight system, not a pile of captions:

- English pattern name, large, centred, upper third, colour-matched, striped fill, dark outline. Roughly 80–100 px on a 1080-wide frame.
- One short grey Thai subtitle under the title, ~30 px.
- One punchy verdict or one stat, lower third, often in a pill or as a hero number (`21.9` is roughly 180–200 px).
- Occasional small badges (`0.25× SLOW-MO`, filament +25%).
- Titles sit just below the top 10% (around y 200–280). Verdicts live in the lower third. Our own safe-zone rule still wins for us: keep type below the top 10% and above the bottom 20%. Their final question sits quite low; we should not copy that placement.
- The type never covers the action. One idea per overlay.

**Audio.** A finished mix, not a silent cut with a "Benson adds sound later" note. Spectrogram shows speech-band formants plus a continuous musical bed for the full 84 s. Loud enough for phones (mean about −17 dB, peak −2 dB). I did not transcribe the Thai voiceover (no Thai ASR on the box); the on-screen lines and the caption make the script obvious: conversational, one beat per chapter, a question at the end.

**Caption** (original, then sense):

> พิมพ์ทรงเดียวกัน แต่ข้างในคนละลาย รับแรงก็ต่างกันครับทุกคน 😄
>
> วันนี้พามาดู Infill 6 ลาย ว่าแต่ละลายเหมาะกับงานอะไร จะได้เลือกใช้ให้ถูกงานครับ
>
> ทุกคนใช้ลายไหนบ่อยสุด หรือ Gyroid ทุกงานเหมือนกัน 😂
>
> #3DPrint #Infill #เทคนิค3DPrint

Sense: "Same shape printed, but the inside is a different pattern, so they take force differently. Today, six infill patterns and what each one is good for, so you can pick the right one. Which do you use most — or is it Gyroid for everything?"

Three hashtags only (generic, topic, niche language). The caption restates the hook, promises the lesson, and ends on a question. No "link in bio". No store URL. No prices.

---

## The five things that make it work

1. **The first second is a visual event with no text.** You already understand "same outside, different inside, something's about to break" before a word appears. The setup line and the mush-payoff only confirm what the picture asked.
2. **One chapter, one idea, one verdict.** Beauty or macro, then a test, then a single punchy line. You can remember six patterns because each one got a colour, a move, and a four-word verdict.
3. **The picture teaches.** Cutaways, a tunnel fly-through, a tensile bar, a sagging beam next to a stiff one, XYZ arrows. Text labels the result; it does not carry the result.
4. **Audio is part of the piece.** Voiceover plus music, mixed for phones, no dead air. The cut is timed to being heard, not only read.
5. **The close is a question that matches the caption,** held long enough to read all six verdicts (~15 s). Comments then do the work (people name a pattern). No follow prompt, no "link in bio".

---

## Gaps vs our current reels

Compared mainly with `business/muse_claude/video_queue/tbd_christmas_cutoff_reel/final_v2.mp4` (13.2 s, silent, text-overlay product cut, QA failed on 1 Dec 2026 only for the missing battery-LED caption line plus paperwork). The rest of the queue is the same family: silent cuts, overlay type, Benson to add sound later.

1. **Audio.** They ship a finished VO + music mix. We ship silence. STANDARDS already say Benson adds voiceover and music at post time — that is fine — but the picture is not yet cut to a timed VO, and a silent file feels unfinished next to this bar. Claude must write a timed VO and leave visual space for it; Benson must actually add the sound before publish.
2. **Hook.** They open on an event (presses already coming down, interiors already visible, zero text). We open on a sales headline (`PERSONALISED OR IN STOCK?`) over a printer timelapse. A first-time scroller has to read to get the point.
3. **The picture vs the overlays.** They teach with cutaways, fly-throughs and side-by-side tests. We lean on stacked captions over mostly locked-off product stills and one timelapse. Our photos are real and good; the cut does not yet let them do the talking.
4. **Shape and close.** They run a chaptered 84 s lesson and close on a 15 s summary + question. We run a 13 s sales montage and close on `FOLLOW ONBRANDCRAFTZ` plus the Payhip URL. Short is fine for a single offer, but the close should still earn a comment or a save, not only point at the shop. Never use "link in bio".
5. **Camera and world.** They stay in one consistent studio and keep the camera motivated in every shot. We crossfade between a workshop timelapse and tabletop stills. Lighting and motion change with every cut, so it reads as a slideshow with type, not as one piece of film.

Craft to steal; topic not to copy unless Scott reopens generic education. The locked mix and `quality-bar-examples.md` already flag generic filament/infill explainers as a weak fit. Aim this craft at our own work: how a tea-light glows through a house, a clicker mechanism, personalised vs in-stock as a visual contrast, REAL footage vs a clearly labelled RENDER of the same file.

---

## Match-this checklist for Claude

Use this on every new reel before `QA: requested`. House rules still win when they conflict with the benchmark (REAL vs RENDER labels, battery LED only / never a real flame, no "link in bio", no financial figures on screen or in FACTS/captions/shared docs).

### Hook

- [ ] The first 1.0 s is a visual event or contrast. A scroller who has the sound off and does not read yet still "gets" the premise from the picture.
- [ ] No title card. No sales headline as the first thing on screen.
- [ ] If text appears in the first 2 s, it is a short setup line (one beat), not an offer.
- [ ] A payoff — the crush, the reveal, the glow, the click — lands by about 5 s.

### Pacing

- [ ] Average shot length is about 4–6 s, not a stack of 2 s stills and not a static hold with no camera move.
- [ ] One chapter per idea: a beauty or macro beat, a demo, one verdict.
- [ ] 15–30 s is right for a single-idea product cut. 45–90 s is right when there are several things to compare (houses, colours, features). Do not default to ~13 s if the idea needs chapters. Do not pad.

### Audio

- [ ] Write a timed voiceover in `SCRIPT.md` that matches the on-screen verdicts, beat for beat. Conversational, one idea per chapter, a question at the end.
- [ ] Leave visual space when a line is spoken. Do not throw a new overlay at the same moment as a new VO line.
- [ ] Note for Benson: music plus VO is required before publish. A silent cut is not the finished bar. Licensed or original only. No dead air.
- [ ] Claude still ships a silent master plus the script (our pipeline). The QA bar is whether that script and picture would play like this reel once Benson adds sound.

### Text

- [ ] One idea per overlay. Big type. Short verdicts, not paragraphs.
- [ ] Titles and verdicts sit below the top 10% and above the bottom 20%.
- [ ] Type does not cover the action.
- [ ] End card is a question (or a save cue) that matches the caption. A shop URL may live in the caption, or discreetly on screen for a sales post. Never "link in bio".
- [ ] No prices or other financial figures. No flame wording. If a village house is on screen, the caption (and preferably the picture) says battery LED only, never a real flame.

### Shot types

- [ ] Open on action or contrast, not a slate.
- [ ] At least one revealing shot the stills cannot do: a cutaway, a macro fly-through, a mechanism, a side-by-side test, a glow through a wall.
- [ ] If it is CGI or a look-dev, label every frame **RENDER**. If it is Scott's footage or photo, label **REAL** (or **REAL · EDITED** if it was stabilised or graded). Never let a render pass as a finished print.
- [ ] Keep one world per piece (same light, same set, same grade) so it does not read as a slideshow.
- [ ] In a comparison, give each option a signature colour and a one-line verdict, then a summary grid at the end.

### Length and close

- [ ] Hook chapter 3–5 s. Body chapters 8–14 s each. Summary 8–15 s if there is more than one option to recap.
- [ ] The last seconds hold long enough to read the verdict and the question. Do not cut off the CTA.
- [ ] A seamless loop is a bonus, not a requirement. A held summary plus a question is the close this reel uses.

### Caption

- [ ] Three parts: restate the hook, promise the lesson or the offer, end on a question.
- [ ] A few tight hashtags, not a dump.
- [ ] Same claims as `FACTS.md`. No "link in bio". No financial figures. LED disclaimer when a house appears.

---

## How this maps onto our series

This reel's grammar (comparison, one colour per option, punchy verdict, question CTA) is closest to **the green line** (VS / comparison). The satisfying camera and the "show the inside" shots can also lift product reels and Maker's Blueprint explainers.

Do not switch our series looks to a white CGI studio just because this one does. Keep the locked series identities. Bring the hook rule, the chaptering, the timed VO, the teaching picture, and the question close into whatever series the post already belongs to.
