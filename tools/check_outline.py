#!/usr/bin/env python3
"""
Zero-token outline gate. Parses the ```yaml beat headers in a book's outline
and checks them against studio rules and universe/canon.yaml.

Usage:
    python tools/check_outline.py books/<slug>/03-outline.md
    python tools/check_outline.py books/<slug>/03-outline.md --beats   # also check beats/ coverage
    python tools/check_outline.py books/<slug>/03-outline.md --beats --from=25   # beats only from Ch.25 (+ epilogue)
A scene with `drafted: true` is already in a locked chapter: a pattern repeat between two
drafted scenes is a WARN (logged in the Part audit), never a FAIL.

The book's canon block is universe/canon.yaml -> <slug with _ for ->. Narrators come
from that block's `narrators: {odd: A, even: B}`, else from the POV of Ch.1 and Ch.2.

Scene variety (see studio/new-book/checklist.md, step 5): each chapter header may list
    scenes:
      - type: intimate_scene        # one of SCENE_CAPS below, or any other name
        pattern: [she_initiates, undresses_him, flat_hands, consent_asked_aloud]
Tags that name a scene type (ambush, near_miss, intimate_scene, ...) count too.
Over-cap counts and scenes that share 3+ pattern elements FAIL; near-repeats WARN.
Caps can be overridden per book with `scene_caps:` in its canon block.

Ledger fields (all optional; a gate switches on once any chapter uses its field; see check_ledgers):
    plants: [id]  pays_off: [id]  once: [id]  closeness: 0-5  firsts: [first_touch]  rapport: {name: 0-5}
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

# Scene-variety caps: how many separate occurrences a book may have of each scene type.
# Chapters of one sequence share a number (`ambush_number: 2`, or `sequence: 2` on a scene).
SCENE_CAPS = {
    "ambush": 2,               # smug antagonist ambush -> takedown (also capped above)
    "near_miss": 2,            # interrupted "almost" (capped before the breakthrough above)
    "intimate_scene": 5,
    "boundary_argument": 3,    # a lead names or resets a boundary / grievance
    "rescue": 2,               # one lead saves the other from a physical or public threat
    "public_defense": 2,       # the hero claims and backs her in front of a room
    "jealousy": 1,
    "evidence_reveal": 4,      # security chief / ally brings the next proof
}
PATTERN_FAIL_SHARED = 3        # two scenes of one type sharing this many pattern elements
PATTERN_STREAK = 3             # one pattern element in this many scenes of one type


def load_beats(path):
    text = Path(path).read_text(encoding="utf-8")
    blocks = re.findall(r"```yaml\n(.*?)```", text, re.S)
    return [yaml.safe_load(b) for b in blocks]


def week_of(date_str, week1):
    d = dt.date.fromisoformat(date_str)
    return (d - week1).days // 7 + 1


def chapter_scenes(b, known):
    """(type, pattern set, sequence key) for each scene a chapter header declares."""
    ch = b.get("chapter")
    out, seen = [], set()
    for sc in b.get("scenes") or []:
        t = sc.get("type")
        if not t:
            continue
        seq = sc.get("sequence") or b.get(f"{t}_number") or ch
        pat = set(sc.get("pattern") or [])
        if sc.get("drafted"):
            pat = {("drafted",)} | pat   # marker: scene already in a locked chapter
        out.append((t, pat, seq))
        seen.add(t)
    for t in b.get("tags") or []:
        if t in known and t not in seen:
            out.append((t, set(), b.get(f"{t}_number") or ch))
    return out


def check_scene_variety(beats, caps, fails, warns):
    by_type = {}
    for b in beats:
        for t, pat, seq in chapter_scenes(b, caps):
            by_type.setdefault(t, []).append((b["chapter"], pat, seq))

    for t, occ in sorted(by_type.items()):
        # over-cap counts
        seqs = []
        for _, _, seq in occ:
            if seq not in seqs:
                seqs.append(seq)
        if t in caps and len(seqs) > caps[t]:
            fails.append(f"Scene type {t}: {len(seqs)} occurrences > cap {caps[t]} (chapters {[c for c, _, _ in occ]})")

        # same type in back-to-back chapters (different sequences)
        ints = [(c, seq) for c, _, seq in occ if isinstance(c, int)]
        for (c1, s1), (c2, s2) in zip(ints, ints[1:]):
            if c2 == c1 + 1 and s1 != s2:
                warns.append(f"Scene type {t} in back-to-back chapters {c1} and {c2}")
        first = {}
        for c, seq in ints:
            first.setdefault(seq, c)
        chs = sorted(first.values())    # one chapter per sequence
        for i in range(len(chs) - 2):
            if chs[i + 2] - chs[i] <= 4:
                warns.append(f"Scene type {t} three times within five chapters: {chs[i:i + 3]}")

        # repeated choreography / shape
        pats = [(c, p) for c, p, _ in occ if p]
        for i, (c1, p1) in enumerate(pats):
            for c2, p2 in pats[i + 1:]:
                shared = sorted(e for e in p1 & p2 if not isinstance(e, tuple))
                both_locked = ("drafted",) in p1 and ("drafted",) in p2
                if len(shared) >= PATTERN_FAIL_SHARED and both_locked:
                    warns.append(f"{t}: Ch.{c2} repeats Ch.{c1}'s pattern {shared} (both already drafted; see audit)")
                elif len(shared) >= PATTERN_FAIL_SHARED:
                    fails.append(f"{t}: Ch.{c2} repeats Ch.{c1}'s pattern {shared}")
                elif len(shared) == 2:
                    warns.append(f"{t}: Ch.{c2} shares {shared} with Ch.{c1}")
        counts = {}
        for c, p in pats:
            for el in p:
                if not isinstance(el, tuple):
                    counts.setdefault(el, []).append(c)
        for el, cs in sorted(counts.items()):
            if len(cs) >= PATTERN_STREAK:
                warns.append(f"{t}: '{el}' recurs in chapters {cs} (pattern converging)")

    tally = ", ".join(f"{t} {len({s for _, _, s in o})}" for t, o in sorted(by_type.items()))
    return tally


def check_beats(outline_path, chapters, fails, warns, start=1):
    """Every outline chapter has a scene-beats block in beats/part*.md with a narrator lead."""
    beats_dir = Path(outline_path).parent / "beats"
    text = "\n".join(p.read_text(encoding="utf-8") for p in sorted(beats_dir.glob("part*.md")))
    blocks = dict(re.findall(r"^## Ch\.?\s*(\d+|epilogue)\s*\n(.*?)(?=^## |\Z)", text, re.S | re.M | re.I))
    for b in chapters:
        if isinstance(b["chapter"], int) and b["chapter"] < start:
            continue
        ch = str(b["chapter"])
        blk = blocks.get(ch)
        if blk is None:
            fails.append(f"Beats: no '## Ch.{ch}' block in {beats_dir}/part*.md")
            continue
        if "Lead:" not in blk:
            fails.append(f"Beats Ch.{ch}: no 'Lead:' line (which beat the narrator leads)")
        spoken_file = any("Spoken:" in f.read_text(encoding="utf-8") and re.search(rf"^## Ch\.?\s*{ch}\b", f.read_text(encoding="utf-8"), re.M) for f in beats_dir.glob("part*.md"))
        if spoken_file and "Spoken:" not in blk:
            fails.append(f"Beats Ch.{ch}: no 'Spoken:' line (spoken exchanges per beat)")
        facts_file = any("**Facts:**" in f.read_text(encoding="utf-8") and re.search(rf"^## Ch\.?\s*{ch}\b", f.read_text(encoding="utf-8"), re.M | re.I) for f in beats_dir.glob("part*.md"))
        if facts_file and "**Facts:**" not in blk:
            fails.append(f"Beats Ch.{ch}: no '**Facts:**' line (times, dates, counts, who knows what the drafter must not contradict)")
        # Reasons on the page (approved Dec 2026 after reader notes on In Good Standing Ch.1-2: scenes showed actions with no
        # why). New books (bans.on) and any beats file that already uses the fields: every beat carries Why here / Payoff / Reader gets.
        reasons_on = (beats_dir.parent / "bans.on").exists() or "Why here:" in text
        if reasons_on:
            beat_lines = re.findall(r"^\s*(\d+)\.\s(.*?)(?=^\s*\d+\.\s|^\*\*|\Z)", blk, re.S | re.M)
            for field in ("Why here:", "Payoff:", "Reader gets:"):
                miss = [n for n, t in beat_lines if field not in t]
                if miss:
                    fails.append(f"Beats Ch.{ch}: beat(s) {', '.join(miss)} have no '{field}' (the on-page reason, what the beat gives the story, the one plain fact the reader needs)")
            sl0 = b.get("scene_list")
            if isinstance(sl0, list) and (beats_dir.parent / "bans.on").exists():
                nowhy = [i + 1 for i, x in enumerate(sl0) if isinstance(x, dict) and not (x.get("why") or x.get("reader_gets"))]
                if nowhy and int(ch) >= 13 if ch.isdigit() else False:
                    warns.append(f"Outline Ch.{ch}: scene(s) {nowhy} carry no why/reader_gets")
        if "Canon check:" not in blk:
            fails.append(f"Beats Ch.{ch}: no 'Canon check:' line")
        if "intimate_scene" in (b.get("tags") or []) and not ("Heat:" in blk and "Avoid" in blk):
            fails.append(f"Beats Ch.{ch}: intimate scene needs a 'Heat:' line and an Avoid list")
        # Backward compatible: only outlines that carry a scene_list are held to it.
        sl = b.get("scene_list")
        if isinstance(sl, list) and sl:
            steps = len(re.findall(r"^\s*\d+\.\s", blk, re.M))
            # Bigger beats (approved after Book 3): an outline whose scenes carry `words:` budgets needs 6+ beats,
            # each with a Words: budget, so a thin first draft is caught before drafting.
            if any(isinstance(x, dict) and x.get("words") for x in sl):
                if steps < max(6, len(sl)):
                    fails.append(f"Beats Ch.{ch}: {steps} numbered beats (need 6+ when the scenes carry word budgets)")
                budgets = [int(m) for m in re.findall(r"Words:\s*~?(\d{2,4})", blk)]
                if len(budgets) < steps:
                    fails.append(f"Beats Ch.{ch}: {len(budgets)} 'Words:' budgets for {steps} beats")
                elif not 2900 <= sum(budgets) <= 3300:
                    fails.append(f"Beats Ch.{ch}: beat word budgets sum to {sum(budgets)} (need 2,900-3,300)")
            if steps < len(sl):
                fails.append(f"Beats Ch.{ch}: {steps} numbered beats for {len(sl)} scenes in scene_list (one or more beats per scene)")
    return len(blocks)


# Closeness stages (0 professional strangers, 1 wary respect, 2 warmth and banter, 3 charged: near-miss or first real confidence,
# 4 a couple, 5 committed) and the earliest day (counted from Ch.1's anchor) each may be reached. Override per book with
# `pacing: {min_day: {3: 20, 4: 35}}` under the book block in canon.yaml (T's call).
DEFAULT_MIN_DAY = {1: 0, 2: 5, 3: 14, 4: 28, 5: 42}
FIRSTS_RANK = {"first_name": 0, "first_touch": 1, "first_confidence": 2, "shared_space": 3, "first_kiss": 4, "first_i_love_you": 5, "first_night": 5}


def _day(anchor, first):
    try:
        return (dt.date.fromisoformat(str(anchor)) - first).days
    except ValueError:
        return None


def check_ledgers(beats, book, fails, warns):
    """Zero-token gates for fields Gemini/Claude add to the header (all optional; each gate switches on when any chapter uses it):
    plants/pays_off (every plant pays off later, every payoff was planted), once (a one-time event appears once),
    closeness 0-5 (+1 per chapter at most, not before its minimum day), firsts (each first once, in a sensible order),
    rapport {name: 0-5} for secondary cast (a jump of 2+ needs a motive_setup)."""
    chs = [b for b in beats if isinstance(b.get("chapter"), int)]
    plants, pays, once = {}, {}, {}
    for b in chs:
        ch = b["chapter"]
        for x in b.get("plants") or []:
            if x in plants:
                fails.append(f"Ch.{ch}: plant '{x}' already planted in Ch.{plants[x]}")
            plants[x] = ch
        for x in b.get("pays_off") or []:
            pays.setdefault(x, ch)
        for x in b.get("once") or []:
            if x in once:
                fails.append(f"Ch.{ch}: one-time event '{x}' already happens in Ch.{once[x]} (a spent beat replayed)")
            once[x] = ch
    for x, ch in plants.items():
        if x not in pays:
            fails.append(f"Ch.{ch}: plant '{x}' never pays off (dropped thread)")
        elif pays[x] <= ch:
            fails.append(f"plant '{x}' (Ch.{ch}) pays off in Ch.{pays[x]}, not later")
    for x, ch in pays.items():
        if x not in plants:
            fails.append(f"Ch.{ch}: payoff '{x}' was never planted")
    if any("closeness" in b for b in chs):
        first = next((dt.date.fromisoformat(str(b["timeline_anchor"])) for b in chs
                      if re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(b.get("timeline_anchor", "")))), None)
        floor = {**DEFAULT_MIN_DAY, **((book.get("pacing") or {}).get("min_day") or {})}
        prev = 0
        for b in chs:
            ch = b["chapter"]
            c = b.get("closeness")
            if not isinstance(c, int) or not 0 <= c <= 5:
                fails.append(f"Ch.{ch}: closeness must be an integer 0-5 (got {c!r})")
                continue
            if c > prev + 1:
                fails.append(f"Ch.{ch}: closeness jumps {prev} -> {c} (max +1 per chapter; pacing acceleration)")
            d = _day(b.get("timeline_anchor"), first) if first else None
            if d is not None and d < floor.get(c, 0):
                fails.append(f"Ch.{ch}: closeness {c} on day {d}, earliest allowed day {floor[c]}")
            prev = c
    seen = {}
    for b in chs:
        for f in b.get("firsts") or []:
            if f in seen:
                fails.append(f"Ch.{b['chapter']}: '{f}' happens for the first time twice (also Ch.{seen[f]})")
            seen[f] = b["chapter"]
    order = [(seen[f], FIRSTS_RANK[f], f) for f in seen if f in FIRSTS_RANK]
    for (ca, ia, fa) in order:
        for (cb, ib, fb) in order:
            if ca < cb and ia > ib:
                warns.append(f"firsts out of the usual order: {fa} (Ch.{ca}) before {fb} (Ch.{cb})")
    rap = {}
    for b in chs:
        has_setup = str(b.get("motive_setup") or "").strip().lower() not in ("", "none", "null")
        for who, v in (b.get("rapport") or {}).items():
            if isinstance(v, int):
                if who in rap and v - rap[who] >= 2 and not has_setup:
                    fails.append(f"Ch.{b['chapter']}: {who} warms {rap[who]} -> {v} with no motive_setup (instant best-friend turn)")
                rap[who] = v
    used = [k for k, v in (("plants", plants), ("once", once), ("firsts", seen)) if v]
    return used + (["closeness"] if any("closeness" in b for b in chs) else [])


def main(path, want_beats=False, start=1):
    canon = yaml.safe_load((ROOT / "universe/canon.yaml").read_text(encoding="utf-8"))
    key = Path(path).resolve().parent.name.replace("-", "_")
    if key not in canon:
        print(f"FAIL: no '{key}' block in universe/canon.yaml\nSTATUS: FAIL")
        return 1
    book = canon[key]
    week1 = dt.date.fromisoformat(book["calendar"]["week_1_starts"])
    beats = load_beats(path)
    fails, warns = [], []

    chapters = [b for b in beats if isinstance(b.get("chapter"), int)]
    narr = book.get("narrators") or {}
    by_ch = {b["chapter"]: b.get("pov") for b in chapters}
    odd_pov, even_pov = narr.get("odd") or by_ch.get(1), narr.get("even") or by_ch.get(2)
    last_week = 0
    for b in beats:
        ch = b["chapter"]
        tag = f"Ch.{ch}"
        # POV alternation
        if isinstance(ch, int):
            want = odd_pov if ch % 2 else even_pov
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
    if povs.count(odd_pov) != povs.count(even_pov):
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

    # scene variety (counts, back-to-back repeats, converging choreography)
    caps = {**SCENE_CAPS, **(book.get("scene_caps") or {})}
    tally = check_scene_variety(beats, caps, fails, warns)

    gates = check_ledgers(beats, book, fails, warns)

    nb = check_beats(path, beats if start > 1 else chapters, fails, warns, start) if want_beats else None

    print(f"Checked {n} chapters + {len(beats) - n} other.")
    print(f"Scene types: {tally or 'none declared'}")
    print(f"Ledger gates active: {gates or 'none (outline has no plants/once/closeness/firsts fields yet)'}")
    if nb is not None:
        print(f"Beats blocks found: {nb}")
    for w in warns:
        print("WARN:", w)
    for f in fails:
        print("FAIL:", f)
    print("STATUS:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    start = next((int(a.split("=")[1]) for a in sys.argv if a.startswith("--from=")), 1)
    sys.exit(main(args[0], want_beats="--beats" in sys.argv, start=start))
