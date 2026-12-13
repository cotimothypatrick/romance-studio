#!/usr/bin/env python3
"""Token ledger: threads AND helpers, measured, never estimated.

    python tools/usage_log.py add books/<slug> --ch 25 --who drafter --tokens 52000 [--source agent-result]
    python tools/usage_log.py add books/<slug> --ch 25-30 --who thread --tokens 410000 --source "session cost readout"
    python tools/usage_log.py add books/<slug> --ch 25-30 --who thread --tokens unmeasured --source "not exposed in this session"
    python tools/usage_log.py summary books/<slug> [--part 3]

Rows go to books/<slug>/usage.csv (ch, who, tokens, source). 'who' is thread, drafter, checker, skimmer, state, blindtest.
Helper rows come from the token count the Agent tool reports; thread rows from the session's own readout at each
handoff (every 6 chapters) and Part end. When the readout is not available, log 'unmeasured' so the gap shows up in
the Part report instead of hiding behind helper numbers. summary prints per-role totals and the thread share."""
import argparse, csv, os, sys, re
from collections import defaultdict
ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["add", "summary"])
ap.add_argument("book")
ap.add_argument("--ch", default="")
ap.add_argument("--who", default="")
ap.add_argument("--tokens", default="")
ap.add_argument("--source", default="")
ap.add_argument("--part", type=int, default=0, help="summary: Part number (Part 1 = Ch.1-12, 2 = 13-24, 3 = 25-36)")
a = ap.parse_args()
f = os.path.join(a.book, "usage.csv")
if a.cmd == "add":
    new = not os.path.exists(f)
    with open(f, "a", newline="") as fh:
        w = csv.writer(fh)
        if new: w.writerow(["ch", "who", "tokens", "source"])
        w.writerow([a.ch, a.who, a.tokens, a.source])
    print("logged"); sys.exit(0)
rows = list(csv.DictReader(open(f))) if os.path.exists(f) else []
tot, unm = defaultdict(int), defaultdict(int)
for r in rows:
    m = re.match(r"(\d+)", r["ch"] or "")
    if a.part and m and not (a.part * 12 - 11 <= int(m.group(1)) <= a.part * 12): continue
    if r["tokens"].isdigit(): tot[r["who"]] += int(r["tokens"])
    else: unm[r["who"]] += 1
all_ = sum(tot.values())
for k, v in sorted(tot.items(), key=lambda x: -x[1]): print(f"  {k:10s} {v:>9,}  {100*v/max(all_,1):4.0f}%")
print(f"  TOTAL measured {all_:,}")
for k, v in unm.items(): print(f"  WARNING: {v} '{k}' row(s) unmeasured; total is a floor, not the Part's cost")
