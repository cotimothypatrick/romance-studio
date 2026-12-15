#!/usr/bin/env python3
"""Zero-token scene-change gate (approved Dec 2026 after reader notes on In Good Standing Ch.1-2: venue changes were not clear).

    python tools/check_scenes.py <slug> [N ...]      # default: every drafted chapter

FAIL: fewer `---` scene breaks than (scenes in the outline's scene_list - 1).
WARN: a scene's first paragraph has no time or place cue (weekday, part of day, 'later', 'that night', or a place name from the bible).
"""
import re, sys, yaml
from pathlib import Path
R = Path(__file__).resolve().parent.parent
slug = sys.argv[1]; want = [int(a) for a in sys.argv[2:]]
B = R / "books" / slug
outline = (B / "03-outline.md").read_text(encoding="utf-8")
sl = {}
for m in re.finditer(r"```yaml\n(.*?)```", outline, re.S):
    try: d = yaml.safe_load(m.group(1))
    except Exception: continue
    if isinstance(d, dict) and isinstance(d.get("chapter"), int): sl[d["chapter"]] = len(d.get("scene_list") or [])
canon = yaml.safe_load((R / "universe" / "canon.yaml").read_text(encoding="utf-8"))
u = (canon.get(slug.replace("-", "_")) or {}).get("universe")
names = []
for k, v in ((canon.get("universes") or {}).get(u, {}).get("places") or {}).items():
    names += [str(n) for n in (v.get("names") or [])] + [k.replace("_", " ")]
CUE = re.compile(r"\b(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|morning|noon|afternoon|evening|night|dawn|dusk|later|that night|next day|by the time|hours? (?:later|before)|minutes? (?:later|before))\b", re.I)
fails, warns = [], []
for f in sorted((B / "chapters").glob("ch[0-9][0-9].md")):
    n = int(f.stem[2:])
    if want and n not in want: continue
    t = f.read_text(encoding="utf-8")
    parts = [p for p in re.split(r"^---\s*$", t, flags=re.M)]
    need = max(sl.get(n, 1) - 1, 0)
    if len(parts) - 1 < need:
        fails.append(f"Ch.{n}: {len(parts) - 1} scene break(s) '---' for {sl.get(n)} scenes in the outline (need {need})")
    for i, p in enumerate(parts[1:], 2):
        first = next((l for l in p.split("\n") if l.strip()), "")
        if not (CUE.search(first[:220]) or any(nm.lower() in first.lower() for nm in names)):
            warns.append(f"Ch.{n} scene {i}: opening line has no time or place cue: {first[:80]!r}")
for w in warns: print("WARN:", w)
for x in fails: print("FAIL:", x)
print("STATUS:", "FAIL" if fails else "PASS")
sys.exit(1 if fails else 0)
