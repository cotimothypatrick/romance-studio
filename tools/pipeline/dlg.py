"""Dialogue share and length gate (zero tokens). Exit 1 if dialogue < 50% or words < 2800.
Usage: python dlg.py <chapter.md> [--min-dlg 50] [--min-words 2800]
Ch.1 (the level T's wife liked) is about 52%. Drafters run this between Write and reply."""
import re, sys
a = sys.argv[1:]
def opt(k, d):
    return float(a[a.index(k) + 1]) if k in a else d
t = open(a[0]).read()
w = len(t.split())
q = sum(len(m.split()) for m in re.findall(r'"([^"]*)"', t))
pct = 100 * q / max(w, 1)
print('words %d, dialogue %.0f%%' % (w, pct))
bad = []
if pct < opt('--min-dlg', 50): bad.append('dialogue under %d%%: turn narrated exchanges into spoken lines' % opt('--min-dlg', 50))
if w < opt('--min-words', 2800): bad.append('words under %d: extend scenes inside the same Write, no patch-extending' % opt('--min-words', 2800))
if bad:
    print('DLG FAIL: ' + '; '.join(bad)); sys.exit(1)
print('DLG PASS')
