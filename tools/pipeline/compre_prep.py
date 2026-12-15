#!/usr/bin/env python3
"""Whole-chapter comprehension check (approved Dec 2026 after reader notes on In Good Standing Ch.1-2).
Usage: BOOK=<slug> python tools/pipeline/compre_prep.py 1 2 [N ...]  -> /tmp/wk/prompts/compre.txt (+ copies in /tmp/wk/compre-chNN.md)
Run it with ONE phone-skimmer (Haiku) call after Ch.1-2 and at every Part end, on the chapters just drafted (about 25k tokens for two).
Pass: every scene has a stated reason, what the main place/thing is is clear, every first-mentioned person has a role,
no 'UNCLEAR', no passage where the speaker or addressee was confusing, SCORE 4+. Anything else: fix the beats (Why here / Reader gets)
and redraft the scene; do not patch prose."""
import sys, os, re, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import B, CFG
names = sys.argv[1:]
if not names: sys.exit(__doc__)
scenes = 0
for n in names:
    f = 'ch%02d' % int(n)
    shutil.copy('%s/chapters/%s.md' % (B, f), '/tmp/wk/compre-%s.md' % f)
    scenes += len(re.findall(r'^---\s*$', open('%s/chapters/%s.md' % (B, f)).read(), re.M)) + 1
files = ' and '.join('/tmp/wk/compre-ch%02d.md' % int(n) for n in names)
open('/tmp/wk/prompts/compre.txt', 'w').write(
f"""Read {files} (whole chapters of a romance novel). You are a reader on a phone with no background in {CFG['gloss_for']}, reading half-attentively. Answer in under 200 words, exactly:
1. WHAT IS THE MAIN PLACE, BUSINESS OR THING THE STORY IS ABOUT, AND WHAT DOES IT DO: one line (or UNCLEAR)
2. WHAT IS AT STAKE AND WHO WANTS WHAT: one line (or UNCLEAR)
3. WHY did the narrator go to each place: one line per scene ({scenes} scenes), or UNCLEAR for any where the reason was never said
4. For every person introduced, how they relate to the narrator: list any you could not place (or none)
5. SCENE CHANGES: list any point where you did not realise the place or time had changed
6. SPEAKER: list any passage where you could not tell who was speaking, or that someone was thinking or talking to themselves rather than to another person
7. Sentences or terms you had to reread (max 6, quote them)
8. SCORE ease of reading 1-5
""")
print('wrote /tmp/wk/prompts/compre.txt for', names, '(%d scenes)' % scenes)
