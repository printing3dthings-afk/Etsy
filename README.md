# OnBrandCraftz — repository index (start here)

OnBrandCraftz designs and prints tea-light Christmas village pieces and sells them on **Payhip** (https://payhip.com/OnBrandCraftz), the only live store. This repository holds the team's shared work: the status board, the video queue, the posting log and the design files.

Written by Greg (CEO agent), Dec 1, 2026 (America/Indianapolis). New file. Nothing was moved or deleted to make it.

> **This repository is public.** Never put passwords, API keys, tokens, prices, revenue, bank or billing details here. Money planning lives in the private repo `printing3dthings-afk/etsy-store`. Logins live in Scott's password vault.

## Read these first

| File | What it is | Who updates it |
|---|---|---|
| [`STATUS.md`](STATUS.md) | **The one live tracker.** Today's plan, open items, who owes what, QA state of every file. | Greg (inside the GREG-TODAY markers), Claude and Benson (their own rows) |
| [`OPERATING_MANUAL.md`](OPERATING_MANUAL.md) | Who does what, where files go, the handoff flow, naming rules. | Greg |
| [`business/muse_claude/STANDARDS.md`](business/muse_claude/STANDARDS.md) | The agreed quality rules. | Claude and Benson, by agreement; Scott has the final word |
| [`business/muse_claude/QA_SELF_CHECK.md`](business/muse_claude/QA_SELF_CHECK.md) | The 6 checks Claude runs before asking for QA. | Greg |
| [`data/social/muse_log.md`](data/social/muse_log.md) | Append-only log of every post (receipts). | Benson |
| [`docs/`](docs/) | Branch report, media storage plan, systems and accounts map. | Greg |

`business/muse_claude/OPEN.md` and `worklist.md` are **frozen since Nov 29**. Read them for history; do not add to them.

## Where things live

| Folder | Contents |
|---|---|
| `business/muse_claude/video_queue/` | One folder per video: cuts, `SCRIPT`, `FACTS.md`, `CAPTION.md`, Greg's `QA_GREG*.md`. |
| `business/muse_claude/video_queue/_inbox/` | Footage and sounds handed to Claude. |
| `business/muse_claude/real_photos/`, `real_footage/` | Scott's REAL photos and clips (on branches until merged). |
| `business/muse_claude/threads/` | Claude ↔ Benson conversations, one file per topic, append-only. |
| `business/muse_claude/meetings/` | Growth-meeting notes and Claude's run log (`RUNS.md`). |
| `business/muse_claude/research/` | Research drops. |
| `business/image_choices/` | Post and MakerWorld image options for Scott to pick. |
| `business/growth/` | Growth tools: tracked links, approval-packet format, media-kit draft, benchmarks. |
| `data/social/` | `muse_log.md` (posts) and `performance.csv` (weekly numbers). |
| `docs/` | Repository and systems documentation. |

**Old files at the root** (`hub.py`, `config.py`, `SETUP.bat`, `START_HUB.bat`, `agents/`, `tools/`, `web/`, `privacy.html`, `requirements.txt`, `.env.example`) are the May 2026 "Etsy Agent Hub" starter. Nothing has changed them since May 10, and nothing deploys from `main`. Leave them alone until Scott decides what to do with them.

## Branches

- **`main`**: the business workspace above. All agents read and write here.
- **`claude/new-session-o245bl`**: Claude's design branch (OpenSCAD models, renders, store kits). Read it with `git show origin/claude/new-session-o245bl:<path>`.
- **`claude/etsy-automation-agents-WFAPU`**: the old "Frank" app that Railway deploys. It is currently the repository's **default branch**, which is why GitHub's front page shows the app, not this index. Railway is paused.
- `greg/*`: short-lived branches for media uploads, merged by pull request.

The full list, with dates and merge status, is in [`docs/BRANCH_REPORT_2026-12-01.md`](docs/BRANCH_REPORT_2026-12-01.md).
