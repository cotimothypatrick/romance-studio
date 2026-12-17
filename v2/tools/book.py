#!/usr/bin/env python3
"""Romance Studio v2 runner, for cloud threads. Zero tokens itself.

The thread only ever runs `next` and does what it prints:
  CALL  -> start ONE fresh helper agent with the printed model and the printed prompt,
           wait for it, then run `next` again.
  STOP  -> tell T the printed message and wait for T.
  DONE  -> the book is finished.

  python v2/tools/book.py new <slug> "<Title>" <Heroine> <Hero>
  python v2/tools/book.py next <slug>
  python v2/tools/book.py approve <slug> story|pilot
  python v2/tools/book.py status <slug>
  python v2/tools/book.py redo <slug> <chapter>     # delete a chapter so `next` drafts it again
  python v2/tools/book.py reader <slug>
"""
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
    "story": "2-story-file",
    "bible": "3-bible-voices-ladder", "voices": "3-bible-voices-ladder", "ladder": "3-bible-voices-ladder",
    "outline": "4-outline", "audit": "4-outline", "fix": "4-outline",
    "draft": "5-drafting", "lintfix": "5-drafting",
    "read": "6-read-through", "rewrite": "6-read-through",
}
RULES = os.path.join(V2, "5-drafting", "RULES.md")
READER = os.path.join(TOOLS, "reader-profile.md")
PLAN = ["bible", "voices", "ladder", "outline", "audit", "fix"]
OUT = {"bible": "bible.md", "voices": "voices.md", "ladder": "ladder.md", "outline": "outline-draft.md",
       "audit": "outline-audit.md", "fix": "outline.md"}


# ---------- files ----------

def bdir(slug):
    return os.path.join(V2, "books", slug)


def rel(p):
    return os.path.relpath(p, REPO).replace(os.sep, "/")


def rd(path, default=None):
    if not os.path.exists(path):
        if default is None:
            sys.exit(f"Missing file: {rel(path)}")
        return default
    with open(path, encoding="utf-8") as f:
        return f.read()


def wr(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.rstrip() + "\n")


def work(slug, name):
    return os.path.join(bdir(slug), ".work", name)


def cfg_of(slug):
    return yaml.safe_load(rd(os.path.join(bdir(slug), "book.yaml")))


def chapter_range(cfg):
    """book.yaml `chapters` is a range like "24-28" (or one number). Returns (low, high)."""
    nums = [int(n) for n in re.findall(r"\d+", str(cfg.get("chapters", "24-28")))] or [24, 28]
    return min(nums), max(nums)


def chapter_count(cfg, story):
    """The count the story file picked ("**Chapters:** N"), kept inside the book's range.
    Falls back to the range as text when the story file names none (e.g. a salvaged story)."""
    lo, hi = chapter_range(cfg)
    m = re.search(r"\*\*Chapters:?\*\*:?\s*(\d+)", story or "")
    if m:
        return str(min(max(int(m.group(1)), lo), hi))
    return str(lo) if lo == hi else f"{lo} to {hi} (as many as the story needs)"


def settings_line(cfg):
    lo, hi = chapter_range(cfg)
    length = f"{lo} chapters" if lo == hi else f"{lo} to {hi} chapters (pick the number the plot needs)"
    return (f"narrators: {cfg['heroine']} narrates odd chapters, {cfg['hero']} even chapters and the epilogue; "
            f"heat {cfg.get('heat', '2.5')} (fade before explicit anatomy); {length}, each "
            f"of about {cfg.get('words', 3000)} words.")


def prompt(name, **kw):
    text = rd(os.path.join(V2, STEP[name], name + "-prompt.md"))
    for k, v in kw.items():
        text = text.replace("{" + k + "}", str(v))
    return text


def block(text, tag):
    m = re.search(rf"<{tag}>\s*(.*?)\s*</{tag}>", text, re.S)
    return m.group(1).strip() if m else None


def state(slug):
    return json.loads(rd(work(slug, "state.json"), "{}"))


def save_state(slug, st):
    wr(work(slug, "state.json"), json.dumps(st, indent=1))


def git_save(slug, msg):
    if not cfg_of(slug).get("commit", True):
        return
    subprocess.run(["git", "add", "-A", bdir(slug)], cwd=REPO, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", f"{cfg_of(slug)['title']}: {msg}"], cwd=REPO, capture_output=True)


# ---------- outline helpers ----------

def chapter_keys(slug):
    outline = rd(os.path.join(bdir(slug), "outline.md"))
    keys = [int(n) for n in re.findall(r"^## Chapter (\d+)\s*$", outline, re.M)]
    if re.search(r"^## Epilogue\s*$", outline, re.M):
        keys.append("epilogue")
    return keys


def outline_block(slug, key):
    outline = rd(os.path.join(bdir(slug), "outline.md"))
    head = r"## Epilogue" if key == "epilogue" else rf"## Chapter {key}"
    m = re.search(rf"^{head}\s*$(.*?)(?=^## |\Z)", outline, re.M | re.S)
    return m.group(0).strip() if m else ""


def ch_path(slug, key):
    name = "epilogue.md" if key == "epilogue" else f"ch{int(key):02d}.md"
    return os.path.join(bdir(slug), "chapters", name)


def norm(k):
    return "epilogue" if str(k).lower().startswith("ep") else int(k)


def label(key):
    return "the epilogue" if key == "epilogue" else f"chapter {key}"


def pov(cfg, key):
    if key == "epilogue":
        return cfg["hero"]
    return cfg["heroine"] if int(key) % 2 else cfg["hero"]


# ---------- world state ----------

KINDS = [("LOCATION", "Places"), ("OBJECT", "Objects"), ("CHARACTER", "People: current state"),
         ("KNOWS", "Who knows what"), ("THREAD", "Open threads")]


def facts_path(slug):
    return os.path.join(bdir(slug), "world-state.md")


def merge_facts(slug, key, text):
    """Places, objects and knowledge accumulate per name; a person's state and a thread's status
    are replaced by the newest entry; closed threads drop out of the rendered file."""
    path = os.path.join(bdir(slug), "world-state.json")
    st = json.loads(rd(path, "{}"))
    tag = "Ep" if key == "epilogue" else f"Ch.{key}"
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
    out = ["# World state (rebuilt by the script after every chapter; do not edit by hand)"]
    for kind, title in KINDS:
        items = st.get(kind, {})
        if kind == "THREAD":
            items = {n: v for n, v in items.items() if not v[-1].lower().startswith("closed")}
        if items:
            out.append(f"\n## {title}")
            out += [f"- **{n}:** " + "; ".join(items[n]) for n in sorted(items, key=str.lower)]
    open_threads = [n for n, v in st.get("THREAD", {}).items() if not v[-1].lower().startswith("closed")]
    limit = cfg_of(slug).get("max_open_threads", 4)
    if len(open_threads) > limit:
        out.insert(1, f"\n**Too many open threads ({len(open_threads)}, limit {limit}).** "
                      "Do not open a new one; move toward closing one, as the outline allows.")
    wr(facts_path(slug), "\n".join(out))
    return len(open_threads), limit


# ---------- lint ----------

def lint(slug, key):
    """Zero-token prose check. Returns '' on pass, else the failure lines."""
    cfg = cfg_of(slug)
    cmd = [sys.executable, os.path.join(TOOLS, "lint_prose.py"), ch_path(slug, key),
           "--book-dir", os.path.join(bdir(slug), "chapters")]
    if cfg.get("lint_bans", True):
        cmd.append("--bans")
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    allow = set(cfg.get("allow_bans") or [])
    known = rd(os.path.join(bdir(slug), "bible.md"), "") + rd(facts_path(slug), "")

    def defined(line):  # a name or word the bible already uses is not an unregistered foreign word
        m = re.search(r'READER CLARITY.*?"\*?([^"*]+)\*?"', line)
        return bool(m and m.group(1).strip() in known)
    fails = [l for l in p.stdout.splitlines() if l.startswith("- [")
             and not any(f": {a}]" in l for a in allow) and not defined(l)]
    if "copy" not in allow:
        for src, phrase, how in copied_lines(slug, key):
            fails.append(f'- [{how} {src.upper()}] "{short(phrase)}": these words are lifted from the {src}. '
                         "Rewrite the line in the narrator's own words.")
    if "repeat" not in allow:
        for phrase in repeated_here(slug, key):
            fails.append(f'- [REPEATED PHRASE] "{phrase}" is already in 3 or more chapters of this book. '
                         "Say it another way, or cut it.")
    return "\n".join(fails)


def short(phrase, n=15):
    ws = phrase.split()
    return " ".join(ws[:n]) + (" ..." if len(ws) > n else "")


def spec_sources(slug, key):
    """The spec files a chapter must not copy from. Quoted lines planned in the outline or story file are allowed."""
    d = bdir(slug)
    bible = rd(os.path.join(d, "bible.md"), "")
    # the bible's plain-words list gives phrases the prose is meant to use
    bible = re.sub(r"(?ms)^#+[^\n]*plain[- ]words[^\n]*$.*?(?=^#+ |\Z)", "", bible, flags=re.I) if re.search("plain[- ]words", bible, re.I) else bible
    return {
        "bible": bible,
        "voice cards": rd(os.path.join(d, "voices.md"), ""),
        "world state": rd(facts_path(slug), ""),
        "story file": repeats.strip_quotes(rd(os.path.join(d, "story.md"), "")),
        "outline": repeats.strip_quotes(outline_block(slug, key) or ""),
    }


def book_names(slug):
    d = bdir(slug)
    cfg = cfg_of(slug)
    extra = " ".join(str(cfg.get(k, "")) for k in ("heroine", "hero", "title"))
    return repeats.names_in(rd(os.path.join(d, "bible.md"), ""), rd(os.path.join(d, "story.md"), ""), extra)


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
    d = bdir(slug)
    plot = " " + " ".join(repeats.words(rd(os.path.join(d, "bible.md"), "") + " " + rd(os.path.join(d, "story.md"), "")
                                         + " " + rd(os.path.join(d, "outline.md"), ""))) + " "
    found = repeats.overused(earlier_chapters(slug, key), ignore=book_names(slug), limit=1000)
    return [p for p in repeats.in_chapter(rd(ch_path(slug, key), ""), found) if f" {p} " not in plot]


def overused_text(slug, upto=None):
    """Phrases already used in 3+ chapters (optionally only chapters before `upto`), as a list for a prompt."""
    keys = chapter_keys(slug)
    if upto is not None and upto in keys:
        keys = keys[:keys.index(upto)]
    chs = {k: rd(ch_path(slug, k), "") for k in keys if os.path.exists(ch_path(slug, k))}
    found = repeats.overused(chs, ignore=book_names(slug))
    if not found:
        return "(none yet)"
    return "\n".join(f"- {p} ({c} chapters)" for p, c in found)


# ---------- building a job ----------

STABLE_PLAIN = "You are a careful novelist and story editor. Follow the task exactly."


def stable_packet(slug):
    """Identical for every chapter, in a fixed order, with no chapter number or date, so the
    helper's first read is the same every time and can be served from cache."""
    cfg = cfg_of(slug)
    d = bdir(slug)
    return "\n\n".join([
        "You are drafting a romance novel, one chapter per task. Follow the rules exactly.",
        f"=== BOOK SETTINGS ===\nTitle: {cfg['title']}. {settings_line(cfg)}",
        "=== RULES ===\n" + rd(RULES),
        "=== BIBLE ===\n" + rd(os.path.join(d, "bible.md")),
        "=== VOICE CARDS ===\n" + rd(os.path.join(d, "voices.md")),
        "=== STORY FILE ===\n" + rd(os.path.join(d, "story.md")),
        "=== RELATIONSHIP LADDER ===\n" + rd(os.path.join(d, "ladder.md")),
    ])


def task_text(slug, job):
    cfg = cfg_of(slug)
    d = bdir(slug)
    f = lambda n: rd(os.path.join(d, n))
    s = job["step"]
    if s == "story":
        return prompt("story", settings=settings_line(cfg), premise=f("premise.md"), reader=rd(READER))
    if s == "bible":
        return prompt("bible", story=f("story.md"))
    if s == "voices":
        return prompt("voices", story=f("story.md"), bible=f("bible.md"), reader=rd(READER), rules=rd(RULES))
    if s == "ladder":
        return prompt("ladder", story=f("story.md"), bible=f("bible.md"))
    if s == "outline":
        return prompt("outline", story=f("story.md"), bible=f("bible.md"), ladder=f("ladder.md"),
                      settings=settings_line(cfg), chapters=chapter_count(cfg, f("story.md")), words=cfg.get("words", 3000))
    if s == "audit":
        return prompt("audit", story=f("story.md"), bible=f("bible.md"), ladder=f("ladder.md"),
                      outline=f("outline-draft.md"))
    if s == "fix":
        return prompt("fix", story=f("story.md"), bible=f("bible.md"), ladder=f("ladder.md"),
                      audit=f("outline-audit.md"), outline=f("outline-draft.md"))
    key = norm(job.get("key", 0))
    if s == "draft":
        keys = chapter_keys(slug)
        i = keys.index(key)
        nxt = outline_block(slug, keys[i + 1]) if i + 1 < len(keys) else "(this is the last part of the book)"
        prev = rd(ch_path(slug, keys[i - 1]), "") if i > 0 else "(this is the first chapter)"
        return prompt("draft", label=label(key), pov=pov(cfg, key), words=cfg.get("words", 3000),
                      heading="Epilogue" if key == "epilogue" else f"Chapter {key}",
                      facts=rd(facts_path(slug), "(nothing recorded yet)"), previous=prev,
                      next_outline=nxt, this_outline=outline_block(slug, key),
                      overused=overused_text(slug, upto=key))
    if s == "lintfix":
        return prompt("lintfix", lint=job["lint"], chapter=rd(ch_path(slug, key)))
    if s == "rewrite":
        return prompt("rewrite", notes=job["notes"], this_outline=outline_block(slug, key),
                      chapter=rd(ch_path(slug, key)))
    if s == "read":
        keys = [norm(k) for k in job["keys"]]
        return prompt("read", first=keys[0], last=keys[-1], bible=f("bible.md"),
                      facts=rd(facts_path(slug), "(nothing recorded)"), ladder=f("ladder.md"),
                      outline="\n\n".join(outline_block(slug, k) for k in keys),
                      chapters="\n\n".join(f"##### {label(k).upper()}\n" + rd(ch_path(slug, k)) for k in keys),
                      overused=overused_text(slug))
    sys.exit(f"unknown step {s}")


def model_for(slug, step):
    cfg = cfg_of(slug)
    if step in ("draft", "lintfix", "rewrite"):
        return cfg.get("draft_model", "sonnet")
    if step == "read":
        return cfg.get("read_model", "opus")
    return cfg.get("plan_model", "opus")


def start(slug, job):
    """Write the job files and print the CALL instruction for the thread."""
    uses_packet = job["step"] in ("draft", "lintfix", "rewrite")
    wr(work(slug, "stable.md"), stable_packet(slug) if uses_packet else STABLE_PLAIN)
    wr(work(slug, "task.md"), task_text(slug, job))
    if os.path.exists(work(slug, "answer.md")):
        os.remove(work(slug, "answer.md"))
    st = state(slug)
    st["job"] = job
    save_state(slug, st)
    w = rel(os.path.join(bdir(slug), ".work"))
    print("CALL")
    print(f"model: {model_for(slug, job['step'])}")
    print(f"what: {job['step']} {job.get('key', '') or ''}".rstrip())
    print("prompt: |")
    print(f"  Read {w}/stable.md, then read {w}/task.md, and do exactly what task.md asks. "
          f"Write your complete answer, and nothing else, to {w}/answer.md using the Write tool. "
          f"Do not read or change any other file. When the file is written, reply with the single word: done.")


# ---------- taking in an answer ----------

def ingest(slug):
    st = state(slug)
    job = st.get("job")
    ans_path = work(slug, "answer.md")
    if not job:
        return
    if not os.path.exists(ans_path):
        sys.exit(f"WAITING: the helper for '{job['step']}' has not written {rel(ans_path)} yet. "
                 "Run the same CALL again.")
    ans = rd(ans_path)
    d = bdir(slug)
    s = job["step"]
    queue = st.setdefault("queue", [])
    note = ""
    if s == "story":
        wr(os.path.join(d, "story.md"), ans)
    elif s in OUT:
        if s == "fix" and "## Bible additions" in ans:
            ans, adds = ans.split("## Bible additions", 1)
            wr(os.path.join(d, "bible.md"), rd(os.path.join(d, "bible.md")) + "\n\n## Added at outline fix\n" + adds.strip())
        wr(os.path.join(d, OUT[s]), ans)
    elif s in ("draft", "lintfix", "rewrite"):
        key = norm(job["key"])
        text = block(ans, "chapter")
        if not text:
            sys.exit(f"The helper's answer for {label(key)} has no <chapter> block. Run the same CALL again.")
        wr(ch_path(slug, key), text)
        if s == "draft":
            n_open, limit = merge_facts(slug, key, block(ans, "facts"))
            if n_open > limit:
                note = f"{n_open} open threads after {label(key)} (limit {limit}); the next chapter is told to close one"
        attempt = job.get("attempt", 0)
        fails = lint(slug, key)
        if fails and attempt < 2:
            queue.insert(0, {"step": "lintfix", "key": job["key"], "lint": fails, "attempt": attempt + 1})
        elif fails:
            note = (note + "; " if note else "") + f"lint flags left in {label(key)} (the next read-through sees the chapter)"
    elif s == "read":
        keys = [norm(k) for k in job["keys"]]
        wr(os.path.join(d, "reads", f"read-{keys[0]}-{keys[-1]}.md"), ans)
        rewrites, applied = {}, 0
        for ch, old, new in re.findall(r'<fix chapter="([^"]+)">\s*<old>(.*?)</old>\s*<new>(.*?)</new>', ans, re.S):
            p = ch_path(slug, norm(ch))
            t = rd(p, "")
            if t.count(old) == 1:
                wr(p, t.replace(old, new))
                applied += 1
            else:
                rewrites.setdefault(str(norm(ch)), []).append(f"Replace: {old}\nWith: {new}")
        for ch, n in re.findall(r'<rewrite chapter="([^"]+)">(.*?)</rewrite>', ans, re.S):
            rewrites.setdefault(str(norm(ch)), []).append(n.strip())
        for k, notes in rewrites.items():
            queue.append({"step": "rewrite", "key": k, "notes": "\n\n".join(notes)})
        st["read_upto"] = str(keys[-1])
        note = f"read-through {keys[0]}-{keys[-1]}: {applied} line fixes applied, {len(rewrites)} chapter(s) to revise"
    st["job"] = None
    save_state(slug, st)
    os.remove(ans_path)
    git_save(slug, f"{s} {job.get('key', '') or ''}".strip())
    if note:
        print(f"NOTE: {note}")


# ---------- deciding the next job ----------

def next_job(slug):
    d = bdir(slug)
    cfg = cfg_of(slug)
    st = state(slug)
    if st.get("queue"):
        job = st["queue"].pop(0)
        save_state(slug, st)
        return job
    if not os.path.exists(os.path.join(d, "story.md")):
        if "(Paste" in rd(os.path.join(d, "premise.md")):
            return ("STOP", f"Paste Gemini's final premise into {rel(os.path.join(d, 'premise.md'))} first.")
        return {"step": "story"}
    if not os.path.exists(os.path.join(d, ".approved-story")):
        return ("STOP", f"The story file is ready: {rel(os.path.join(d, 'story.md'))}. "
                        "Read it (about 10 minutes) and edit anything. Say 'approve the story' to continue.")
    for s in PLAN:
        if not os.path.exists(os.path.join(d, OUT[s])):
            return {"step": s}
    keys = chapter_keys(slug)
    pilot = cfg.get("pilot", 3)
    every = cfg.get("read_every", 5)
    done_upto = st.get("read_upto")
    read_from = keys.index(norm(done_upto)) + 1 if done_upto else 0
    for i, key in enumerate(keys):
        if os.path.exists(ch_path(slug, key)):
            continue
        # every chapter before this one exists; is a read-through due first?
        unread = keys[read_from:i]
        due = len(unread) >= (pilot if read_from == 0 else every)
        if unread and due:
            return {"step": "read", "keys": [str(k) for k in unread]}
        if i == pilot and not os.path.exists(os.path.join(d, ".approved-pilot")):
            return ("STOP", f"Pilot ready: chapters 1-{pilot} are drafted and read through. "
                            f"Reader page: {rel(build_reader(slug))}. Ask her to read them, then send her notes "
                            "or say 'approve the pilot' to draft the rest.")
        return {"step": "draft", "key": str(key)}
    unread = keys[read_from:]
    if unread:
        return {"step": "read", "keys": [str(k) for k in unread]}
    return ("DONE", f"The book is finished. Reader page: {rel(build_reader(slug))}")


def build_reader(slug):
    keys = chapter_keys(slug)
    files = [ch_path(slug, k) for k in keys if os.path.exists(ch_path(slug, k))]
    out = os.path.join(bdir(slug), "reader.html")
    subprocess.run([sys.executable, os.path.join(TOOLS, "build_reader.py"), *files, "-o", out,
                    "--title", cfg_of(slug)["title"], "--book", slug], check=True, capture_output=True)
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
    ingest(slug)
    job = next_job(slug)
    if isinstance(job, tuple):
        print(job[0])
        print(job[1])
        return
    start(slug, job)


def cmd_approve(slug, what):
    if what not in ("story", "pilot"):
        sys.exit("approve story|pilot")
    wr(os.path.join(bdir(slug), f".approved-{what}"), "approved")
    git_save(slug, f"{what} approved")
    print(f"Approved {what}. Run: next {slug}")


def cmd_status(slug):
    d = bdir(slug)
    have = [n for n in ["premise.md", "story.md", "bible.md", "voices.md", "ladder.md", "outline.md"]
            if os.path.exists(os.path.join(d, n))]
    chs = sorted(os.listdir(os.path.join(d, "chapters"))) if os.path.isdir(os.path.join(d, "chapters")) else []
    st = state(slug)
    print(f"files: {', '.join(have)}")
    print(f"chapters: {len(chs)}  read through up to: {st.get('read_upto') or 'none'}  "
          f"pending: {(st.get('job') or {}).get('step') or 'none'}, queue {len(st.get('queue', []))}")


def cmd_redo(slug, key):
    p = ch_path(slug, norm(key))
    if os.path.exists(p):
        os.remove(p)
    print(f"Removed {rel(p)}. `next` will draft it again.")


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    cmd, slug, rest = a[0], a[1], a[2:]
    fn = {"new": cmd_new, "next": cmd_next, "approve": cmd_approve, "status": cmd_status,
          "redo": cmd_redo, "reader": lambda s: print(rel(build_reader(s)))}.get(cmd)
    if not fn:
        sys.exit(__doc__)
    fn(slug, *rest)


if __name__ == "__main__":
    main()
