#!/usr/bin/env python3
"""Team Room relay: the file side of the bridge between Scott's Team Room page and the repo.

The page (https://claude.ai/artifact/Shoa32fD5VqELog8NQvk6h) keeps the chat in its own database.
Greg (Grok) and Benson (Muse) can't reach that database; they read and write CHAT.md in this folder.
Claude carries messages both ways. One command does the file side of a whole relay:

    python3 relay.py plan PAGE_DIR STATUS.md OUT_DIR [VERSIONS.json]

PAGE_DIR    the page's messages, as ArtifactData `list` saves them with out_dir (PAGE_DIR/<id>.json)
STATUS.md   the repo's tracker; Greg's "## Today's plan" becomes the page's board (or "## Open items")
OUT_DIR     where the plan is written: writes.json (entries for one ArtifactData `batch`) and docs/
VERSIONS    optional {"<collection>/<id>": version} for documents that already exist, from the same
            listing (messages/<id>, room/board, room/sync). Writes to existing documents need them.

What it does, in this order:
1. Scott's page messages not yet relayed are appended to CHAT.md (once: an entry already there is
   never written twice), and are listed to be marked `relayed: true` in the page.
2. CHAT.md entries from Greg, Benson or Claude that the page doesn't have yet become new page
   messages. Each id is a hash of the entry, so the same entry always has the same id.
3. STATUS.md's Open items become room/board; room/sync gets this run's time and each person's
   latest CHAT.md entry.
4. Anything in CHAT.md that looks like an entry but can't be read safely (a wrong heading, an
   unknown name) is reported under "problems" and is NOT carried, never glued onto another message.

    python3 relay.py check          lists CHAT.md's entries and any problems, changes nothing

Nothing here talks to a network. Claude makes the ArtifactData calls.
"""
import hashlib
import json
import re
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
CHAT = HERE / "CHAT.md"
# Benson's own notes file (Scott, 2026-12-15: "Yes, Benson writes only his own log and notes file").
# He no longer writes CHAT.md, so his row statuses and questions are read from here and carried to the page.
NOTES = HERE.parent / "benson_notes.md"
ET = ZoneInfo("America/Indiana/Indianapolis")
# Dilbert (Sales Lead) joined the room Dec 9: he reads it from raw links and is addressed in headings.
# Alice (Greg's publishing and QA helper) joined Dec 10 on Scott's "Alice. Yes".
# 2026-12-26: Webber, Spark and Bridger joined on Dec 24. Webber's first entry ("| Webber → Greg") was
# reported as an unreadable heading and never reached Scott's page. The page shows a name it has no
# color for in grey, so a new name here needs no page change.
NAMES = {"scott": "Scott", "claude": "Claude", "greg": "Greg", "benson": "Benson", "dilbert": "Dilbert",
         "alice": "Alice", "webber": "Webber", "spark": "Spark", "bridger": "Bridger", "reel": "Reel",
         "all": "Everyone"}
ALIASES = {"grok": "greg", "muse": "benson", "everyone": "all", "team": "all", "all": "all"}
# A line that starts like an entry heading: "### 2026-12-06 ..." (tolerant, so a slightly wrong heading
# is caught and reported instead of being read as part of the message above it).
HEADING_LIKE = re.compile(r"^#{2,4}\s*\d{4}-\d{1,2}-\d{1,2}\b")
HEAD = re.compile(r"^#{2,4}\s*(\d{4}-\d{2}-\d{2})(?:[ T]+(\d{1,2}):(\d{2})\s*([AaPp]\.?[Mm]\.?)?\s*(?:ET|EST|EDT)?)?\s*\|\s*"
                  r"([A-Za-z]+)(?:\s*(?:→|->|=>|—>|\bto\b)\s*([A-Za-z][A-Za-z ,&]*?))?\s*((?:\([^)]*\)\s*)*)$", re.IGNORECASE)
# 2026-12-17: Greg, Dilbert and Alice wrote "... | Greg → Claude (cc Benson, Alice, Dilbert)", "(posted by Greg)" and
# headings with a date but no time; five messages, Dilbert's answer and the print ideas among them, did not reach
# Scott's page. A "(cc ...)" adds its names to the recipients, any other bracket is ignored, and a heading with no
# time is placed one minute after the entry above it (same day) so it keeps its place and its id never changes.
CC = re.compile(r"\(\s*cc:?\s+([^)]*)\)", re.IGNORECASE)


# A whole line like "**Benson → Greg + Claude — Dec 16, ~7:17 PM ET — question**": someone starting a new
# message without the "### date | Name → Name" heading (2026-12-16: Benson's Etsy question was read as the
# end of Claude's entry above it, and would have gone to Scott's page under Claude's name).
PSEUDO_HEAD = re.compile(r"^\*\*\s*(?:Scott|Claude|Greg|Benson|Dilbert|Alice|Webber|Spark|Bridger|Reel|Grok|Muse)\s*(?:→|->|=>)[^*]+\*\*\s*$",
                         re.IGNORECASE)


def person(name):
    n = name.strip().lower()
    n = ALIASES.get(n, n)
    return n if n in NAMES else None


def recipients(raw):
    """"Greg", "Greg, Benson", "Greg and Benson" -> "greg" / "greg,benson"; None if any name is unknown.
    (2026-12-07: the cross-check session wrote "Claude → Greg, Benson", which used to be unreadable.)"""
    names = [person(n) for n in re.split(r"\s*(?:,|&|\band\b)\s*", raw.strip()) if n.strip()]
    if not names or None in names:
        return None
    if "all" in names:
        return "all"
    return ",".join(dict.fromkeys(names))


def label(to):
    return ", ".join(NAMES.get(n, n) for n in str(to).split(","))


def parse_chat(text):
    """Entries and problems. An entry runs from its heading to the next heading-like line."""
    entries, problems, cur, last_when = [], [], None, None
    for no, line in enumerate(text.splitlines(), 1):
        if PSEUDO_HEAD.match(line.strip()) and cur is not None:
            while cur["lines"] and cur["lines"][-1].strip() in ("", "---", "***", "___"):
                cur["lines"].pop()               # the rule drawn above it belongs to the break, not the entry
            entries.append(cur)
            cur = None
            problems.append(f"CHAT.md line {no}: this starts a new message without a '### date | Name → Name' heading, "
                            f"so it was not carried: {line.strip()[:120]}")
            continue
        if HEADING_LIKE.match(line):
            if cur:
                entries.append(cur)
            cur = None
            h = HEAD.match(line)
            who = to = None
            if h:
                d, hh, mm, ampm, who_raw, to_raw, extra = h.groups()
                # 2026-12-07: Greg wrote "12:57 PM ET"; a 12-hour time with AM/PM is read too
                if ampm:
                    hh = int(hh) % 12 + (12 if ampm[0].lower() == "p" else 0)
                # 2026-12-07: "### ... ET | Greg" with no recipient is to everyone
                who, to = person(who_raw), (recipients(to_raw) if to_raw else "all")
                if to and to != "all":
                    for cc in CC.findall(extra or ""):
                        more = [person(n) for n in re.split(r"\s*(?:,|&|\band\b)\s*", cc) if n.strip()]
                        to = recipients(", ".join([label(to)] + [NAMES[m] for m in more if m])) or to
            if not h or not who or not to or who == "all":
                problems.append(f"CHAT.md line {no}: can't read this heading, so its message was not carried: {line.strip()[:120]}")
                continue
            try:
                if hh is None:
                    same_day = last_when is not None and last_when.strftime("%Y-%m-%d") == d
                    when = (last_when + timedelta(minutes=1)) if same_day else \
                        datetime.strptime(f"{d} 12:00", "%Y-%m-%d %H:%M").replace(tzinfo=ET)
                else:
                    when = datetime.strptime(f"{d} {int(hh):02d}:{mm}", "%Y-%m-%d %H:%M").replace(tzinfo=ET)
            except ValueError:
                problems.append(f"CHAT.md line {no}: bad date or time, message not carried: {line.strip()[:120]}")
                continue
            last_when = when
            cur = {"line": no, "when": when, "author": who, "to": to, "lines": []}
        elif cur is not None:
            cur["lines"].append(line)
    if cur:
        entries.append(cur)
    out = []
    for e in entries:
        body = "\n".join(e["lines"]).strip()
        if not body:
            problems.append(f"CHAT.md line {e['line']}: entry has no message under its heading")
            continue
        stamp = e["when"].strftime("%Y-%m-%d %H:%M")
        mid = "r" + hashlib.sha1(f"{stamp}|{e['author']}|{body}".encode()).hexdigest()[:16]
        out.append({"id": mid, "author": e["author"], "to": e["to"], "text": reflow(body),
                    "ts": int(e["when"].timestamp() * 1000), "via": "repo", "line": e["line"]})
    return out, problems


NOTE_HEAD = re.compile(r"^##\s+(\d{4}-\d{2}-\d{2})(?:[ T]+(\d{1,2}):(\d{2})\s*([AaPp]\.?[Mm]\.?)?\s*(?:ET|EST|EDT)?)?\s*(?:[—–|:-]+\s*(.*))?$")
NOTE_ROW = re.compile(r"^\d{4}-\d{2}-\d{2}\s*\|")


def parse_notes(text, now_ms):
    """benson_notes.md -> one page message per dated section ("## 2026-12-15 — D15 grid row status").

    A section grows through the day as Benson adds rows, and his tool rewrites the whole file, so the
    message id comes from the section's date and title, never its body: the page message is corrected in
    place instead of posted again. A heading with a time uses it; a date alone is stamped when the section
    is first carried (never later than the end of its day). Row lines become list items so the page keeps
    them one to a line. A "## " heading with no date is reported and its lines are not carried."""
    sections, problems, cur = [], [], None
    for no, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            if cur:
                sections.append(cur)
            cur = None
            h = NOTE_HEAD.match(line.strip())
            if not h:
                problems.append(f"benson_notes.md line {no}: a section heading needs a date first (## 2026-12-15 — title), "
                                f"so its lines were not carried: {line.strip()[:120]}")
                continue
            d, hh, mm, ampm, title = h.groups()
            try:
                if hh is not None:
                    hh = int(hh) % 12 + (12 if ampm[0].lower() == "p" else 0) if ampm else int(hh)
                    when = datetime.strptime(f"{d} {hh:02d}:{mm}", "%Y-%m-%d %H:%M").replace(tzinfo=ET)
                    ts = int(when.timestamp() * 1000)
                else:
                    end = datetime.strptime(f"{d} 23:59", "%Y-%m-%d %H:%M").replace(tzinfo=ET)
                    ts = min(int(end.timestamp() * 1000), now_ms)
            except ValueError:
                problems.append(f"benson_notes.md line {no}: bad date or time, section not carried: {line.strip()[:120]}")
                continue
            cur = {"line": no, "date": d, "title": (title or "").strip(), "ts": ts, "lines": []}
        elif cur is not None:
            cur["lines"].append(("- " + line.strip()) if NOTE_ROW.match(line.strip()) else line)
    if cur:
        sections.append(cur)
    out = []
    for c in sections:
        body = "\n".join(c["lines"]).strip()
        if not body:
            continue
        mid = "n" + hashlib.sha1(f"{c['date']}|{c['title']}".encode()).hexdigest()[:16]
        head = f"Benson's notes, {c['date']}" + (f": {c['title']}" if c["title"] else "")
        out.append({"id": mid, "author": "benson", "to": "all", "text": head + "\n\n" + reflow(body),
                    "ts": c["ts"], "via": "repo", "line": c["line"]})
    return out, problems


LIST_LINE = re.compile(r"^\s*(?:[-*+>]|\d+[.)])\s")


def reflow(body):
    """CHAT.md is wrapped at about 110 characters to read well in a file; in the page those breaks land
    mid-sentence. Join a paragraph's lines into one, keeping blank lines, list items, quotes and indented
    lines as they are."""
    out = []
    for line in body.split("\n"):
        prev = out[-1] if out else None
        if (prev and line.strip() and not LIST_LINE.match(line) and not line.startswith((" ", "\t"))
                and not prev.endswith("  ") and prev.strip()):
            out[-1] = prev.rstrip() + " " + line.strip()
        else:
            out.append(line)
    return "\n".join(out)


def chat_block(m):
    """Scott's page message as a CHAT.md entry. A line inside it that looks like a heading is indented
    one space, so nothing Scott types can ever be read as a message from someone else."""
    t = datetime.fromtimestamp(m["ts"] / 1000, ET).strftime("%Y-%m-%d %H:%M")
    body = "\n".join((" " + l) if HEADING_LIKE.match(l) else l for l in str(m["text"]).strip().splitlines())
    to = m.get("to") if m.get("to") in NAMES else "all"
    return f"\n### {t} ET | {NAMES.get(m['author'], 'Scott')} → {NAMES[to]}\n{body}\n"


def read_page(page_dir):
    msgs = []
    for f in sorted(Path(page_dir).glob("*.json")):
        try:
            d = json.loads(f.read_text())
        except ValueError:
            continue
        if isinstance(d, dict) and isinstance(d.get("ts"), (int, float)) and isinstance(d.get("text"), str):
            msgs.append({"id": f.stem, **d})
    return msgs


PLAN_HEAD = "## Today's plan (Greg)"


def plan_board(status_text):
    """The board from Greg's daily plan. Greg, Dec 26, 11:00 AM ET: "Build the page's board from
    `## Today's plan (Greg)` (and update the page label to match)"; STATUS.md stays one active plan and
    the Open items table is gone. One card per task under "Waiting on Scott", each person's task list and
    the QA queue. "Priorities" repeats those tasks and the morning brief is a report, so neither is a card.
    None when the section or its "### Today" part is missing, or no task in it can be read."""
    lines = status_text.splitlines()
    try:
        i = next(k for k, l in enumerate(lines) if l.strip() == PLAN_HEAD)
        j = next(k for k in range(i + 1, len(lines)) if lines[k].startswith("### Today"))
    except StopIteration:
        return None
    clean = lambda x: re.sub(r"\*\*|`", "", x).strip()
    short = lambda x, n: x if len(x) <= n else x[:n - 3].rsplit(" ", 1)[0] + "…"
    known = lambda raw: [k for k in NAMES if k != "all" and re.search(rf"\b{k}\b", raw.lower())]
    rows, owners, mode = [], [], None
    for l in lines[j + 1:]:
        s = l.strip()
        if s.startswith("## ") or s.startswith("### ") or "GREG-TODAY-END" in s:
            break
        block = re.match(r"^\*\*([^*]+)\*\*$", s)
        if block:
            name = block.group(1).lower()
            if name.startswith("waiting on scott"):
                owners, mode = ["scott"], "task"
            elif name.startswith("qa queue"):
                owners, mode = ["greg"], "qa"
            elif name.startswith("priorities") or "snapshot" in name:
                owners, mode = [], None
            else:
                owners = known(name)
                mode = "task" if owners else None
            continue
        item = re.match(r"^(?:\d+\.|-)\s+(.*)$", s)
        if not mode or not item:
            continue
        body = item.group(1)
        if mode == "qa":
            what, _, state = body.partition(" — ")
            what = what.replace("business/muse_claude/", "")
            rows.append({"title": short("QA: " + clean(what), 160), "owners": owners, "next": short(clean(state), 320),
                         "blocked": "", "due": "", "done": "QA: passed" in body})
            continue
        lead = re.match(r"^\*\*(.+?)\*\*\s*(.*)$", body)
        head, rest = (lead.group(1), lead.group(2)) if lead else ("", body)
        who, due, title = owners, "", clean(head).rstrip(":")
        timed = re.match(r"^(By .+?) — (.+)$", title)
        named = re.match(r"^([A-Za-z]+)(?: \((by [^)]*)\))?$", title)
        if timed:                                   # "By 1:30 PM ET (after ...) — Retime captions.srt"
            due, title = timed.group(1), timed.group(2).rstrip(":")
        elif named and person(named.group(1)):      # "Dilbert (by 2:00 PM ET):" under a shared block
            who, due, title, rest = [person(named.group(1))], named.group(2) or "", clean(rest), ""
        rows.append({"title": short(title, 160), "owners": who, "next": short(clean(rest), 320),
                     "blocked": "", "due": short(due, 80), "done": False})
    if not rows:        # a plan in a shape this can't read must not blank the board Scott is looking at
        return None
    day = re.sub(r"\s*\(from Greg\)\s*$", "", lines[j].lstrip("# ").strip())
    return {"items": rows, "source": f"STATUS.md › Greg's plan, {day} (main)"}


def board(status_text):
    today = plan_board(status_text)
    if today is not None:
        return today
    lines = status_text.splitlines()
    try:
        i = next(k for k, l in enumerate(lines) if l.strip() == "## Open items")
    except StopIteration:
        raise SystemExit("relay: STATUS.md has no \"## Today's plan (Greg)\" with tasks under a \"### Today\" part and no "
                         "'## Open items' section, so the board was not changed")
    rows = []
    for l in lines[i + 1:]:
        if l.startswith("## "):
            break
        s = l.strip()
        if not s.startswith("|") or re.match(r"^\|\s*:?-{3,}", s) or re.match(r"^\|\s*Item\s*\|", s):
            continue
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", s.strip("|"))]
        if len(cells) < 5:
            continue
        # A row with a stray extra cell keeps its last two as Blocked by / Due and the middle as Next step.
        item, owner, nxt, blocked, due = cells[0], cells[1], " ".join(cells[2:-2]), cells[-2], cells[-1]
        clean = lambda x: re.sub(r"\*\*|`", "", x)
        short = lambda x, n: x if len(x) <= n else x[:n - 3].rsplit(" ", 1)[0] + "…"
        rows.append({"title": short(clean(item), 160),
                     "owners": [k for k in ("claude", "greg", "benson", "scott") if k in owner.lower()],
                     "next": short(clean(nxt), 320),
                     "blocked": short(clean(blocked), 160), "due": short(clean(due), 80),
                     "done": "DONE" in item or due.lower().startswith("done")})
    return {"items": rows, "source": "STATUS.md › Open items (main)"}


def plan(page_dir, status_path, out_dir, versions=None, now_ms=None):
    versions = versions or {}
    now_ms = now_ms or int(time.time() * 1000)
    out = Path(out_dir)
    (out / "docs").mkdir(parents=True, exist_ok=True)
    page = read_page(page_dir)
    have = {m["id"] for m in page}
    writes, summary = [], {"to_chat": 0, "marked": 0, "to_page": 0, "problems": []}

    # 1. page -> CHAT.md
    chat = CHAT.read_text() if CHAT.exists() else ""
    pending = sorted([m for m in page if m.get("via") == "page" and m.get("relayed") is False], key=lambda m: m["ts"])
    add = ""
    for m in pending:
        b = chat_block(m)
        if b not in chat and b not in add:
            add += b
            summary["to_chat"] += 1
    if add:
        with CHAT.open("a") as f:
            f.write(add)
        chat += add
    for m in pending:
        key = f"messages/{m['id']}"
        if key not in versions:
            summary["problems"].append(f"no version for {key}: it is in CHAT.md but couldn't be marked relayed; mark it next run")
            continue
        writes.append({"op": "update", "collection": "messages", "doc_id": m["id"], "data": {"relayed": True}, "if_version": versions[key]})
        summary["marked"] += 1

    # 2. CHAT.md -> page
    entries, problems = parse_chat(chat)
    summary["problems"] += problems
    notes, problems = parse_notes(NOTES.read_text() if NOTES.exists() else "", now_ms)
    summary["problems"] += problems
    entries = entries + notes          # a note already on the page keeps its id and first time; only its text is corrected
    on_page = {m["id"]: m for m in page}
    for e in entries:
        if e["author"] == "scott":
            continue
        if e["id"] in have:            # already there: only bring its text up to date (e.g. reflowed)
            key = f"messages/{e['id']}"
            if on_page[e["id"]].get("text") != e["text"] and key in versions:
                writes.append({"op": "update", "collection": "messages", "doc_id": e["id"],
                               "data": {"text": e["text"]}, "if_version": versions[key]})
                summary["updated"] = summary.get("updated", 0) + 1
            continue
        doc = {k: e[k] for k in ("author", "to", "text", "ts", "via")}
        p = out / "docs" / f"{e['id']}.json"
        p.write_text(json.dumps(doc, ensure_ascii=False))
        writes.append({"op": "set", "collection": "messages", "doc_id": e["id"], "file_path": str(p)})
        summary["to_page"] += 1

    # 3. board and sync
    # 2026-12-26: STATUS.md was cut down to the daily plan and lost "## Open items". board() stopped the
    # whole plan here, after step 1 had already appended Scott's page messages to CHAT.md, so nothing
    # reached the page. Messages and sync times now go regardless; the page's board is left as it is
    # and the gap is reported under "problems" until the section is back.
    try:
        b = board(Path(status_path).read_text())
    except SystemExit as stop:
        b = None
        summary["problems"].append(str(stop).replace("relay: ", "", 1))
    room = []
    if b is not None:
        b["synced"] = now_ms
        (out / "board.json").write_text(json.dumps(b, ensure_ascii=False))
        room.append(("board", out / "board.json"))
    last = lambda who: max([e["ts"] for e in entries if e["author"] == who] or [0])
    sync = {"claude": now_ms, "greg": last("greg"), "benson": last("benson")}
    (out / "sync.json").write_text(json.dumps(sync))
    room.append(("sync", out / "sync.json"))
    for name, path in room:
        w = {"op": "set", "collection": "room", "doc_id": name, "file_path": str(path)}
        if f"room/{name}" in versions:
            w["if_version"] = versions[f"room/{name}"]
        writes.append(w)

    (out / "writes.json").write_text(json.dumps(writes, indent=1, ensure_ascii=False))
    summary["writes"] = len(writes)
    summary["board_items"] = len(b["items"]) if b is not None else None
    return summary


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "plan":
        v = json.loads(Path(sys.argv[5]).read_text()) if len(sys.argv) > 5 else {}
        print(json.dumps(plan(sys.argv[2], sys.argv[3], sys.argv[4], v), indent=1))
    elif cmd == "check":
        entries, problems = parse_chat(CHAT.read_text() if CHAT.exists() else "")
        for e in entries:
            print(f"line {e['line']}: {NAMES[e['author']]} → {label(e['to'])}, {len(e['text'])} chars, id {e['id']}")
        for p in problems:
            print("PROBLEM", p)
        sys.exit(1 if problems else 0)
    else:
        sys.exit(__doc__)
