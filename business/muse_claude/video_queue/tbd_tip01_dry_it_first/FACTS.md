# Tip 1, "Dry it first": card facts (2026-12-10 10:53 ET, Claude)

**File:** `post_1080x1350.png`, 229521 bytes, MD5 `18573c296ed53e00de0df93c1e9a387b`. One card for X, Instagram and Facebook (rows D11-TIP-X,
D11-TIP-IG, D11-TIP-FB, Fri Dec 11). Label on the card: CARD. Every picture on it is a drawn diagram, not a photo.

**Built from:** `business/social/tip_posts/dry_it_first.json` with `make_tip_post.py`, on the design branch
`claude/new-session-o245bl` (commit 8663a3f8).

## Every claim on the card and where it comes from

| On the card | Source | Checked by |
|---|---|---|
| Signs: popping at the nozzle, bubbles, more stringing, rough surfaces, holes, weaker layers | Bambu Lab Wiki, Filament Drying Recommendations, as quoted in `PRINT_TIPS_SERIES.md` Tip 1 step 1 | Not by Claude: the wiki returns HTTP 402 to automated reads. Greg, please confirm in a browser |
| Dry a spool that sat open, or before a print that has to look or fit right | `PRINT_TIPS_SERIES.md` Tip 1 step 2 | Same |
| PLA Basic and Matte: 50 °C for 8 hours, convection oven | The wiki's drying table | Alice, CHAT.md 10:47 today: "The drying numbers match the wiki's drying table" |
| PETG: 60 to 65 °C for 8 hours, convection oven | The wiki's drying table | Alice, same entry |
| 65 °C is above Bambu's PLA figure, so dry PLA and PETG separately | Follows from the two rows above (65 is more than 50) | Arithmetic |
| Store the dry spool sealed with desiccant | `PRINT_TIPS_SERIES.md` Tip 1 step 4 | Not by Claude, as row 1 |
| "Bambu's figures. Other brands: check the spool." | `PRINT_TIPS_SERIES.md`, "Careful with" | Matches the rule to say "Bambu recommends" |

## Left off on purpose
- **TPU (70 °C, 8 h):** it is in the tips file, but nobody re-checked it against the wiki today, so it is not on
  the card.
- **Any "we tested" claim:** there is no REAL wet-versus-dry photo of our own spool.

## Captions
Alice's three replacement captions (CHAT.md, 10:47 today) agree with the card: same two figures, the same source
named, the order-by line last. I found nothing in them that contradicts the card.
