# PRINT TIPS SERIES: "Useful While Printing"

QA: pending (Greg)

Written Mon Dec 7, 2026 by the executor for Greg. Nothing here is scheduled or posted. No financial figures.

**Why:** Scott, Dec 7: "We need to put out quality content. Information or knowledge that people can actually use while printing. Spotlight techniques that work for major creators or new things that companies are doing." Our grid is mostly result-first sales posts. This series adds posts people save and come back to, and it gives the Thursday YouTube long-form real substance.

**Why now (a hypothesis, not a fact):** after Dec 25 a wave of people unwrap their first printer. Drying, first layer, layer height and seams are exactly their first questions. We test that against saves and replies, see the scoreboard rule at the end.

## How the series runs

- **3 posts a week**, proposed for the 1:30 PM X slot on Mon, Wed and Fri, mirrored to Instagram and Facebook as a carousel or text-card post the same day. Greg locks the exact rows in `POST_SCHEDULE.md`; this file does not change the grid.
- **Thursday long-form feed:** each Thursday's YouTube long-form carries that week's three tips as a chapter of about 3 minutes ("Useful While Printing"), plus the best-of material already planned. Week 1 feeds Thu Dec 17, week 2 Thu Dec 24, week 3 Thu Dec 31, week 4 Thu Jan 7. The Dec 10 long-form is already being built and is not changed.
- **First post:** Fri Dec 11 uses Topic 4 and doubles as the follow-up to the H3C catch-up post (`launch_response/h3c_swaptek_multicolor_villages/`). Then Weeks 1 to 4 below, starting Mon Dec 14.
- **Christmas dates:** Dec 25 and Jan 1 are holidays. Greg decides skip or move to the next day when he locks the rows.
- **Closing line:** every post still ends with the cutoff-date rule from `VIDEO_SLATE_2026-12-07.md` until Dec 17, then the post-cutoff line.
- **Roles:** Greg picks the order, QAs every card and checks every number against the source. Claude makes the text cards, slicer screenshots and Short cuts (new files in `video_queue/`). Benson posts and logs. Scott only supplies the phone photos marked NEEDS SCOTT.

## Rules for every tip post

1. Credit the creator or wiki **by name on the image and in the caption**, with the link in the first reply. Short credited quotes only. No copied images or frames (Bambu, Prusa and creator images are theirs).
2. Say "Bambu recommends" or "in CNC Kitchen's test". Never present their result as ours.
3. A "we tested" or "our print" claim needs our own REAL photo or SLICER screenshot first. Label REAL, SLICER, CARD or STOCK on every image.
4. Battery LED tea lights only wherever a village house appears. American spelling. Never "link in bio". Say "affiliate" or "gifted", never "partner".
5. If a number cannot be re-checked against the linked page, drop it. Caveats are listed per topic.

## Week map (12 topics)

| Week | Dates (proposed) | Topics | Thursday long-form |
|---|---|---|---|
| 0 | Fri Dec 11 | 4 (Cut multi-color waste) | Dec 10 is built already |
| 1 | Mon Dec 14, Wed Dec 16, Fri Dec 18 | 1 Dry it first, 2 Layer height, 3 Walls beat infill | Thu Dec 17 |
| 2 | Mon Dec 21, Wed Dec 23, Fri Dec 25 (holiday, Greg decides) | 5 Seam, 6 Ironing, 7 Lithophane | Thu Dec 24 |
| 3 | Mon Dec 28, Wed Dec 30, Fri Jan 1 (holiday, Greg decides) | 8 Color change at a layer, 9 First layer, 10 Design rules | Thu Dec 31 |
| 4 | Mon Jan 4, Wed Jan 6, Fri Jan 8 | 11 Flow calibration, 12 2.85 mm TPU, plus the first reader-question follow-up | Thu Jan 7 |

Topic 4 is the launch tie-in and appears in week 0 so it rides the H3C news. Its full content is below with the others.

## Locked order (Greg, Mon Dec 7, ~8:25 AM ET)

The first three scheduled posts, locked into `POST_SCHEDULE.md`, are:

- Fri Dec 11, 1:30 PM ET X (IG/FB 1:45): **Tip 1**, Dry it first
- Mon Dec 14, 1:30 PM ET X (IG/FB 1:45): **Tip 4**, Cut multi-color waste
- Wed Dec 16, 1:30 PM ET X (IG/FB 1:45): **Tip 8**, Two colors on any printer

This supersedes the week-0 / week-1 start in the map above for those three dates only. Later tips stay in the map until Greg locks them.


## Filming needs at a glance

| Topic | Needs Scott to film? |
|---|---|
| 1 Drying | Optional, one phone photo of wet vs dry |
| 2 Layer height | No |
| 3 Walls vs infill | No |
| 4 Multi-color waste | No (Claude needs one village .3mf) |
| 5 Seam | **Yes, one phone photo pair (about 5 min)** |
| 6 Ironing | **Yes, one phone photo pair** |
| 7 Lithophane | Optional, one lit photo if none on file |
| 8 Color change | No |
| 9 First layer | **Yes, one phone photo of a first-layer square (about 10 min)** |
| 10 Design rules | Optional, a lid-fit photo |
| 11 Flow calibration | Optional, a macro photo |
| 12 TPU | No |

Three of twelve need Scott's phone, and each is one photo, not footage. If Scott cannot, those three go out as text card plus slicer view with no "we found" claim, and the rest of the series is unaffected.

---

## The 12 topics

### 1. Dry it first: when filament needs drying and how long

- **Ties to what we print:** All villages (matte PLA), Gingerbread Tin lids, anything PETG or TPU we test
- **The tip, step by step:**
  1. Know the symptoms: popping at the nozzle, bubbles in extrusion, more stringing, rough surfaces, holes, weaker layers. Bambu's wiki lists these as the signs of wet filament.
  2. Dry before printing when a spool has sat open, when you cannot tell if it is wet, or before anything that must look or fit well.
  3. Bambu's numbers for Bambu filament in a convection oven: PLA Basic and Matte 50 C for 8 hours, PETG 60 to 65 C for 8 hours, TPU 85A/90A 70 C for 8 hours. Their table also lists the AMS and heatbed methods.
  4. Never dry PLA and PETG together at the PETG temperature; PLA softens first. Store sealed with desiccant after.
- **Why it works:** Moisture turns to steam in the hot nozzle, expands the melt and wrecks extrusion, which is why wet filament strings and weakens parts.
- **Credit and source:** Bambu Lab Wiki, Filament Drying Recommendations: https://wiki.bambulab.com/en/filament-acc/filament/dry-filament
- **Careful with:** Values are Bambu's test data for Bambu filament. Say 'Bambu recommends' and add 'other brands vary, check the spool'.
- **Made with:** Text cards plus a CARD table. No footage needed.
- **Needs Scott?** Optional: one phone photo of a wet-vs-dry stringing test on our own spool (REAL). Without it, no 'we tested' claim.
- **X draft (242 characters):** Wet filament pops, strings and weakens prints. Bambu's wiki: PLA 50 C for 8 h, PETG 60-65 C for 8 h in an oven (Bambu filament, others vary). Dry before anything that has to look right, like a lit village house. Do you dry before every print?

### 2. The layer height rule: stay at or under half your nozzle

- **Ties to what we print:** Village houses and the Gingerbread Tin (where we trade speed for strength)
- **The tip, step by step:**
  1. With a 0.4 mm nozzle, keep layer height at or under 0.2 mm for parts that must be strong.
  2. In CNC Kitchen's test (Prusament PLA, 0.4 mm hardened nozzle) 0.15 mm was strongest. 0.3 mm held about half the load and 0.4 mm almost nothing.
  3. Going thinner than 0.15 mm did not bond better. It only added print time, and at 0.05 mm the color even came out uneven.
  4. General rule from the same article: strength starts to suffer once layers are thicker than half the nozzle diameter.
- **Why it works:** Thicker layers leave gaps and bond less well, and the printed layers are the weak plane in a standing part.
- **Credit and source:** CNC Kitchen, 'The influence of layer height on the strength of FDM 3D prints': https://www.cnckitchen.com/blog/the-influence-of-layer-height-on-the-strength-of-fdm-3d-prints
- **Careful with:** One filament and one hook shape. Say 'in CNC Kitchen's test'.
- **Made with:** CARD with the 0.05-0.4 mm ladder and the 'half the nozzle' line. No footage.
- **Needs Scott?** None.
- **X draft (255 characters):** Strong parts: keep layer height at or under half your nozzle. CNC Kitchen tested 0.05 to 0.4 mm on a 0.4 mm nozzle: 0.15 mm was strongest, 0.3 mm held about half the load, and thinner than 0.15 bought nothing but time. What layer height do you default to?

### 3. Walls beat infill for strength

- **Ties to what we print:** Gingerbread Tin snap tabs, snow globe base, anything that carries a load
- **The tip, step by step:**
  1. If a part must be stronger, add wall loops before you raise infill.
  2. CNC Kitchen's hook advice: print flat and use more perimeters instead of more infill, because the printed lines then run along the load path.
  3. Do not under-extrude. Bending pulls perimeters apart if the lines are not fully bonded.
  4. Our house default is 3 walls and 15% infill. That suits display villages. Raise walls, not infill, for the load-bearing bits.
- **Why it works:** Perimeters carry most of the load in bending, so material in the walls works harder than material in the infill.
- **Credit and source:** CNC Kitchen, 'How designs the strongest hook?': https://www.cnckitchen.com/blog/how-designs-the-strongest-hook-polymaker-competition
- **Careful with:** Hook geometry, PLA, 2020 article. Say 'for a hook-style part'. The 'six walls equal two walls plus full infill' figure comes from his video, not the article; do not quote it until Claude has watched and timestamped it.
- **Made with:** CARD plus a SLICER screenshot of 3 walls vs 5 walls on one of our tabs (Claude makes it). No footage.
- **Needs Scott?** None.
- **X draft (277 characters):** Want a stronger print? Add walls before infill. CNC Kitchen's hook advice: more perimeters, not more infill, because the lines then follow the load. Our village houses run 3 walls and 15% infill; only load-bearing bits get more walls. Walls or infill, which do you raise first?

### 4. Cut multi-color waste: three Bambu Studio habits

- **Ties to what we print:** Village family sets and every multi-color house; the H3C launch angle
- **The tip, step by step:**
  1. Flush multiplier: in the Flushing Volumes dialog, try 0.8 or 0.9 and test print. Too low shows as discolored layers.
  2. Rotate the part so color changes sit low. In Bambu's example the prime tower dropped from 14.76 g to 9.05 g (about 40% less) just by turning the part upside down.
  3. Put identical models on one plate. The changes stay the same while you get more finished parts.
  4. Dark-to-light changes need bigger flushes than light-to-dark, so plan the color order. Use 'flush into infill' only with dark colors and thick walls; light or transparent colors show it.
- **Why it works:** Waste comes from the number of filament changes on each layer, not from how many colors the plate has.
- **Credit and source:** Bambu Lab Wiki, Reduce Waste during Filament Change: https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change
- **Careful with:** Do not say 'we cut waste by X' until we slice both versions of one of our own plates and keep the screenshots.
- **Made with:** SLICER screenshots (Claude slices a village plate both ways) plus CARDs.
- **Needs Scott?** None. Claude needs a current .3mf of one village plate.
- **X draft (263 characters):** Multi-color waste tip from Bambu's wiki: rotate the part so color changes sit low. Their example: prime tower 14.76 g down to 9.05 g. Also try a 0.8-0.9 flush multiplier, then test print. Villages are all color changes, so this is our favorite. Have you tried it?

### 5. Hide the seam on round parts

- **Ties to what we print:** Snow globe base, Gingerbread Tin canister, lighthouse towers
- **The tip, step by step:**
  1. Corners: use Nearest or Aligned so the seam hides in a concave corner.
  2. Smooth cylinders: Random scatters tiny zits, or use Rear and turn the part so the back faces the wall.
  3. Exact control: seam painting. Paint 'enforce' on a hidden side and 'block' on the front.
  4. Tuning: Prusa notes you cannot eliminate a seam, but lower extrusion multiplier and calibrated linear advance reduce it.
- **Why it works:** Every outer loop has to start and stop somewhere. Where it starts decides whether you see it.
- **Credit and source:** Prusa Knowledge Base, Seam position: https://help.prusa3d.com/article/seam-position_151069
- **Careful with:** Written for PrusaSlicer. Bambu Studio has similar seam options; confirm the exact names on screen before filming.
- **Made with:** Before/after of our own cylinder print is the proof.
- **Needs Scott?** NEEDS SCOTT: one phone photo pair (seam facing front vs seam at rear) of a Tin canister or snow globe base, REAL. About 5 minutes. Fallback: slicer preview only, no 'we got' claim.
- **X draft (198 characters):** Hide the seam on a round part: use Nearest or Aligned if it has corners, Random on a smooth cylinder, or paint the seam to the back. From Prusa's knowledge base. Where does your seam usually end up?

### 6. Ironing for smooth flat tops

- **Ties to what we print:** Tin lids, snow globe base plates, flat village rooftops that take snow paint
- **The tip, step by step:**
  1. Bambu Studio: Quality > Ironing type > Top Surfaces (or Topmost Surface for only the last layer). It is off by default.
  2. Ironing re-passes the top at the same height with a tiny flow, so it only helps flat tops. Curved tops see no benefit.
  3. Smaller line spacing than the nozzle diameter gives repeated passes. Bambu shows 0.15 mm looking better than 0.5 mm. A 45 degree ironing direction is usually better.
  4. Costs: extra print time, a small risk of heat creep in low-softening materials such as PLA, PETG and TPU, and the nozzle drags on the part, so it needs good bed adhesion.
- **Why it works:** The nozzle's heat softens the ridges and a thin pass of plastic fills the gaps between lines.
- **Credit and source:** Bambu Lab Wiki, Ironing: https://wiki.bambulab.com/en/software/bambu-studio/parameter/ironing
- **Careful with:** Starting flow and speed numbers vary by filament. Do not quote a flow percent until we print Bambu's own ironing calibration test and photograph the winner.
- **Made with:** REAL close-up of a lid top, ironed vs not, is the proof.
- **Needs Scott?** NEEDS SCOTT: one phone photo pair of an ironed vs non-ironed flat top, REAL. Fallback: CARD only.
- **X draft (244 characters):** Smoother flat tops: turn on ironing (Quality > Ironing > Top Surfaces). The nozzle re-passes the top with a tiny flow to fill the lines. Only helps flat tops, adds time, and needs a well-stuck part. From Bambu's wiki. What would you iron first?

### 7. Lithophane settings that work

- **Ties to what we print:** Our lithophane prints (physical prints) and any frame or backlight build
- **The tip, step by step:**
  1. Make the STL from a photo with a lithophane maker. Bambu's guide uses a 144 by 108 mm size for its frame and backlight board.
  2. Slice with a 0.15 mm first layer, 3 top and bottom shell layers, and 100% rectilinear infill. For color (CMYK) lithophanes Bambu recommends a 0.2 mm nozzle.
  3. Bed 45 to 55 C for PLA Basic. Mono lithophanes need only white (PLA Basic Jade White).
  4. Frame in a dark PLA, 5 wall loops, 50% infill, tree supports. Light guide plate in white, 5 walls.
- **Why it works:** Dense solid infill and white filament let light pass in graduated thickness; the frame blocks light leaks.
- **Credit and source:** Bambu Lab Wiki, CMYK Lithophane Printing Guide: https://wiki.bambulab.com/en/knowledge-sharing/CMYK-color-lithophane-printing-instructions
- **Careful with:** Bambu's guide is built around its Bambu LED backlight board and CMYK bundle. Say what it is for. Our own lit builds stay battery LED only.
- **Made with:** CARD plus a REAL photo of one of our lithophanes lit (existing photo if one is QA-cleared).
- **Needs Scott?** Optional: one lit lithophane photo if none is on file.
- **X draft (236 characters):** Lithophane basics from Bambu's guide: 0.15 mm first layer, 3 top and bottom shells, 100% rectilinear infill, bed 45-55 C. Mono lithophane needs just white filament. Dense and white lets the light through in shades. Have you printed one?

### 8. Two colors on any printer: a color change at a layer

- **Ties to what we print:** Two-tone village roofs and snow globe bases on printers without an AMS (for our followers)
- **The tip, step by step:**
  1. Slice normally, then drag the layer slider on the right to the first layer of the new color.
  2. Click the orange plus (right-click to pick the color for the preview). PrusaSlicer inserts M600 and the printer pauses.
  3. Swap filament when it asks. Use the same material type for every color (PLA with PLA).
  4. Not compatible with sequential printing. The platter shows estimated time to each change so you know when to be at the printer.
- **Why it works:** M600 pauses the print at that layer, so one nozzle can print stripes or two-tone parts with no extra hardware.
- **Credit and source:** Prusa Knowledge Base, Color change: https://help.prusa3d.com/article/color-change_1687
- **Careful with:** Bambu Studio has its own color change button on the layer slider; confirm the label before filming. The Prusa article says there is no automatic prime after the change.
- **Made with:** SLICER screenshot of the slider on our own roof model plus CARD.
- **Needs Scott?** None.
- **X draft (233 characters):** No AMS? Two-color prints still work: slice, drag the layer slider to where the new color starts, add a color change, swap filament when it pauses. Same material type for both. From Prusa's knowledge base. What would you stripe first?

### 9. The first layer: the cause of most failed prints

- **Ties to what we print:** Big flat village bases and the December rush, where one failed plate costs a day
- **The tip, step by step:**
  1. Print a first-layer test square (Teaching Tech's page makes one, 25 by 25 mm scaled to your layer height).
  2. Good squish: lines just touching with no gaps and no ridges. Adjust Z offset until the square looks right, then save it.
  3. Redo it after a nozzle change, a new bed surface, a big filament change, or any time the frame is touched.
  4. Keep the first layer of your model simple and round. Slant 3D's design rules say the same.
- **Why it works:** A good first layer is the foundation: if the bottom layer does not stick, nothing above it matters.
- **Credit and source:** Teaching Tech, 3D Printer Calibration (first-layer tab): https://teachingtechyt.github.io/calibration.html
- **Careful with:** The page calls the first layer probably the number-one cause of failed prints for new users. Quote that exactly, not as our own statistic.
- **Made with:** REAL photo of our own first-layer square (a good one) plus CARD.
- **Needs Scott?** NEEDS SCOTT: one phone photo of a first-layer test square on a printer in the shop, REAL. About 10 minutes including the print.
- **X draft (246 characters):** Most failed prints start at the first layer. Teaching Tech's calibration site: print a 25x25 mm first-layer square, tune Z offset until the lines just touch, then redo it after any nozzle, bed surface or frame change. Last time you checked yours?

### 10. Design rules that make parts print every time

- **Ties to what we print:** Gingerbread Tin lid and canister, snow globe base-to-dome fit, village LED pockets
- **The tip, step by step:**
  1. Walls at least 0.8 mm; Slant 3D's own service uses 1 mm walls at 0.2 mm layers on a 0.4 mm nozzle.
  2. Overhangs steeper than 45 degrees need support. Use a chamfer instead. Bridges: up to 10 mm unsupported in their rule set.
  3. Moving or fitting parts: their service rule is at least 0.5 mm clearance. On a well-tuned printer you can go tighter, so print a small lid and groove test before committing.
  4. Round the vertical edges. Corners slow the toolhead and hurt finish.
- **Why it works:** These are the limits where a standard 0.4 mm FDM printer stops being reliable.
- **Credit and source:** Slant 3D, 'How to Design for The Teleport Ecommerce 3D Printing Service': https://www.slantpod.com/post/how-to-design-for-teleport
- **Careful with:** These are Slant's service limits, not universal laws. Say 'Slant 3D's rules'. Our own lid clearance is whatever the Tin's own FACTS.md says.
- **Made with:** CARD list plus a SLICER cut-away of the Tin lid. No footage.
- **Needs Scott?** Optional: photo of a lid-fit test on the Tin.
- **X draft (245 characters):** Design for the printer you have. Slant 3D's rule set: walls at least 0.8 mm, overhangs max 45 degrees, bridges up to 10 mm, 0.5 mm clearance for moving parts. Tin lids and snow globe bases live or die by that last one. Which rule bites you most?

### 11. Clean walls: calibrate flow so thin walls and window frames look right

- **Ties to what we print:** Village windows and thin gable walls where the LED light shows every flaw
- **The tip, step by step:**
  1. Teaching Tech's calibration site includes a slicer flow test: print a single-wall cube and measure wall thickness with calipers.
  2. Adjust flow (extrusion multiplier) until the wall matches the expected thickness. Look for gaps (too low) and bulging (too high).
  3. Prusa's seam article adds that calibrated linear advance and a well-set extrusion multiplier make seams less visible.
  4. Change one setting at a time and save the profile per filament.
- **Why it works:** Over- or under-extrusion is what makes thin walls look wavy, gappy or thick. Light shining through a window shows it.
- **Credit and source:** Teaching Tech, 3D Printer Calibration; Prusa Knowledge Base, Seam position: https://teachingtechyt.github.io/calibration.html
- **Careful with:** Read the flow tab again on camera for the exact steps; the summary here is from the page's tab list and a search summary of the flow instructions, not a full read. Claude confirms before the post is cut.
- **Made with:** CARD plus a REAL macro photo of a lit window wall if one exists.
- **Needs Scott?** Optional: macro photo of a lit window wall.
- **X draft (224 characters):** Thin walls look wavy? Calibrate flow. Teaching Tech's site has a single-wall cube test: measure the wall with calipers and tune flow until it matches. Lit windows show every flaw. Do you have a flow value saved per filament?

### 12. Soft prints without jams: why 2.85 mm TPU is back

- **Ties to what we print:** Concept only: soft feet or bumpers for snow globe bases and tins. We do not sell this and any new product needs Scott's approval
- **The tip, step by step:**
  1. Thicker filament resists bending in the feed path, which is the main reason soft TPU jams. eSUN says 2.85 mm offers greater bending resistance at the same hardness.
  2. Bambu's H3C and P3C accept 2.85 mm filament (bypass feed only) and Bambu claims TPU as soft as 75A at up to 3 times the flow of traditional printers.
  3. CNC Kitchen printed Recreus 60A TPU at 10 mm3/s on the H3C and combined TPU with PLA and PETG in shoes and a watch.
  4. eSUN has a 2.85 mm TPU line in 70A, 75A, 80A, 85A marked 'coming soon' (Nov 12, 2026).
- **Why it works:** Soft filament buckles before it reaches the nozzle; bigger diameter and a short, supported path fix the buckling.
- **Credit and source:** eSUN press release; Bambu Lab H3C page; CNC Kitchen H3C review: https://www.globenewswire.com/news-release/2026/11/13/3402370/0/en/esun-expands-flexible-3d-printing-options-with-upcoming-2-85mm-tpu-filament-series.html
- **Careful with:** Do not imply that we print TPU parts for sale. Pair with the launch calendar: watch for the eSUN drop date.
- **Made with:** CARDs and source screenshots only. No footage.
- **Needs Scott?** None.
- **X draft (237 characters):** Why 2.85 mm TPU is back: thicker filament resists buckling in the feed path, so very soft TPU jams less. eSUN just announced a 70A-85A line (coming soon), and Bambu's H3C takes 2.85 mm filament. Would you print TPU feet for a snow globe?

## Scoreboard rule

- Tag the X link on tip posts with `utm_content=tip-<number>` and log each tip in the social dashboard as series = "tips".
- After 4 weeks, Greg compares tip posts with the grid median for saves (bookmarks) and replies. If tips are below the median on both, cut to 2 a week and keep the Thursday segment; if above, move to the 10:00 AM slot on one day.
- Reader questions under tip posts become week 4's follow-up and the next batch of topics.

## Backlog (unverified, not yet usable)

- **Thomas Sanladerer:** no specific video was verified in this pass, so none is used. Add a topic only when Greg or Claude has opened the exact video and timestamp (first-layer squish and PETG fit are the likely fits).
- **Printables and Prusa knowledge base:** PrusaSlicer 3.0 preview (blog.prusa3d.com, Sep 1, 2026) could be a tip once its settings are read in full.
- **More Bambu wiki:** prime tower parameter page and the H2C purge mode page for week 5.
