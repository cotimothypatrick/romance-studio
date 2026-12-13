#!/usr/bin/env python3
"""Zero-token continuity facts check: banned words, clock times, distances.
Usage: BOOK=<slug> python tools/pipeline/check_continuity.py books/<slug>/chapters/chNN.md
Reads books/<slug>/continuity.yaml:
  banned: [radiator, boiler]            # whole words, any case; one hit fails
  facts:                                # a line matching `when` may only carry times/distances in `allow`
    - {name: warren_lock, when: 'lock', allow_times: ['9:52'], allow_dist: []}
  distances: {hamptons_drive: {when: 'Hamptons', allow: ['two hours', '2 hours']}}   # same idea, per place
Also checks, per scene (split on --- or * * *): clock times must not run backwards.
Prints a FACTS list (times and distances in order) the checker reads instead of re-deriving. Exit 1 on FAIL."""
import re, sys, os, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from books import B
p = sys.argv[1]
cfg = {}
cf = B + '/continuity.yaml'
if os.path.exists(cf): cfg = yaml.safe_load(open(cf)) or {}
lines = open(p, encoding='utf-8').read().split('\n')
NUM = r'(?:\d+|a|an|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|thirty|forty|half an?|a couple of)'
TIME = re.compile(r'\b(\d{1,2}):(\d{2})\s*([ap])\.?m\.?|\b(\d{1,2})\s*([ap])\.?m\.?\b|\b(\d{1,2}) o\'clock', re.I)
DIST = re.compile(r'\b(' + NUM + r'(?:\s+and a half)?)\s+(minutes?|miles?|blocks?|hours?|floors?|feet|yards?)\b', re.I)
fails, facts = [], []
def mins(m):
    if m.group(1): h, mi, ap = int(m.group(1)), int(m.group(2)), m.group(3).lower()
    elif m.group(4): h, mi, ap = int(m.group(4)), 0, m.group(5).lower()
    else: return None
    h = h % 12 + (12 if ap == 'p' else 0)
    return h * 60 + mi
for w in cfg.get('banned', []):
    for i, l in enumerate(lines, 1):
        if re.search(r'\b%s\w*\b' % re.escape(w), l, re.I): fails.append('banned word "%s" line %d' % (w, i))
last = None
for i, l in enumerate(lines, 1):
    if re.match(r'^\s*(---+|\* \* \*|\*\*\*)\s*$', l): last = None
    for m in TIME.finditer(l):
        t = m.group(0); v = mins(m)
        facts.append('L%d time %s' % (i, t))
        if v is not None:
            if last is not None and v < last[0] and last[0] - v < 600: fails.append('clock runs backwards line %d: %s after %s (line %d)' % (i, t, last[1], last[2]))
            last = (v, t, i)
    for m in DIST.finditer(l): facts.append('L%d dist %s' % (i, m.group(0)))
    for f in (cfg.get('facts') or []) + [dict(name=k, when=v['when'], allow_dist=v.get('allow', []), allow_times=None) for k, v in (cfg.get('distances') or {}).items()]:
        if re.search(f['when'], l, re.I):
            for m in TIME.finditer(l):
                if f.get('allow_times') is not None and not any(a in m.group(0) for a in f['allow_times']): fails.append('fact %s line %d: time %s not in %s' % (f['name'], i, m.group(0), f['allow_times']))
            for m in DIST.finditer(l):
                if f.get('allow_dist') is not None and f.get('allow_dist') != [] and m.group(0).lower() not in [a.lower() for a in f['allow_dist']]: fails.append('fact %s line %d: "%s" not in %s' % (f['name'], i, m.group(0), f['allow_dist']))
print('FACTS: ' + ('; '.join(facts) or 'none'))
for f in fails: print('FAIL: ' + f)
print('CONTINUITY ' + ('FAIL' if fails else 'PASS')); sys.exit(1 if fails else 0)
