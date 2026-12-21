#!/usr/bin/env python3
"""Romance Studio v2 runner, for cloud threads. Zero tokens itself.

The thread only ever runs `next` and does what it prints:
  CALL  -> start ONE fresh helper agent with the printed model and the printed prompt,
           wait for it, then run `next` again.
  NOTE  -> keep it for the next update to T; carry on.
  STOP  -> tell T the printed message and wait for T.
  DONE  -> the book is finished.

  python v2/tools/book.py new <slug> "<Title>" <Heroine> <Hero>
  python v2/tools/book.py next <slug>
  python v2/tools/book.py approve <slug> story|pilot
  python v2/tools/book.py notes <slug> <file with her notes>   # her notes, any time after the pilot
  python v2/tools/book.py redo <slug> <chapter>                # draft a chapter again, cleanly
  python v2/tools/book.py retry <slug>                         # after a STOP for two failures
  python v2/tools/book.py status <slug>
  python v2/tools/book.py reader <slug>
  python v2/tools/book.py lock                                 # T only: after T changes the locked files

Locked files: v2/tools/reader-profile.md and v2/tools/style-guide.md are T's. Every command checks them
against v2/tools/locked.sha256 and stops if either was changed; only T's say-so changes them (then `lock`).

The book: 24 chapters plus the epilogue (25 parts), in 5 blocks of 5. The story file fixes the
anchors (the 3 conflict solves, the near-miss, the breakthrough, the ending); a one-line-per-chapter
map keeps the whole-book shape; each block is planned in detail just before it is drafted, from
what the book has actually become.
"""
import hashlib
import json
import os
import re
import subprocess
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repeats  # noqa: E402

TOOLS = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(TOOLS)
REPO = os.path.dirname(V2)
STEP = {  # prompt name -> step folder
    "story": "2-story-file", "anchors": "2-story-file",
    "bible": "3-bible-voices-ladder", "voices": "3-bible-voices-ladder", "ladder": "3-bible-voices-ladder",
    "map": "4-outline", "audit": "4-outline", "fix": "4-outline", "plan": "4-outline",
    "draft": "5-drafting", "lintfix": "5-drafting", "notes": "5-drafting",
    "read": "6-read-through", "rewrite": "6-read-through", "final": "6-read-through", "titles": "6-read-through",
}
RULES = os.path.join(V2, "5-drafting", "RULES.md")
READER = os.path.join(TOOLS, "reader-profile.md")
STYLE = os.path.join(TOOLS, "style-guide.md")
VOICE_SAMPLES = os.path.join(TOOLS, "voice-samples.md")
LOCKED = [READER, STYLE]   # T's files: no script, helper or thread changes them without T's yes
LOCKFILE = os.path.join(TOOLS, "locked.sha256")
SETUP = [("bible", "bible.md", 300), ("voices", "voices.md", 150), ("ladder", "ladder.md", 150)]
ANCHORS = ["C1", "C2", "C3", "NM", "BT", "END"]
ANCHOR_NAMES = {"C1": "Conflict 1 solved", "C2": "Conflict 2 solved", "C3": "Conflict 3 solved",
                "NM": "the near-miss", "BT": "the breakthrough", "END": "the ending"}
WINDOW = 2          # an anchor may land this many chapters either side of its story-file chapter
TRIES = 2           # a step that fails this many times stops and tells T
FIX_ROUNDS = 2      # rounds of automatic line fixes before the read-through takes over
CHAPTER_FIELDS = ["POV", "When/where", "Relationship", "Cause", "Scenes", "Changes"]


class Retry(Exception):
    """The helper's answer can't be used. The same step runs again (twice at most)."""


# ---------- files ----------

def bdir(slug):
    return os.path.join(V2, "books", slug)


def rel(p):
    return os.path.relpath(p, REPO).replace(os.sep, "/")


def rd(path, default=None):
    if not os.path.exists(path):
        if default is None:
            sys.exit(f"STOP\nMissing file: {rel(path)}")
        return default
    with open(path, encoding="utf-8") as f:
        return f.read()


def wr(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.rstrip() + "\n")


def bf(slug, name):
    return os.path.join(bdir(slug), name)


def work(slug, name):
    return os.path.join(bdir(slug), ".work", name)


def cfg_of(slug):
    return yaml.safe_load(rd(bf(slug, "book.yaml")))


def n_chapters(cfg):
    return int(cfg.get("chapters", 24))


def settings_line(cfg):
    return (f"narrators: {cfg['heroine']} narrates odd chapters, {cfg['hero']} even chapters and the epilogue; "
            f"heat {cfg.get('heat', '2.5')} (fade before explicit anatomy); exactly {n_chapters(cfg)} chapters plus "
            f"a short epilogue ({n_chapters(cfg) + 1} parts in all), in blocks of {cfg.get('block', 5)}; "
            f"each chapter about {cfg.get('words', 3000)} words." + ladder_start_line(cfg))


def ladder_start_line(cfg):
    """ladder_start: 1 in book.yaml = the leads already know each other well (e.g. years as boss and secretary):
    rung 1 of the ladder may happen in Ch. 1. The default (2) keeps rung 1 for Ch. 2 or later."""
    if int(cfg.get("ladder_start", 2)) <= 1:
        return (" The leads already know each other well (years of working closeness), so the ladder's rung 1 may "
                "happen as early as Ch. 1 (give rung 1 'earliest chapter: 1'), and Ch. 1 sits at rung 1, not rung 0.")
    return ""


def prompt(name, **kw):
    text = rd(os.path.join(V2, STEP[name], name + "-prompt.md"))
    for k, v in kw.items():
        text = text.replace("{" + k + "}", str(v))
    return text


def block(text, tag):
    m = re.search(rf"<{tag}>\s*(.*?)\s*</{tag}>", text, re.S)
    return m.group(1).strip() if m else None


def nwords(text):
    return len(re.findall(r"[^\W_]+", text or ""))


def state(slug):
    return json.loads(rd(work(slug, "state.json"), "{}"))


def save_state(slug, st):
    wr(work(slug, "state.json"), json.dumps(st, indent=1))


def git_save(slug, msg):
    if not cfg_of(slug).get("commit", True):
        return
    subprocess.run(["git", "add", "-A", bdir(slug)], cwd=REPO, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", f"{cfg_of(slug)['title']}: {msg}"], cwd=REPO, capture_output=True)


# ---------- chapters and blocks ----------

def chapter_keys(slug):
    return list(range(1, n_chapters(cfg_of(slug)) + 1)) + ["epilogue"]


def blocks(slug):
    """[[1..5], [6..10], ..., [21..24, 'epilogue']]: the last block takes the epilogue."""
    keys, size = chapter_keys(slug), cfg_of(slug).get("block", 5)
    return [keys[i:i + size] for i in range(0, len(keys), size)]


def block_of(slug, key):
    return next(b for b in blocks(slug) if key in b)


def norm(k):
    return "epilogue" if str(k).lower().startswith("ep") else int(k)


def label(key):
    return "the epilogue" if key == "epilogue" else f"chapter {key}"


def short_label(key):
    return "Epilogue" if key == "epilogue" else f"Ch. {key}"


def span(keys):
    return f"{short_label(keys[0])}-{short_label(keys[-1]).replace('Ch. ', '')}" if len(keys) > 1 else short_label(keys[0])


def ch_path(slug, key):
    name = "epilogue.md" if key == "epilogue" else f"ch{int(key):02d}.md"
    return os.path.join(bdir(slug), "chapters", name)


def pov(cfg, key):
    if key == "epilogue":
        return cfg["hero"]
    return cfg["heroine"] if int(key) % 2 else cfg["hero"]


def titles(slug):
    """{'1': 'The Heels', ..., 'epilogue': '...'}: each part's short spoiler-free title, for the reader page."""
    return json.loads(rd(bf(slug, "titles.json"), "{}"))


def good_title(t):
    t = (t or "").strip().strip('"\u201c\u201d').strip()
    return t if 1 <= nwords(t) <= 6 and ":" not in t and "\n" not in t else None


def save_title(slug, key, title):
    ts = titles(slug)
    if title:
        ts[str(key)] = title
    else:
        ts.pop(str(key), None)
    wr(bf(slug, "titles.json"), json.dumps(ts, indent=1, ensure_ascii=False))


def missing_titles(slug):
    ts = titles(slug)
    return [k for k in chapter_keys(slug) if os.path.exists(ch_path(slug, k)) and str(k) not in ts]


# ---------- T's locked files ----------

def file_hash(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def check_locked():
    """Stop if the reader profile or style guide differs from what T last locked."""
    want = {}
    for line in rd(LOCKFILE, "").splitlines():
        if line.strip():
            h, name = line.split(None, 1)
            want[name.strip()] = h
    bad = [rel(p) for p in LOCKED if not os.path.exists(p) or want.get(rel(p)) != file_hash(p)]
    if bad:
        sys.exit("STOP\nT's locked file(s) changed or missing: " + ", ".join(bad) + ". Only T changes these. "
                 "Tell T. If T did not ask for the change, restore them with `git checkout -- " + " ".join(bad) +
                 "`; if T did, T runs `python v2/tools/book.py lock`.")


def cmd_lock():
    wr(LOCKFILE, "\n".join(f"{file_hash(p)}  {rel(p)}" for p in LOCKED))
    print(f"Locked {', '.join(rel(p) for p in LOCKED)} in {rel(LOCKFILE)}.")


def outline_blocks(text):
    """{key: block text} for every '## Chapter N' (a title after the number is fine) and '## Epilogue'."""
    out = {}
    for m in re.finditer(r"^## (Chapter (\d+)\b|Epilogue\b)[^\n]*\n(.*?)(?=^## |\Z)", text or "", re.M | re.S):
        key = int(m.group(2)) if m.group(2) else "epilogue"
        out[key] = m.group(0).strip()
    return out


def outline_block(slug, key):
    return outline_blocks(rd(bf(slug, "outline.md"), "")).get(key, "")


def write_outline(slug, blocks_by_key, path="outline.md"):
    keys = [k for k in chapter_keys(slug) if k in blocks_by_key]
    wr(bf(slug, path), "# Outline (planned a block at a time)\n\n" + "\n\n".join(blocks_by_key[k] for k in keys))


# ---------- the map, the anchors and the ladder ----------

MAP_LINE = re.compile(r"^\s*-?\s*(?:Ch(?:apter)?\.?\s*(\d+)|(Epilogue))\s*\|\s*rung\s*(\d+)\s*\|\s*([A-Z0-9, -]*?)\s*\|\s*(.+)$",
                      re.I | re.M)


def parse_map(text):
    """{key: (rung, [anchor tags], job)} from lines like 'Ch. 7 | rung 5 | C1 | they fix the test together'."""
    out = {}
    for m in MAP_LINE.finditer(text or ""):
        key = int(m.group(1)) if m.group(1) else "epilogue"
        tags = [t for t in re.split(r"[,\s]+", m.group(4).upper()) if t and t != "-"]
        out[key] = (int(m.group(3)), tags, m.group(5).strip())
    return out


def parse_anchors(story):
    """{tag: chapter} from the story file's Anchors section: '- C1 | Ch. 7 | ...'."""
    return {m.group(1).upper(): int(m.group(2)) for m in
            re.finditer(r"^\s*-\s*(C1|C2|C3|NM|BT|END)\s*\|\s*Ch(?:apter)?\.?\s*(\d+)", story or "", re.M | re.I)}


def has_arc(story):
    return len(re.findall(r"^\s*-\s*Part\s*[1-5]\b", story or "", re.M | re.I)) >= 5


def parse_ladder(text):
    """{rung: earliest chapter} from lines like '5. first names | earned by: ... | earliest chapter: 6'."""
    return {int(m.group(1)): int(m.group(2)) for m in
            re.finditer(r"^\s*(?:-\s*)?(?:rung\s*)?(\d+)[.):]?\s.*?earliest chapter:?\s*(?:Ch\.?\s*)?(\d+)", text or "", re.M | re.I)}


def check_story(story):
    errs = []
    anchors = parse_anchors(story)
    missing = [t for t in ANCHORS if t not in anchors]
    if missing:
        errs.append("The Anchors section is missing " + ", ".join(f"{t} ({ANCHOR_NAMES[t]})" for t in missing)
                    + ". Each anchor is one line: '- C1 | Ch. 7 | what happens'.")
    if not has_arc(story):
        errs.append("The Romance arc section needs one line per part: '- Part 1 (end of Ch. 5): ...' up to Part 5.")
    if all(t in anchors for t in ("C1", "C2", "C3")) and not anchors["C1"] < anchors["C2"] < anchors["C3"]:
        errs.append("The conflicts must be solved in order: C1 before C2 before C3.")
    if "NM" in anchors and "BT" in anchors and not anchors["NM"] < anchors["BT"]:
        errs.append("The near-miss (NM) must come before the breakthrough (BT).")
    return errs


def check_plan(slug, map_text, outline_text, keys):
    """Free check after every plan: the map's shape, the anchors in their windows, the ladder never early,
    and every planned chapter in `keys` complete. Returns a list of plain-words problems."""
    cfg = cfg_of(slug)
    errs = []
    all_keys = chapter_keys(slug)
    mp = parse_map(map_text)
    missing = [short_label(k) for k in all_keys if k not in mp]
    if missing:
        errs.append(f"The map needs one line for every chapter and the epilogue; missing: {', '.join(missing)}. "
                    "Each line: 'Ch. 7 | rung 5 | C1 | the chapter's job in a few words' (use '-' for no anchor).")
    extra = [short_label(k) for k in mp if k not in all_keys]
    if extra:
        errs.append(f"The book has exactly {n_chapters(cfg)} chapters plus the epilogue; the map also has {', '.join(extra)}.")
    story = rd(bf(slug, "story.md"), "")
    anchors = parse_anchors(story)
    where = {}
    for k, (_, tags, _) in mp.items():
        for t in tags:
            where.setdefault(t, []).append(k)
    for t in ANCHORS:
        if t not in anchors:
            continue
        got = where.get(t, [])
        target = anchors[t]
        if len(got) != 1:
            errs.append(f"{ANCHOR_NAMES[t]} ({t}) must be tagged on exactly one chapter of the map; found {len(got)}.")
            continue
        k = got[0]
        n = n_chapters(cfg) + 1 if k == "epilogue" else k
        if abs(n - target) > WINDOW:
            errs.append(f"{ANCHOR_NAMES[t]} ({t}) is in {short_label(k)}; the story file puts it in Ch. {target}, "
                        f"so it must stay between Ch. {max(1, target - WINDOW)} and Ch. {target + WINDOW}.")
    pos = {t: (n_chapters(cfg) + 1 if v[0] == "epilogue" else v[0]) for t, v in where.items() if len(v) == 1}
    if all(t in pos for t in ("C1", "C2", "C3")) and not pos["C1"] < pos["C2"] < pos["C3"]:
        errs.append("The conflicts must be solved in order on the map: C1, then C2, then C3.")
    if "NM" in pos and "BT" in pos and not pos["NM"] < pos["BT"]:
        errs.append("The near-miss (NM) must come before the breakthrough (BT) on the map.")
    ladder = parse_ladder(rd(bf(slug, "ladder.md"), ""))
    last = 0
    for k in all_keys:
        if k not in mp:
            continue
        r = mp[k][0]
        n = n_chapters(cfg) + 1 if k == "epilogue" else k
        if ladder and r not in ladder:
            errs.append(f"{short_label(k)} is at rung {r}, which the ladder doesn't have.")
        elif ladder and n < ladder[r]:
            errs.append(f"{short_label(k)} is at rung {r}, but the ladder says rung {r} comes no earlier than Ch. {ladder[r]}.")
        if r < last:
            errs.append(f"{short_label(k)} drops to rung {r} after rung {last}; the rung says how close they may be "
                        "by now, so it never goes down (a pull-back is shown in the chapter, not by lowering the rung).")
        last = max(last, r)
    planned = outline_blocks(outline_text)
    for k in keys:
        b = planned.get(k)
        if not b:
            errs.append(f"{short_label(k)} has no detailed plan ('## Chapter {k}' or '## Epilogue').")
            continue
        lacking = [f for f in CHAPTER_FIELDS if not re.search(rf"^\s*-\s*{re.escape(f)}\s*:", b, re.M | re.I)]
        if lacking:
            errs.append(f"{short_label(k)}'s plan is missing: {', '.join(lacking)}.")
        rm = re.search(r"^\s*-\s*Relationship\s*:.*?rung\s*(\d+)", b, re.M | re.I)
        if not rm:
            errs.append(f"{short_label(k)}'s Relationship line must name its rung ('rung 5: ...').")
        elif k in mp and int(rm.group(1)) != mp[k][0]:
            errs.append(f"{short_label(k)}'s plan says rung {rm.group(1)} but the map says rung {mp[k][0]}.")
        scenes = re.search(r"^\s*-\s*Scenes\s*:(.*?)(?=^\s*-\s*[A-Z][\w/ ]*:|\Z)", b, re.M | re.S | re.I)
        n_sc = len(re.findall(r"^\s*\d+[.)]", scenes.group(1), re.M)) if scenes else 0
        if not 1 <= n_sc <= 4:
            errs.append(f"{short_label(k)} needs 1 to 4 numbered scene notes; it has {n_sc}.")
    return errs


# ---------- world state ----------

KINDS = [("LOCATION", "Places"), ("OBJECT", "Objects"), ("CHARACTER", "People: current state"),
         ("KNOWS", "Who knows what"), ("THREAD", "Open threads")]


def facts_path(slug):
    return bf(slug, "world-state.md")


def tag_of(key):
    return "Ep" if key == "epilogue" else f"Ch.{key}"


def render_facts(slug, st):
    out = ["# World state (rebuilt by the script after every chapter; do not edit by hand)"]
    for kind, title in KINDS:
        items = {n: v for n, v in st.get(kind, {}).items() if v}
        if kind == "THREAD":
            items = {n: v for n, v in items.items() if not v[-1].lower().startswith("closed")}
        if items:
            out.append(f"\n## {title}")
            out += [f"- **{n}:** " + "; ".join(items[n]) for n in sorted(items, key=str.lower)]
    open_threads = [n for n, v in st.get("THREAD", {}).items() if v and not v[-1].lower().startswith("closed")]
    limit = cfg_of(slug).get("max_open_threads", 4)
    if len(open_threads) > limit:
        out.insert(1, f"\n**Too many open threads ({len(open_threads)}, limit {limit}).** "
                      "Do not open a new one; move toward closing one, as the outline allows.")
    wr(facts_path(slug), "\n".join(out))
    return len(open_threads), limit


def merge_facts(slug, key, text):
    """Places, objects and knowledge accumulate per name; a person's state and a thread's status
    are replaced by the newest entry; closed threads drop out of the rendered file."""
    path = bf(slug, "world-state.json")
    st = json.loads(rd(path, "{}"))
    tag = tag_of(key)
    for line in (text or "").splitlines():
        parts = [p.strip() for p in line.strip().lstrip("-").split("|")]
        if len(parts) < 3 or parts[0].upper() not in dict(KINDS):
            continue
        kind, name, detail = parts[0].upper(), parts[1], " | ".join(parts[2:])
        bucket = st.setdefault(kind, {})
        if kind in ("CHARACTER", "THREAD"):
            bucket[name] = [f"{detail} ({tag})"]
        elif not any(e.rsplit(" (", 1)[0] == detail for e in bucket.get(name, [])):
            bucket.setdefault(name, []).append(f"{detail} ({tag})")
    wr(path, json.dumps(st, indent=1, ensure_ascii=False))
    return render_facts(slug, st)


def drop_facts(slug, key):
    """Remove every world-state entry a chapter recorded (used by redo)."""
    path = bf(slug, "world-state.json")
    st = json.loads(rd(path, "{}"))
    end = f"({tag_of(key)})"
    for kind in st:
        for name in list(st[kind]):
            st[kind][name] = [e for e in st[kind][name] if not e.endswith(end)]
            if not st[kind][name]:
                del st[kind][name]
    wr(path, json.dumps(st, indent=1, ensure_ascii=False))
    render_facts(slug, st)


# ---------- checks on a chapter ----------

def target_words(slug, key):
    cfg = cfg_of(slug)
    return cfg.get("epilogue_words", 1500) if key == "epilogue" else cfg.get("words", 3000)


def word_band(slug, key):
    w = target_words(slug, key)
    return int(w * 0.7), int(w * 1.3)


def lint(slug, key):
    """Zero-token prose check. Returns '' on pass, else the failure lines."""
    cfg = cfg_of(slug)
    cmd = [sys.executable, os.path.join(TOOLS, "lint_prose.py"), ch_path(slug, key),
           "--book-dir", os.path.join(bdir(slug), "chapters"), "--bible", bf(slug, "bible.md"),
           "--narrator", pov(cfg, key)]
    if cfg.get("lint_bans", True):
        cmd.append("--bans")
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if p.returncode not in (0, 1):
        sys.exit(f"STOP\nThe prose check crashed on {label(key)}:\n{p.stderr.strip()[-800:]}")
    allow = set(cfg.get("allow_bans") or [])
    known = rd(bf(slug, "bible.md"), "") + rd(facts_path(slug), "")

    def defined(line):  # a name or word the bible already uses is not an unregistered foreign word
        m = re.search(r'READER CLARITY.*?"\*?([^"*]+)\*?"', line)
        return bool(m and m.group(1).strip() in known)
    fails = [l for l in p.stdout.splitlines() if l.startswith("- [")
             and not any(f": {a}]" in l for a in allow) and not defined(l)]
    fails += narrator_check(slug, key)
    if "copy" not in allow:
        for src, phrase, how in copied_lines(slug, key):
            fails.append(f'- [{how} {src.upper()}] "{short(phrase)}": these words are lifted from the {src}. '
                         "Rewrite the line in the narrator's own words.")
    if "repeat" not in allow:
        for phrase in repeated_here(slug, key):
            fails.append(f'- [REPEATED PHRASE] "{phrase}" is already in 3 or more chapters of this book. '
                         "Say it another way, or cut it.")
    return "\n".join(fails)


QUOTE_SPAN = re.compile(r'"[^"\n]*"|“[^”\n]*”')


def narrator_check(slug, key):
    """First person: the narrator is 'I'. Their own name in narration (outside dialogue) means the
    chapter slipped into the wrong voice or the wrong narrator."""
    cfg = cfg_of(slug)
    me = str(pov(cfg, key)).split()[0]
    lines = rd(ch_path(slug, key), "").splitlines()
    hits = [i + 1 for i, l in enumerate(lines)
            if not l.startswith("#") and re.search(rf"\b{re.escape(me)}\b", QUOTE_SPAN.sub("", l))]
    narration = " ".join(QUOTE_SPAN.sub("", l) for l in lines)
    out = []
    if len(hits) > 2:
        out += [f"- [NARRATOR] Line {n}: the narrator {me} is named in narration. This chapter is in {me}'s first "
                f"person: use I/me, or make clear someone else is speaking." for n in hits]
    if len(re.findall(r"\bI\b", narration)) < (5 if key == "epilogue" else 15):
        out.append(f"- [NARRATOR] The chapter is not in first person. It must be told by {me} as 'I'.")
    return out


def short(phrase, n=15):
    ws = phrase.split()
    return " ".join(ws[:n]) + (" ..." if len(ws) > n else "")


def spec_sources(slug, key):
    """The spec files a chapter must not copy from. Quoted lines planned in the outline or story file are allowed."""
    bible = rd(bf(slug, "bible.md"), "")
    # the bible's plain-words list gives phrases the prose is meant to use
    if re.search("plain[- ]words", bible, re.I):
        bible = re.sub(r"(?ms)^#+[^\n]*plain[- ]words[^\n]*$.*?(?=^#+ |\Z)", "", bible, flags=re.I)
    return {
        "bible": bible,
        "voice cards": rd(bf(slug, "voices.md"), ""),
        "world state": rd(facts_path(slug), ""),
        "story file": repeats.strip_quotes(rd(bf(slug, "story.md"), "")),
        "outline": repeats.strip_quotes(outline_block(slug, key) or ""),
        "voice samples": rd(VOICE_SAMPLES, ""),
    }


def book_names(slug):
    cfg = cfg_of(slug)
    extra = " ".join(str(cfg.get(k, "")) for k in ("heroine", "hero", "title"))
    return repeats.names_in(rd(bf(slug, "bible.md"), ""), rd(bf(slug, "story.md"), ""), extra)


def earlier_chapters(slug, key):
    keys = chapter_keys(slug)
    keys = keys[:keys.index(key)] if key in keys else keys
    return {k: rd(ch_path(slug, k), "") for k in keys if os.path.exists(ch_path(slug, k))}


def copied_lines(slug, key):
    """(source, phrase, label) for every run lifted from a spec file, near-copied from one,
    or reused word for word from an earlier chapter."""
    text = rd(ch_path(slug, key), "")
    names = book_names(slug)
    specs = spec_sources(slug, key)
    out = [(s, p, "COPIED FROM") for s, p in repeats.copied(text, specs, ignore=names)]
    out += [(s, p, "NEAR-COPY OF") for s, p in repeats.near_copied(text, specs, ignore=names, skip=[p for _, p, _ in out])]
    for k, t in earlier_chapters(slug, key).items():
        out += [(label(k), p, "REUSED FROM") for _, p in repeats.copied(text, {label(k): t}, ignore=names, need=3)]
    return out


def repeated_here(slug, key):
    """Phrases in this chapter that earlier chapters already used 3+ times between them,
    unless the bible, story file or outline uses them (a plot term or a name)."""
    plot = " " + " ".join(repeats.words(rd(bf(slug, "bible.md"), "") + " " + rd(bf(slug, "story.md"), "")
                                         + " " + rd(bf(slug, "outline.md"), ""))) + " "
    found = repeats.overused(earlier_chapters(slug, key), ignore=book_names(slug), limit=1000)
    return [p for p in repeats.in_chapter(rd(ch_path(slug, key), ""), found) if f" {p} " not in plot]


def overused_text(slug, upto=None):
    """Phrases already used in 3+ chapters (optionally only chapters before `upto`), for the editors' prompts."""
    keys = chapter_keys(slug)
    if upto is not None and upto in keys:
        keys = keys[:keys.index(upto)]
    chs = {k: rd(ch_path(slug, k), "") for k in keys if os.path.exists(ch_path(slug, k))}
    found = repeats.overused(chs, ignore=book_names(slug))
    if not found:
        return "(none yet)"
    return "\n".join(f"- {p} ({c} chapters)" for p, c in found)


def flagged_lines(text, fails):
    """The lines of the chapter a lint failure points at: by line number, or by the quoted phrase."""
    lines = text.splitlines()
    norm_lines = [" ".join(repeats.words(l)) for l in lines]
    out = set()
    for f in fails.splitlines():
        for n in re.findall(r"\bL(?:ine )?(\d+)\b", f):
            if 0 < int(n) <= len(lines):
                out.add(int(n) - 1)
        q = re.search(r'"([^"]+)"', f)
        if q:
            ws = repeats.words(q.group(1).replace("...", " "))
            probe = " ".join(ws[:6])
            if probe:
                out |= {i for i, l in enumerate(norm_lines) if probe in l}
    return out


def apply_line_fixes(text, ans, fails):
    """Apply <fix><old>..</old><new>..</new></fix> only where <old> lies inside a flagged line.
    Returns (new text, applied, rejected)."""
    allowed = flagged_lines(text, fails)
    applied, rejected = 0, 0
    for old, new in re.findall(r"<fix>\s*<old>(.*?)</old>\s*<new>(.*?)</new>\s*</fix>", ans, re.S):
        old, new = old.strip(), new.strip()
        lines = text.splitlines()
        hit = [i for i, l in enumerate(lines) if old and old in l]
        if len(hit) == 1 and hit[0] in allowed and text.count(old) == 1 and "\n" not in new:
            lines[hit[0]] = lines[hit[0]].replace(old, new)
            text = "\n".join(lines)
            applied += 1
        else:
            rejected += 1
    return text, applied, rejected


# ---------- building a job ----------

STABLE_PLAIN = "You are a careful novelist and story editor. Follow the task exactly."


def voice_model():
    """What her favourite books sound like (real scenes) plus the dialogue-and-voice part of her style guide,
    so the drafter writes natural conversation instead of rule-shaped conversation."""
    guide = rd(STYLE, "")
    keep = []
    for line in guide.splitlines():
        if re.match(r"^- \*\*(Voice & Register|Sentence Rhythm & Momentum)", line):
            keep.append(line)
    m = re.search(r"(?ms)^### Everyday Banter & Friction\n(.*?)(?=^### )", guide)
    if m:
        keep.append("Everyday banter:\n" + m.group(1).strip())
    return rd(VOICE_SAMPLES, "") + "\n\n## From her style guide\n" + "\n".join(keep)


def stable_packet(slug):
    """Identical for every chapter, in a fixed order, with no chapter number or date, so the
    helper's first read is the same every time and can be served from cache."""
    cfg = cfg_of(slug)
    return "\n\n".join([
        "You are drafting a romance novel, one chapter per task. Follow the rules exactly.",
        f"=== BOOK SETTINGS ===\nTitle: {cfg['title']}. {settings_line(cfg)}",
        "=== RULES ===\n" + rd(RULES),
        "=== VOICE MODEL ===\n" + voice_model(),
        "=== BIBLE ===\n" + rd(bf(slug, "bible.md")),
        "=== VOICE CARDS ===\n" + rd(bf(slug, "voices.md")),
        "=== STORY FILE ===\n" + rd(bf(slug, "story.md")),
        "=== RELATIONSHIP LADDER ===\n" + rd(bf(slug, "ladder.md")),
    ])


def her_notes(slug):
    return rd(bf(slug, "her-notes.md"), "(none yet)")


def last_read_notes(slug):
    d = os.path.join(bdir(slug), "reads")
    if not os.path.isdir(d):
        return "(no read-through yet)"
    files = sorted((f for f in os.listdir(d) if f.startswith("read-")), key=lambda f: os.path.getmtime(os.path.join(d, f)))
    return rd(os.path.join(d, files[-1])) if files else "(no read-through yet)"


def written_so_far(slug):
    ob = outline_blocks(rd(bf(slug, "outline.md"), ""))
    got = [ob[k] for k in chapter_keys(slug) if k in ob and os.path.exists(ch_path(slug, k))]
    return "\n\n".join(got) if got else "(nothing written yet)"


def task_text(slug, job):
    cfg = cfg_of(slug)
    f = lambda n: rd(bf(slug, n))
    s = job["step"]
    if s == "story":
        return prompt("story", settings=settings_line(cfg), premise=f("premise.md"), reader=rd(READER))
    if s == "anchors":
        return prompt("anchors", settings=settings_line(cfg), story=f("story.md"))
    if s == "bible":
        return prompt("bible", story=f("story.md"))
    if s == "voices":
        return prompt("voices", story=f("story.md"), bible=f("bible.md"), reader=rd(READER), rules=rd(RULES))
    if s == "ladder":
        return prompt("ladder", story=f("story.md"), bible=f("bible.md"), settings=settings_line(cfg))
    first = blocks(slug)[0]
    if s == "map":
        return prompt("map", story=f("story.md"), bible=f("bible.md"), ladder=f("ladder.md"), reader=rd(READER),
                      settings=settings_line(cfg), first=first[0], last=first[-1], words=cfg.get("words", 3000))
    if s == "audit":
        return prompt("audit", story=f("story.md"), bible=f("bible.md"), ladder=f("ladder.md"), reader=rd(READER),
                      map=f("map-draft.md"), outline=f("outline-draft.md"))
    if s == "fix":
        return prompt("fix", story=f("story.md"), bible=f("bible.md"), ladder=f("ladder.md"),
                      audit=f("outline-audit.md"), map=f("map-draft.md"), outline=f("outline-draft.md"))
    if s == "plan":
        keys = [norm(k) for k in job["keys"]]
        prev = [k for k in chapter_keys(slug) if os.path.exists(ch_path(slug, k))]
        return prompt("plan", first=short_label(keys[0]), last=short_label(keys[-1]),
                      keys=", ".join(short_label(k) for k in keys), settings=settings_line(cfg),
                      story=f("story.md"), bible=f("bible.md"), ladder=f("ladder.md"), reader=rd(READER),
                      map=f("map.md"), outline=written_so_far(slug), facts=rd(facts_path(slug), "(nothing recorded yet)"),
                      previous=rd(ch_path(slug, prev[-1]), "") if prev else "(no chapter written yet)",
                      read=last_read_notes(slug), her=her_notes(slug), words=cfg.get("words", 3000))
    if s == "titles":
        keys = [norm(k) for k in job["keys"]]
        return prompt("titles", chapters="\n\n".join(f"##### {short_label(k)}\n" + rd(ch_path(slug, k)) for k in keys))
    if s == "notes":
        return prompt("notes", notes=job["notes"], story=f("story.md"), rules=rd(RULES),
                      outline="\n\n".join(outline_block(slug, k) for k in chapter_keys(slug)
                                          if os.path.exists(ch_path(slug, k))))
    key = norm(job.get("key", 0))
    if s == "draft":
        keys = chapter_keys(slug)
        i = keys.index(key)
        nxt = outline_block(slug, keys[i + 1]) if i + 1 < len(keys) else "(this is the last part of the book)"
        prev = rd(ch_path(slug, keys[i - 1]), "") if i > 0 else "(this is the first chapter)"
        return prompt("draft", label=label(key), pov=pov(cfg, key), words=target_words(slug, key),
                      heading="Epilogue" if key == "epilogue" else f"Chapter {key}",
                      facts=rd(facts_path(slug), "(nothing recorded yet)"), previous=prev,
                      next_outline=nxt or "(not planned yet: end the chapter on this chapter's own turn)",
                      this_outline=outline_block(slug, key))
    if s == "lintfix":
        text = rd(ch_path(slug, key))
        nums = sorted(flagged_lines(text, job["lint"]))
        lines = text.splitlines()
        shown = "\n".join(f"{i + 1}: {lines[i]}" for i in nums) or "(see the check output)"
        return prompt("lintfix", lint=job["lint"], lines=shown, chapter=text)
    if s == "rewrite":
        return prompt("rewrite", notes=job["notes"], this_outline=outline_block(slug, key),
                      chapter=rd(ch_path(slug, key)))
    if s in ("read", "final"):
        keys = [norm(k) for k in job["keys"]]
        st = state(slug)
        left = "\n".join(f"{label(norm(k))}:\n{v}" for k, v in (st.get("leftover") or {}).items()
                         if norm(k) in keys) or "(none)"
        common = dict(story=f("story.md"), reader=rd(READER), style=rd(STYLE), her=her_notes(slug), bible=f("bible.md"),
                      facts=rd(facts_path(slug), "(nothing recorded)"), ladder=f("ladder.md"),
                      overused=overused_text(slug), leftover=left,
                      chapters="\n\n".join(f"##### {label(k).upper()}\n" + rd(ch_path(slug, k)) for k in keys))
        if s == "final":
            return prompt("final", map=f("map.md"), **common)
        return prompt("read", first=short_label(keys[0]), last=short_label(keys[-1]),
                      outline="\n\n".join(outline_block(slug, k) for k in keys), **common)
    sys.exit(f"STOP\nunknown step {s}")


def model_for(slug, step):
    cfg = cfg_of(slug)
    if step in ("draft", "lintfix", "rewrite", "titles"):
        return cfg.get("draft_model", "sonnet")
    if step in ("read", "final"):
        return cfg.get("read_model", "opus")
    return cfg.get("plan_model", "opus")


def job_id(job):
    return f"{job['step']}:{job.get('key') or '-'.join(map(str, job.get('keys') or []))}:{job.get('attempt', 0)}"


def start(slug, job):
    """Write the job files and print the CALL instruction for the thread."""
    uses_packet = job["step"] in ("draft", "lintfix", "rewrite")
    wr(work(slug, "stable.md"), stable_packet(slug) if uses_packet else STABLE_PLAIN)
    task = task_text(slug, job)
    if job.get("feedback"):
        task += ("\n\n=== YOUR LAST ANSWER COULD NOT BE USED ===\n" + job["feedback"]
                 + "\nFix exactly this, and answer in full again.")
    wr(work(slug, "task.md"), task)
    if os.path.exists(work(slug, "answer.md")):
        os.remove(work(slug, "answer.md"))
    st = state(slug)
    st["job"] = job
    tries = st.setdefault("tries", {})
    tries[job_id(job)] = tries.get(job_id(job), 0) + 1
    save_state(slug, st)
    w = rel(os.path.join(bdir(slug), ".work"))
    print("CALL")
    print(f"model: {model_for(slug, job['step'])}")
    what = span([norm(k) for k in job["keys"]]) if job.get("keys") else (job.get("key") or "")
    print(f"what: {job['step']} {what}".rstrip())
    print("prompt: |")
    print(f"  Read {w}/stable.md, then read {w}/task.md (all of it: if it is long, read it in parts until the end), "
          f"and do exactly what task.md asks. Write your complete answer, and nothing else, to {w}/answer.md "
          f"using the Write tool. Do not read or change any other file. When the file is written, reply with the single word: done.")


# ---------- taking in an answer ----------

def take_chapter(slug, key, ans, need_facts):
    text = block(ans, "chapter")
    if not text:
        raise Retry(f"The answer for {label(key)} has no <chapter> block.")
    lo, hi = word_band(slug, key)
    n = nwords(text)
    if not lo <= n <= hi:
        raise Retry(f"{label(key).capitalize()} is {n} words; it must be between {lo} and {hi}. "
                    "Cover everything the outline asks for, at the right length.")
    facts = block(ans, "facts")
    if need_facts and facts is None:
        raise Retry(f"The answer for {label(key)} has no <facts> block (write 'none' inside it if nothing is new).")
    return text, facts


def after_chapter(slug, st, key, attempt=0):
    """Run the free checks on a chapter that was just written, and queue line fixes if needed."""
    fails = lint(slug, key)
    left = st.setdefault("leftover", {})
    left.pop(str(key), None)
    if fails and attempt < FIX_ROUNDS:
        st.setdefault("queue", []).insert(0, {"step": "lintfix", "key": str(key), "lint": fails, "attempt": attempt + 1})
        return ""
    if fails:
        left[str(key)] = fails
        return f"{len(fails.splitlines())} check flag(s) left in {label(key)} after {FIX_ROUNDS} fix rounds; the next read-through gets them"
    return ""


def apply_read(slug, st, ans, keys, name):
    """Exact fixes are applied by the script; anything else becomes a rewrite job."""
    if not re.search(r"<verdict>\s*(CLEAN|FIXED)\s*</verdict>", ans):
        raise Retry("The answer has no <verdict>CLEAN</verdict> or <verdict>FIXED</verdict> line at the end.")
    wr(os.path.join(bdir(slug), "reads", name), ans)
    rewrites, applied = {}, 0
    for ch, old, new in re.findall(r'<fix chapter="([^"]+)">\s*<old>(.*?)</old>\s*<new>(.*?)</new>', ans, re.S):
        try:
            k = norm(ch.replace("Ch.", "").replace("Chapter", "").strip())
        except ValueError:
            continue
        p = ch_path(slug, k)
        t = rd(p, "")
        if t.count(old) == 1:
            wr(p, t.replace(old, new))
            applied += 1
        else:
            rewrites.setdefault(str(k), []).append(f"Replace: {old}\nWith: {new}")
    for ch, n in re.findall(r'<rewrite chapter="([^"]+)">(.*?)</rewrite>', ans, re.S):
        try:
            rewrites.setdefault(str(norm(ch.replace("Ch.", "").replace("Chapter", "").strip())), []).append(n.strip())
        except ValueError:
            continue
    for k, notes in rewrites.items():
        st.setdefault("queue", []).append({"step": "rewrite", "key": k, "notes": "\n\n".join(notes)})
    for k in keys:
        st.setdefault("leftover", {}).pop(str(k), None)
    return applied, len(rewrites)


def take_plan(slug, ans, keys, map_name, outline_name):
    """Split a planner's answer into the map and the detailed chapters, and run the plan check.
    Map lines for chapters already written never change."""
    mp, ol = block(ans, "map"), block(ans, "outline")
    if mp is None or ol is None:
        raise Retry("The answer needs a <map> block and an <outline> block.")
    written = [k for k in chapter_keys(slug) if os.path.exists(ch_path(slug, k))]
    if written:
        old, new = parse_map(rd(bf(slug, "map.md"), "")), parse_map(mp)
        for k in written:
            if k in old:
                new[k] = old[k]
        mp = "\n".join(f"{short_label(k)} | rung {new[k][0]} | {', '.join(new[k][1]) or '-'} | {new[k][2]}"
                       for k in chapter_keys(slug) if k in new)
    ol_blocks = outline_blocks(ol)
    merged = outline_blocks(rd(bf(slug, outline_name), "")) if outline_name == "outline.md" else {}
    for k in keys:
        if k in ol_blocks:
            merged[k] = ol_blocks[k]
    full_outline = "\n\n".join(merged[k] for k in chapter_keys(slug) if k in merged)
    errs = check_plan(slug, mp, full_outline, keys)
    if errs:
        raise Retry("The plan check found these problems:\n- " + "\n- ".join(errs))
    wr(bf(slug, map_name), "# Book map (one line per chapter: chapter | rung | anchor | job)\n\n" + mp)
    write_outline(slug, merged, outline_name)
    adds = re.search(r"## Bible additions\s*(.*)", ans.split("</outline>")[-1], re.S)
    if adds and adds.group(1).strip():
        wr(bf(slug, "bible.md"), rd(bf(slug, "bible.md")) + "\n\n## Added while planning\n" + adds.group(1).strip())


def ingest(slug):
    """Take in the helper's answer. Raises Retry when it can't be used. Returns a NOTE or ''."""
    st = state(slug)
    job = st.get("job")
    ans_path = work(slug, "answer.md")
    if not job:
        return ""
    if not os.path.exists(ans_path):
        raise Retry(f"The helper did not write its answer to {rel(ans_path)}.")
    ans = rd(ans_path)
    s = job["step"]
    note = ""
    if s == "story":
        errs = check_story(ans)
        if nwords(ans) < 600 or errs:
            raise Retry("The story file is incomplete:\n- " + "\n- ".join(errs or ["it is far too short."]))
        wr(bf(slug, "story.md"), ans)
    elif s == "anchors":
        errs = check_story(ans)
        if errs or nwords(ans) < nwords(rd(bf(slug, "story.md"))) * 0.8:
            raise Retry("The story file must come back whole, with both new sections:\n- " + "\n- ".join(errs or ["parts of it are missing."]))
        wr(bf(slug, "story.md"), ans)
    elif s in dict((a, b) for a, b, _ in SETUP):
        name, least = next((b, c) for a, b, c in SETUP if a == s)
        if nwords(ans) < least:
            raise Retry(f"The {s} is only {nwords(ans)} words; it must cover every section the task lists.")
        if s == "ladder" and len(parse_ladder(ans)) < 10:
            raise Retry("The ladder needs 12 to 18 rungs, each on one line ending in 'earliest chapter: N'.")
        wr(bf(slug, name), ans)
    elif s == "map":
        take_plan(slug, ans, blocks(slug)[0], "map-draft.md", "outline-draft.md")
    elif s == "audit":
        v = re.search(r"<verdict>\s*(CLEAN|PROBLEMS)\s*</verdict>", ans)
        if not v:
            raise Retry("The audit has no <verdict>CLEAN</verdict> or <verdict>PROBLEMS</verdict> line at the end.")
        wr(bf(slug, "outline-audit.md"), ans)
        if v.group(1) == "CLEAN":  # nothing to fix: the drafts become the plan, and the fix call is skipped
            wr(bf(slug, "map.md"), rd(bf(slug, "map-draft.md")))
            wr(bf(slug, "outline.md"), rd(bf(slug, "outline-draft.md")))
            note = "outline audit came back clean; the fix step was skipped"
        else:
            st.setdefault("queue", []).insert(0, {"step": "fix"})
    elif s == "fix":
        take_plan(slug, ans, blocks(slug)[0], "map.md", "outline.md")
    elif s == "plan":
        keys = [norm(k) for k in job["keys"]]
        written = [k for k in chapter_keys(slug) if os.path.exists(ch_path(slug, k))]
        take_plan(slug, ans, keys, "map.md", "outline.md")
        note = f"planned {span(keys)}" + (f" after {span(written[-1:])}" if written else "")
    elif s == "notes":
        note = take_notes(slug, st, ans)
    elif s in ("draft", "rewrite"):
        key = norm(job["key"])
        text, facts = take_chapter(slug, key, ans, need_facts=(s == "draft"))
        wr(ch_path(slug, key), text)
        if s == "draft" and good_title(block(ans, "title")):
            save_title(slug, key, good_title(block(ans, "title")))
        if s == "draft":
            n_open, limit = merge_facts(slug, key, facts)
            if n_open > limit:
                note = f"{n_open} open threads after {label(key)} (limit {limit}); the next chapter is told to close one"
        more = after_chapter(slug, st, key)
        note = "; ".join(x for x in (note, more) if x)
    elif s == "lintfix":
        key = norm(job["key"])
        if not re.search(r"<fix>", ans) and "<nofix" not in ans:
            raise Retry("The answer has no <fix> blocks.")
        text, applied, rejected = apply_line_fixes(rd(ch_path(slug, key)), ans, job["lint"])
        wr(ch_path(slug, key), text)
        if rejected:
            note = f"{rejected} line fix(es) in {label(key)} were refused because they changed text outside the flagged lines"
        more = after_chapter(slug, st, key, job.get("attempt", 1))
        note = "; ".join(x for x in (note, more) if x)
    elif s == "titles":
        keys = [norm(k) for k in job["keys"]]
        got = {}
        for ch, t in re.findall(r'<title chapter="([^"]+)">(.*?)</title>', ans, re.S):
            try:
                got[norm(ch.replace("Ch.", "").replace("Chapter", "").strip())] = good_title(t)
            except ValueError:
                continue
        bad = [short_label(k) for k in keys if not got.get(k)]
        if bad:
            raise Retry("These parts need a title of 1 to 6 words, with no colon: " + ", ".join(bad) + ".")
        for k in keys:
            save_title(slug, k, got[k])
        note = f"titles written for {span(keys)}"
    elif s == "read":
        keys = [norm(k) for k in job["keys"]]
        applied, n_rw = apply_read(slug, st, ans, keys, f"read-{keys[0]}-{keys[-1]}.md")
        st["read"] = sorted(set(st.get("read", [])) | {str(k) for k in keys}, key=lambda x: (x == "epilogue", int(x) if x != "epilogue" else 0))
        st["reread"] = [k for k in st.get("reread", []) if norm(k) not in keys]
        note = f"read-through {span(keys)}: {applied} line fixes applied, {n_rw} chapter(s) to revise"
    elif s == "final":
        keys = [norm(k) for k in job["keys"]]
        applied, n_rw = apply_read(slug, st, ans, keys, "read-whole-book.md")
        st["final_done"] = True
        note = f"whole-book read: {applied} line fixes applied, {n_rw} chapter(s) to revise"
    st["job"] = None
    st.get("tries", {}).pop(job_id(job), None)
    save_state(slug, st)
    os.remove(ans_path)
    git_save(slug, f"{s} {job.get('key', '') or ''}".strip())
    return note


def take_notes(slug, st, ans):
    """Her notes, sorted by the helper: style rules, story notes for the planner, chapters to revise."""
    style, story, replan = block(ans, "style"), block(ans, "story"), block(ans, "replan")
    chapters = re.findall(r'<chapter n="([^"]+)">(.*?)</chapter>', ans, re.S)
    if style is None or story is None or replan is None:
        raise Retry("The answer needs <style>, <story> and <replan> blocks (write 'none' or 'no' inside when empty).")
    job = st["job"]
    raw = job["notes"].strip()
    log = rd(bf(slug, "her-notes.md"), "# Her notes (every planner and editor reads these)\n")
    log += f"\n\n## Notes {len(re.findall(r'^## Notes', log, re.M)) + 1}\n\n**In her words:**\n\n{raw}\n"
    if story.lower() not in ("none", ""):
        log += f"\n**For the story:**\n{story}\n"
    wr(bf(slug, "her-notes.md"), log)
    rules_added = 0
    if style.lower() not in ("none", ""):
        rules = rd(RULES)
        lines = [l.strip() for l in style.splitlines() if l.strip()]
        lines = ["- " + l.lstrip("-* ").strip() for l in lines]
        if "## From her notes" not in rules:
            rules += "\n\n## From her notes\n"
        wr(RULES, rules.rstrip() + "\n" + "\n".join(lines))
        rules_added = len(lines)
        subprocess.run(["git", "add", RULES], cwd=REPO, capture_output=True)
    queued = []
    for ch, what in chapters:
        try:
            k = norm(ch)
        except ValueError:
            continue
        if os.path.exists(ch_path(slug, k)):
            st.setdefault("queue", []).append({"step": "rewrite", "key": str(k), "notes": "Her notes on this chapter:\n" + what.strip()})
            st.setdefault("reread", []).append(str(k))
            queued.append(short_label(k))
    replanned = []
    if replan.strip().lower().startswith("y"):
        ob = outline_blocks(rd(bf(slug, "outline.md"), ""))
        for k in chapter_keys(slug):
            if k in ob and not os.path.exists(ch_path(slug, k)):
                del ob[k]
                replanned.append(short_label(k))
        write_outline(slug, ob)
    wr(bf(slug, ".approved-pilot"), "approved with her notes")
    return (f"her notes: {rules_added} style rule(s) added, chapters to revise: {', '.join(queued) or 'none'}, "
            f"re-planning: {', '.join(replanned) or 'none'}")


# ---------- deciding the next job ----------

def next_job(slug):
    cfg = cfg_of(slug)
    st = state(slug)
    if st.get("queue"):
        job = st["queue"].pop(0)
        save_state(slug, st)
        return job
    story = rd(bf(slug, "story.md"), "")
    if not story:
        if "(Paste" in rd(bf(slug, "premise.md")):
            return ("STOP", f"Paste Gemini's final premise into {rel(bf(slug, 'premise.md'))} first.")
        return {"step": "story"}
    if check_story(story) and not os.path.exists(bf(slug, ".approved-story")):
        return {"step": "anchors"}
    if not os.path.exists(bf(slug, ".approved-story")):
        return ("STOP", f"The story file is ready: {rel(bf(slug, 'story.md'))}. "
                        "Read it (about 10 minutes) and edit anything. Say 'approve the story' to continue.")
    errs = check_story(story)
    if errs:
        return ("STOP", "The approved story file can't be used for planning:\n- " + "\n- ".join(errs)
                + f"\nFix {rel(bf(slug, 'story.md'))}, then run next again.")
    for s, name, _ in SETUP:
        if not os.path.exists(bf(slug, name)):
            return {"step": s}
    if not os.path.exists(bf(slug, "map.md")):
        if not os.path.exists(bf(slug, "map-draft.md")):
            return {"step": "map"}
        return {"step": "audit"}

    keys = chapter_keys(slug)
    pilot = cfg.get("pilot", 3)
    read = set(st.get("read", []))
    redo = [norm(k) for k in st.get("reread", [])]
    if redo and all(os.path.exists(ch_path(slug, k)) for k in redo):
        return {"step": "read", "keys": [str(k) for k in sorted(set(redo), key=keys.index)]}
    # read-throughs happen at the pilot and at the end of every block
    stops = {keys[pilot]} | {b[0] for b in blocks(slug)[1:]}
    for i, key in enumerate(keys):
        if os.path.exists(ch_path(slug, key)):
            continue
        unread = [k for k in keys[:i] if str(k) not in read]
        if unread and key in stops:
            return {"step": "read", "keys": [str(k) for k in unread]}
        if i == pilot and not os.path.exists(bf(slug, ".approved-pilot")):
            if missing_titles(slug):
                return {"step": "titles", "keys": [str(k) for k in missing_titles(slug)]}
            return ("STOP", f"Pilot ready: chapters 1-{pilot} are drafted and read through. "
                            f"Reader page: {rel(build_reader(slug))}. Ask her to read them, then say "
                            f"'approve the pilot', or send her notes in her own words.")
        if not outline_block(slug, key):
            todo = [k for k in block_of(slug, key) if not os.path.exists(ch_path(slug, k))]
            return {"step": "plan", "keys": [str(k) for k in todo]}
        return {"step": "draft", "key": str(key)}
    unread = [k for k in keys if str(k) not in read]
    if unread:
        return {"step": "read", "keys": [str(k) for k in unread]}
    if not st.get("final_done"):
        return {"step": "final", "keys": [str(k) for k in keys]}
    if missing_titles(slug):
        return {"step": "titles", "keys": [str(k) for k in missing_titles(slug)]}
    return ("DONE", f"The book is finished. Reader page: {rel(build_reader(slug))}\n"
                    "Three optional questions for her when she's done (send her answers with `notes`): "
                    "Was the heat right, too warm, or not warm enough? Did she skim anywhere? Which moment did she love?")


def build_reader(slug):
    keys = chapter_keys(slug)
    cfg, ts = cfg_of(slug), titles(slug)
    have = [k for k in keys if os.path.exists(ch_path(slug, k))]
    meta = [{"title": ts.get(str(k), ""), "pov": pov(cfg, k)} for k in have]
    out = bf(slug, "reader.html")
    subprocess.run([sys.executable, os.path.join(TOOLS, "build_reader.py"), *[ch_path(slug, k) for k in have],
                    "-o", out, "--title", cfg["title"], "--book", slug, "--meta", json.dumps(meta)],
                   check=True, capture_output=True)
    git_save(slug, "reader page")
    return out


# ---------- commands ----------

def cmd_new(slug, title, heroine, hero):
    d = bdir(slug)
    if os.path.exists(d):
        sys.exit(f"{rel(d)} already exists")
    t = rd(os.path.join(TOOLS, "book-template.yaml"))
    wr(os.path.join(d, "book.yaml"), t.replace("TITLE", title).replace("HEROINE", heroine).replace("HERO", hero))
    wr(os.path.join(d, "premise.md"), "# Premise\n\n(Paste Gemini's final premise here, from step 1.)")
    git_save(slug, "new book")
    print(f"Made {rel(d)}/. Next: put the premise in premise.md, then run: next {slug}")


def cmd_next(slug):
    try:
        note = ingest(slug)
    except Retry as r:
        st = state(slug)
        job = dict(st["job"])
        if st.get("tries", {}).get(job_id(job), 0) >= TRIES:
            print("STOP")
            print(f"The '{job['step']}' step failed {TRIES} times, so I stopped instead of guessing. Last problem: {r}\n"
                  f"To try again, say 'retry'; to change course, edit the book's files first.")
            return
        print(f"NOTE: the '{job['step']}' step's answer couldn't be used ({' '.join(str(r).split())[:240]}); running it once more")
        job["feedback"] = str(r)
        start(slug, job)
        return
    if note:
        print(f"NOTE: {note}")
    job = next_job(slug)
    if isinstance(job, tuple):
        print(job[0])
        print(job[1])
        return
    start(slug, job)


def cmd_retry(slug):
    st = state(slug)
    job = st.get("job")
    if not job:
        sys.exit("Nothing to retry. Run: next " + slug)
    st["tries"] = {}
    save_state(slug, st)
    job = dict(job)
    job.pop("feedback", None)
    start(slug, job)


def cmd_approve(slug, what):
    if what not in ("story", "pilot"):
        sys.exit("approve story|pilot")
    if what == "story":
        errs = check_story(rd(bf(slug, "story.md"), ""))
        if errs:
            sys.exit("STOP\nThe story file isn't ready to approve:\n- " + "\n- ".join(errs))
    wr(bf(slug, f".approved-{what}"), "approved")
    git_save(slug, f"{what} approved")
    print(f"Approved {what}. Run: next {slug}")


def cmd_notes(slug, path):
    """Her notes, in her own words. A helper sorts them; then `next` carries on."""
    notes = rd(path).strip()
    if not notes:
        sys.exit("The notes file is empty.")
    st = state(slug)
    if st.get("job"):
        sys.exit("A helper step is still open. Run `next` until it prints STOP, then send the notes.")
    st.setdefault("queue", []).insert(0, {"step": "notes", "notes": notes})
    save_state(slug, st)
    print(f"Her notes are queued. Run: next {slug}")


def cmd_status(slug):
    have = [n for n in ["premise.md", "story.md", "bible.md", "voices.md", "ladder.md", "map.md", "outline.md", "her-notes.md"]
            if os.path.exists(bf(slug, n))]
    chs = sorted(os.listdir(os.path.join(bdir(slug), "chapters"))) if os.path.isdir(os.path.join(bdir(slug), "chapters")) else []
    planned = sorted(outline_blocks(rd(bf(slug, "outline.md"), "")), key=chapter_keys(slug).index)
    st = state(slug)
    print(f"files: {', '.join(have)}")
    print(f"chapters written: {len(chs)} of {len(chapter_keys(slug))}  planned up to: "
          f"{short_label(planned[-1]) if planned else 'none'}  read: {len(st.get('read', []))}")
    print(f"pending: {(st.get('job') or {}).get('step') or 'none'}, queue {len(st.get('queue', []))}, "
          f"flags left for the read-through: {', '.join(st.get('leftover', {})) or 'none'}")


def cmd_redo(slug, key):
    """Draft a chapter again from its plan: its text, its world-state notes and its read-through go."""
    k = norm(key)
    st = state(slug)
    if st.get("job"):
        sys.exit("A helper step is still open. Run `next` until it prints STOP, then redo.")
    p = ch_path(slug, k)
    if os.path.exists(p):
        os.remove(p)
    drop_facts(slug, k)
    save_title(slug, k, None)
    st["read"] = [x for x in st.get("read", []) if norm(x) != k]
    st.setdefault("leftover", {}).pop(str(k), None)
    st["queue"] = [j for j in st.get("queue", []) if norm(j.get("key", 0) or 0) != k]
    later = [x for x in chapter_keys(slug) if x != k and os.path.exists(ch_path(slug, x))
             and chapter_keys(slug).index(x) > chapter_keys(slug).index(k)]
    if later:  # chapters after it already exist: draft it now and read it on its own
        st["queue"].insert(0, {"step": "draft", "key": str(k)})
        st.setdefault("reread", []).append(str(k))
    save_state(slug, st)
    git_save(slug, f"redo {label(k)}")
    print(f"Removed {rel(p)} and its world-state notes. `next` will draft it again.")


def main():
    a = sys.argv[1:]
    if a[:1] == ["lock"]:
        return cmd_lock()
    check_locked()
    if len(a) < 2:
        sys.exit(__doc__)
    cmd, slug, rest = a[0], a[1], a[2:]
    fn = {"new": cmd_new, "next": cmd_next, "approve": cmd_approve, "status": cmd_status, "notes": cmd_notes,
          "redo": cmd_redo, "retry": cmd_retry, "reader": lambda s: print(rel(build_reader(s)))}.get(cmd)
    if not fn:
        sys.exit(__doc__)
    fn(slug, *rest)


if __name__ == "__main__":
    main()
