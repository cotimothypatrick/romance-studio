#!/usr/bin/env python3
"""Book-close step: tell the next Gemini run what NOT to reuse (zero tokens; T's yes only for new tics).

    python tools/close_book.py <slug>            # dry run: prints what would be added
    python tools/close_book.py <slug> --apply    # writes it

Harvests from the finished book and writes the three files Gemini's prompt is built from (`intake_gemini.py --prompt`):
  1. studio/new-book/plot-ledger.yaml  the book's 10 plot blocks (from drafts/<slug>-canon-seed.yaml) + `props:` (props.txt, canon props,
                                       last state's objects) + `set_pieces:` (outline `once:` ids, last state's `spent:` events)
  2. universe/canon.yaml name_registry first names of every bible character not yet registered
  3. studio/new-book/bans.yaml         names.surnames of those characters
Then prints the cross-book tic report (tools/tic_watch.py) as the list to put to T: nothing joins the ban list without T's yes, and
company/venue names (listed from the bible's places) are added by hand.
Run it after the last Part audit, before the Deliver step."""
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import ledger_check  # noqa: E402


def harvest(slug):
    key = slug.replace("-", "_")
    canon = yaml.safe_load((ROOT / "universe/canon.yaml").read_text(encoding="utf-8"))
    book = canon.get(key) or {}
    bdir = ROOT / "books" / slug
    props = set()
    pt = bdir / "props.txt"
    if pt.exists():
        for ln in pt.read_text(encoding="utf-8").splitlines():
            ln = ln.split("#")[0].strip()
            if ln:
                props.add(re.sub(r"\s+\d+$", "", ln))
    props |= {str(k).replace("_", " ") for k in (book.get("props") or {})}
    pieces = set()
    outline = bdir / "03-outline.md"
    if outline.exists():
        for blk in re.findall(r"```ya?ml\s*\n(.*?)```", outline.read_text(encoding="utf-8"), re.S):
            try:
                h = yaml.safe_load(blk)
            except yaml.YAMLError:
                continue
            if isinstance(h, dict):
                pieces |= {str(x) for x in h.get("once") or []}
    states = sorted((bdir / "state").glob("ch[0-9][0-9]-state.md"))
    if states:
        m = re.search(r"```ya?ml\s*\n(.*?)```", states[-1].read_text(encoding="utf-8"), re.S)
        if m:
            led = (yaml.safe_load(m.group(1)) or {}).get("ledger") or {}
            pieces |= {str(x) for x in led.get("spent") or []}
            props |= {str(o.get("id")).replace("_", " ") for o in led.get("objects") or [] if isinstance(o, dict) and o.get("id")}
    chars = {}
    for u in (canon.get("universes") or {}).values():
        if key in (u.get("books") or []):
            chars.update(u.get("characters") or {})
    places = [k for u in (canon.get("universes") or {}).values() if key in (u.get("books") or []) for k in (u.get("places") or {})]
    return canon, props, pieces, chars, places


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    slug, apply = args[0], "--apply" in sys.argv
    canon, props, pieces, chars, places = harvest(slug)
    reg = canon.get("name_registry") or {}
    bans_path = ROOT / "studio/new-book/bans.yaml"
    bans = yaml.safe_load(bans_path.read_text(encoding="utf-8"))
    banned_sur = {s.lower() for s in (bans.get("names") or {}).get("surnames") or []}
    new_first, new_sur = {}, []
    for k in chars:
        parts = str(k).split("_")
        if parts[0] not in reg:
            new_first[parts[0]] = k
        if len(parts) > 1 and " ".join(parts[1:]).lower() not in banned_sur:
            new_sur.append(" ".join(parts[1:]))
    print(f"props ({len(props)}): {', '.join(sorted(props)) or 'none'}")
    print(f"set pieces ({len(pieces)}): {', '.join(sorted(pieces)) or 'none (outline has no `once:` ids and last state has no `spent:`)'}")
    print(f"new first names for name_registry: {', '.join(new_first) or 'none'}")
    print(f"new banned surnames: {', '.join(new_sur) or 'none'}")
    print(f"company/venue candidates to add to bans.yaml names.companies by hand (from the bible's places): {', '.join(places) or 'none'}")
    if apply:
        key = slug.replace("-", "_")
        if key in ledger_check.load()["books"]:
            print(f"ledger already has {key}; props/set pieces NOT merged (edit studio/new-book/plot-ledger.yaml by hand)")
        else:
            ledger_check.add_book(slug, props, pieces)
        cp = ROOT / "universe/canon.yaml"
        text = cp.read_text(encoding="utf-8")
        if new_first:
            m = re.search(r"^name_registry:\n((?:[ \t]+.*\n|\n)*)", text, re.M)
            add = "".join(f"  {n}: {key}\n" for n in new_first)
            text = text[: m.end()].rstrip("\n") + "\n" + add + text[m.end():]
            cp.write_text(text, encoding="utf-8")
        if new_sur:
            b = bans_path.read_text(encoding="utf-8")
            b = re.sub(r"^(  surnames: \[)(.*?)(\])", lambda m: m.group(1) + m.group(2) + ", " + ", ".join(new_sur) + m.group(3), b, count=1, flags=re.M)
            bans_path.write_text(b, encoding="utf-8")
        yaml.safe_load(cp.read_text(encoding="utf-8"))
        yaml.safe_load(bans_path.read_text(encoding="utf-8"))
        print("applied. Commit it alone: 'Close <slug>: ledger, names, bans'.")
    else:
        print("dry run: add --apply to write")
    chdir = ROOT / "books" / slug / "chapters"
    if chdir.exists():
        print("\n--- tic watch (put the real tics to T; nothing is added without a yes) ---")
        r = subprocess.run([sys.executable, str(ROOT / "tools/tic_watch.py"), str(chdir)], capture_output=True, text=True)
        print((r.stdout + r.stderr)[-1800:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
