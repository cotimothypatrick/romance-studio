#!/usr/bin/env python3
"""Zero-token knowledge gate: nobody uses a fact before they could know it, and every later learner has a scene.

    python tools/check_knowledge.py <slug> --ledger        # outline-time: every entry has `via` for later learners
    python tools/check_knowledge.py <slug> [N ...]         # drafted chapters (default: all): `tell` regex vs the from-chapters

Reads `knowledge_ledger` of the book block in universe/canon.yaml. Entry shape (existing keys keep working):

    - fact: "Dr. Imboden cuts the ring"
      henri_from: Ch.18                    # <name>_from or <name>_knows_from: first chapter that person knows it
      olivier_from: Ch.22
      via: {olivier: "Ch.22 Lukas's call log shows the Basel booking"}   # how each LATER learner finds out (text or {name: text})
      tell: 'Imboden|Basel (?:lab|metallurgist)'                           # regex that only appears when the fact is used

Book 1's audit: Olivier called a Basel metallurgist nobody had told him about; Henri knew a hidden bank letter; Delacroix knew a secret
romance. All three were author-level facts leaking into characters.

--ledger  FAIL  entry without a fact; a learner whose from-chapter is later than the first knower's but has no `via` text;
                a `via` that names a chapter later than that learner's from-chapter.
          WARN  entry with no `tell` (the chapter scan cannot guard it).
chapters  FAIL  a `tell` matches in a chapter earlier than the earliest `_from`.
          WARN  a `tell` matches in a chapter whose narrator learns it later (narration may not use it).
Exit 1 on FAIL."""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def first_ch(v):
    m = re.search(r"(\d+)", str(v))
    return int(m.group(1)) if m else None


def learners(entry):
    out = {}
    for k, v in entry.items():
        m = re.fullmatch(r"(.+?)(?:_knows)?_from", k)
        if m and first_ch(v) is not None:
            out[m.group(1)] = first_ch(v)
    return out


def via_for(entry, who):
    v = entry.get("via")
    if isinstance(v, dict):
        return next((str(x) for k, x in v.items() if str(k).lower() == who.lower()), "")
    return str(v or "")


def load(slug):
    canon = yaml.safe_load((ROOT / "universe/canon.yaml").read_text(encoding="utf-8"))
    book = canon.get(slug.replace("-", "_")) or {}
    return book, book.get("knowledge_ledger") or []


def check_ledger(entries):
    fails, warns = [], []
    for i, e in enumerate(entries, 1):
        name = str(e.get("fact") or "")[:50]
        if not e.get("fact"):
            fails.append(f"ledger entry {i}: no `fact`")
            continue
        ls = learners(e)
        if not ls:
            fails.append(f"'{name}': no <name>_from chapters")
            continue
        low = min(ls.values())
        for who, ch in ls.items():
            if ch > low:
                text = via_for(e, who)
                if not text:
                    fails.append(f"'{name}': {who} learns it in Ch.{ch} but there is no `via` (how? which scene?)")
                else:
                    vc = first_ch(text)
                    if vc is not None and vc > ch:
                        fails.append(f"'{name}': {who}'s `via` points to Ch.{vc}, after they already know it (Ch.{ch})")
        if not e.get("tell"):
            warns.append(f"'{name}': no `tell` regex, so drafted chapters cannot be scanned for it")
    return fails, warns


def check_chapters(slug, book, entries, only):
    fails, warns = [], []
    chdir = ROOT / "books" / slug / "chapters"
    narr = book.get("narrators") or {}
    for p in sorted(chdir.glob("ch[0-9][0-9].md")):
        n = int(p.stem[2:])
        if only and n not in only:
            continue
        text = p.read_text(encoding="utf-8")
        pov = (narr.get("odd") if n % 2 else narr.get("even")) or ""
        for e in entries:
            if not e.get("tell"):
                continue
            ls = learners(e)
            if not ls:
                continue
            m = re.search(e["tell"], text, re.I)
            if not m:
                continue
            low = min(ls.values())
            name = str(e.get("fact"))[:50]
            if n < low:
                fails.append(f"Ch.{n}: '{m.group(0)[:30]}' used before anyone knows it (earliest Ch.{low}): {name}")
            else:
                mine = next((c for w, c in ls.items() if pov and w.lower().startswith(pov.lower())), None)
                if mine is not None and n < mine:
                    warns.append(f"Ch.{n}: narrator {pov} learns '{name}' only in Ch.{mine}; check the mention is not narration")
    return fails, warns


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    slug = args[0]
    book, entries = load(slug)
    if not entries:
        print(f"FAIL: no knowledge_ledger for {slug} in universe/canon.yaml\nSTATUS: FAIL")
        return 1
    if "--ledger" in sys.argv:
        fails, warns = check_ledger(entries)
    else:
        fails, warns = check_chapters(slug, book, entries, {int(x) for x in args[1:]})
    for w in warns:
        print("WARN:", w)
    for f in fails:
        print("FAIL:", f)
    print("STATUS:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
