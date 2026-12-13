#!/usr/bin/env python3
"""Zero-token repetition and readability scan for a book in progress.

Run after every locked chapter (it reads all chapters so far):

    python tools/scan_repeats.py books/<slug>/chapters [--upto 12] [--watch walls,priced,position]

Reports, without any model call:
  1. REPEATS: 3-6 word phrases that recur across chapters (default: in 4+ chapters).
     Catches signature beats going stale ("prices her", "good at waiting") long before
     a reader notices. Fix the next chapters' beats, not the old prose.
  2. LOAD: per-chapter technical load = glossary-term hits + number tokens per 1,000 words.
     Flags chapters over the caps (defaults are set from The Watchmaker's Wager, whose
     reader found Ch.1, 3, 8 and 22 hard going; see studio/reference/lessons-learned.md §6).
  3. WATCH: book-wide counts for words you name (e.g. a narrator's metaphor domain).

Exit code 1 only when a chapter is over the LOAD cap (a gate). REPEATS and WATCH are
a report: some hits are ordinary phrasing ("want to know"); the checker reads the list,
picks the real tics ("through his nose", "looks at me for a long") and adds them to the
next chapters' Avoid lists. Run on this book, it lists both of those by Ch.12-15.
"""
import argparse
import glob
import os
import re
import sys
from collections import defaultdict

try:
    import yaml  # type: ignore
except ImportError:  # glossary load is optional
    yaml = None

STOP = set(
    "a an the and or but of to in on at by for with from as is are was were be been it its "
    "i me my we our you your he him his she her they them their this that these those there "
    "here not no do does did have has had so if then than just what who how when where which "
    "up out down over into one all can could would will should".split()
)
NUMBER = re.compile(
    r"\b\d[\d.,:]*\b|\b(?:hundredths?|thousandths?|tenths?|percent|millimet(?:er|re)s?|mm|CHF)\b",
    re.I,
)
WORD = re.compile(r"[A-Za-zÀ-ÿ']+")


def chapter_files(d, upto):
    files = sorted(glob.glob(os.path.join(d, "ch[0-9][0-9].md")))
    if upto:
        files = [f for f in files if int(re.search(r"ch(\d+)", f).group(1)) <= upto]
    ep = os.path.join(d, "epilogue.md")
    if not upto and os.path.exists(ep):
        files.append(ep)
    return files


def label(path):
    m = re.search(r"ch(\d+)", os.path.basename(path))
    return f"Ch.{int(m.group(1))}" if m else "Ep"


def glossary_patterns(path):
    if not (yaml and path and os.path.exists(path)):
        return []
    data = yaml.safe_load(open(path, encoding="utf-8")) or {}
    pats = []
    for section in ("craft_terms", "foreign_phrases"):
        for entry in (data.get(section) or {}).values():
            if isinstance(entry, dict) and entry.get("match"):
                try:
                    pats.append(re.compile(entry["match"]))
                except re.error:
                    pass
    return pats


def body(text):
    return "\n".join(l for l in text.splitlines() if not l.startswith("#"))


COMMON = set("""about above after again against almost already always another anything around because before behind being below between could doing during either enough every everyone everything first happen having itself looks maybe might never nobody nothing other people please really right second should since small something still stand stops takes thing things think those three through today together toward under until using where while whole without would wrong years""".split())


def cross_book(opening, top, book="", fail=False, cap=4):
    """Zero-token tic finder: lowercase words (5+ letters) used 3+ times in one book's opening chapters
    that also do so in at least one other book. Catches motifs that carry from book to book (e.g. radiators)."""
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "books")
    per = {}
    for d in sorted(glob.glob(os.path.join(root, "*", "chapters"))):
        slug = os.path.basename(os.path.dirname(d))
        fs = sorted(glob.glob(os.path.join(d, "ch*.md")))[:opening]
        if not fs:
            continue
        cnt = defaultdict(int)
        for f in fs:
            for w in re.findall(r"\b[a-z][a-z'-]{4,}\b", body(open(f, encoding="utf-8").read())):
                if w not in STOP and w not in COMMON and "'" not in w:
                    cnt[w] += 1
        per[slug] = cnt
    if len(per) < 2:
        print("need at least two books with drafted chapters")
        return 0
    words = defaultdict(dict)
    for slug, cnt in per.items():
        for w, n in cnt.items():
            if n >= 3:
                words[w][slug] = n
    rows = [(w, d) for w, d in words.items() if len(d) >= 2]
    rows.sort(key=lambda r: -sum(r[1].values()))
    if book or fail:
        # Image gate (approved after Book 3): any concrete object word, not just radiators. Words T has judged fine
        # (settings, universal objects) live in studio/cross_book_ok.txt; verbs, adverbs and abstract words are skipped.
        okf = os.path.join(root, "..", "studio", "cross_book_ok.txt")
        ok = {l.split("#")[0].strip().lower() for l in open(okf, encoding="utf-8")} if os.path.exists(okf) else set()
        skip = re.compile(r"(ing|ly|ed|ness|ment|tion|ous|ful|self)$")
        rows = [(w, d) for w, d in rows if w not in ok and not skip.search(w)
                and (not book or d.get(book, 0) >= cap)]
        if book:
            print(f"IMAGE GATE for {book}: words used {cap}+ times in its first {opening} chapters and 3+ times in an earlier book's opening")

    print(f"CROSS-BOOK MOTIFS (3+ uses in the first {opening} chapters of 2+ books; judge each: setting words are fine, a repeated image is a tic)")
    for w, d in rows[:top]:
        print(f"  {w:14s} " + "  ".join(f"{s}:{n}" for s, n in sorted(d.items())))
    if fail and rows:
        print(f"IMAGE GATE FAIL: {len(rows)} word(s). Vary the image in the next chapters' beats, or add the word to studio/cross_book_ok.txt if it is just setting.")
        return 1
    if fail:
        print("IMAGE GATE PASS")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chapters_dir", nargs="?", default="")
    ap.add_argument("--cross-book", action="store_true", help="report motif words that recur in the opening chapters of 2+ books (no chapters_dir needed)")
    ap.add_argument("--opening", type=int, default=5, help="how many opening chapters per book for --cross-book")
    ap.add_argument("--book", default="", help="with --cross-book: only words this book overuses (use at the Ch.2 pilot, with --opening 2)")
    ap.add_argument("--fail", action="store_true", help="with --cross-book: exit 1 on any word not in studio/cross_book_ok.txt")
    ap.add_argument("--upto", type=int, default=0)
    ap.add_argument("--glossary", default="studio/glossary.yaml")
    ap.add_argument("--min-chapters", type=int, default=4, help="report phrases in this many chapters")
    ap.add_argument("--flag-chapters", type=int, default=6, help="mark phrases in this many chapters")
    ap.add_argument("--max-load", type=float, default=14.0, help="glossary+number hits per 1k words")
    ap.add_argument("--watch", default="", help="comma-separated words to count book-wide")
    ap.add_argument("--top", type=int, default=25)
    a = ap.parse_args()

    if a.cross_book:
        sys.exit(cross_book(a.opening, a.top, a.book, a.fail))
    files = chapter_files(a.chapters_dir, a.upto)
    if not files:
        sys.exit("no chapters found")
    gloss = glossary_patterns(a.glossary)
    seen = defaultdict(set)
    failed = False

    print("LOAD (glossary terms + numbers per 1,000 words)")
    for f in files:
        text = body(open(f, encoding="utf-8").read())
        words = WORD.findall(text)
        n = max(len(words), 1)
        g = sum(len(p.findall(text)) for p in gloss)
        nums = len(NUMBER.findall(text))
        load = (g + nums) * 1000 / n
        flag = "  <-- OVER" if load > a.max_load else ""
        failed |= bool(flag)
        print(f"  {label(f):6s} {n:5d} words  terms {g:3d}  numbers {nums:3d}  load {load:5.1f}{flag}")
        toks = [w.lower() for w in words]
        for k in range(3, 7):
            for i in range(len(toks) - k + 1):
                gram = toks[i : i + k]
                if gram[0] in STOP or gram[-1] in STOP:
                    continue
                if sum(w not in STOP for w in gram) < 2:
                    continue
                seen[" ".join(gram)].add(label(f))

    hits = [(p, c) for p, c in seen.items() if len(c) >= a.min_chapters]
    # drop phrases contained in a longer phrase with the same chapter set
    hits.sort(key=lambda x: (-len(x[1]), -len(x[0])))
    kept = []
    for p, c in hits:
        if any(p in q and c == d for q, d in kept):
            continue
        kept.append((p, c))
    print(f"\nREPEATS (phrases in {a.min_chapters}+ chapters)")
    for p, c in kept[: a.top]:
        flag = "  <-- TRIM?" if len(c) >= a.flag_chapters else ""
        order = sorted(c, key=lambda s: (s == "Ep", int(s[3:]) if s != "Ep" else 0))
        print(f"  {len(c):2d}x  \"{p}\"  ({', '.join(order)}){flag}")

    if a.watch:
        print("\nWATCH (book-wide counts)")
        alltext = " ".join(body(open(f, encoding="utf-8").read()).lower() for f in files)
        for w in [w.strip().lower() for w in a.watch.split(",") if w.strip()]:
            print(f"  {w:14s} {len(re.findall(r'\b' + re.escape(w) + r'\w*', alltext))}")

    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
