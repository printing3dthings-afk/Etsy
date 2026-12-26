#!/usr/bin/env python3
"""Design gate (Dec 26, 2026). Two hard checks that a builder cannot talk its way past.

    python3 design_gate.py idea   IDEA.json      before any CAD
    python3 design_gate.py final  REVIEW.json    after the blind review (REVIEWER.md)
    python3 design_gate.py example               prints both file shapes

Exit code 0 = PASSED, 1 = FAILED. Why it exists: all 17 designs built Dec 14 to 19 were marked
"Quality check: passed" although every one also said the best sellers' photos had not been seen, and
16 of 17 called their own demand evidence weak. A missing fact is a FAIL here, never a note.
The script checks that the facts are there and add up. Whether they are true is on you: every number
and every rival fault must come from a page you opened, or from the week's brief.
"""
import json, re, sys
from datetime import date

TOP_MIN, COMPARABLE_MIN, N_COMPARABLE, MAX_AGE = 5000, 1000, 3, 45
HEDGE = re.compile(r"\b(unknown|not seen|unseen|could ?n[o']t (see|open|read)|thin evidence|weak evidence|"
                   r"no evidence|n/?a|tbd|assumed?|probably|not checked|todo)\b", re.I)
LOOKS = re.compile(r"\b(texture[sd]?|pattern(ed|s)?|colou?r(s|ed)?|decorat\w+|motif|relief|themed?|cute|"
                   r"pretty|style[d]?|look(s)?|inlay|engrav\w+|carved|knit|birch)\b", re.I)

IDEA = {
  "slug": "example_slug", "built_on": "YYYY-MM-DD",
  "person": "who has the problem, in a few words",
  "problem": "what annoys them today, in one sentence",
  "three_seconds": "what a stranger sees it DO in a 3-second clip",
  "holds": "the real object it works with, and its size in mm",
  "demand": [{"title": "", "url": "https://...", "downloads": 0, "likes": 0, "read_on": "YYYY-MM-DD"}],
  "best_rival": {"title": "", "looks_like": "its shape and finish, in your own words, from its photo",
                 "photo_seen_in": "brief YYYY-MM-DD, or your own browser", "does_well": ""},
  "rival_faults": [{"fault": "", "where": "page or review you read it on", "our_fix": "", "number": "a size, count or time"}],
  "why_ours": "one line: what ours does that the best free one does not",
  "mechanism": {"action": "what the hand does", "saves": "the step or annoyance it removes",
                "stop": "what ends the travel", "holds_by": "what keeps it in each position",
                "joint": "joint type", "proven": "PRINT_RESULTS row, or the coupon's name"},
  "seasonal": False, "last_subject_use": "date in LOG.md, or never",
}
FINAL = {
  "slug": "example_slug", "reviewer": "separate agent", "rounds": 3,
  "in_use_render": "RENDER_x_in_use.png", "motion_renders": ["RENDER_x_open.png", "RENDER_x_closed.png"],
  "rank": 1, "of": 5, "would_choose_over_best_free": True, "worst_fault": "", "worst_fault_fixed": True,
  "scores": {"useful": 0, "mechanism": 0, "finish": 0, "clear_at_300px": 0, "worth_paying_for": 0},
}


def text(v):
    return v.strip() if isinstance(v, str) else ""


def need(d, k, where, out, n=8):
    t = text(d.get(k))
    if len(t) < n:
        out.append(f"{where}{k}: missing or too short")
    elif HEDGE.search(t):
        out.append(f"{where}{k}: says it is not known ({HEDGE.search(t).group(0)!r}); find out or drop the idea")
    return t


def idea(d):
    bad = []
    for k in ("person", "problem", "three_seconds", "holds", "why_ours"):
        need(d, k, "", bad)
    if not re.search(r"\d", text(d.get("holds"))):
        bad.append("holds: no size in mm")
    try:
        built = date.fromisoformat(d.get("built_on", ""))
    except ValueError:
        built = date.today()
    counted, urls = [], set()
    for i, c in enumerate(d.get("demand") or []):
        try:
            age = (built - date.fromisoformat(c.get("read_on", ""))).days
        except ValueError:
            bad.append(f"demand {i + 1}: no date read"); continue
        u = text(c.get("url"))
        if not u.startswith("https://") or u in urls:
            bad.append(f"demand {i + 1}: no address, or the same one twice"); continue
        urls.add(u)
        if age > MAX_AGE:
            bad.append(f"demand {i + 1}: read {age} days ago, read it again"); continue
        counted.append(int(c.get("downloads") or 0))
    if len([x for x in counted if x >= COMPARABLE_MIN]) < N_COMPARABLE:
        bad.append(f"demand: needs {N_COMPARABLE} comparable items with {COMPARABLE_MIN}+ downloads, has "
                   f"{len([x for x in counted if x >= COMPARABLE_MIN])}")
    if not counted or max(counted) < TOP_MIN:
        bad.append(f"demand: best comparable has {max(counted or [0])} downloads, needs {TOP_MIN}")
    r = d.get("best_rival") or {}
    for k in ("title", "looks_like", "photo_seen_in", "does_well"):
        need(r, k, "best_rival.", bad, 4)
    faults = d.get("rival_faults") or []
    if len(faults) < 2:
        bad.append(f"rival_faults: needs 2 real faults of the best sellers that ours fixes, has {len(faults)}")
    for i, f in enumerate(faults):
        for k in ("fault", "where", "our_fix"):
            need(f, k, f"rival_faults {i + 1}.", bad, 5)
        if not re.search(r"\d", text(str(f.get("number", "")))):
            bad.append(f"rival_faults {i + 1}.number: our fix has no number")
    m = d.get("mechanism") or {}
    for k in ("action", "saves", "stop", "holds_by", "joint", "proven"):
        need(m, k, "mechanism.", bad, 4)
    w = text(d.get("why_ours"))
    if w and LOOKS.search(w) and not re.search(r"\d", w):
        bad.append(f"why_ours: rests on looks ({LOOKS.search(w).group(0)!r}); name what it does, with a number")
    return bad


def final(d):
    bad = []
    if "agent" not in text(d.get("reviewer")).lower() and "scott" not in text(d.get("reviewer")).lower():
        bad.append("reviewer: must be a separate agent that did not build it (REVIEWER.md), or Scott")
    if int(d.get("rounds") or 0) < 3:
        bad.append("rounds: a first draft never ships; all three design rounds (ROUTINE_PROMPT section 2)")
    if not text(d.get("in_use_render")):
        bad.append("in_use_render: no picture of it holding the real object at true size")
    if len(d.get("motion_renders") or []) < 2:
        bad.append("motion_renders: needs both ends of the movement")
    rank, of = int(d.get("rank") or 99), int(d.get("of") or 0)
    if of < 4 or rank > 2:
        bad.append(f"rank: {rank} of {of}; needs first or second against at least 3 best sellers")
    if d.get("would_choose_over_best_free") is not True:
        bad.append("would_choose_over_best_free: the reviewer would take the free one")
    if text(d.get("worst_fault")) and d.get("worst_fault_fixed") is not True:
        bad.append("worst_fault: not fixed")
    s = d.get("scores") or {}
    for k in FINAL["scores"]:
        if int(s.get(k) or 0) < 4:
            bad.append(f"scores.{k}: {s.get(k, 0)} of 5, needs 4")
    return bad


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "example":
        print(json.dumps({"IDEA.json": IDEA, "REVIEW.json": FINAL}, indent=1)); return 0
    if len(sys.argv) != 3 or sys.argv[1] not in ("idea", "final"):
        print(__doc__); return 2
    d = json.load(open(sys.argv[2]))
    bad = {"idea": idea, "final": final}[sys.argv[1]](d)
    print(f"{d.get('slug', '?')}: {sys.argv[1]} gate {'FAILED' if bad else 'PASSED'}")
    for b in bad:
        print("  -", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
