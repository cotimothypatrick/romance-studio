#!/usr/bin/env python3
"""Batch the phone-skim check (approved by T after Part 3). Usage: python tools/pipeline/skim_batch.py 31 32 33 [epilogue]
After readability.py wrote /tmp/wk/skim/chNN.txt for each chapter, this joins the pages into /tmp/wk/skim/batch.txt and
writes /tmp/wk/prompts/skimbatch.txt: ONE phone-skimmer call per Part (about 35k tokens) instead of one per chapter."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import CFG
names = sys.argv[1:]
if not names: sys.exit(__doc__)
parts = []
for n in names:
    f = "/tmp/wk/skim/%s.txt" % (n if n == "epilogue" else "ch%02d" % int(n))
    parts.append("=== PAGE: %s ===\n%s\n" % (n, open(f, encoding="utf-8").read().strip()))
open("/tmp/wk/skim/batch.txt", "w", encoding="utf-8").write("\n".join(parts))
base = open("/tmp/wk/skim_prompt.txt", encoding="utf-8").read().split("\n")[0].replace("{GLOSSFOR}", CFG["gloss_for"]).replace("{SKIM_STORY}", CFG.get("skim_story", ""))
base = base.replace("Read /tmp/wk/skim/ch{NN}.txt (one page from Chapter {N}).", "Read /tmp/wk/skim/batch.txt (%d pages, one per chapter)." % len(names))
tail = base.split("Reply in under 70 words, exactly:")[0]
open("/tmp/wk/prompts/skimbatch.txt", "w", encoding="utf-8").write(
    tail + "For EACH page, reply in under 40 words, exactly:\nPAGE: <name>\nGIST: <one sentence>\nLOST: <items or none>\nSCORE: <1-5>\n")
print("wrote /tmp/wk/skim/batch.txt and /tmp/wk/prompts/skimbatch.txt for", names)
