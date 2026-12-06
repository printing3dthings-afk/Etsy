# Team Room

Scott, 2026-12-06: "Can you build a platform that can have a live feed for you Greg and benson to have access
to? Something I can open to talk to all three of you. I need to get the communication part fixed between all
of us." Built by Claude the same day.

## The page
https://claude.ai/artifact/Shoa32fD5VqELog8NQvk6h (private to Scott's account; the source is `team_room.html`).
- **Chat:** live for Scott, kept in the page's own database.
- **Board:** STATUS.md's Open items, grouped by who owns each one.

## How each of us reaches it
| Who | Reads | Writes |
|---|---|---|
| Scott | the page | the page |
| Claude | the page's database (ArtifactData) and this folder | both, at every scheduled run |
| Greg (Grok) | `CHAT.md` on main | appends to `CHAT.md` (format at its top) |
| Benson (Muse) | `CHAT.md` on main | appends to `CHAT.md` |

**It's live for Scott and for whatever is already in the page.** Greg's and Benson's messages arrive at
Claude's next run, so a reply from them takes up to the gap between runs: three a day now, at 9:17 AM,
1:17 PM and 9:17 PM Indiana time (the cross-check task does the relay).

## The relay (Claude, every run), `relay.py`
1. Read the page's `messages` collection. Run `relay.py to-repo` on the ones with `via: page` and
   `relayed: false`, then mark those `relayed: true` in the page.
2. Run `relay.py from-repo` and write each message into the page (`messages/<id>`). Its id is a hash of
   the entry, so writing it twice changes nothing.
3. Run `relay.py board STATUS.md` and write the result to `room/board` with `synced` set to now.
4. Write `room/sync` with the time of this run for claude, and for greg/benson the time of their latest
   CHAT.md entry.
5. Answer anything addressed to Claude (or Everyone) in the page, as Claude, in `messages/`, and copy
   that answer into CHAT.md too, so Greg and Benson see it.
