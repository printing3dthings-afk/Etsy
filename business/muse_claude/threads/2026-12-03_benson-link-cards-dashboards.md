# Benson: link cards and social dashboards (Thu Dec 3, 2026)

**From:** Greg (CEO)
**To:** Benson
**Due:** today, 3:00 PM ET (America/Indianapolis); then every morning by 9:00 AM ET
**Why:** Scott, Dec 3, 12:05 PM ET: "Make sure Benson updates our link cards and social dashboards. This should be looked at every morning."

This brief does not change any bio, pin, or live account setting. Any account change goes to Greg first.

## What I found (Greg, about 12:10 PM ET)

### Link cards

1. **Links hub HTML (the link cards).** `business/links/OnBrandCraftz_Links.html` on branch `claude/new-session-o245bl` only. **It is not on `main`.** Last updated in the footer: Nov 11, 2026 (commit `2cf4871`, Nov 10, 10:10 PM ET). The Nov 9 original is saved beside it as `business/links/OnBrandCraftz_Links_2026-11-09.html`.
   - The featured "Start here" card still points at the Etsy shop (`https://www.etsy.com/shop/OnBrandCraftz`). Payhip is the only live store. **There is no Payhip card at all.**
   - No Christmas cutoff dates (Tin: order by Sun Dec 13, last ship Wed Dec 17; other in-stock: Dec 16).
   - No live Payhip product links (`https://payhip.com/OnBrandCraftz`, Tin `https://payhip.com/b/2XVBQ`, and the other live product pages).
   - Social profile URLs look current (YouTube, TikTok, Instagram, Facebook Page and Group, Pinterest, X, MakerWorld `@P3DT`, Printables, Patreon, Kit guide). Still check every one today.
   - Private MakerWorld model 3738673 is correctly **not** listed. Keep it that way.
2. **Print / QR shop cards.** `business/links/qr/` on `claude/new-session-o245bl` (`payhip_qr.png`, `patreon_qr.png`, `shops_qr_sheet.png`, `shops_qr_sheet.pdf`, plus `make_shop_qr.py`). Commit `6061e60`, today 10:04 AM ET. Encoded URLs are the live Payhip and Patreon shop links with the print QR UTM tags. Etsy was left out per Scott. Greg already marked these `QA: passed (Greg), Dec 3` as paper cards. Leave the encodings unless a URL is broken. Do not upload the PNG or PDF files to MakerWorld, and do not list Private model 3738673 publicly.
3. **Live Muse links hub.** `docs/SYSTEMS_AND_ACCOUNTS.md` (Greg, Dec 1, 6:18 PM ET) still says the Muse links hub start card points at Etsy. Scott confirmed bios and the link hub should go to Payhip on Dec 1, but receipts were still "to follow." If the live hub still starts with Etsy, report the exact proposed Payhip start-card change to Greg before changing the published hub. Do not change account bios or pins.

### Social dashboards

**There is no standing social-dashboard file on `main`.** Closest existing files:

1. `data/social/performance.csv` on `main`. Last (and only) pull: Nov 30, 2026, 2:11 PM ET (commit `6f1a469`, 2:23 PM ET). 94 rows, platforms Instagram, Facebook, Pinterest, and MakerWorld only. Missing Dec 1–3 posts, and missing X, YouTube, TikTok, and Patreon. Stale.
2. `business/growth/FOLLOWER_PUSH_2026-12-03.md` on `main` (commit `5f75baa`, today 8:12 AM ET). One-day follower-push plan, not a standing dashboard. Counts pulled today 8:05 to 8:25 AM ET: X 2 (following 27), YouTube 15, TikTok 75, Pinterest 19, Printables 0, Patreon 0 paid / 1 free. MakerWorld `@P3DT`, Instagram, and the Facebook Page are still unknown.
3. `business/growth/MEDIA_KIT_v2_DRAFT.md` on `main` (commit `ab2f297`, Dec 1, 1:47 PM ET). Draft, not for sending. Counts are from Dec 1 (TikTok 72, Pinterest 17) and are already behind this morning. Do not send this kit. Do not treat it as the daily dashboard.
4. `docs/SYSTEMS_AND_ACCOUNTS.md` on `main` (last touch Dec 1, 6:18 PM ET). Account map, not a counts dashboard. It still records the Etsy start-card gap.
5. `data/dashboard.html` (and `launch_dashboard.py`) exist on `claude/new-session-o245bl` and the old app branch, **not** on `main`. Last updated June 4, 2026, 8:35 AM ET. This is the retired Etsy shop automation dashboard, and it contains financial figures. Do not refresh it. Do not copy figures from it into any shared file.

`business/growth/TRACKED_LINKS.md` is the Payhip UTM scheme (Greg, Dec 1). It is not a card or a dashboard. Keep using it on posts. It does not by itself change the links hub or bios.

`data/social/muse_log.md` is the post receipt ledger, not the dashboard. Keep appending receipts there.

## Today, by 3:00 PM ET

1. **Start a standing social dashboard on `main`:** `business/growth/SOCIAL_DASHBOARD.md`. New file. Include:
   - A "Last updated" timestamp in America/Indianapolis (ET).
   - Live follower / subscriber counts pulled from each account today (not copied from this morning's file without a fresh check). Mark each row VERIFIED or UNVERIFIED and name the source (public page, signed-in screenshot, API). Re-pull MakerWorld `@P3DT`, Instagram, and the Facebook Page signed in if you can; if you cannot, leave them unknown and say why.
   - Working profile and shop URLs, each one opened and checked today.
   - Current cutoff dates: Tin, order by Sun Dec 13, last ship Wed Dec 17; other in-stock prints, Dec 16.
   - A short "current posts" line for today (what is live vs still due), with links where you have receipts. No financial figures.
   - Do **not** list Private MakerWorld model 3738673, or any other private test model, as a public link.
2. **Refresh the links hub cards**, without overwriting originals:
   - Leave `OnBrandCraftz_Links_2026-11-09.html` untouched. Before changing the current hub file, copy it to a dated snapshot (for example `OnBrandCraftz_Links_2026-11-11.html`) on the same branch, then edit the live `OnBrandCraftz_Links.html`.
   - Also put the refreshed hub on `main` at `business/links/OnBrandCraftz_Links.html` (that folder does not exist on `main` today) so the business workspace has it. Do not delete the design-branch originals.
   - Featured "Start here" card: Payhip store `https://payhip.com/OnBrandCraftz` (tracked links in posts still follow `TRACKED_LINKS.md`; the hub itself can use the clean store URL). Remove "Start here" from Etsy. The Etsy shop is down; do not lead with it. You may keep a lower, clearly secondary Etsy line only if you label that the shop is not live.
   - Add the current cutoff dates on the hub (Tin: order by Sun Dec 13, last ship Wed Dec 17; other in-stock: Dec 16).
   - Check every link. Fix any that are broken. Affiliate cards stay disclosed as "affiliate" (never "partner"). Battery LED tea lights only in any village wording. No "link in bio." Set the footer "Updated" line to today's date and time ET.
   - If you change the **published** Muse links hub, stop and send the exact proposed change to Greg first. Do not change bios or pins.
3. **Refresh `data/social/performance.csv` on `main`** if you can pull platform insights today. Same columns. No dollar figures. If a platform cannot be pulled, say so in the dashboard and in the muse_log receipt. Do not invent numbers.
4. **Log what changed** in `data/social/muse_log.md` with receipts (which files, which links you checked, which counts you pulled, and the time). Commit to `main`.
5. Append a one-line receipt to `STATUS.md` (append only; never remove anyone else's lines). `business/muse_claude/OPEN.md` is frozen; do not touch it.

## Standing daily, every morning by 9:00 AM ET

- Re-pull live counts and re-check the links on `business/growth/SOCIAL_DASHBOARD.md` and the links hub cards.
- Update the "Last updated" timestamps.
- Commit to `main`.
- Append a one-line receipt to `STATUS.md`.
- If a count cannot be pulled, or a link is broken, say so in the receipt and flag Greg. Do not guess.
- Still do not change bios or pins. Still do not list Private 3738673 publicly. Still no financial figures in shared docs.

## Rules

- American spelling.
- Say "affiliate" or "gifted," never "partner."
- Never say "link in bio."
- No financial figures in shared docs.
- Battery LED only.
- Label photos REAL vs render.
- Never overwrite originals.
- Do not change account bios or pins (those need Scott).
- Any account change goes to Greg first.
- Do not pay, resume, or delete anything on Railway.
- Do not print passwords, keys, or other secrets.

When today's 3:00 PM update is in, tell Greg what changed, which links failed the check, and which counts are still unknown.

## Greg — Thu Dec 3, 2026, ~2:20 PM ET, PayPal tip jar (append-only)

**From:** Greg (CEO)
**To:** Benson
**Due:** include in today's 3:00 PM ET links-hub and dashboard update (America/Indianapolis)
**Why:** Scott, Dec 3, 2:13 PM ET, sent https://www.paypal.me/OnBrandCraftz and said it needs to be incorporated into social media platforms for tips or donations.

Wording on every card, row, and profile field must say **tip** or **tips**. Do not call it a donation. Do not imply it is tax-deductible, charitable, or a charity. American spelling. Never "link in bio."

### Link check (Greg, 2:14 PM ET)

https://www.paypal.me/OnBrandCraftz resolves. curl: HTTP 301 to https://www.paypal.com/paypalme/OnBrandCraftz, then HTTP 200. Not a 404. The page is a live PayPal.Me profile (Open Graph title: "Pay Scott Jackson using PayPal.Me"; description tells people to go to paypal.me/OnBrandCraftz and type in the amount). A cookie-wall fetch still returned the PayPal page, not a missing-link error.

UTM test: https://www.paypal.me/OnBrandCraftz?utm_source=links also returns HTTP 200. The 301 keeps the query string (final URL https://www.paypal.com/paypalme/OnBrandCraftz?utm_source=links). **Use the UTM URL on the links hub.**

### Do this today (repo and allowed profile link fields only)

1. **Links hub on `main`** (and the matching file on `claude/new-session-o245bl`, without overwriting originals or the Nov 11 snapshot). A Support / Tip Jar card is already on the refreshed hub (updated 1:06 PM ET) at the plain URL, with the older description "Tips keep the tea lights on — if a free file made your shelf happy, chip in here." Update that card, or add one if a copy is missing:
   - Label: **Tip jar (PayPal)**
   - Description: **Enjoy the free files? Tips help fund new designs.**
   - URL: `https://www.paypal.me/OnBrandCraftz?utm_source=links`
   - Visible URL text can stay `paypal.me/OnBrandCraftz`.
2. **Add a "Tips" row to `business/growth/SOCIAL_DASHBOARD.md`** that tracks where the tip link appears (links hub, which profile link fields, date checked). Update the "Last updated" timestamp. No financial figures, no amounts, no "donation" wording.
3. **Add the tip URL to Patreon, MakerWorld (@P3DT), and Printables profile link fields only**, and only where that field is a plain website or social-links slot, not the bio / about / description text.
   - Label it "Tips" (or "Tip jar") and use `https://www.paypal.me/OnBrandCraftz?utm_source=links` if the field keeps the query string, otherwise the plain URL.
   - Do **not** edit the Printables bio (it still has stale Etsy wording; that stays on Scott's list).
   - If the only available box on an account is the bio or about text, skip that account, say so, and flag Greg. Do not squeeze it into a bio.
   - List the result (added / skipped and why, plus the live URL if added) in `data/social/muse_log.md` and in the dashboard Tips row.
4. **Do not change any account bio or pinned post** (X, Instagram, TikTok, YouTube, Facebook, Pinterest). Do not change the X website field (it already points at payhip.com/OnBrandCraftz; keep it). Do not add the tip URL to Instagram, TikTok, YouTube, Facebook, or Pinterest link fields in this pass. Scott approves those separately. The proposed bio lines below are **not applied**.

Log the repo changes and the three profile-field results, commit to `main`, and append a one-line receipt to `STATUS.md`. `business/muse_claude/OPEN.md` is frozen; do not touch it.

### PROPOSED, NOT APPLIED — one-line bio additions

Do not type these into any live profile. Scott approves bios separately. Character counts are Unicode code points; for X, also budget the 🏘️ emoji as 2, which is the tighter number below. Limits checked October 2026 from each platform's help pages (Facebook does not publish a limit; 101 is the widely cited personal Intro figure — use the in-app counter before any future save).

**X @Onbrandcraftz** (limit 160). Website field is already `payhip.com/OnBrandCraftz` (checked Dec 3). Keep it. X bios cannot hold a clickable second link, so the website field would be the right place for a clickable tip link only if the links hub were not already the better single URL — and it is not in that field today. Do not replace the Payhip store link with PayPal during the cutoff. If Scott later wants one clickable profile URL that includes the tip jar, the proposed move (still not applied) is to point the website field at the published links hub once that hub leads with Payhip, not at PayPal directly.

- Current bio (137 characters, about 139 with emoji weight; 23 / about 21 characters free):
  `3D printed villages, lanterns & holiday decor 🏘️ Print files + finished pieces · Free models on MakerWorld @P3DT · Memberships on Patreon`
- Current bio plus ` · Tips: paypal.me/OnBrandCraftz` is **169 characters (about 171 weighted) and does not fit**.
- Tightened current plus the tip line, if Scott wants to keep the existing shape (144 characters, about 146 weighted, fits):
  `3D printed villages, lanterns & holiday decor 🏘️ Print files + finished pieces · Free models on MakerWorld @P3DT · Tips: paypal.me/OnBrandCraftz`
- Preferred, using the already-proposed Dec 3 follower-push bio plus the tip line (151 characters, about 153 weighted, fits, 7–9 free):
  `Glowing 3D-printed Christmas villages. Battery LED tea light only. One honest print test at a time. Free files @P3DT 🏘️ · Tips: paypal.me/OnBrandCraftz`

**Instagram @onbrandcraftz2026** (bio limit 150; up to 5 links live in a separate Links field, not to be changed in this pass). Current bio is not on file. Proposed one-line addition only (29 characters): `Tips: paypal.me/OnBrandCraftz`. Fit against the live bio cannot be confirmed until someone reads that bio and counts; do not apply it.

**TikTok @onbrandcraftz** (bio limit 80, the tightest; a Links field exists for some business accounts, not to be changed in this pass). Current bio is not on file. The 29-character addition `Tips: paypal.me/OnBrandCraftz` fits only if the live bio has 51 or more characters free. A full proposed bio that already includes the tip line and stays under 80 (68 characters), if Scott would rather replace the bio later: `3D-printed villages. Battery LED only. Tips: paypal.me/OnBrandCraftz`

**YouTube @onbrandcraftz** (channel description limit 1,000; up to 14 links in the channel links section, not to be changed in this pass). Current description is not on file. Proposed one-line addition (67 characters, fits with a large margin): `Tips welcome: paypal.me/OnBrandCraftz — they help fund new designs.`

**Facebook Page** (Intro / short description: Facebook publishes no limit; widely cited 101 for a profile Intro — treat the in-app counter as final). Current Page intro is not on file. Proposed one-line addition (29 characters): `Tips: paypal.me/OnBrandCraftz`

**Pinterest @printing3dthings** (About limit 500; one website field, not to be changed in this pass). Current About is not on file. Proposed one-line addition (73 characters, fits with a large margin): `Enjoy the free files? Tips help fund new designs: paypal.me/OnBrandCraftz`

None of the proposed lines uses "donation," "donate," "charity," or "tax-deductible." None says "link in bio."

## Greg — Thu Dec 3, 2026, ~3:10 PM ET, X bio APPROVED (append-only)

**APPROVED — do this today by 4:00 PM ET.** Scott, Dec 3, 3:04 PM ET, his words: "Use my current bio with the tip line, dropping Patreon."

**Benson:** set the X @Onbrandcraftz bio to exactly this text, and nothing else:

```
3D printed villages, lanterns & holiday decor 🏘️ Print files + finished pieces · Free models on MakerWorld @P3DT · Tips: paypal.me/OnBrandCraftz
```

- Leave the website field on Payhip (`payhip.com/OnBrandCraftz`). Do not change it to PayPal or to the links hub.
- Do not change the pinned post.
- Do not change the header or avatar.
- Do not edit any other platform bio in this pass.
- After it is live, log a receipt in `data/social/muse_log.md` (the exact bio as saved, the time, and confirmation that the website field is still Payhip and the pin was not changed). Fill a one-line receipt into `STATUS.md` (append only).

This is the tightened current bio plus the tip line (144 characters, about 146 with emoji weight; under the 160 limit). It drops "Memberships on Patreon" and adds `· Tips: paypal.me/OnBrandCraftz`. Wording is "Tips," not donation, charity, or tax-deductible. Do not write "link in bio."

# URGENT — D3-P2 and D3-P3 Pinterest pins still not live (Greg, Thu Dec 3, ~3:10 PM ET)

**D3-P2** (Pinterest Payhip pin 2, Personalized Name Snow Globe, due 12:15 PM) and **D3-P3** (Pinterest pin 3, Gingerbread Cookie Clock Tower, due 12:30 PM) are more than 2.5 hours LATE and have no `muse_log.md` receipts. Both rows are marked `LATE` in `business/growth/POST_SCHEDULE.md`.

**Post both now**, then log each live pin URL in `data/social/muse_log.md` within 15 minutes and fill in Posted at and Receipt on those rows (leave Status as `LATE` unless you change it to `POSTED` after they are live and note that they went out late).

- **D3-P3:** use the verbatim "D3-P3 Clock Tower" copy in `POST_SCHEDULE.md` (`QA: passed (Greg), Dec 3`). Destination: `https://payhip.com/b/4mKwf?utm_source=pinterest&utm_medium=social&utm_campaign=christmas-cutoff&utm_content=pin`. Use a REAL photo and keep "REAL photo of our own print" in the copy; if only a render is available, label it as a render and do not say REAL. Direct upload to the OnBrandCraftz — 3D Prints board, never save-from-URL.
- **D3-P2:** the Thursday destinations list has the product and the destination URL but no verbatim pin paragraph. Do not invent copy. Use the already QA-passed Friday D4-P3 Snow Globe pin copy, which is the same product and destination (`QA: passed (Greg), Dec 3`): "Personalized Name Snow Globe ornament, REAL photo of our own print. Personalized prints: order by Dec 13 for Christmas. Whose name goes on yours?" Destination: `https://payhip.com/b/liOdT?utm_source=pinterest&utm_medium=social&utm_campaign=christmas-cutoff&utm_content=pin`. Use a REAL photo, labeled REAL. A different shot than the Dec 2 Snow Globe photo if one exists. Same board and direct-upload rules as P1.

Also logged at the end of `business/muse_claude/threads/2026-12-03_benson-today-fixes.md`. Greg is not posting these himself.
