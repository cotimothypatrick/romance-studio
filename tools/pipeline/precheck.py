#!/usr/bin/env python3
"""Run every zero-token check once and write their output where the checker reads it (approved after Book 3).
Usage: BOOK=<slug> python tools/pipeline/precheck.py N|epilogue
Writes /tmp/wk/prompts/precheckNN.txt: check_continuity.py (facts, banned words, clock times, relative-time and count checks),
check_props.py (prop caps, contractions in the formal lead's speech) and dlg.py. The checker reads this file and only judges,
instead of running the scripts itself (about 10k fewer checker tokens; its late catches were exactly these)."""
import subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
n = sys.argv[1]
sys.path.insert(0, here)
from books import B
f = 'epilogue' if n == 'epilogue' else 'ch%02d' % int(n)
ch = '%s/chapters/%s.md' % (B, f)
out = []
for name, cmd in (('check_continuity', ['check_continuity.py', ch]), ('check_props', ['check_props.py', n]), ('dlg', ['dlg.py', ch])):
    r = subprocess.run([sys.executable, os.path.join(here, cmd[0])] + cmd[1:], capture_output=True, text=True, env=os.environ)
    out.append('## %s (exit %d)\n%s%s' % (name, r.returncode, r.stdout, r.stderr))
os.makedirs('/tmp/wk/prompts', exist_ok=True)
p = '/tmp/wk/prompts/precheck%s.txt' % ('epilogue' if n == 'epilogue' else '%02d' % int(n))
open(p, 'w').write('\n'.join(out))
print('wrote', p); print('\n'.join(out)[:1500])
