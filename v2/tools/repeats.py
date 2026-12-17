#!/usr/bin/env python3
"""Zero-token checks against copied spec text and book-wide repeated phrases.

copied():      word runs (6+ words) a chapter shares with a spec file or an earlier chapter.
near_copied(): the same, with one word swapped or the words reordered.
overused(): phrases (4+ words) that appear in 3 or more chapters of the book so far.

Both ignore runs made only of common words, so ordinary English ("I don't want to")
is never flagged. Used by book.py; can also be run by hand:
    python v2/tools/repeats.py <book dir>
"""

import os
import re
import sys
from collections import defaultdict

COPY_N = 6          # words in a row shared with a spec file
REPEAT_N = 4        # words in a phrase counted across chapters
REPEAT_CHAPTERS = 3  # chapters a phrase must appear in to count as overused
MAX_LIST = 40

STOP = set("""
a about above after again against all am an and any are as at be because been before being below
between both but by can could did do does doing down during each few for from further had has have
having he her here hers herself him himself his how i if in into is it its itself just me more most
my myself no nor not now of off on once only or other our ours ourselves out over own same she should
so some such than that the their theirs them themselves then there these they this those through to
too under until up very was we were what when where which while who whom why will with would you your
yours yourself yourselves don't doesn't didn't isn't wasn't aren't weren't won't wouldn't can't couldn't
i'm i've i'll i'd you're you've you'll you'd he's she's it's we're we've they're they've that's there's
what's let's get got go goes going went say says said tell tells told know knows knew think thinks
thought want wants like one two back still yes yeah okay ok oh well just really something nothing
""".split())

WORD = re.compile(r"[^\W_]+(?:['’][^\W_]+)?")


def words(text):
    return [w.replace("’", "'") for w in WORD.findall(text.lower())]


def grams(ws, n):
    return [tuple(ws[i:i + n]) for i in range(len(ws) - n + 1)]


def contentful(g, need):
    return sum(1 for w in g if w not in STOP and not w.isdigit()) >= need


def _merge(hits, n):
    """Join overlapping n-gram hits (by start index) into longer runs of words."""
    runs, cur = [], None
    for i in sorted(hits):
        if cur and i <= cur[1]:
            cur[1] = i + n
        else:
            if cur:
                runs.append(tuple(cur))
            cur = [i, i + n]
    if cur:
        runs.append(tuple(cur))
    return runs


QUOTED = re.compile(r'"[^"\n]*"|“[^”\n]*”')


def strip_quotes(text):
    """Remove quoted lines: a line the outline or story file plans in quotes may be used as written."""
    return QUOTED.sub(" | ", text)


def names_in(*texts):
    """Lowercased capitalised words that are not sentence openers: character, place and company names."""
    found = set()
    for t in texts:
        found |= {w.lower() for w in re.findall(r"(?<![.!?:#\-]\s)(?<!^)\b[A-Z][\w'’-]{2,}", t, re.M)}
    return found - STOP


def copied(chapter, sources, n=COPY_N, ignore=(), need=2):
    """sources: {name: text}. Returns [(source name, phrase)] for runs of n+ words shared with a source.
    `ignore` is a set of lowercase words (character and place names) that do not count as content."""
    ws = words(chapter)
    out = []
    for name, text in sources.items():
        src = set(grams(words(text), n))
        hits = [i for i, g in enumerate(grams(ws, n))
                if g in src and contentful([w for w in g if w not in ignore], need)]
        for a, b in _merge(hits, n):
            out.append((name, " ".join(ws[a:b])))
    return out


def _keys(g):
    """Ways two 6-word runs count as near-copies: the same words in any order, or 5 of the 6 in the same order."""
    yield ("set",) + tuple(sorted(g))
    for i in range(len(g)):
        yield ("drop", i) + g[:i] + g[i + 1:]


def near_copied(chapter, sources, n=COPY_N, ignore=(), skip=()):
    """Like copied(), but also catches a word swapped or the words reordered. Needs 3 content words
    (names don't count), so ordinary English is not flagged. `skip` holds phrases already reported."""
    ws = words(chapter)
    out = []
    for name, text in sources.items():
        idx = set()
        for g in grams(words(text), n):
            if contentful([w for w in g if w not in ignore], 3):
                idx.update(_keys(g))
        hits = [i for i, g in enumerate(grams(ws, n))
                if contentful([w for w in g if w not in ignore], 3) and any(k in idx for k in _keys(g))]
        for a, b in _merge(hits, n):
            phrase = " ".join(ws[a:b])
            if not any(phrase in s or s in phrase for s in skip):
                out.append((name, phrase))
    return out


def overused(chapters, n=REPEAT_N, min_chapters=REPEAT_CHAPTERS, ignore=(), limit=MAX_LIST):
    """chapters: {key: text}. Returns [(phrase, number of chapters)] most widespread first."""
    seen = defaultdict(set)
    for key, text in chapters.items():
        for g in set(grams(words(text), n)):
            if contentful([w for w in g if w not in ignore], 2):
                seen[g].add(key)
    hits = {g: len(k) for g, k in seen.items() if len(k) >= min_chapters}
    # drop a phrase that is only part of a longer listed phrase with the same spread
    phrases = sorted(hits.items(), key=lambda x: (-x[1], x[0]))
    out = []
    for g, c in phrases:
        s = " ".join(g)
        if any(s in o and c == oc for o, oc in out):
            continue
        out.append((s, c))
    return out[:limit]


def in_chapter(chapter, phrases):
    """The listed phrases that occur in this chapter."""
    t = " " + " ".join(words(chapter)) + " "
    return [p for p, _ in phrases if f" {p} " in t]


if __name__ == "__main__":
    d = sys.argv[1]
    chd = os.path.join(d, "chapters")
    chs = {f: open(os.path.join(chd, f), encoding="utf-8").read() for f in sorted(os.listdir(chd)) if f.endswith(".md")}
    for p, c in overused(chs):
        print(f"{c} chapters: {p}")
