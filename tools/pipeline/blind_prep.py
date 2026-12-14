#!/usr/bin/env python3
"""Build a POV blind-test prompt (approved after Book 3: test both voices at Ch.1 and Ch.2, then after every 4th chapter).
Usage: BOOK=<slug> python tools/pipeline/blind_prep.py 1 2 [6 ...]  -> /tmp/wk/prompts/blind.txt  (+ answer key printed here, not in the file)
Takes ~450 words from the middle of each chapter, masks both leads' names, shuffles. Run it with a Sonnet call (not Haiku) when the
verdict matters: Haiku misread the quieter lead in Books 2 and 3. Pass if every excerpt is attributed correctly at confidence 4+;
a confidence of 3 or less on the same lead twice means rewrite that lead's beats block (voice markers) before the next chapter."""
import sys, os, re, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import B, CFG
names = sys.argv[1:]
if not names: sys.exit(__doc__)
ex = []
for n in names:
    f = 'epilogue' if n == 'epilogue' else 'ch%02d' % int(n)
    t = [l for l in open('%s/chapters/%s.md' % (B, f), encoding='utf-8').read().split('\n') if l.strip() and not l.startswith('#')]
    w = ' '.join(t).split(); mid = len(w) // 2
    s = ' '.join(w[mid - 225: mid + 225])
    for nm in (CFG['odd'], CFG['even']): s = re.sub(r'\b%s\b' % nm, '[NAME]', s)
    ex.append((n, s))
random.shuffle(ex)
card = lambda k: open('%s/voice-cards/%s.md' % (B, k), encoding='utf-8').read().split('## 3')[0][:1800]
head = ('Blind POV test. Two narrators alternate in this novel: A (%s voice card) and B (%s). Read each excerpt and say which narrator '
        'is speaking. Reply per excerpt in under 25 words: "E<k>: A or B, confidence 1-5, the phrase that decided it".\n\nVOICE A\n%s\n\nVOICE B\n%s\n\n'
        % (CFG['odd'], CFG['even'], card(CFG['cards'][0]), card(CFG['cards'][1])))
open('/tmp/wk/prompts/blind.txt', 'w').write(head + '\n'.join('=== E%d ===\n%s\n' % (i + 1, s) for i, (n, s) in enumerate(ex)))
print('wrote /tmp/wk/prompts/blind.txt; key: ' + ', '.join('E%d=ch%s (%s)' % (i + 1, n, 'A' if n != 'epilogue' and int(n) % 2 else 'B') for i, (n, _) in enumerate(ex)))
