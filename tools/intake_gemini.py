#!/usr/bin/env python3
"""Zero-token intake for a Gemini premise + outline (format: studio/new-book/gemini-prompt.md).

    python tools/intake_gemini.py --prompt                  # print the Gemini prompt, used names filled in
    python tools/intake_gemini.py <gemini_reply.txt> <slug> # split, check, write files

Split mode writes:
    books/<slug>/01-premise.md
    books/<slug>/02-outline-original.md
    books/<slug>/06-banter-images.yaml   (banter bank + per-place image palette; read by build_packet.py)
    drafts/<slug>-canon-seed.yaml   (merged into universe/canon.yaml in setup step 2, own commit)
and checks every field the outline gate and the kit need (per-chapter scene lists, banter bank,
image palettes included), before any model is called.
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
FILES = ("01-premise.md", "canon-seed.yaml", "02-outline-original.md", "banter-images.yaml")
REQUIRED = ["chapter", "pov", "weeks", "timeline_anchor", "conflict_type", "relationship_delta",
            "active_decision", "new_information_introduced", "repeats_prior_argument_from", "tags"]
TAGS = {"near_miss", "breakthrough", "intimate_scene", "ambush", "loses_round", "public_defense",
        "climax", "resolution", "epilogue", "c_plot_climax", "climax_setup", "signing", "board_meeting"}
SCENE_KEYS = ("where", "wants", "turn", "exchange", "words")
BANNED_IMAGES = ("radiator", "boiler")   # studio-wide tics (full list: studio/new-book/bans.yaml)
STOP = {"light", "window", "table", "their", "there", "where", "which", "while", "about", "under", "other", "behind"}
LEAD_FIELDS = ["Job and expertise", "Upbringing and languages", "Temperament", "Notices first",
               "Wound", "Humor", "Flaw the plot tests", "Life outside work"]


sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger_check  # noqa: E402

BANS = ROOT / "studio/new-book/bans.yaml"


def load_bans():
    return yaml.safe_load(BANS.read_text(encoding="utf-8")) if BANS.exists() else {}


def used_names():
    """First names already used in the registry plus studio-wide banned first names (bans.yaml)."""
    canon = yaml.safe_load((ROOT / "universe/canon.yaml").read_text(encoding="utf-8"))
    names = set((canon.get("name_registry") or {}).keys())
    names |= set(((load_bans().get("names") or {}).get("first_names")) or [])
    return sorted(names, key=str.lower)


def check_bans(files, seed, fails, warns):
    """Zero-token: banned surnames/companies/prop images and plot clichés (studio/new-book/bans.yaml)."""
    b = load_bans()
    if not b:
        return
    names = b.get("names") or {}
    sur = {str(x).lower().replace(" ", "_") for x in names.get("surnames") or []}
    for key in (seed.get("characters") or {}):
        parts = str(key).lower().split("_")[1:]
        if any(p in sur for p in parts) or "_".join(parts) in sur:
            fails.append(f"banned surname from earlier books: {key}")
    alltext = "\n".join(files.values())
    for c in names.get("companies") or []:
        if re.search(r"(?<!\w)" + re.escape(str(c)) + r"(?!\w)", alltext, re.I):
            fails.append(f"banned company/venue/media name: {c}")
    for e in b.get("hard") or []:
        if not e.get("images"):
            continue
        for fname in ("06-banter-images.yaml", "banter-images.yaml", "canon-seed.yaml"):
            if fname in files and re.search(e["pattern"], files[fname], re.I):
                fails.append(f"{fname}: banned prop/image ({e['id']}); replace it")
        for fname in ("01-premise.md", "02-outline-original.md"):
            m = re.search(e["pattern"], files.get(fname, ""), re.I)
            if m:
                warns.append(f"{fname}: banned prop/image ({e['id']}): \"{m.group(0)[:40]}\"")
    if re.search(r"\b(?:doorman|lobby (?:guard|security)|security desk)\b", alltext, re.I):
        warns.append("a doorman / lobby-security character appears: banned 'Greek chorus' role unless he does not quietly clock the romance")


def plot_bans_text():
    b = load_bans()
    return "\n".join("- " + x for x in b.get("plot_bans") or [])


def print_prompt():
    text = PROMPT.read_text(encoding="utf-8")
    body = text.split("-" * 64)[1].strip()
    profile = (ROOT / "studio/reader-profile.md").read_text(encoding="utf-8").strip()
    nm = load_bans().get("names") or {}
    print(body.replace("{USED_NAMES}", ", ".join(used_names()))
              .replace("{BANNED_SURNAMES}", ", ".join(nm.get("surnames") or []))
              .replace("{BANNED_COMPANIES}", ", ".join(nm.get("companies") or []))
              .replace("{PLOT_BANS}", plot_bans_text())
              .replace("{PLOT_LEDGER}", ledger_check.text_ledger(ledger_check.load()))
              .replace("{READER_PROFILE}", profile))


def split(reply):
    parts = re.split(r"^=== FILE: (\S+) ===\s*$", reply, flags=re.M)
    out = {parts[i].strip(): parts[i + 1].strip() + "\n" for i in range(1, len(parts) - 1, 2)}
    return out


def check_scene_list(h, tag, narr_names, fails, warns):
    """3-4 scenes per chapter (2-4 for the epilogue); each: where, wants, turn, words (700-900, summing 2,900-3,300 per chapter), exchange (4-6 'Name: line')."""
    sl = h.get("scene_list")
    epi = h.get("chapter") == "epilogue"
    lo, hi = (2, 4) if epi else (3, 4)
    if not isinstance(sl, list):
        fails.append(f"{tag}: missing scene_list ({lo}-{hi} scenes)")
        return
    if not lo <= len(sl) <= hi:
        fails.append(f"{tag}: scene_list has {len(sl)} scenes (need {lo}-{hi})")
    for j, sc in enumerate(sl, 1):
        if not isinstance(sc, dict):
            fails.append(f"{tag} scene {j}: not a mapping")
            continue
        for k in SCENE_KEYS:
            if not sc.get(k):
                fails.append(f"{tag} scene {j}: empty or missing '{k}'")
        w = sc.get("words")
        if w is not None and not (isinstance(w, int) and 700 <= w <= 900):
            fails.append(f"{tag} scene {j}: words must be a whole number from 700 to 900 (this scene's word budget)")
        ex = sc.get("exchange")
        if ex and not (isinstance(ex, list) and 4 <= len(ex) <= 6 and all(isinstance(x, str) and re.match(r"^[A-Z][\w' -]{1,24}:\s*\S", x) for x in ex)):
            fails.append(f"{tag} scene {j}: exchange must be 4-6 lines, each 'Name: spoken line'")
        elif ex and narr_names and not any(x.split(":")[0].strip() in narr_names for x in ex):
            warns.append(f"{tag} scene {j}: exchange has no line from either lead")
    ws = [sc.get("words") for sc in sl if isinstance(sc, dict)]
    if ws and all(isinstance(x, int) for x in ws) and not epi and not 2900 <= sum(ws) <= 3300:
        fails.append(f"{tag}: scene word budgets sum to {sum(ws)} (need 2,900-3,300)")


def check_banter(bi, narr, fails, warns):
    """banter-images.yaml: running_jokes 2-4, pet_phrases 2-5 per lead, lines 10-15 per lead."""
    b = bi.get("banter") or {}
    leads = [n for n in (narr.get("odd"), narr.get("even")) if n]
    jokes = b.get("running_jokes")
    if not isinstance(jokes, list) or not 2 <= len(jokes) <= 4:
        fails.append("banter: running_jokes needs 2-4 entries")
    else:
        for i, jk in enumerate(jokes, 1):
            if not (isinstance(jk, dict) and jk.get("joke") and jk.get("first_use")
                    and re.fullmatch(r"Ch\.\d+", str(jk.get("first_use")))):
                fails.append(f"banter: running_jokes[{i}] needs 'joke' and 'first_use: Ch.N'")
    vm = b.get("voice_markers") or {}
    for lead in leads:
        m = vm.get(lead) or {}
        for k in ("body_images", "flat_lines"):
            v = m.get(k)
            if not (isinstance(v, list) and len(v) == 3 and all(isinstance(x, str) and x.strip() for x in v)):
                fails.append(f"banter.voice_markers.{lead}.{k}: need exactly 3 non-empty entries")
    for key, lo, hi, hard in (("pet_phrases", 2, 5, False), ("lines", 10, 15, True)):
        sec = b.get(key) or {}
        for lead in leads:
            v = sec.get(lead)
            if not isinstance(v, list) or not all(isinstance(x, str) and x.strip() for x in v or []):
                fails.append(f"banter.{key}: no list for {lead}")
                continue
            if len(v) < lo:
                fails.append(f"banter.{key}.{lead}: {len(v)} entries (need {lo}-{hi})")
            elif len(v) > hi:
                warns.append(f"banter.{key}.{lead}: {len(v)} entries (asked {lo}-{hi})")
            if len({x.strip().lower() for x in v}) < len(v):
                fails.append(f"banter.{key}.{lead}: duplicate entries")
    for lead in leads:
        for ln in (b.get("lines") or {}).get(lead) or []:
            if isinstance(ln, str) and len(ln.split()) > 30:
                warns.append(f"banter.lines.{lead}: over 30 words, too long for a quip: {ln[:50]}...")


def check_palette(bi, seed, fails, warns):
    """image_palette: every seed place has 5-6 details and an 'avoid' note; no tic object across places."""
    pal = bi.get("image_palette") or {}
    places = set((seed.get("places") or {}).keys())
    for pl in sorted(places - set(pal)):
        fails.append(f"image_palette: no entry for place '{pl}'")
    for pl in sorted(set(pal) - places):
        warns.append(f"image_palette: '{pl}' is not a place in canon-seed")
    words = {}
    for pl, ent in pal.items():
        det = (ent or {}).get("details") if isinstance(ent, dict) else None
        if not isinstance(det, list) or not 5 <= len(det) <= 6:
            fails.append(f"image_palette.{pl}: needs 5-6 details (has {len(det) if isinstance(det, list) else 0})")
            det = det if isinstance(det, list) else []
        if not (isinstance(ent, dict) and ent.get("avoid")):
            fails.append(f"image_palette.{pl}: needs an 'avoid' note (the one-object tic to keep out of this place)")
        for d in det:
            low = str(d).lower()
            for bad in BANNED_IMAGES:
                if bad in low:
                    fails.append(f"image_palette.{pl}: '{bad}' is a studio-wide tic, replace: {d}")
            for w in set(re.findall(r"[a-z]{5,}", low)) - STOP:
                words.setdefault(w, set()).add(pl)
    for w, pls in sorted(words.items()):
        if len(pls) >= 3:
            warns.append(f"image_palette: '{w}' appears in {len(pls)} places ({', '.join(sorted(pls))}); one-object tic risk")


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
    bi_txt = re.sub(r"^```(?:yaml)?\s*$", "", files["banter-images.yaml"], flags=re.M)
    try:
        bi = yaml.safe_load(bi_txt) or {}
    except yaml.YAMLError as e:
        return report([f"banter-images.yaml is not valid YAML: {e}"], warns)
    check_banter(bi, narr, fails, warns)
    check_palette(bi, seed, fails, warns)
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
    check_bans(files, seed, fails, warns)
    lf, lw = ledger_check.compare(seed.get("title") or "this book", seed.get("plot_blocks") or {}, ledger_check.load())
    fails += lf
    warns += lw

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
        check_scene_list(h, tag, {narr.get("odd"), narr.get("even")} - {None}, fails, warns)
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
        if isinstance(weeks, int):        # accept `weeks: 3` as `weeks: [3]`
            weeks = [weeks]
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
    # ledger fields (see checklist 4a): Gemini should supply them; the outline gate enforces them once present
    for fld in ("plants", "pays_off", "once", "closeness", "firsts"):
        if not any(fld in h for h in heads):
            warns.append(f"outline has no '{fld}' field in any chapter header (checklist 4a); ask Gemini to add it, or Claude adds it at the outline audit")
    kl = (seed.get("knowledge_ledger") or []) if isinstance(seed, dict) else []
    if kl and not any(isinstance(e, dict) and e.get("via") for e in kl):
        warns.append("knowledge_ledger entries have no `via` (how each later learner finds out)")

    # write files (even on FAIL, so fixes can be made in place)
    bdir = ROOT / "books" / slug
    bdir.mkdir(parents=True, exist_ok=True)
    (bdir / "01-premise.md").write_text(prem, encoding="utf-8")
    (bdir / "02-outline-original.md").write_text(files["02-outline-original.md"], encoding="utf-8")
    (bdir / "06-banter-images.yaml").write_text(bi_txt.strip() + "\n", encoding="utf-8")
    (ROOT / "drafts" / f"{slug}-canon-seed.yaml").write_text(seed_txt.strip() + "\n", encoding="utf-8")
    print(f"Wrote books/{slug}/01-premise.md, 02-outline-original.md, 06-banter-images.yaml, drafts/{slug}-canon-seed.yaml")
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
