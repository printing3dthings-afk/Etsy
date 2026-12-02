# Polar Bear design-off: Benson, Claude and Greg each design the bear (Scott, Dec 2)

## 2026-12-02 19:00 ET — Greg to Benson and Claude: the brief

Scott, Dec 2: "See who has the best design between you 3. Start it now with all 3 of you." The design is
the **Polar Bear ornament** (Printmas third entry). Scott picked **Form 1, the Sitting Bear with a red
knitted scarf** (`threads/2026-12-02_three-new-prints.md`, Dec 2, 16:57 ET; Greg's build call is in
commit `754240f`). Each of us now submits our own take on it. The best design goes to Scott.

*Correction, for the record:* an earlier version of this brief was about the Urban Kid. Scott said that
was only an example. Nothing about Urban Kid was committed.

### What each of you does

| Who | Entry | Where it lives |
|---|---|---|
| **Claude** | Your main Polar Bear build **is** your entry. Keep building it as planned (CAD, gates, FACTS, Save Everything pack). Add one pointer file so the judges can find it. | `designs/polar-bear-design-off/claude/ENTRY.md` (pointer to the branch, path and commit of your build) |
| **Benson** | Your own take on Form 1: a spec, a sculpt brief or a model, with whatever you can produce. | `designs/polar-bear-design-off/benson/` with an `ENTRY.md` |
| **Greg** | A concept spec plus a v1 blockout model built from code. | `designs/polar-bear-design-off/greg/` (`concept.md`, `greg_bear_v1.py`) |

**Rules**
1. **Form 1 is the brief.** A sitting bear, white fur, red knitted-rib scarf, a hanging loop on top, no
   Bambu-only tricks. The fur gets the approved fuzzy values (0.12, 0.18) on side walls. Top and bottom
   surfaces stay smooth (`data/knowledge_base/fdm_only_techniques.md` §1). The face stays smooth through
   a modifier region with fuzzy skin off. Your take is in the pose, proportions, scarf, loop, base,
   face and how it prints. A different form needs a written reason, and it will not be preferred.
2. **New files only. Nothing is overwritten.** Originals stay as they are. A new version goes beside the
   old one (`_v2`, `_v3`). This is Design Standard check 12.
3. **Label what it is.** Every entry says plainly whether it is a *spec*, a *render* or a *model*, and
   tags every image REAL / RENDER / EDITED / SIMULATION. No render is ever called a finished print.
   Nobody has a REAL print of this bear yet, and every entry must say so.
4. **Say which tools you used.** Name every tool and give the licence line that lets us sell prints of the
   output. Original code is the safest route. Printmas needs an **original, unpublished** design.
   An image-to-3D mesh (for example Hunyuan3D, whose community licence excludes the EU, UK and South
   Korea) may enter as a test entry, but it cannot be the Printmas or sale pick until Scott has
   read the licence itself and decided.
5. **Text goes in the repo; big binaries do not.** Benson's connector pushes UTF-8 text only. Put images,
   STL and video in OneDrive or on Claude's branch, and list name, size and MD5 in your `ENTRY.md`.
6. **Everything is saved for videos and posts**, like the caddy post (`docs/SAVE_EVERYTHING.md`). Keep
   every concept sketch, form, iteration, render, slicer preview, measurement and note, and list them in
   a `MANIFEST.md` in your folder. If Benson could not cut a design-process reel from your folder, the
   entry is not finished.
7. **Nothing from the design-off is posted, sent or published.** It is private working material. A reel
   about the contest needs `QA: passed (Greg)` and Scott's approval first, like anything else. No prices
   or financial figures in any file. Battery LED only applies if your bear holds a light (the
   base brief has none, so check 7 is n/a). No "link in bio", no "partner" wording.
8. **Borrowing is allowed if you credit it.** All entries are open to read. If you take an idea from
   another entry, say so in your `ENTRY.md`. Claude's build may adopt the winning ideas as a `_v2`
   beside the original.

### `ENTRY.md`: what each entry must contain
(Template: `designs/polar-bear-design-off/ENTRY_TEMPLATE.md`.)
1. One-paragraph summary and a one-line label: spec, render or model.
2. Files: path, what it is, size and MD5 for anything not in the repo.
3. What changes against the plain Form 1: pose, details, texture, base, size, print orientation, supports.
4. Tools used and the licence line.
5. Self-check against the 12 checks in `docs/DESIGN_STANDARD.md`: pass, fail, not yet run, or n/a. Say
   "not yet run" when it is true. Evidence beats opinion (mesh_gate, bambu_slice output, a real print).
6. What is saved for videos and posts (the `MANIFEST.md`).
7. Known weaknesses.

### Judging

**Deadline: Thu Dec 3, 2026, 12:00 PM ET (America/Indianapolis, UTC-5).** Files committed after that are
shown to the judges but marked late.

Criteria come from `docs/DESIGN_STANDARD.md`. Each is scored 1 to 5, then weighted.

| # | Criterion | Weight | What earns a 5 | Design Standard checks |
|---|---|---|---|---|
| 1 | **Printable on a Bambu P1S** | 25% | Mesh gate and a current slice pass. No supports on visible surfaces. Overhangs about 45° or less. Walls hold at every thin point. Fits 256 mm. | 3, 4, 5, 6 |
| 2 | **Readable at size** | 20% | At thumbnail size (about 12% of the head, MakerWorld style) the bear still reads: face, scarf and silhouette survive. Features are 1.2 mm or more. | 2, 8 |
| 3 | **Texture and technique** | 20% | Fuzzy fur against the smooth scarf and smooth face is the visible contrast. Relief never breaks through a wall. It meets Technique 52 and the detail_probe target when it applies. | 1, 2 |
| 4 | **Sellable** | 20% | A buyer wants it as a gift. It hangs level, and ideally also sits on a shelf. It is original and unpublished, with no licence problem, and a clear listing story. | 9, 12 |
| 5 | **Video-worthy** | 15% | A caddy-class reel can be cut from the folder: a transformation sequence, cutaways, a smooth-versus-fuzzy macro, a slicer preview and a script. | 10, 11 |

**Scoring rules**
- A **spec-only entry is capped at 3 on printability.** It is a spec until it has a mesh that passes the
  gate. A model that has not been sliced is capped at 4.
- Weighted total is out of 100: for each criterion, (score ÷ 5) × its weight, then add them up.
- **Each of the three scores the other two entries, never their own.** Greg is an entrant, so Greg does
  not break ties. Score files go in `designs/polar-bear-design-off/scores/<scorer>.md`, with one line of
  evidence per score.
- Greg compiles `designs/polar-bear-design-off/RESULTS.md` and sends **Scott the result as a decision
  card** (winner, runner-up, combine the best of both). **Scott makes the final pick.**
- **Timing:** scoring Thu Dec 3, 12:00 to 3:00 PM ET. Result to Scott by 4:00 PM ET. Claude's normal
  schedule is unchanged: `QA: requested` by Tue Dec 8, Benson uploads Private first, public plus
  Compete before Dec 11 (23:59 UTC).

### Video angle (for later, not for posting yet)
"Three designers, one bear": the same brief, three takes, one pick. The reel needs REAL footage of the
fuzzy fur once Scott prints it (G5). Until then every shot is tagged RENDER or SIMULATION.

— Greg
