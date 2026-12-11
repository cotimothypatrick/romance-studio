#!/usr/bin/env python3
"""
Zero-token outline gate. Parses the ```yaml beat headers in a book's outline
and checks them against studio rules and universe/canon.yaml.

Usage:
    python tools/check_outline.py books/watchmakers-wager/03-outline.md

Exit 0 = PASS (warnings allowed), 1 = FAIL.
Needs PyYAML:  pip install pyyaml
"""
import datetime as dt
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
MAX_AMBUSH = 2
MAX_NEAR_MISS = 2


def load_beats(path):
    text = Path(path).read_text(encoding="utf-8")
    blocks = re.findall(r"```yaml\n(.*?)```", text, re.S)
    return [yaml.safe_load(b) for b in blocks]


def week_of(date_str, week1):
    d = dt.date.fromisoformat(date_str)
    return (d - week1).days // 7 + 1


def main(path):
    canon = yaml.safe_load((ROOT / "universe/canon.yaml").read_text(encoding="utf-8"))
    book = canon["watchmakers_wager"]
    week1 = dt.date.fromisoformat(book["calendar"]["week_1_starts"])
    beats = load_beats(path)
    fails, warns = [], []

    chapters = [b for b in beats if isinstance(b.get("chapter"), int)]
    last_week = 0
    for b in beats:
        ch = b["chapter"]
        tag = f"Ch.{ch}"
        # POV alternation
        if isinstance(ch, int):
            want = "Camille" if ch % 2 else "Henri"
            if b["pov"] != want:
                fails.append(f"{tag}: POV {b['pov']} breaks alternation (want {want})")
        # circular arguments
        if b.get("repeats_prior_argument_from") is not None:
            fails.append(f"{tag}: repeats_prior_argument_from must be null")
        # active decision (passive-plateau guard)
        if isinstance(ch, int) and not b.get("active_decision"):
            fails.append(f"{tag}: no active_decision (passive chapter)")
        # timeline arithmetic
        weeks = b.get("weeks") or []
        anchor = str(b.get("timeline_anchor", ""))
        if weeks and re.fullmatch(r"\d{4}-\d{2}-\d{2}", anchor):
            w = week_of(anchor, week1)
            if w not in weeks:
                fails.append(f"{tag}: anchor {anchor} is Week {w}, header says {weeks}")
            if dt.date.fromisoformat(anchor).weekday() >= 5 and "board_meeting" in (b.get("tags") or []):
                warns.append(f"{tag}: board business on a weekend ({anchor})")
        if weeks:
            if min(weeks) < last_week:
                fails.append(f"{tag}: time runs backwards (Week {min(weeks)} after Week {last_week})")
            last_week = max(weeks)

    # passive plateau: same POV character with no decision 3 chapters running is covered above.

    # ambush cap (a multi-chapter sequence shares one ambush_number)
    ambushes = {b.get("ambush_number") for b in beats if "ambush" in (b.get("tags") or [])}
    if len(ambushes) > MAX_AMBUSH:
        fails.append(f"Ambush beats: {len(ambushes)} > cap {MAX_AMBUSH}")
    if ambushes and not any("loses_round" in (b.get("tags") or []) for b in beats if "ambush" in (b.get("tags") or [])):
        fails.append("No ambush sequence where the protagonists lose round one")

    # near-miss cap before breakthrough
    bt = next((b["chapter"] for b in chapters if "breakthrough" in (b.get("tags") or [])), None)
    if bt is None:
        fails.append("No breakthrough chapter tagged")
    else:
        nm = [b["chapter"] for b in chapters if b["chapter"] < bt and "near_miss" in (b.get("tags") or [])]
        if len(nm) > MAX_NEAR_MISS:
            fails.append(f"Near-misses before breakthrough: {nm} > cap {MAX_NEAR_MISS}")

    # intimate scenes: count, POV split, heat
    intim = [b for b in beats if "intimate_scene" in (b.get("tags") or [])]
    povs = [b["pov"] for b in intim]
    if povs.count("Camille") != povs.count("Henri"):
        warns.append(f"Intimate scenes POV split uneven: {povs}")
    for b in intim:
        if str(b.get("heat")).startswith("OPEN"):
            warns.append(f"Ch.{b['chapter']}: heat level is an open decision (gates default to Level 2)")

    # post-climax budget: after the last main climax, max 1 resolution chapter + epilogue
    climax = [b["chapter"] for b in chapters if "climax" in (b.get("tags") or [])]
    if climax:
        after = [b for b in chapters if b["chapter"] > max(climax)]
        lap = [b["chapter"] for b in after if not {"resolution", "c_plot_climax"} & set(b.get("tags") or [])]
        res = [b["chapter"] for b in after if "resolution" in (b.get("tags") or [])]
        if lap:
            fails.append(f"Post-climax chapters with no climax/resolution job: {lap}")
        if len(res) > 1:
            fails.append(f"More than one resolution chapter: {res}")

    # chapter count
    n = len(chapters)
    if not 34 <= n <= 36:
        fails.append(f"Chapter count {n} outside 34-36")

    # name registry near-duplicates
    names = list((canon.get("name_registry") or {}).keys())
    for i, a in enumerate(names):
        for c in names[i + 1:]:
            if a != c and a[:5].lower() == c[:5].lower() and "chose to keep" not in str(canon["name_registry"].get(c, "")) + str(canon["name_registry"].get(a, "")):
                warns.append(f"Near-duplicate names in registry: {a} / {c}")

    print(f"Checked {n} chapters + {len(beats) - n} other.")
    for w in warns:
        print("WARN:", w)
    for f in fails:
        print("FAIL:", f)
    print("STATUS:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
