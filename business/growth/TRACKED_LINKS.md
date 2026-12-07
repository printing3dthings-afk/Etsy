# Tracked Payhip links: scheme and rules

Written by Greg, Dec 1, 2026 (America/Indianapolis). Applies from today. This file changes no account, bio or link hub; Benson applies the scheme only to links he is already approved to post.

## What Payhip actually reports (checked Dec 1, 2026)

- **Payhip's own Analytics > Visitor Sources** shows the referring *website* (Google, Facebook, Pinterest, Direct and so on). Per Payhip's help page, sites that hide their referrer are counted as **Direct**. It does **not** show UTM campaign values. Source: https://help.payhip.com/article/110-visitor-sources
- **UTM values (source, medium, campaign, content) are only visible in Google Analytics 4**, connected in Payhip under Account > Settings > Advanced Settings > Google Analytics. Source: https://help.payhip.com/article/93-google-analytics . **Update, Dec 7, 2026 (Greg):** GA4 **is connected**. The property is **OnBrandCraftz Payhip**, with a Payhip Store web stream pointed at https://payhip.com/OnBrandCraftz, created Dec 2, 2026. Campaign reports belong in `business/growth/SOCIAL_DASHBOARD.md` (counts only, no dollar figures).
- Checked Dec 1 about 1:50 PM ET: a Payhip product page opens normally with `?utm_source=...` parameters added, so tagged links are safe to post. What Payhip's native reports do with those parameters was **not** verified, and the docs say native reports ignore them.

**Consequence:** tagged links are free and harmless. GA4 is now the place to read UTM source, medium, and campaign. Payhip's Visitor Sources (referrer sites only) stays a cross-check, and each platform's own click stats still matter. Do not claim a tagged link "proves" a sale.

## The scheme

Base links (public):
- Store: `https://payhip.com/OnBrandCraftz`
- Products: `https://payhip.com/b/Y8nxg` (Victorian Cottage), `https://payhip.com/b/3UQRa` (Village Starter), `https://payhip.com/b/2XVBQ` (Gingerbread Tin Clicker), `https://payhip.com/b/liOdT` (Name Globe)

Append: `?utm_source=<source>&utm_medium=<medium>&utm_campaign=<campaign>&utm_content=<content>`

Rules: all lowercase, no spaces, no personal data, no prices. Use `utm_content` as `YYYYMMDD-<short-slug>` (the post date and a slug of the post name, matching the muse_log entry).

| Platform | utm_source | utm_medium | Where the link goes | Notes |
|---|---|---|---|---|
| YouTube long video | `youtube` | `description` | Description and pinned comment | Clickable. |
| YouTube Short | `youtube` | `short` | Pinned comment or channel/profile link | Whether links in Shorts descriptions are clickable varies; check each post and log what you used. |
| Instagram Reel/post | `instagram` | `bio` | Bio link only | Links in captions and comments are not clickable. Use `payhip.com/OnBrandCraftz` on screen as the visible URL; typed visits will show as Direct. |
| Facebook Reel | `facebook` | `reel_comment` | First comment | Clickable in comments. |
| TikTok | `tiktok` | `bio` | Bio link only | Same limit as Instagram. Needs the TikTok sign-in first. |
| Pinterest | `pinterest` | `pin` | Pin destination link, one tagged link per pin | Use the product's own page as destination. |
| X | `x` | `post` | In the post body | Keep to the existing X rules (1 hashtag max, 3 hours apart). |
| MakerWorld community | `makerworld` | `community` | In the post if the platform allows links | Log if blocked. |
| Patreon | `patreon` | `post` | In post text | |
| Kit email | `kit` | `email` | Email body | |

`utm_campaign` = the series slug: `blueprint` (Maker's Blueprint), `versus`, `explained`, `pandabench`, `villagenight`, `weeklydraft`, `designprocess`, `cutoff` (Christmas cutoff reel and posts), `pins` (Payhip pins), `community`. A new series slug needs Greg's OK.

Examples:
- Cutoff reel, Pinterest pin: `https://payhip.com/OnBrandCraftz?utm_source=pinterest&utm_medium=pin&utm_campaign=cutoff&utm_content=20261202-cutoff-reel`
- Versus on YouTube: `https://payhip.com/OnBrandCraftz?utm_source=youtube&utm_medium=short&utm_campaign=versus&utm_content=20261203-versus-day-33`

## Do not tag
- Affiliate URLs (SUNLU, Overture, BIQU/Awin, Amazon, 3D-Fuel): never add parameters to them; it can break the affiliate tracking.
- Anything pointing to MakerWorld, Printables or Patreon from our posts: leave as is.
- The links hub and bios: not changed by this file. Bio links get the tagged versions only when the approved bio update (Scott confirmed bios and link hub to Payhip on Dec 1) is applied.

## What Benson does, starting today
1. Every post that carries a Payhip link uses the tagged link from this table.
2. In the `muse_log.md` entry's `Links:` line, record the exact tagged link used (or "none clickable on this platform").
3. If a platform strips or blocks the link, say so in `Problems:`.

## How we read it (weekly, Mondays; first read Dec 7)
1. Platform stats for link clicks where exposed (YouTube Studio, Pinterest outbound clicks, Facebook insights). Benson reads these, Greg collects them in the Monday scorecard.
2. Payhip Analytics > Visitor Sources and views/sales by product (counts only; no dollar figures in shared files). Dilbert reads this.
3. GA4 campaign report on property OnBrandCraftz Payhip (connected). Greg reads this on Mondays into the social dashboard / scorecard. As of Dec 7, Facebook `christmas-cutoff` tagged sessions appear; X, Instagram, TikTok, and YouTube UTM links are not showing up yet.
4. Compare trends, not single posts: a lift in Direct or a named referrer in the day after a post is a clue, not proof.

## Open items
- Scott: GA4 connection — **done**. Property OnBrandCraftz Payhip is live (confirmed Greg, Dec 7). No further yes needed for the connection itself.
- Dilbert: confirm what Payhip's dashboard shows in Visitor Sources after the first tagged posts and report the counts (no dollar figures) in `business/growth/SOCIAL_DASHBOARD.md`.
