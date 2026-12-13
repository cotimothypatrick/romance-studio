#!/usr/bin/env python3
"""Zero-token intake for a Gemini premise + outline (format: studio/new-book/gemini-prompt.md).

    python tools/intake_gemini.py --prompt                  # print the Gemini prompt, used names filled in
    python tools/intake_gemini.py <gemini_reply.txt> <slug> # split, check, write files

Split mode writes:
    books/<slug>/01-premise.md
    books/<slug>/02-outline-original.md
    drafts/<slug>-canon-seed.yaml   (merged into universe/canon.yaml in setup step 2, own commit)
and checks every field the outline gate and the kit need, before any model is called.
It never touches universe/canon.yaml. Exit 1 if anything must be fixed (ask Gemini, quoting the
FAIL lines, or fix by hand); WARN lines are notes for the Sonnet outline audit.
"""
import datetime as dt
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PROMPT = ROOT / "studio/new-book/gemini-prompt.md"
FILES = ("01-premise.md", "canon-seed.yaml", "02-outline-original.md")
REQUIRED = ["chapter", "pov", "weeks", "timeline_anchor", "conflict_type", "relationship_delta",
            "active_decision", "new_information_introduced", "repeats_prior_argument_from", "tags"]
TAGS = {"near_miss", "breakthrough", "intimate_scene", "ambush", "loses_round", "public_defense",
        "climax", "resolution", "epilogue", "c_plot_climax", "climax_setup", "signing", "board_meeting"}
LEAD_FIELDS = ["Job and expertise", "Upbringing and languages", "Temperament", "Notices first",
               "Wound", "Humor", "Flaw the plot tests", "Life outside work"]


def used_names():
    canon = yaml.safe_load((ROOT / "universe/canon.yaml").read_text(encoding="utf-8"))
    return sorted((canon.get("name_registry") or {}).keys())


def print_prompt():
    text = PROMPT.read_text(encoding="utf-8")
    body = text.split("-" * 64)[1].strip()
    profile = (ROOT / "studio/reader-profile.md").read_text(encoding="utf-8").strip()
    print(body.replace("{USED_NAMES}", ", ".join(used_names())).replace("{READER_PROFILE}", profile))


def split(reply):
    parts = re.split(r"^=== FILE: (\S+) ===\s*$", reply, flags=re.M)
    out = {parts[i].strip(): parts[i + 1].strip() + "\n" for i in range(1, len(parts) - 1, 2)}
    return out


def main(reply_path, slug):
    fails, warns = [], []
    files = split(Path(reply_path).read_text(encoding="utf-8"))
    for f in FILES:
        if f not in files:
            fails.append(f"missing section '=== FILE: {f} ==='")
    if fails:
        return report(fails, warns)

    # canon seed
    seed_txt = re.sub(r"^```(?:yaml)?\s*$", "", files["canon-seed.yaml"], flags=re.M)
    try:
        seed = yaml.safe_load(seed_txt) or {}
    except yaml.YAMLError as e:
        return report([f"canon-seed.yaml is not valid YAML: {e}"], warns)
    narr = seed.get("narrators") or {}
    try:
        week1 = dt.date.fromisoformat(str(seed["calendar"]["week_1_starts"]))
        if week1.weekday() != 0:
            fails.append(f"week_1_starts {week1} is not a Monday")
    except (KeyError, TypeError, ValueError):
        week1 = None
        fails.append("canon-seed: calendar.week_1_starts missing or not YYYY-MM-DD")
    if not (narr.get("odd") and narr.get("even")):
        fails.append("canon-seed: narrators {odd, even} missing")
    for k in ("characters", "places", "looks", "knowledge_ledger"):
        if not seed.get(k):
            warns.append(f"canon-seed: '{k}' empty")
    taken = {n.lower() for n in used_names()}
    for key in (seed.get("characters") or {}):
        first = str(key).split("_")[0]
        if first.lower() in taken:
            fails.append(f"name reused from an earlier book: {first} ({key})")

    # premise
    prem = files["01-premise.md"]
    if "## Leads" not in prem:
        fails.append("premise: no '## Leads' section")
    else:
        leads = prem.split("## Leads", 1)[1]
        for fld in LEAD_FIELDS:
            n = len(re.findall(re.escape(fld), leads))
            if n < 2:
                fails.append(f"premise: lead field '{fld}' found {n}x (need one per lead)")
    if not re.search(r"\*\*Heat:\*\*\s*Level\s*2(\.5)?", prem):
        warns.append("premise: heat level line missing")

    # outline
    blocks = re.findall(r"```yaml\n(.*?)```", files["02-outline-original.md"], re.S)
    heads = []
    for i, b in enumerate(blocks, 1):
        try:
            heads.append(yaml.safe_load(b))
        except yaml.YAMLError as e:
            fails.append(f"outline block {i}: bad YAML ({str(e).splitlines()[0]})")
    nums = [h.get("chapter") for h in heads if isinstance(h.get("chapter"), int)]
    if nums != list(range(1, len(nums) + 1)):
        fails.append(f"chapters not numbered 1..N in order: {nums}")
    if not 34 <= len(nums) <= 36:
        fails.append(f"chapter count {len(nums)} outside 34-36")
    if not any(h.get("chapter") == "epilogue" for h in heads):
        warns.append("no epilogue block")
    last_week, bt = 0, None
    for h in heads:
        ch = h.get("chapter")
        tag = f"Ch.{ch}"
        for k in REQUIRED:
            if k not in h:
                fails.append(f"{tag}: missing '{k}'")
        if isinstance(ch, int):
            want = narr.get("odd") if ch % 2 else narr.get("even")
            if want and h.get("pov") != want:
                fails.append(f"{tag}: pov {h.get('pov')} (want {want})")
            if not h.get("active_decision"):
                fails.append(f"{tag}: empty active_decision")
        if h.get("repeats_prior_argument_from") is not None:
            fails.append(f"{tag}: repeats_prior_argument_from must be null")
        if "motive_setup" not in h:
            warns.append(f"{tag}: no motive_setup field")
        for t in h.get("tags") or []:
            if t not in TAGS:
                warns.append(f"{tag}: unknown tag '{t}' (fine if intended)")
        if "breakthrough" in (h.get("tags") or []):
            bt = bt or ch
        weeks = h.get("weeks") or []
        anchor = str(h.get("timeline_anchor", ""))
        if week1 and weeks and re.fullmatch(r"\d{4}-\d{2}-\d{2}", anchor):
            w = (dt.date.fromisoformat(anchor) - week1).days // 7 + 1
            if w not in weeks:
                fails.append(f"{tag}: anchor {anchor} is Week {w}, header says {weeks}")
        if weeks:
            if min(weeks) < last_week:
                fails.append(f"{tag}: time runs backwards")
            last_week = max(weeks)
    if bt is None:
        fails.append("no chapter tagged breakthrough")

    # write files (even on FAIL, so fixes can be made in place)
    bdir = ROOT / "books" / slug
    bdir.mkdir(parents=True, exist_ok=True)
    (bdir / "01-premise.md").write_text(prem, encoding="utf-8")
    (bdir / "02-outline-original.md").write_text(files["02-outline-original.md"], encoding="utf-8")
    (ROOT / "drafts" / f"{slug}-canon-seed.yaml").write_text(seed_txt.strip() + "\n", encoding="utf-8")
    print(f"Wrote books/{slug}/01-premise.md, books/{slug}/02-outline-original.md, drafts/{slug}-canon-seed.yaml")
    print(f"Parsed {len(nums)} chapters + {len(heads) - len(nums)} other; breakthrough Ch.{bt}")
    return report(fails, warns)


def report(fails, warns):
    for w in warns:
        print("WARN:", w)
    for f in fails:
        print("FAIL:", f)
    print("STATUS:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    if "--prompt" in sys.argv:
        print_prompt()
        sys.exit(0)
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
