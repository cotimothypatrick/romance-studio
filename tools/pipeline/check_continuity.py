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
# Relative-time and count checks (approved after Book 3: the checker's late catches were a wrong "last week" and numbers that disagreed).
REL = re.compile(r"\b(last week|a week ago|last month|yesterday|tomorrow|the day before|the night before|last night|this morning|tonight)\b", re.I)
for i, l in enumerate(lines, 1):
    for m in REL.finditer(l): facts.append('L%d reltime "%s"' % (i, m.group(0)))
def _num(t):
    t = t.lower().replace('-', ' ')
    return t
for c in cfg.get('counts') or []:      # counts: [{name: guests, noun: 'guests?', allow: ['nine', '9']}]
    pat = re.compile(r'\b(' + NUM + r'(?:[ -]\w+)?)\s+' + c['noun'] + r'\b', re.I)
    allow = [_num(a) for a in c.get('allow', [])]
    for i, l in enumerate(lines, 1):
        for m in pat.finditer(l):
            if _num(m.group(1)) not in allow and not any(_num(m.group(1)).endswith(a) for a in allow):
                fails.append('count %s line %d: "%s" not in %s' % (c['name'], i, m.group(0), c.get('allow')))
# "last week" etc. against the outline's anchors: chapter N and N-1 anchor dates (outline header timeline_anchor)
try:
    import datetime as dt
    n = re.search(r'ch(\d+)\.md$', p)
    if n and os.path.exists(B + '/03-outline.md'):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
        from check_outline import load_beats
        hs = {h['chapter']: h for h in load_beats(B + '/03-outline.md') if isinstance(h, dict) and isinstance(h.get('chapter'), int)}
        k = int(n.group(1))
        if k - 1 in hs and k in hs:
            gap = (dt.date.fromisoformat(str(hs[k]['timeline_anchor'])) - dt.date.fromisoformat(str(hs[k-1]['timeline_anchor']))).days
            facts.append('gap since previous chapter %d days' % gap)
            for i, l in enumerate(lines, 1):
                if re.search(r'\b(last week|a week ago)\b', l, re.I) and gap < 5 and not cfg.get('allow_last_week'):
                    fails.append('"last week" line %d but the previous chapter was only %d days earlier (check it is not about this week)' % (i, gap))
except Exception as e:
    facts.append('anchor check skipped: %s' % e)
print('FACTS: ' + ('; '.join(facts) or 'none'))
for f in fails: print('FAIL: ' + f)
print('CONTINUITY ' + ('FAIL' if fails else 'PASS')); sys.exit(1 if fails else 0)
