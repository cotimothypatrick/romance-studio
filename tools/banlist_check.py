#!/usr/bin/env python3
"""Zero-token helper for the per-book Gemini ban-list check (studio/new-book/gemini-banlist-check.md).

    python tools/banlist_check.py --prompt <slug>                    # print the Gemini prompt, filled from bans.yaml + plot-ledger.yaml
    python tools/banlist_check.py --prompt generic                   # same, with <<BOOK TITLE>> / <<book-slug>> left for T to fill
    python tools/banlist_check.py --export <slug> [-o book.md]       # the finished book as one .md file, to attach in Gemini
    python tools/banlist_check.py --check <reply.yaml> <slug>        # verify Gemini's reply against the real chapters; numbered list for T
    python tools/banlist_check.py --apply <reply.yaml> --ids a,b     # append ONLY the items T approved (ids from --check)

--check never writes. Each finding gets a verdict:
  OK        pattern compiles, matches its own examples, and hits the book (or the reply says 2+ books)
  COVERED   an existing bans.yaml pattern already matches one of its examples (report as a leak instead)
  BROAD     over 60 hits in this book: the regex catches ordinary sentences; tighten before adding
  WEAK      fewer than 2 hits in this book and only this book listed
  BAD       regex does not compile, contains a single quote, misses its own examples, or reuses an id
--apply refuses anything that is not OK unless --force. Ids: hard/cap ids as given, plot1..plotN, `names`, `ledger`.
Nothing here commits; the thread commits after T's yes.
"""
import argparse
import contextlib
import io
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger_check  # noqa: E402
import tic_watch  # noqa: E402

PROMPT = ROOT / "studio/new-book/gemini-banlist-check.md"
BANS = ROOT / "studio/new-book/bans.yaml"
LEDGER = ROOT / "studio/new-book/plot-ledger.yaml"
BROAD = 60


def bans():
    return yaml.safe_load(BANS.read_text(encoding="utf-8"))


def chapter_files(slug):
    d = ROOT / "books" / slug / "chapters"
    fs = sorted(d.glob("ch[0-9][0-9].md"))
    fs += sorted(p for p in d.glob("*.md") if not re.match(r"ch\d\d\.md$", p.name) and p.name != "prologue.md")
    pro = d / "prologue.md"
    return ([pro] if pro.exists() else []) + fs


def title(slug):
    p = ROOT / "books" / slug / "01-premise.md"
    if p.exists():
        return re.split(r" — | - ", p.read_text(encoding="utf-8").splitlines()[0].lstrip("# "))[0].strip()
    return slug.replace("-", " ").title()


def export(slug, out):
    fs = chapter_files(slug)
    if not fs:
        sys.exit(f"no chapters in books/{slug}/chapters")
    text = f"# {title(slug)}\n\n" + "\n\n".join(f.read_text(encoding="utf-8").strip() for f in fs) + "\n"
    if out:
        Path(out).write_text(text, encoding="utf-8")
        print(f"wrote {out}: {len(fs)} chapter files, {len(text.split()):,} words")
    else:
        sys.stdout.write(text)
    return 0


def prompt(slug):
    b = bans()
    nm = b.get("names") or {}
    body = PROMPT.read_text(encoding="utf-8").split("-" * 64, 1)[1].strip()
    hard = "\n".join(f"- {e['id']}: {e['pattern']}" for e in b.get("hard") or [])
    caps = "\n".join(f"- {e['id']} ({e.get('chapter', 1)}/{e.get('book', 2)}): {e['pattern']}" for e in b.get("caps") or [])
    if slug == "generic":   # ready-to-paste copy: T fills the three <<...>> by hand
        book = {"{BOOK_TITLE}": "<<BOOK TITLE>>", "{BOOK_SLUG}": "<<book-slug>>", "{LEDGER_KEY}": "<<book_slug>>"}
    else:
        book = {"{BOOK_TITLE}": title(slug), "{BOOK_SLUG}": slug, "{LEDGER_KEY}": slug.replace("-", "_")}
    subs = {
        **book,
        "{HARD_BANS}": hard, "{CAPS}": caps,
        "{FIRST_NAMES}": ", ".join(nm.get("first_names") or []),
        "{SURNAMES}": ", ".join(nm.get("surnames") or []),
        "{COMPANIES}": ", ".join(nm.get("companies") or []),
        "{PLOT_BANS}": "\n".join("- " + x for x in b.get("plot_bans") or []),
        "{PLOT_LEDGER}": ledger_check.text_ledger(ledger_check.load()),
    }
    for k, v in subs.items():
        body = body.replace(k, v)
    left = re.findall(r"\{[A-Z_]+\}", body)
    if left:
        sys.exit(f"unfilled placeholders: {left}")
    print(body)
    return 0


def load_reply(path):
    text = Path(path).read_text(encoding="utf-8")
    m = re.search(r"```(?:yaml)?\s*\n(.*?)```", text, re.S)
    data = yaml.safe_load(m.group(1) if m else text)
    if not isinstance(data, dict):
        sys.exit("reply is not a YAML mapping; paste only the YAML block")
    return data


def strip_cite(q):
    return re.sub(r"\s*\((?:Ch\.?|Chapter|Epilogue|Prologue)[^)]*\)\s*$", "", str(q), flags=re.I).strip().strip('"“”')


def judge(item, kind, texts, known_ids, existing, slug_key):
    rid, rx = str(item.get("id", "")), str(item.get("regex", ""))
    if not re.fullmatch(r"[a-z][a-z0-9_]*", rid):
        return "BAD", "id is not snake_case", 0, 0
    if rid in known_ids:
        return "BAD", "id already in bans.yaml", 0, 0
    if "'" in rx:
        return "BAD", "regex contains a single quote (write (?:\\x27|’))", 0, 0
    try:
        pat = re.compile(rx, re.I | re.M)
    except re.error as e:
        return "BAD", f"regex error: {e}", 0, 0
    ex = [strip_cite(q) for q in item.get("examples") or []]
    if not ex:
        return "BAD", "no examples", 0, 0
    miss = [q for q in ex if not pat.search(q)]
    if miss:
        return "BAD", f"misses its own example: \"{miss[0][:50]}\"", 0, 0
    hits = {n: len(pat.findall(t)) for n, t in texts.items()}
    total, chs = sum(hits.values()), sum(1 for v in hits.values() if v)
    cov = [i for i, p in existing if any(p.search(q) for q in ex)]
    if cov:
        return "COVERED", f"already matched by {cov[0]}", total, chs
    if total > BROAD:
        return "BROAD", f"{total} hits: too wide", total, chs
    books = [str(x) for x in item.get("books") or []]
    if total < 2 and not [x for x in books if x != slug_key]:
        return "WEAK", "under 2 hits and only this book", total, chs
    return "OK", "", total, chs


def check(path, slug, quiet=False):
    data, b = load_reply(path), bans()
    texts = {f.stem: tic_watch.body(f.read_text(encoding="utf-8")) for f in chapter_files(slug)}
    if not texts:
        sys.exit(f"no chapters in books/{slug}/chapters")
    existing = [(e["id"], re.compile(e["pattern"], re.I | re.M)) for e in (b.get("hard") or []) + (b.get("caps") or [])]
    known_ids = {i for i, _ in existing} | set((b.get("special") or {}).keys())
    key = slug.replace("-", "_")
    rows, n = {}, 0
    out = []
    seen = set()
    for kind in ("hard", "caps"):
        out.append(f"\n{kind.upper()}")
        for it in data.get(kind) or []:
            v, why, tot, chs = judge(it, kind, texts, known_ids | seen, existing, key)
            seen.add(str(it.get("id")))
            n += 1
            rows[str(it.get("id"))] = (kind, it, v)
            cap = f" cap {it.get('cap_chapter', 1)}/{it.get('cap_book', 2)}" if kind == "caps" else ""
            out.append(f"{n:3d}. [{v:7s}] {it.get('id')}{cap}: {it.get('what', '')}  "
                       f"(here {tot} in {chs} ch; Gemini {it.get('count', '?')}; books {', '.join(map(str, it.get('books') or []))})"
                       + (f"  <- {why}" if why else ""))
    out.append("\nPLOT BANS (go into the next Gemini premise prompt)")
    have = {x.lower() for x in b.get("plot_bans") or []}
    for i, it in enumerate(data.get("plot_bans") or [], 1):
        rule = str(it.get("rule", it) if isinstance(it, dict) else it)
        v = "COVERED" if rule.lower() in have else "OK"
        rows[f"plot{i}"] = ("plot", rule, v)
        out.append(f"  plot{i} [{v}] {rule}  (books {', '.join(map(str, it.get('books') or [])) if isinstance(it, dict) else '?'})")
    nm, new_names = b.get("names") or {}, {}
    for k in ("first_names", "surnames", "companies"):
        old = {str(x).lower() for x in nm.get(k) or []}
        new_names[k] = [str(x) for x in (data.get("names") or {}).get(k) or [] if str(x).lower() not in old]
    rows["names"] = ("names", new_names, "OK")
    out.append("\nNAMES (id `names` adds all of them)")
    for k, v in new_names.items():
        out.append(f"  {k}: {', '.join(v) or '-'}")
    led = data.get("ledger") or {}
    rows["ledger"] = ("ledger", led, "OK" if led else "BAD")
    out.append(f"\nLEDGER (id `ledger`): props: {'; '.join(map(str, led.get('props') or [])) or '-'}")
    if led.get("plot_blocks"):
        full = ledger_check.load()
        others = {**full, "books": {k: v for k, v in full["books"].items() if k != key}}
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            fails, warns = ledger_check.compare(title(slug), led["plot_blocks"], others)
        out += ["  " + l.strip() for l in buf.getvalue().splitlines() if l.strip().startswith("vs ")]
        for w in warns + fails:
            out.append("  " + w)
    out.append("\nLEAKS (existing bans this book still breaks; the gate that should have caught them needs a look)")
    pats = dict(existing)
    for it in data.get("leaks") or []:
        p = pats.get(str(it.get("id")))
        cnt = sum(len(p.findall(t)) for t in texts.values()) if p else "?"
        out.append(f"  {it.get('id')}: {cnt} hits here  e.g. {'; '.join(map(str, (it.get('examples') or [])[:2]))}")
    if not quiet:
        print("\n".join(out).lstrip())
        ok = [k for k, r in rows.items() if r[2] == "OK"]
        print(f"\nOK ids: {','.join(ok)}")
        print("Next: T picks; then `python tools/banlist_check.py --apply <reply> --ids <ids>`.")
    return rows


def set_flow_list(text, key, items, indent):
    m = re.search(rf"(?m)^{indent}{key}: \[(.*)\]$", text)
    if not m:
        sys.exit(f"cannot find `{key}:` list")
    cur = [x.strip() for x in m.group(1).split(",") if x.strip()]
    cur += [i for i in items if i not in cur]
    return text[:m.start()] + f"{indent}{key}: [{', '.join(cur)}]" + text[m.end():]


def apply(path, ids, force):
    slug = load_reply(path).get("book", "")
    slug = str(slug).replace("_", "-")
    if not (ROOT / "books" / slug).exists():
        sys.exit(f"reply's book `{slug}` has no books/{slug}/ folder")
    rows = check(path, slug, quiet=True)
    for i in ids:
        if i not in rows:
            sys.exit(f"unknown id {i}")
        if rows[i][2] != "OK" and not force:
            sys.exit(f"{i} is {rows[i][2]}; fix it in the reply or pass --force")
    for i in ids:
        kind, it, _ = rows[i]
        if kind in ("hard", "caps"):
            tic_watch.add("hard" if kind == "hard" else "cap", i, str(it["regex"]),
                          int(it.get("cap_chapter", 1)), int(it.get("cap_book", 2)))
        elif kind == "plot":
            text = BANS.read_text(encoding="utf-8").rstrip("\n") + "\n  - '" + it.replace("'", "''") + "'\n"
            yaml.safe_load(text)
            BANS.write_text(text, encoding="utf-8")
            print(f"added plot ban {i}")
        elif kind == "names":
            text = BANS.read_text(encoding="utf-8")
            for k, v in it.items():
                if v:
                    text = set_flow_list(text, k, v, "  ")
            yaml.safe_load(text)
            BANS.write_text(text, encoding="utf-8")
            print("added names: " + "; ".join(f"{k} {len(v)}" for k, v in it.items()))
        elif kind == "ledger":
            key = slug.replace("-", "_")
            text = LEDGER.read_text(encoding="utf-8")
            led = yaml.safe_load(text)
            if key not in led["books"]:
                print(f"{key} is not in the ledger yet: run `python tools/ledger_check.py --add {slug}` first, then --apply ledger again")
                continue
            start = text.index(f"\n  {key}:\n")
            m = re.compile(r"(?m)^    props: \[(.*)\]$").search(text, start)
            if not m:
                sys.exit(f"cannot find props line for {key}")
            cur = [x.strip() for x in m.group(1).split(",") if x.strip()]
            new = [str(p).replace(",", ";") for p in it.get("props") or [] if str(p) not in cur]
            text = text[:m.start()] + f"    props: [{', '.join(cur + new)}]" + text[m.end():]
            yaml.safe_load(text)
            LEDGER.write_text(text, encoding="utf-8")
            print(f"added {len(new)} props to {key} (plot_blocks are left to ledger_check --add; compare them by hand)")
    print("Done. Add a `packet_never` line for each new prop or gesture, then commit.")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--prompt", metavar="SLUG")
    ap.add_argument("--export", metavar="SLUG")
    ap.add_argument("-o", "--out")
    ap.add_argument("--check", nargs=2, metavar=("REPLY", "SLUG"))
    ap.add_argument("--apply", metavar="REPLY")
    ap.add_argument("--ids", default="")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    if a.prompt:
        return prompt(a.prompt)
    if a.export:
        return export(a.export, a.out)
    if a.check:
        check(*a.check)
        return 0
    if a.apply:
        ids = [x.strip() for x in a.ids.split(",") if x.strip()]
        if not ids:
            ap.error("--ids required")
        return apply(a.apply, ids, a.force)
    ap.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
