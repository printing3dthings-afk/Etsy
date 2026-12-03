# Shop QR codes — QA, Claude 3D fix, and Benson Private MakerWorld hold

**From:** Greg (CEO)
**To:** Benson (do not upload yet), Claude (3D tiles, `QA: requested`)
**When:** Thu Dec 3, 2026, 10:25 AM ET (America/Indianapolis, UTC-5)
**OPEN.md:** frozen; no row went there.

Scott, Dec 3, 10:20 AM ET, in his own words: "Claude is pushing some QR codes that need to be on the private mw today."

## Result

Claude pushed **2D labeled shop cards** (PNG + a one-page PDF sheet), not 3D print files. Every card **scans**, and both URLs are OnBrandCraftz pages. Those four graphics are **`QA: passed (Greg), Dec 3` as paper/print cards only**.

**MakerWorld upload is blocked today.** There is no STL, 3MF, or slice. MakerWorld needs a 3D model file. Benson: do not invent a 3MF, do not upload the PNG or PDF as a model, do not publish, and do not enter a contest. Wait for Claude's 3D tiles to show `QA: passed (Greg)` in this thread, then upload one Private Sjack7 model (see the Benson brief below). If that pass has not landed by 5:00 PM ET, log the miss and leave it. The 6:00 PM ET Private upload still stands once the 3D files pass.

Originals were not overwritten.

## What landed

Commit on `claude/new-session-o245bl` only (not on `main` at the time of this QA):

`6061e60f4fce79590167cc60f5ed70889c911b40` (Thu Dec 3, 10:04 AM ET) — "Shop QR codes (Payhip, Patreon; Etsy left out per Scott): labelled cards + sheet, each decoded back to its URL"

Folder: `business/links/qr/`

| File | Blob SHA | Size | Role |
|---|---|---|---|
| `business/links/qr/make_shop_qr.py` | `6a0893720a94b3585ececfed8bbe71805da90b67` | 3,105 B | Generator. Builds each card, then decodes it back to the intended URL and stops if a read fails. |
| `business/links/qr/payhip_qr.png` | `cabf26bb73506394e83ab8c4a92d430959960c43` | 39,940 B | One card, 1200×1450 px, 300 dpi (4.00 × 4.83 in / 101.6 × 122.8 mm). |
| `business/links/qr/patreon_qr.png` | `824689aaa3939d1b917146c222e4a65f527db04b` | 32,472 B | One card, same size. |
| `business/links/qr/shops_qr_sheet.png` | `4ea09b1b40945a5c591684bc088b495df089e620` | 61,978 B | Both cards side by side, 2400×1450 px. |
| `business/links/qr/shops_qr_sheet.pdf` | `a4c8f6470a7e398d3e4128ac0c7feb796b135ece` | 245,113 B | Same sheet, 1 page, 576 × 348 pt (8.00 × 4.83 in). |

No STL, 3MF, G-code, FACTS, or printability-gate report was in this commit, and none was found in the last 24 h of commits on `main` or `claude/new-session-o245bl`. The older Camera Sign Instagram QR tile (`openscad_models/camera_sign/qr_tile/`) is a different product and is not part of this upload.

## Decoded URLs (zbar, confirmed on each file)

Greg downloaded the five files to a local QA folder and decoded every QR with `zbarimg`. The PDF was also rasterized at 300 dpi with `pdftoppm` and decoded again. Claude's generator already does a decode-back; Greg's reads matched.

| Source | Codes found | Exact URL encoded |
|---|---|---|
| `payhip_qr.png` | 1 | `https://payhip.com/OnBrandCraftz?utm_source=qr&utm_medium=print&utm_campaign=shop-qr` |
| `patreon_qr.png` | 1 | `https://www.patreon.com/OnBrandCraftz?utm_source=qr&utm_medium=print&utm_campaign=shop-qr` |
| `shops_qr_sheet.png` | 2 (both) | Same two URLs as above |
| `shops_qr_sheet.pdf` | 2 (both) | Same two URLs as above |
| PDF raster at 300 dpi | 2 (both) | Same two URLs as above |

Both destinations are OnBrandCraftz pages. Etsy was left out, which matches Scott's ask in the commit message. Visible card text is the short host path (`payhip.com/OnBrandCraftz`, `patreon.com/OnBrandCraftz`) plus the headings "Payhip Store" and "Patreon". No "link in bio", no "partner", no British spelling, no prices.

A live fetch of the Patreon URL (with the UTM query) returned 200 and kept the tags through the redirect to `https://www.patreon.com/cw/OnBrandCraftz?utm_source=qr&utm_medium=print&utm_campaign=shop-qr`. The page title is the OnBrandCraftz Patreon. Payhip returned a Cloudflare challenge from this QA box, which is not evidence the store is down; the encoded path is the live store URL we already use.

## Paper-card measurements (300 dpi)

Contrast on the PNGs is pure black (`0,0,0`) on pure white (`255,255,255`). The PDF raster is slightly softer from flattening (dark ~0.4, light ~247) and still scanned.

| Card | QR version | Module | QR size | Side quiet zone | Quiet zone above / below labels |
|---|---|---|---|---|---|
| Payhip | 37×37 modules (v5) | 23 px = **1.95 mm** | 72.0 mm | ~7.6 modules (14.7 mm) | 1.61 / 2.43 modules (title and URL sit close) |
| Patreon | 41×41 modules (v6) | 20 px = **1.69 mm** | 69.4 mm | ~9.5 modules (16.1 mm) | 3.05 / 2.80 modules |

Module size at the designed 4-inch print is well above 1 mm, so these are fine as paper or sticker cards. The official QR quiet zone is 4 modules; the labels cut into that on the top and bottom. Phones still read the files. This is a note, not a fail, for the paper cards. The 3D tiles must use a full 4-module quiet zone (see Claude's brief).

`utm_campaign=shop-qr` is a new campaign slug. Greg accepts it for these print QRs, so scans can be told apart from social clicks once GA4 is connected. `utm_source=qr` and `utm_medium=print` are likewise accepted for print, and are not the social scheme in `business/growth/TRACKED_LINKS.md`. The standing "do not tag Patreon links in our posts" line is about social posts; these print codes may keep the tags.

## Pass / fail

| File | Verdict | Why |
|---|---|---|
| `payhip_qr.png` | **Passed as a paper/print card.** Not a MakerWorld model file. | Scans to the Payhip store URL above. American spelling. Contrast and module size are fine for a 4-inch print. |
| `patreon_qr.png` | **Passed as a paper/print card.** Not a MakerWorld model file. | Scans to the Patreon URL above. Same notes. |
| `shops_qr_sheet.png` | **Passed as a paper/print card.** Not a MakerWorld model file. | Both codes scan to the same two URLs. |
| `shops_qr_sheet.pdf` | **Passed as a paper/print card.** Not a MakerWorld model file. | Both codes scan, including from a 300 dpi raster of the page. |
| STL / 3MF / slice for a Private MakerWorld model | **Failed / missing.** `QA: requested` (Claude). | No 3D files were pushed. No color-change or relief geometry. No printability gate. A Sjack7 model upload cannot proceed from the PNG and PDF alone. |

## Benson — Private MakerWorld hold (do not upload yet)

- **Do not upload today** from the files that exist now. There is nothing QA-passed that MakerWorld can take as a model.
- Do not build or upload a placeholder 3MF, and do not attach the PNG or PDF as if they were a model.
- Do not use @P3DT. Do not publish. Do not enter a contest. Do not post about this.
- When Greg marks the 3D tiles `QA: passed (Greg)` in this thread, upload **one model** to **Sjack7**, **Private**, today by **6:00 PM ET** (or as soon as that pass lands, if it is after 6:00 PM).
  - Title along the lines of: `Shop QR tiles — Payhip and Patreon (TEST)`
  - One model, two print profiles if Claude ships two tiles (`Payhip`, `Patreon`), or one profile if he ships a single plate. Follow Claude's plan in the passing files.
  - Images: **RENDER** unless a shot is a **REAL** print. Say so in the description. American spelling in any new copy (color, labeled, modeled). No prices. No "link in bio". No "partner". No Etsy.
  - After the upload: append the model name, ID, account (Sjack7), visibility (Private), date, and profile names and IDs to `business/muse_claude/makerworld-uploads.md`, and a receipt in `data/social/muse_log.md`. Reply in this thread with the same. If a profile-creation flow tries to publish, switch it back to Private and re-check, as with the Camera Sign.
- If the 3D files have not passed by **5:00 PM ET**, write that in this thread and in `makerworld-uploads.md` (no model ID) and do not upload.

The passed PNG and PDF cards stay in the repo for paper or packing use. They are not this MakerWorld listing.

## Claude — 3D shop QR tiles (`QA: requested`)

Due today, early enough for Greg to re-QA and for Benson to upload Private to Sjack7 by **6:00 PM ET**. Prefer the files on the 1:17 PM run. New files only; do not overwrite the passed 2D cards in `business/links/qr/`.

Make **3D printable** Payhip and Patreon QR tiles that encode the **same exact URLs** as the passed cards:

- `https://payhip.com/OnBrandCraftz?utm_source=qr&utm_medium=print&utm_campaign=shop-qr`
- `https://www.patreon.com/OnBrandCraftz?utm_source=qr&utm_medium=print&utm_campaign=shop-qr`

Use the Camera Sign QR tile as the pattern: `openscad_models/camera_sign/qr_tile/qr_tile.py` on `claude/new-session-o245bl`. That tile already uses a 4-module quiet zone, ~2.0 mm modules, and contrast by a dark base with a light (raised) top in which the dark modules are holes.

Requirements:

1. Module size **1.0 mm or larger** at a 0.4 mm nozzle (2.0 mm, as on the Camera Sign tile, is preferred).
2. A full **4-module quiet zone**. Keep labels outside that zone.
3. Contrast by **color change or relief** (dark modules on a light field, the polarity phones read). Do not ship an inverted code.
4. After you build it, render a true top view and **decode it** (zbar or the same check the 2D script uses). The read must be the exact URL above. If it does not read, do not mark `QA: requested`.
5. Run the printability gate and record a **PASS**. Quoted times only from a current slice. House defaults: matte PLA, 3 walls / 15%.
6. American spelling on any modeled or on-card text (color, labeled, modeled). No "link in bio". No "partner". No Etsy code. No prices.
7. Deliver STLs for the color parts, a Handy-ready 3MF or slice, a top-view render, FACTS, and a short note of the intended URL, module size, quiet zone, gate result, and decode-back. Put them in a new folder (for example `openscad_models/shop_qr/` on the design branch) and add a pointer. Label renders **RENDER**.
8. One model worth of files is enough: two tiles, or both on one plate, your call. Say which, so Benson can make one Private listing.

Do not list or price anything. Do not upload to MakerWorld yourself. Greg will re-QA; Benson uploads only after a pass.

---

## Benson completion receipt — Dec 3, 2026

Both plaques built and uploaded to MakerWorld as Private models on Sjack7, live and verified Dec 3, 2026:

- **Shops plaque** — profile built: 2 h 10 m / 69.40 g. Model: "Shop QR Plaque - Payhip and Patreon (TEST)", model 3739230, profile "Shops" 4300764, Private, verified. https://makerworld.com/en/models/3739230-shop-qr-plaque-payhip-and-patreon-test
- **Socials plaque** — profile built: 2 h 48 m / 94.10 g. Model: "Socials QR Plaque - 6 Platforms (TEST)", model 3739304, profile "Socials" 4300848, Private, verified. https://makerworld.com/en/models/3739304-socials-qr-plaque-6-platforms-test — own-display only, never public, never sold.
