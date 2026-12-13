#!/usr/bin/env python3
"""Zero-token prop-cap and voice check. Usage: BOOK=<slug> python tools/pipeline/check_props.py N|epilogue [chapter.md]
1. Prop caps: books/<slug>/props.txt lines 'word cap' (e.g. 'cufflinks 3'); fails if the chapter mentions a word
   more than cap times (chapter-level; the chapter log tracks book-wide caps).
2. Contractions in the other lead's speech (warning only, exit 0): in a chapter narrated by one lead, a quote tagged
   'he says' / 'Reed says' (Claire POV) is checked for contractions when the book's formal speaker has
   books/<slug>/formal.txt = 'name|tag-regex' (e.g. 'Reed|(?:he|Reed) (?:says|adds|asks)')."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import B
n = sys.argv[1]
ch = sys.argv[2] if len(sys.argv) > 2 else (f"{B}/chapters/epilogue.md" if n == "epilogue" else f"{B}/chapters/ch{int(n):02d}.md")
text = open(ch, encoding="utf-8").read()
low = text.lower()
fail = False
pf = B + "/props.txt"
if os.path.exists(pf):
    for line in open(pf, encoding="utf-8"):
        if line.strip() and not line.startswith("#"):
            w, cap = line.rsplit(None, 1)
            c = len(re.findall(r"\b" + re.escape(w.lower()) + r"\w*", low))
            print(f"PROP {w}: {c} (cap {cap})")
            if c > int(cap): fail = True; print(f"PROP FAIL: {w} {c} > {cap}")
ff = B + "/formal.txt"
if os.path.exists(ff):
    name, tag = open(ff, encoding="utf-8").read().strip().split("|", 1)
    for i, l in enumerate(text.split("\n"), 1):
        for q, t in re.findall(r'[“"]([^”"]+)[”"],?\s*((?:' + tag + r')[^.]*)', l):
            if re.search(r"\b\w+(n't|'re|'ll|'ve|'d|'m)\b|\b(it|that|there|he|she|what|who)'s\b", q, re.I):
                print(f"VOICE WARN line {i}: contraction in {name}'s speech: {q[:60]}")
print("PROPS CHECK " + ("FAIL" if fail else "PASS"))
sys.exit(1 if fail else 0)
