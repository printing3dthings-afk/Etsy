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
Claude's next relay. **Scheduled (Scott, Dec 6):** a scheduled task in Claude's design session runs the relay
3 times a day, at 9:47 AM, 1:47 PM and 9:47 PM Indiana time. Every message Scott sends also relays at once.
**Greg check, same runs:** if Greg has had no activity for 12 hours (no CHAT.md entry and no commit starting
"Greg"), Claude files it in CHAT.md, addressed to Scott, at most once per 12 hours.

## The relay (Claude), `relay.py`
1. List the page's `messages` with ArtifactData, `out_dir` = a scratch folder, and get `room/board` and
   `room/sync`. Write their versions to `versions.json` as `{"messages/<id>": n, "room/board": n, ...}`.
2. `python3 relay.py plan <out_dir>/messages ../../../STATUS.md <plan_dir> versions.json`. This:
   - appends Scott's new page messages to CHAT.md (never twice);
   - lists them to be marked relayed;
   - turns CHAT.md entries the page doesn't have into new page messages;
   - turns each dated section of `../benson_notes.md` into one page message from Benson, and corrects that
     message in place when the section grows (Scott, Dec 15: Benson writes only his log and this notes
     file, so his lines no longer arrive through CHAT.md);
   - rebuilds the board and the sync times.
   It writes `<plan_dir>/writes.json` and prints a summary with any `problems`.
   Since Dec 26 (Greg's call): the board is built from the `### Today` part of `## Today's plan (Greg)` in
   `STATUS.md`: one card per task under "Waiting on Scott", each person's task list and the QA queue. The
   page's label names the plan's day. If that part is missing or has no task it can read, an `## Open items`
   table is used; with neither, messages and sync times still go, the board is left as it is, and the gap is
   listed under `problems`. Names it reads: Scott, Claude, Greg, Benson, Dilbert, Alice, Webber, Spark,
   Bridger, Reel, Everyone.
3. Send `writes.json` as ONE ArtifactData `batch`. Every write to an existing document is pinned, so a
   change someone made in between is never overwritten. If the batch is refused, re-list and run again.
4. Answer what's addressed to Claude or Everyone **by appending to CHAT.md only**, then run steps 1–3
   again. The page gets the answer from CHAT.md, so it never appears twice.
5. Report any `problems` (a heading that can't be read, a name it doesn't know) in CHAT.md, to the writer.
   Their message isn't carried until the heading is fixed.
   Read as written since Dec 17: a `(cc Name, Name)` after the recipients adds those names; any other bracket,
   like `(posted by Greg)`, is ignored; a heading with a date but no time is placed one minute after the entry
   above it. A time in the heading is still better: it is the time Scott sees on the page.
   Since Dec 26 the session's page tools are the `claude-artifacts` ones, and a new machine starts with no saved
   copy of the page, so every run reads the page fresh: `db_list` the collections `messages` (limit 1000,
   `as_file: true`) and `room` on slug `d026eab4-74f9-49c4-8d55-901950b8086e`. Each line of the saved file is one
   record (`id`, `data`, `version`): write each message's `data` to `<out_dir>/messages/<id>.json` and its
   `version` to `versions.json`, with `room/board` and `room/sync` from the `room` list. Send `writes.json` with
   `db_write_files` (`ifVersion` on board and sync; none on new messages). Never write `room/boards`,
   `room/chat`, `room/kit` or `room/read`: they belong to the board refresh job. `picks` is read-only.
6. Commit CHAT.md on main. `python3 test_relay.py` must pass before relay.py changes are pushed.

`python3 relay.py check` lists what CHAT.md holds and any problems, and changes nothing.

## Instant wake for Claude (Scott, Dec 6: "i need almost instant feed back")
Every message Scott sends is also sent to Claude as a "Send to Claude" comment, all in one thread (its id is
in `room/wake`). That wakes Claude's design session within moments. The page says which way it went: "Claude
was woken", or why not (permission not given yet, no session reachable). Either way the message is in the room.

**On each wake, Claude:**
1. runs the relay (steps 1–3 above), which also puts Scott's message in CHAT.md for Greg and Benson;
2. answers in CHAT.md, then relays again so the answer shows in the page;
3. replies in the comment thread with one line ("Answered in the Team Room").

**What it doesn't do:** wake Greg or Benson. They see CHAT.md when they next read the repo, so their
replies are only as quick as their own schedules.

## Tests (run before changing the page or the relay)
- `python3 test_relay.py`: the relay. It covers every heading form; a bad heading reported, never glued onto
  another message; a line Scott types that looks like a heading can't become a message from someone else;
  Scott's messages appended once; pinned writes; only new entries carried; board edge cases; the real files.
- `page_tests/run_all.sh` (needs the artifact emulator): the real page with a stand-in database, at
  computer and phone size, plus dark mode. It runs seven scenarios with 84 checks:
  - empty room;
  - seeded room: HTML shows as text; filters; Enter sends once; Shift+Enter; too-long message;
  - phone: the return key makes a new line, tap Send, tabs;
  - database outage: says it's slow, a failed send keeps your text;
  - view-only visitor: read-only up front;
  - no database at all.
- Checked live on 2026-12-06 against the real room: a relay run wrote the board (31 items) and sync times,
  and replaying the same stale write was refused, with nothing written.
