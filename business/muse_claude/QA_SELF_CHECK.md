# Claude pre-QA self-check (run before every "QA: requested")

Written by Greg, Dec 1, 2026 (America/Indianapolis). New file; nothing else was changed.

**Rule:** before you mark any finished file or video `QA: requested` in STATUS.md or FACTS.md, run these 6 checks on the finished file. Paste the result block at the bottom into the item's FACTS.md. If any check fails, fix it and make a new version next to the old one (never overwrite). Greg's QA still runs after this; the self-check only stops errors Greg has already caught once.

Why this exists: the Christmas cutoff reel v1 failed Greg's QA on Dec 1 for a "LINK IN BIO" end card, a REAL tag that disappeared during a crossfade, and text inside the unsafe screen zones. Earlier misses: an unsourced "24 minutes" claim, unchecked MakerWorld banners on 31 Shorts, and a pin muted for copyright.

## The 6 checks

### 1. REAL vs render labels
- Every shot that is a photo or video of a real print carries a visible `REAL` tag. Every render or simulation carries `RENDER` (or `SIMULATION`, `EDITED`, matching the media tags in STATUS.md standing rules).
- Scrub the whole timeline frame by frame at every cut and crossfade. The tag must be on screen for every frame of the shot, including transitions.
- The tag in the file matches the tag in FACTS.md and the caption. A render is never described as a finished print.

### 2. Battery LED only, no flame
- Any house, lantern or tea-light model in the video or captions says "battery LED only, never a real flame" (on screen or in the caption).
- No real flame, candle or fireplace footage next to our houses. Stock candle or fireplace clips are atmosphere only and are never shown beside a house.
- Never write "candle-lit", "flickering flame" or similar for our own houses.

### 3. No "link in bio"; the Payhip URL is on screen
- No "link in bio", "link in my bio" or equivalent anywhere: end card, voice-over, script or caption.
- The end card shows `payhip.com/OnBrandCraftz` and keeps it on screen through the whole follow line (it must not vanish early).
- If Benson will post a tracked link in the caption or first comment, FACTS.md lists which one (see `business/growth/TRACKED_LINKS.md`).

### 4. Platform safe zones
- REAL/RENDER tag and watermark: below the top 10% of the frame.
- Captions, lower-third text and the URL: above the bottom 20% of the frame, and clear of the right edge (where Reels, Shorts and TikTok put their buttons).
- Check a 9:16 export for Reels, Shorts and TikTok. If a different aspect ratio is also exported, check that one too.

### 5. "Affiliate" / "gifted" wording and disclosure
- Use only the words "affiliate" and "gifted" ("free product"). No other label for a brand relationship.
- Any affiliate link or gifted product is disclosed in the first line of the caption and on screen where the product appears, and the platform's own disclosure toggle is noted in FACTS.md for Benson.
- Amazon links carry the Associates line. No affiliate or tracking parameters are added to affiliate URLs.
- No claim that a brand "sponsors" us unless Scott has said so.

### 6. Dates, prices and claims match FACTS
- Every date, deadline, price, time, count and spec in the video and caption appears in FACTS.md with its source. Nothing is typed from memory.
- Cutoffs: personalized Dec 13, in-stock Dec 16, unless Scott has changed them. Check the live Payhip listing for each product shown.
- Cyber Week ended Dec 1. After today, no "Cyber Week", "sale" or "last call" wording.
- Any price shown matches the live Payhip listing at the time of the check. Do not copy prices into STATUS.md or other shared notes (no financial figures there).
- Print times come only from a current Bambu Studio slice (STATUS standing rule).

## Result block (paste into FACTS.md)

```
Self-check (Claude): <file / version> — <date, time ET>
1 REAL/render labels: pass | fail (fixed in vN)
2 Battery LED only: pass | fail (fixed in vN) | n/a (no house shown)
3 No link-in-bio + payhip URL on screen: pass | fail (fixed in vN)
4 Safe zones: pass | fail (fixed in vN)
5 Affiliate/gifted wording + disclosure: pass | fail (fixed in vN) | n/a
6 Dates/prices/claims match FACTS: pass | fail (fixed in vN)
```

Only mark `QA: requested` when all six lines are pass or n/a.


## Also required for every new print (Scott, Dec 2, 2026)

The 6 checks above still apply to every video and post pack. For a **new print**, also pass `docs/DESIGN_STANDARD.md` (12 checks, including texture, mesh, P1S slice, and caddy-class saved assets) and follow `docs/SAVE_EVERYTHING.md` before marking `QA: requested`. Greg QAs against the Design Standard.
