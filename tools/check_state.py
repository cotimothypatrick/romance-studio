#!/usr/bin/env python3
"""Zero-token world-state gate: compares the ledger block of state N with state N-1 (and the outline).

    python tools/check_state.py books/<slug> N

Every state file ends with a `## Ledger` section holding one fenced yaml block (template: studio/new-book/state-template.md):

    ledger:
      leads:   {Alice: {where: "Southwark flat", how: "bus home after Ch.4"}}   # where each lead is at the END of the chapter
      objects: [{id: bench, where: "south wing", status: in use, count: 1}]       # things that exist once, or are counted
      spent:   [first_strike]                                                    # one-time events that have happened (append-only)
      threads: [{id: bank_letter, opened: 1, status: open}]                      # status: open | closed (closed needs `closed: N`)
      retired: [{id: old_drawer, why: "burned in Ch.5"}]                         # an object leaving the ledger on purpose

Why: Book 1's audit found a bench that moved twice, a case built twice, a ring cut once and shown twice, a flight that never
happened, and four threads that vanished. All were state facts nobody carried forward.

FAIL  missing/invalid ledger block; an object, thread or spent event of N-1 missing in N (unless retired/closed);
      an object whose count rose above its N-1 count without `copies_ok: true`; a thread closed without `closed: N`;
      a spent event that the outline schedules (`once:`) in a LATER chapter; a lead's `where` changed with no `how`.
WARN  state prose over 340 words (limit 300 is the writer's target); a thread open for more than 8 chapters.
Exit 1 on FAIL."""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WORD_WARN = 340
STALE_THREAD = 8


def state_path(book, n):
    return Path(book) / "state" / f"ch{int(n):02d}-state.md"


def load_state(book, n, fails, required=True):
    p = state_path(book, n)
    if not p.exists():
        if required:
            fails.append(f"{p}: state file missing")
        return None, 0
    text = p.read_text(encoding="utf-8")
    m = re.search(r"```ya?ml\s*\n(.*?)```", text, re.S)
    prose = text[: m.start()] if m else text
    words = len(re.findall(r"\S+", re.sub(r"^#+ Ledger.*$", "", prose, flags=re.M)))
    if not m:
        if required:
            fails.append(f"ch{int(n):02d} state: no yaml `ledger:` block under '## Ledger'")
        return None, words
    try:
        d = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as e:
        fails.append(f"ch{int(n):02d} state: ledger block is not valid yaml ({str(e).splitlines()[0]})")
        return None, words
    led = d.get("ledger")
    if not isinstance(led, dict):
        fails.append(f"ch{int(n):02d} state: block must start with `ledger:`")
        return None, words
    return led, words


def ids(items):
    out = {}
    for it in items or []:
        if isinstance(it, dict) and it.get("id"):
            out[str(it["id"])] = it
        elif isinstance(it, str):
            out[it] = {"id": it}
    return out


def outline_once(book):
    """{once_id: chapter} from the outline's `once:` headers (empty when the book has no such fields)."""
    p = Path(book) / "03-outline.md"
    res = {}
    if not p.exists():
        return res
    for blk in re.findall(r"```ya?ml\s*\n(.*?)```", p.read_text(encoding="utf-8"), re.S):
        try:
            h = yaml.safe_load(blk)
        except yaml.YAMLError:
            continue
        if isinstance(h, dict) and isinstance(h.get("chapter"), int):
            for o in h.get("once") or []:
                res[str(o)] = h["chapter"]
    return res


def check(book, n):
    fails, warns = [], []
    cur, words = load_state(book, n, fails)
    if words > WORD_WARN:
        warns.append(f"ch{n:02d} state prose is {words} words (target 300)")
    if cur is None:
        return fails, warns
    for key in ("leads", "objects", "spent", "threads"):
        if key not in cur:
            fails.append(f"ch{n:02d} state ledger: missing `{key}:`")
    prev, _ = load_state(book, n - 1, fails, required=False) if n > 1 else (None, 0)
    cobj, cthr = ids(cur.get("objects")), ids(cur.get("threads"))
    cspent = {str(x) for x in cur.get("spent") or []}
    retired = ids(cur.get("retired"))
    if prev is not None:
        for oid, o in ids(prev.get("objects")).items():
            if oid not in cobj and oid not in retired:
                fails.append(f"object '{oid}' dropped from the ledger without `retired:` (was: {o.get('where')})")
            elif oid in cobj:
                a, b = o.get("count"), cobj[oid].get("count")
                if isinstance(a, int) and isinstance(b, int) and b > a and not cobj[oid].get("copies_ok"):
                    fails.append(f"object '{oid}' count rose {a} -> {b} (a second copy needs `copies_ok: true` and an on-page making)")
        for tid, t in ids(prev.get("threads")).items():
            if str(t.get("status", "open")) == "closed":
                continue
            if tid not in cthr:
                fails.append(f"open thread '{tid}' vanished (close it with `status: closed, closed: {n}`)")
        for s in prev.get("spent") or []:
            if str(s) not in cspent:
                fails.append(f"spent event '{s}' removed (the list is append-only)")
        pl, cl = prev.get("leads") or {}, cur.get("leads") or {}
        for who, v in cl.items():
            pw = (pl.get(who) or {}).get("where") if isinstance(pl.get(who), dict) else pl.get(who)
            cw = v.get("where") if isinstance(v, dict) else v
            how = v.get("how") if isinstance(v, dict) else None
            if pw and cw and pw != cw and not how:
                fails.append(f"{who} moved '{pw}' -> '{cw}' with no `how` (the Paris flight that never happened)")
    for tid, t in cthr.items():
        st = str(t.get("status", "open"))
        if st == "closed" and not t.get("closed"):
            fails.append(f"thread '{tid}' closed without `closed: <chapter>`")
        if st != "closed" and isinstance(t.get("opened"), int) and n - t["opened"] > STALE_THREAD:
            warns.append(f"thread '{tid}' open since Ch.{t['opened']} ({n - t['opened']} chapters): pay it off or close it")
    for s, ch in outline_once(book).items():
        if s in cspent and ch > n:
            fails.append(f"event '{s}' is spent by Ch.{n} but the outline schedules it again in Ch.{ch}")
    return fails, warns


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    fails, warns = check(sys.argv[1], int(sys.argv[2]))
    for w in warns:
        print("WARN:", w)
    for f in fails:
        print("FAIL:", f)
    print("STATUS:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
