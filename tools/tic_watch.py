#!/usr/bin/env python3
"""Zero-token tic watch: find NEW recurring phrases, within the book and across books, that the ban list does not cover yet.

Run every 4 chapters (with the voice test), after the chapter's own lock:

    python tools/tic_watch.py books/<slug>/chapters            # report
    python tools/tic_watch.py books/<slug>/chapters --upto 12  # only chapters 1-12

Reports (no model call):
  1. WITHIN-BOOK: 3-5 word phrases in 3+ chapters of this book that no ban/cap pattern already covers.
  2. ACROSS BOOKS: 4-5 word phrases found in 2+ books (this one included); a phrase the studio's models reuse book after book.
  3. CAPS IN USE: how many of each capped phrase this book has used so far, against its cap.
Many hits are ordinary English ("at the end of"): read the list and pick the real tics. Nothing is added automatically.
Additions need T's yes. After it, one command appends an entry to studio/new-book/bans.yaml:

    python tools/tic_watch.py --add cap  <id> '<regex>' [--chapter 1 --book 2]
    python tools/tic_watch.py --add hard <id> '<regex>'

From then on build_packet.py puts it in the next drafting packets (add a line to `packet_never` too) and lint_prose.py --bans enforces it.
"""
import argparse
import glob
import os
import re
import sys
from collections import defaultdict

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANS = os.path.join(ROOT, "studio", "new-book", "bans.yaml")
STOP = set("a an the and or but of to in on at by for with from as is are was were be been it its i me my we our you your he him his she her they them their this that these those there here not no do does did have has had so if then than just what who how when where which up out down over into one all can could would will should".split())


def body(text):
    return "\n".join(l for l in text.splitlines() if not l.startswith("#"))


def chapters(d, upto=0):
    fs = sorted(glob.glob(os.path.join(d, "ch[0-9][0-9].md")))
    if upto:
        fs = [f for f in fs if int(re.search(r"ch(\d+)", f).group(1)) <= upto]
    return fs


def grams(text, lo, hi):
    toks = re.findall(r"[a-z][a-z'’-]*", text.lower())
    out = set()
    for k in range(lo, hi + 1):
        for i in range(len(toks) - k + 1):
            g = toks[i:i + k]
            if g[0] in STOP or g[-1] in STOP or sum(w not in STOP for w in g) < 2:
                continue
            out.add(" ".join(g))
    return out


def load():
    d = yaml.safe_load(open(BANS, encoding="utf-8"))
    pats = [re.compile(e["pattern"], re.I) for e in (d.get("hard") or []) + (d.get("caps") or [])]
    return d, pats


def report(cdir, upto, min_ch):
    d, pats = load()
    known = lambda p: any(x.search(p) for x in pats)
    files = chapters(cdir, upto)
    if not files:
        sys.exit("no chapters found")
    slug = os.path.basename(os.path.dirname(os.path.abspath(cdir)))
    texts = {f: body(open(f, encoding="utf-8").read()) for f in files}
    seen = defaultdict(set)
    for f, t in texts.items():
        for g in grams(t, 3, 5):
            seen[g].add(int(re.search(r"ch(\d+)", f).group(1)))
    rows = [(g, c) for g, c in seen.items() if len(c) >= min_ch and not known(g)]
    rows.sort(key=lambda r: (-len(r[1]), -len(r[0])))
    kept = []
    for g, c in rows:
        if any(g in q and c == dd for q, dd in kept):
            continue
        kept.append((g, c))
    print(f"WITHIN-BOOK ({slug}, {len(files)} chapters): phrases in {min_ch}+ chapters not on the ban list")
    for g, c in kept[:25]:
        print(f"  {len(c):2d}x  \"{g}\"  (Ch.{', '.join(map(str, sorted(c)))})")

    # across books
    bookgrams = {}
    for bd in sorted(glob.glob(os.path.join(ROOT, "books", "*", "chapters"))):
        b = os.path.basename(os.path.dirname(bd))
        fs = chapters(bd, upto if os.path.abspath(bd) == os.path.abspath(cdir) else 0)
        if not fs:
            continue
        cnt = defaultdict(int)
        for f in fs:
            for g in grams(body(open(f, encoding="utf-8").read()), 4, 5):
                cnt[g] += 1
        bookgrams[b] = cnt
    if len(bookgrams) >= 2:
        allg = defaultdict(dict)
        for b, cnt in bookgrams.items():
            for g, n in cnt.items():
                if n >= 2:
                    allg[g][b] = n
        cross = [(g, v) for g, v in allg.items() if len(v) >= 2 and not known(g)]
        cross.sort(key=lambda r: (-len(r[1]), -sum(r[1].values()), -len(r[0])))
        out = []
        for g, v in cross:
            if any(g in q for q, _ in out):
                continue
            out.append((g, v))
        print(f"\nACROSS BOOKS (4-5 word phrases used 2+ times in each of 2+ books; {', '.join(bookgrams)})")
        for g, v in out[:25]:
            print(f"  \"{g}\"  " + "  ".join(f"{b}:{n}" for b, n in sorted(v.items())))
    else:
        print("\nACROSS BOOKS: needs two books with drafted chapters")

    # caps in use
    alltext = "\n".join(texts.values())
    print("\nCAPS IN USE (this book so far; book cap in brackets)")
    any_ = False
    for e in d.get("caps") or []:
        n = len(re.findall(e["pattern"], alltext, re.I))
        if n:
            any_ = True
            print(f"  {e['id']:20s} {n} [{e['book']}]" + ("  <-- OVER" if n > e["book"] else ""))
    if not any_:
        print("  none used")
    print("\nNext: pick the real tics, ask T, then `python tools/tic_watch.py --add cap|hard <id> '<regex>'`.")
    return 0


def add(kind, tid, pattern, ch, bk):
    re.compile(pattern)
    text = open(BANS, encoding="utf-8").read()
    if f"id: {tid}," in text:
        sys.exit(f"id {tid} already exists")
    if kind == "cap":
        line = f"  - {{id: {tid}, chapter: {ch}, book: {bk}, pattern: '{pattern}'}}\n"
        marker = "\n# ---- SPECIAL"
    else:
        line = f"  - {{id: {tid}, pattern: '{pattern}'}}\n"
        marker = "\n# ---- CAPS"
    i = text.index(marker)
    text = text[:i].rstrip("\n") + "\n" + line + text[i:]
    open(BANS, "w", encoding="utf-8").write(text)
    yaml.safe_load(text)
    print(f"added {kind} {tid}; also add it to `packet_never` in bans.yaml so drafters are told up front")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chapters_dir", nargs="?", default="")
    ap.add_argument("--upto", type=int, default=0)
    ap.add_argument("--min-chapters", type=int, default=3)
    ap.add_argument("--add", nargs=3, metavar=("KIND", "ID", "REGEX"), help="append an approved ban: cap|hard id regex")
    ap.add_argument("--chapter", type=int, default=1)
    ap.add_argument("--book", type=int, default=2)
    a = ap.parse_args()
    if a.add:
        if a.add[0] not in ("cap", "hard"):
            sys.exit("KIND must be cap or hard")
        return add(a.add[0], a.add[1], a.add[2], a.chapter, a.book)
    if not a.chapters_dir:
        ap.error("chapters_dir required")
    return report(a.chapters_dir, a.upto, a.min_chapters)


if __name__ == "__main__":
    sys.exit(main())
