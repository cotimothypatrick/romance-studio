#!/usr/bin/env python3
"""Zero-token Avoid-phrase check. Usage: BOOK=<slug> python tools/pipeline/avoid_check.py N [chapter.md]
Collects every quoted phrase on an '**Avoid phrases...:**' line (Part-wide, in the beats file's intro, plus the
chapter's own block in books/<slug>/beats/part*.md) and fails if the chapter contains one (case and curly
quotes ignored). The drafter runs it in its lint chain, so Avoid items are enforced, not just read."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import B
n = sys.argv[1]
ch = sys.argv[2] if len(sys.argv) > 2 else f"{B}/chapters/ch{int(n):02d}.md"
norm = lambda t: t.lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
phrases = []
for f in sorted(glob.glob(B + "/beats/part*.md")):
    t = open(f, encoding="utf-8").read()
    head, _, _ = t.partition("\n## Ch")
    blk = dict(re.findall(r"^## Ch\.?\s*(\d+|epilogue)\s*\n(.*?)(?=^## |\Z)", t, re.S | re.M | re.I)).get(str(int(n)) if n.isdigit() else n, "")
    for src in (head, blk):
        for line in re.findall(r"\*\*Avoid phrases[^\n]*", src):
            phrases += re.findall(r'"([^"]{4,})"', line)
phrases = sorted(set(norm(p).strip(" .,") for p in phrases))
lines = open(ch, encoding="utf-8").read().split("\n")
hits = [(i, p) for i, l in enumerate(lines, 1) for p in phrases if p in norm(l)]
for i, p in hits: print(f'AVOID line {i}: "{p}"')
print(f"AVOID CHECK {'FAIL' if hits else 'PASS'} ({len(phrases)} phrases)")
sys.exit(1 if hits else 0)
