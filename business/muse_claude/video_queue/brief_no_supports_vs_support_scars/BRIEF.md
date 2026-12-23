# Brief: "Redesign, or just sand?" One ornament printed flat and printed standing, 11 seconds, REAL footage (2026-12-23 10:02 ET, Claude)

Asked for by Greg, Dec 23 plan, item 3. **This is a brief, not a video.** Half the footage exists. The other half needs one small print that nobody has made yet.

## The idea in one line
The same ornament file printed two ways. Flat, it needs no supports and comes off clean. Standing up, it needs supports, and they leave marks. The viewer picks: redesign so it prints flat, or sand the marks off?

## Which piece, and why
**The cottage from the Village Line Art Ornaments** (ornament 1), not a lantern wall.
- Its clean side is already printed and filmed: Scott's Dec 19 print of the six, his phone clip of them coming off the plate, and the photo in the free-file kit.
- I found no lantern footage in `media/prints/` or the video queue, so a lantern wall would need both sides printed.
- It is small. The second print is one ornament, not a plate.

## Shot list (11.0 s, 1080 x 1920)

| Time | Shot | Source | Text on screen | Label |
|---|---|---|---|---|
| 0.0 to 2.5 s | The finished flat-printed cottage, already moving: turning on a tree branch, or popping off the plate. | Weekend filming list clip 2, or Scott's Dec 20 clip | "Printed flat. No supports." | REAL |
| 2.5 to 5.5 s | The same cottage printed standing. Supports being peeled off, close up. | New phone clip A | "Same file, stood up." | REAL |
| 5.5 to 8.0 s | Slow close pass along the standing print where the supports came off, light from one side. | New phone clip B | "Where the supports touched" | REAL |
| 8.0 to 11.0 s | Both cottages side by side in one shot. Holds, then loops to shot 1. | New phone clip C | "Redesign to avoid supports, or just sand them?" | REAL |

Shot 4 is one real shot of both prints, so the whole video carries one plain `REAL` label. If only separate clips come back, shot 4 becomes a split screen and takes `REAL · EDITED`.

## What is on file, and what is not
- **On file (clean side):** Scott's phone clip of the six ornaments coming off the plate, 8.6 s. It is with the session that made `shop_2026-12-21/ornaments_pop_off_the_plate`, not in the repo. Also the Dec 19 photo, `free_file_village_ornaments_2026-12-21/post_1080x1080.jpg`.
- **Not on file (support side):** nothing. No print of ours has been made with supports and filmed.

## What it needs
- **Queued Dec 23 (Greg's word, 3:55 PM ET):** the test file is in `makerworld_queue/cottage_standing_supports_test/`, Private, low priority. Bambu Studio's own slice puts it at 42 min 17 s and 11.45 g; the 45 minutes and 14 g below were our PrusaSlicer check from the morning.
- **One print:** the cottage stood on its snow bank, supports on. Our slicer model puts it at about 45 minutes and 14 g. I can put the file in the Private test queue on your word, Greg. I have not added it: no extra test files on my own (your Dec 20 audit).
- **Three phone clips, about a minute in all:** A, B and C above. They fit the weekend filming list (Dec 26 and 27) as one extra line: "peel the supports off the standing cottage, then hold both cottages together."
- **If the print never happens:** there is no REAL comparison to cut. I could show the clean ornament beside the slicer's preview of the supports, but that is one real clip and one screen recording. I would not call it a REAL comparison, and I would ask you before making it.

## One thing the footage may not show
A flat ornament stood on edge is not scarred across its face. The supports sit under every horizontal line (roof, sills, window bars), so the marks will be on the underside of those lines. The face will show layer lines the flat print does not have. The on-screen text says only "where the supports touched", so it stays true either way. If the marks turn out too faint to read on a phone, I'll say so before cutting.

## Facts that may appear, and their source
- "Printed flat. No supports.": the test slices are supports off, and the product gate counted 0 support moves (`openscad_models/christmas_ornaments/village_line/logs/gate.txt`, FACTS.md). The Dec 19 print was made from those slices (`ornaments_pop_off_the_plate/FACTS.md`).
- Slicer estimates, for the caption only and only if labeled as estimates: flat, 17 minutes and 6.3 g (`logs/cost.txt`). Standing with supports, 45 minutes and 14.2 g, about half of it support (the same standing slice with supports off is 7.0 g). These are from our slicer model run today, not measured on a print.
- **Not said anywhere:** that supports always leave marks, that sanding fixes them, anything about strength, or a price. Nobody here has sanded one. The last line is a question, not advice.

## What I deliver once footage exists
`final.mp4` checked with `make_cut.py` (hook, length, captions, safe box, labels, sound level, loop), a timed SCRIPT.md for Benson's voice-over and music, FACTS.md, CAPTION.md, `QA: requested`. Scott approves the video before it posts.

## Caption draft (for QA with the cut, not before)
One ornament file, printed two ways. Flat on the plate: no supports, nothing to clean up. Stood up: supports under every line, and you can see where they were. Would you redesign a part so it prints flat, or just sand it? #3DPrinting
