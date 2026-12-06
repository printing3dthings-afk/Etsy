#!/usr/bin/env python3
"""Team Room relay: the file side of the bridge between Scott's Team Room page and the repo.

The page (https://claude.ai/artifact/Shoa32fD5VqELog8NQvk6h) keeps the chat in its own database.
Greg (Grok) and Benson (Muse) can't reach that database; they read and write this repo. So Claude
carries messages both ways at each run, through this file and CHAT.md:

    python3 relay.py board STATUS.md > board.json
        STATUS.md's "Open items" table as the page's board document
    python3 relay.py to-repo messages.json
        appends page messages not yet in CHAT.md (relayed: false) to CHAT.md
    python3 relay.py from-repo
        prints CHAT.md entries written by Greg, Benson or Claude, as page messages (JSON),
        each with a stable id, so writing them twice changes nothing

Claude does the database side with its ArtifactData tool: read the page's messages, run to-repo,
mark them relayed; run from-repo and write those into the page. Nothing here talks to a network.
"""
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
CHAT = HERE / "CHAT.md"
ET = ZoneInfo("America/Indiana/Indianapolis")
NAMES = {"scott": "Scott", "claude": "Claude", "greg": "Greg", "benson": "Benson", "all": "Everyone"}
HEAD = re.compile(r"^### (\d{4}-\d{2}-\d{2} \d{1,2}:\d{2}) ET \| (\w+) → (\w+)\s*$")


def owners(cell):
    c = cell.lower()
    return [k for k in ("claude", "greg", "benson", "scott") if k in c]


def board(status_path):
    lines = Path(status_path).read_text().splitlines()
    i = next(k for k, l in enumerate(lines) if l.strip() == "## Open items")
    rows = []
    for l in lines[i + 1:]:
        if l.startswith("## "):
            break
        if not l.startswith("|") or l.startswith("|---") or l.startswith("| Item |"):
            continue
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        item, owner, nxt, blocked, due = cells[:5]
        clean = lambda s: re.sub(r"\*\*|`", "", s)
        nxt = clean(nxt)
        rows.append({"title": clean(item), "owners": owners(owner) or ["scott"],
                     "next": nxt if len(nxt) <= 320 else nxt[:317].rsplit(" ", 1)[0] + "…",
                     "blocked": clean(blocked), "due": clean(due),
                     "done": "DONE" in item or due.lower().startswith("done")})
    return {"items": rows, "source": "STATUS.md › Open items (main)"}


def to_repo(messages_json):
    msgs = json.loads(Path(messages_json).read_text())
    new = [m for m in msgs if m.get("via") == "page" and not m.get("relayed")]
    if not new:
        print("nothing to relay")
        return []
    text = CHAT.read_text() if CHAT.exists() else ""
    with CHAT.open("a") as f:
        for m in sorted(new, key=lambda m: m["ts"]):
            t = datetime.fromtimestamp(m["ts"] / 1000, ET).strftime("%Y-%m-%d %H:%M")
            block = f"\n### {t} ET | {NAMES.get(m['author'], m['author'])} → {NAMES.get(m.get('to', 'all'), 'Everyone')}\n{m['text'].strip()}\n"
            if block not in text:
                f.write(block)
    print(f"relayed {len(new)}")
    return [m["id"] for m in new if "id" in m]


def from_repo():
    out, cur = [], None
    for l in (CHAT.read_text().splitlines() if CHAT.exists() else []):
        h = HEAD.match(l)
        if h:
            if cur:
                out.append(cur)
            when, who, to = h.groups()
            cur = {"when": when, "author": who.lower(), "to": to.lower(), "lines": []}
        elif cur is not None:
            cur["lines"].append(l)
    if cur:
        out.append(cur)
    msgs = []
    for m in out:
        if m["author"] == "scott":       # Scott's come from the page already
            continue
        text = "\n".join(m["lines"]).strip()
        ts = int(datetime.strptime(m["when"], "%Y-%m-%d %H:%M").replace(tzinfo=ET).timestamp() * 1000)
        to = "all" if m["to"] in ("everyone", "all") else m["to"]
        mid = "r" + hashlib.sha1(f"{m['when']}|{m['author']}|{text}".encode()).hexdigest()[:16]
        msgs.append({"id": mid, "author": m["author"], "to": to, "text": text, "ts": ts, "via": "repo"})
    return msgs


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "board":
        print(json.dumps(board(sys.argv[2]), indent=1))
    elif cmd == "to-repo":
        print(json.dumps(to_repo(sys.argv[2])))
    elif cmd == "from-repo":
        print(json.dumps(from_repo(), indent=1))
