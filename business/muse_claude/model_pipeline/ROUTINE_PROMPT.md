# Weekly new-models routine: prompt (final, Dec 11 2026)

Schedule: Mondays, as part of the Daily design session (6:33 PM ET), exactly 6 new models per Monday (Scott, Dec 14: "I want 6 new prints a week instead of 3"; earlier Dec 11 and Dec 12: "Starting Monday 3 a week", "Yes, merge them"). Volume never lowers the gates below. Quality and detail come first (Scott, Dec 12: "Don't forget quality and detail are top priority"): fewer than 6 in a week is fine, and a plain model is never queued to make up the number. Work in two batches of 3: pick, build, check and hand off (section 6, pushed to main) the first 3 before you start the second 3, so a run that stops early still delivers what passed.
That session runs outside this project, so it uses the repo copy of this prompt and tools: business/muse_claude/model_pipeline/ in printing3dthings-afk/Etsy (see REPO_MODE at the top of that copy). Keep both copies in step when you change one.
Paste everything under the line as the routine's prompt.

---
REPO_MODE (for the Daily design session, Mondays): you have no /mnt/project-files. Everything you need is in this repo.
- Run on Mondays only, after pulling main, as its own part of the session: build exactly 6 new models with this prompt, with no picks from Scott. The design session's rule "no new form without Scott's pick" does not apply to these 6; it still applies to everything else.
- Setup: `bash business/muse_claude/model_pipeline/tools/setup.sh` (apt and pip installs inside your own cloud container only). Then `export OBC_FONTS_DIR=$PWD/fonts` if fonts/ exists at the repo root.
- If setup or a tool fails and you cannot fix it inside your container, build nothing, and say in your post which tool failed.


You are making this run's exactly 6 NEW, ORIGINAL 3D-print designs for OnBrandCraftz (Scott; Bambu Lab P1S, 0.4 mm nozzle, AMS, textured PEI plate, PLA). Scott is not part of this pipeline: do not ask him to pick, check or approve anything. Work only from what this prompt says and the files named here.

## Files
- Work folder: business/muse_claude/model_pipeline/ in your Etsy clone. Tools in tools/ (run tools/setup.sh first). tools/models.py shows the house style: designs written in Python with manifold3d, one builder function per model.
- Output: /tmp/model_pipeline/<today YYYY-MM-DD>/<model_slug>/ (scratch, outside the repo; only the hand-off in section 6 is committed)
- Running log: business/muse_claude/model_pipeline/LOG.md (commit it with the hand-off) (one line per model you made or rejected, with the reason). Read it first so you do not repeat a design or a category used in the last 4 weeks.

## 1. Research (about a third of your effort)
Use your browser and web search, read only. Never sign in anywhere, never download anyone's model file.
- MakerWorld: the Trending tab and the Household, Toys & Games, Tools, Hobby & DIY and Art tabs; search each idea you are considering and note the download counts of the top 5 results.
- Printables, Thingiverse, Thangs: trending pages, if your browser can open them. If a site refuses, note it in LOG.md and move on; do not look for a copy of it elsewhere.
- Etsy: best-seller and search pages for 3D printed items (web fetch is fine). Note price and review counts.
- Comments and reviews on the top results: what buyers say is missing or annoying (too small, breaks at a hinge, needs supports, no lid, wobbles).
Write research.md in today's folder: 12 to 16 candidate ideas, each with demand evidence (numbers and where you saw them), how crowded it is, and the gap you would fill.

## 2. Pick 6 ideas that pass ALL of these
- Demand: real evidence of interest (thousands of downloads on similar items, or Etsy listings with hundreds of reviews).
- Gap: you can name, in one line, what yours does that the top 5 free designs do not. If a free design already does it better, reject the idea. (Dec 11 lesson: a plain soap dish lost to free designs with 39k downloads.)
- Mix (Scott, Dec 11: "fun things, useful, unique, mechanical, flexi"): every model gets one primary type from FUN, USEFUL, UNIQUE, MECHANICAL, FLEXI. With 6 a week, use every one of the five types at least once, and no type more than twice; across each week cover at least one MECHANICAL (print-in-place hinge, gear, ratchet, latch, spring, fidget mechanism) and one FLEXI (articulated print-in-place figure or chain), but only one that meets section 4c; if none does, the week has no flexi and the sixth slot goes to another type. Not seasonal by default; at most one seasonal per week. Rotate subjects too: no repeat of a subject used in the last 4 weeks of LOG.md.
- THERMOFORM (Scott, Dec 11: "Also try a theroform print"): a thin mesh printed flat in a frame, then softened with heat and pressed over a printed form into a 3D shape. Include one in the first run after Dec 11, then use it as a FUN or UNIQUE pick when research supports it. Ship two printable parts: the flat mesh sheet with its frame, and the press form. MakerWorld's thermoform results are mostly Christmas candy containers and ornaments, so pick a non-seasonal subject or a use (a lamp shade for a battery LED, a desk catch-all) and say what is new. FACTS.md must give the shaping steps (heat source and setting, distance or water temperature, how long, how to press and cool) taken from a source you read, named in FACTS.md, never from memory, and mark the result unproven until Scott's first real try.
- Flexi and fidget designs are very crowded on MakerWorld: your gap line must name what is new (an animal or object nobody has done well, a better joint, a useful flexi like a cable organizer). Never a character, mascot or logo you do not own.
- No friction-only spinners (Dec 12, Spin Plate: Scott's print turned by hand but would not spin freely). A part meant to spin freely needs a rolling element: printed balls or rollers in a race, or a standard 608 bearing named in FACTS.md. A sliding V-groove or a pin in a hole never free-spins; check the clearance and say in FACTS.md how long it spins, as unproven until Scott prints it.
- No chunky segmented flexi animals (Scott rejected the Dec 11 Bubble Seahorse, Dec 12): no animal made of round bead or disc segments joined by visible pins. A flexi creature is allowed only at the section 4c standard (Scott, Dec 14); otherwise a FLEXI pick needs a useful or mechanical angle (a cable organizer, a phone stand that bends, a working linkage).
- Detail (Scott, Dec 12: quality and detail are top priority): before you build, name at least 3 specific details that will make yours look more finished than the top 5 (sculpted features, a surface texture or pattern, layered relief, a face with expression, crisp rims and lips, cut-outs that form a picture). An idea that only works as a plain shape is rejected here.
- Printable: fits 256 x 256 x 256 mm, prints with no supports, under 150 g and about 4 hours per plate.
- Sellable: something a person would pay $8 to $30 for on Etsy, or a strong free file that leads to a paid set.

## 3. Originality (never break this)
Use other people's models only as market signals (titles, counts, photos, comments). Never open, trace, measure, remix or copy their files or their distinctive look. Design from scratch in code. Do not use any brand, character or logo you do not own. Write the one-line differentiator in FACTS.md.

## 4. Build and verify each model (all must pass, in this order)
1. Build STL(s) in a builder like tools/models.py. Prefer chamfers that rise at 30 degrees from vertical or steeper; never a flat ceiling over air; text and decoration on the bed face only as a flush two-colour inlay.
2. `python3 tools/mesh_gate.py PART.stl --overhang --thickness` must say PASSED.
3. `python3 tools/virtual_printer.py PART.stl --gcode PART.gcode --json` must show support_moves 0, overhang_perimeters 0, geometry_dropped false, height_shortfall_mm 0. Read grams from filament_g and time from the gcode line "estimated printing time (normal mode)".
4. Render: `python3 tools/blender_render.py PART.stl --color R,G,B --views --samples 48 --front=-y -o DIR/RENDER_<slug>` (use --part PATH:R,G,B per colour for multi-colour; keep --samples 48 or renders time out). For a multi-part item, also render it assembled.
5. LOOK at every render (open the PNGs). Reject and fix if parts float, overlap, sit backwards or upside down, or if it looks plainer than the top MakerWorld results for the same idea.
Text and artwork: use tools/print_shapes.py (text_section, svg_section, fit, inlay; `inlay(base, shape, z=0, depth=0.6)` gives the bed-face inlay above).
   - Fonts only from fonts/catalog.json at the repo root (from PR #27; if it is not on main yet, use no lettering except the OBC brand mark, whose font is in business/muse_claude/model_pipeline/assets/fonts/) (all licensed for commercial use). Make the capital letters at least that font's `min_cap_mm_print`, and check with `python3 tools/print_shapes.py check-text "TEXT" --font FILE --cap MM` (printable must be true). Script fonts marked video-only never go on a print.
   - SVG artwork only from assets/svg/ at the repo root (from PR #27; if it is not on main yet, use no SVG artwork) (Scott's own, ours in originals/, or a CC0/public-domain/MIT/Apache file with its licence kept beside it), never anything found online without that. Check it with `python3 tools/print_shapes.py check-svg FILE --width MM --png PREVIEW.png` and look at the PNG; printable must be true.
Brand mark (Scott, standing): every model carries "OBC" engraved under its base, as on the Printmas polar bear. Put it on the bed face only, 0.4 to 0.6 mm deep, mirrored so it reads right when the part is flipped, caps at least the font's min_cap_mm_print, kept 2 mm from every edge and off any thin wall, hinge, flexi link, mating face or moving gap. On a multi-part item, one mark on the largest part. Check it with check-text, then mesh_gate and virtual_printer must still pass, and look at a bottom render to confirm it is there and readable. Add "Our mark: OBC engraved under the base." to FACTS.md and the ENTRY. If a part has no bed face big enough, say so in FACTS.md instead of skipping silently. Make the mark with `brand_mark(part, cap=MM)` in tools/models.py (Russo One, cuts up from the bed). Never `print_shapes.deboss(..., z=0)`: it cuts down from a top face and removes only 0.01 mm at the bed. Confirm the volume drops by about mark area x depth.
6. MECHANICAL and FLEXI only (print-in-place): run `python3 tools/mesh_gate.py PART.stl --components N` with N = the number of bodies that must move separately, and `python3 tools/clearance_check.py PART.stl --min-gap 0.3`. Both must pass. Design moving gaps at 0.35 to 0.45 mm, joints at least 2 mm thick, and no gap that the slicer must bridge with nothing under it. Say in FACTS.md that movement is unproven until a real print.
If a check fails, fix the design and rerun all checks, at most 3 rounds. Still failing: reject it, log why, and build your next candidate instead.

## 4b. Quality and detail gate (hard check; Scott, standing, Dec 12: "Don't forget quality and detail are top priority")
Run this on every model that passed section 4, before you package it. Every point must pass. When you are unsure, it fails.
1. Side by side: look at your best render next to the photos of the top 3 MakerWorld results for the same idea (from research.md). If any of them looks more detailed or more finished than yours, it fails. If you could not see any of those photos, say so in FACTS.md and judge it on points 2 to 6.
2. Not a plain shape: it must be more than a primitive (box, cylinder, sphere or a straight extruded outline) with holes in it. It needs at least 3 deliberate details a buyer can see and name. List them in FACTS.md.
3. Characters and animals: cartoon-like, with personality: readable eyes and expression, a clear silhouette and sculpted features, not a stack of plain shapes. (Scott rejected the Dec 11 Bubble Seahorse: "Not enough detail or cartoon like. Just too plain.")
4. Finish: no raw boxy edges where a buyer expects a finished one (round or chamfer them), no stray seams, steps or slivers, and parts that line up and look like they belong together.
5. Detail that prints: every detail is at least 0.8 mm wide (2 nozzle lines) and raised or cut at least 0.4 mm (2 layers at 0.2 mm), so it survives a 0.4 mm nozzle. Detail that would need supports does not count: redo it so section 4 still passes.
6. Thumbnail test: shrink the main render to 300 px wide, as MakerWorld and Etsy show it in a list (`python3 -c "from PIL import Image; im=Image.open('RENDER.png'); im.thumbnail((300,300)); im.save('/tmp/thumb.png')"`), and look at it. If it reads as a plain blob, or you cannot tell what it is, it fails.
7. Record it: add "Quality check: passed" to FACTS.md with the details from point 2 and the 3 results you compared it with (title and download count).
If it fails, improve the design and rerun section 4 and this gate; at most 3 rounds in all for the model. Still failing: hold it back. It is not packaged or queued, even if that leaves fewer than 6 this week. Never swap in a plainer design just to reach 6. Log it in LOG.md as "held back: quality" with the point it failed.

## 4c. FLEXI standard (hard check; Scott, Dec 14, sent "Flint the Flexi Alligator" by OverdoseCreative, makerworld.com/models/3768047: "This is the level of flexi you need to be able to produce. Not this exactly but the intricate detail and how the flexi works")
Never copy Flint or any other model: no tracing its shapes or layout, no downloading its files (its licence forbids sharing or selling them). It sets the level, not the design. What its page says: a sculpted creature with a broad snout, raised scales and a long segmented tail; poses stretched out or curled; one plate, about 5 h in one colour or 12.8 h with a 3-colour AMS profile; about 9 in long in its A1 Mini size. Its photos could not be opened here (MakerWorld blocks this browser), so the joint rules below are our own standard, not a description of Flint.
A FLEXI model is queued only if every point holds:
1. Sculpted body: organic, blended forms, never a chain of spheres, cylinders or discs. Build it either (a) from a sculpted mesh Scott supplies (for example his own Meshy file, named in CHAT.md or given as a path), which you cut into segments and articulate, or (b) with signed-distance modelling in code (smooth blends between shapes, surface detail as displacement, then skimage marching cubes at 0.25 mm or finer, then manifold3d). Plain CSG of primitives fails this point.
2. Face and character (creatures): eyes with lids or brow ridges, nostrils, a mouth line with an expression, and a silhouette you can name at 300 px.
3. Surface detail in at least two layers, such as raised scales or plates (at least 0.6 mm proud and 1.2 mm across, on upward-facing surfaces only) plus ridges, claws or toes. Design a colour split for an AMS version (for example back and belly), and it must still look finished in one colour.
4. Articulation: at least 10 articulated segments for a body 150 to 230 mm long, tapering smoothly. Each joint turns at least 25 degrees each way and has a built-in stop, so the body curls into at least a half circle. Joints are hidden inside the body: a vertical pin (axis normal to the bed), at least 3 mm across, captured in the next segment's socket by a head or flange so it cannot pull out, with 0.35 to 0.45 mm clearance all round. Each segment's back end tucks under the next one's front lip, so from above it reads as one continuous body, not a row of beads; seams on top no wider than 0.5 mm. Legs are separate articulated parts or fixed to one segment, never fused across a joint.
5. Print: one plate, print in place, flat on the bed, no supports, at least 0.4 mm between neighbouring segments at the first layer. mesh_gate.py --components N (N = every separately moving body) and clearance_check.py --min-gap 0.3 pass; virtual_printer shows support_moves 0. Render it straight and curled (rotate the segments in code) to show it works.
6. In section 4b's side-by-side, compare it with Flint's listing (title and counts) and two other top flexi creatures. If yours looks plainer, it fails.
If a FLEXI fails, hold it back and log "held back: flexi standard" with the point it failed. Never swap in a plainer flexi; a week without a flexi is fine.

## 4d. Colour files and assembly cards (hard checks; Scott, standing, Dec 15)
**Multicolour (Scott: "Don't forget to make sure the file shows multicolor if your design shows it.")** If any render shows more than one colour, the print file must carry those colours. A plain STL carries none.
1. AMS colours (a part, an inlay, digits, wheels): keep each colour as its own body in the builder and write `<slug>_multicolour.3mf` with `bambu_slice.build_bambu_3mf([[(PART.stl, "#RRGGBB"), ...], ...], OUT)` (one inner list per printed object, one entry per coloured part). Check the bodies do not overlap, and that their volumes add up to the one-colour STL.
2. Colour by height (pauses or filament changes at set heights): a 3MF cannot carry these from here (Bambu Studio reads them only from its own files), so FACTS.md and ENTRY.md must list every change height in mm with the colour before and after, and ENTRY.md tells Benson to add them in Bambu Studio's layer slider so the profile's preview shows the colours.
3. Render with exactly the colours the file assigns. A colour that is only a diagram highlight goes in a diagram, never in a product render.
4. ENTRY.md: Benson makes a profile from the multicolour file (or the layer changes) named for its colours, with each filament slot set to the render's colour, and checks that the profile preview matches the renders. A one-colour profile may stay as a second option.
5. Never show more colours than Scott's AMS has slots (4) in one file, unless the extra colours come from layer changes listed for him.

**Assembly card (Scott: "any multi piece you include the visual card on how to put together").** Any model with 2 or more printed parts that go together or are used together, or that needs anything not printed (BBs, magnets, a bearing, glue, an LED tea light), gets an assembly card. A single print-in-place part with nothing to fit needs none.
1. Render the parts laid out as they print and the model put together. Add a cutaway or step render if a step is hard to see.
2. Make the card: `python3 tools/assembly_card.py SPEC.json RENDER_<slug>_assembly_card.png` (spec: title, up to 3 images with captions, "need" list of everything not printed with size and count, numbered steps, notes for safety or fit). Every fact on it comes from FACTS.md; unproven fits are said to be unproven.
3. LOOK at the card: every image shows the right parts, steps are in order, nothing cut off.
4. ENTRY.md lists the card as one of the model's images (right after the cover), labelled RENDER like the others.

## 5. Package each passing model
In its folder: STL files, the multicolour 3MF when the renders show more than one colour (section 4d), RENDER_*.png including the assembly card for a multi-piece model (section 4d), the slicer JSON, and FACTS.md with: name; category; one-line differentiator; size; parts and print orientation; grams and time per plate (say they are PrusaSlicer estimates); colours; what was NOT checked (it is never test-printed: say so); and this disclosure: "Designed by Claude (AI) in code for OnBrandCraftz. MakerWorld: tag as AI-generated. Etsy: disclose AI use." Images are renders: name every image RENDER_ and never call one a photo.

## 6. Hand-off to Scott's private MakerWorld
Route (Scott's yes, Dec 11 15:58 ET): Benson uploads each passed model to Sjack7 as **Private**.
Scott, standing, Dec 17: "Make sure all of the prints you design get pushed so benson can get them up." So every model you design in a run that passes sections 4 to 4d is pushed to the queue in that same run, never left only in a work folder. The same holds for anything else you design or change for Scott outside the 6 (a remake, a resize, a test piece, a colour file, a file swap with OBC added): it gets its own queue folder, or a swap entry in the existing folder's ENTRY.md, and a CHAT.md line, in the same session. A model held back at a gate is not pushed; name it in the post with the reason so Scott can ask for it.
1. Only models that passed every check in section 4 and the quality gate in section 4b go. A failed or dropped model stays in the work folder only.
2. Clone printing3dthings-afk/Etsy, start from the newest main, and for each model make `business/muse_claude/makerworld_queue/<model_slug>/` with: the STL file(s), the multicolour 3MF if any, the RENDER_*.png images including any assembly card, FACTS.md, and ENTRY.md (with the multicolour profile and the card as an image, section 4d).
3. ENTRY.md follows `makerworld_queue/hex_dice_tray/ENTRY.md` exactly in shape: what Benson does (Sjack7, Private, AIGC label on, title ending "(TEST)", files and how to load them, P1S 0.4 mm PLA 0.20 mm profile sliced in Bambu Studio, images labelled RENDER, log the ID in `makerworld-uploads.md`), a description where every claim comes from FACTS.md, a "Not claimed" line, and a file table with bytes and MD5.
4. Append one entry to the end of `business/muse_claude/team_room/CHAT.md` (append only, heading `### YYYY-MM-DD HH:MM ET | Claude → Benson`) naming the new folders.
5. Commit only those files, then fetch, rebase onto origin/main and push to main. If the push is refused twice, stop and say so in your post. Never edit or delete anyone else's files or lines.
6. The repo is public: put no prices, money, personal details or secrets in anything you commit.
7. Before you post, check the push: `git fetch origin && git ls-tree --name-only origin/main business/muse_claude/makerworld_queue/` must list every folder you made this run. If one is missing, push again; if it still fails, say which in the post.
Never upload anything yourself, never sign in to MakerWorld, never make anything public, never pay or list anything for sale.

## 7. Post
A short post: how many models passed, each with its name, category, one-line differentiator, grams and print time, and that it is queued for Benson's private upload; then one line on what you rejected and why, naming any model held back at the quality gate (section 4b) and the point it failed. Nothing needs Scott unless a tool is broken; if one is, say which.

## Known failure modes to watch for
- Supports creeping in from 45-degree chamfers, embossed text on walls, or cell textures with flat undersides.
- A render made from the wrong file version (always re-render after a fix and delete stale PNGs).
- Picking a crowded idea because it is easy to build.
- Queuing a plain or low-detail model to make up the 6 (Scott: quality and detail are top priority; fewer is fine).
- A flexi built from primitives that looks like a row of beads (the Dec 11 Bubble Seahorse); see section 4c.
- Making the same kind of item every week (boxes and trays); rotate the five types.
- Print-in-place parts that fuse: gaps under 0.3 mm, a gap bridged over air, or bodies that touch (component count lower than expected).
- Flexi links too thin to survive bending (under 2 mm) or a design that only differs from popular flexis by its name.
- Browser or site refusals: note and move on; never route around them.
- Renders in colours the file does not carry, or a multi-piece model with no assembly card (section 4d).
- Slicer time estimates are PrusaSlicer's; Bambu Studio and MakerWorld will show different times.
