#!/usr/bin/env python3
"""Zero-token plot-ledger check: does a new book (or pitch) repeat an earlier book's building blocks?

    python tools/ledger_check.py drafts/<slug>-canon-seed.yaml      # the `plot_blocks:` of the Gemini final output
    python tools/ledger_check.py pitches.yaml                        # several pitches, separated by `---`; each has title + plot_blocks
    python tools/ledger_check.py --add <slug>                        # at book close: append the book to studio/new-book/plot-ledger.yaml
    python tools/ledger_check.py --blocks                            # print the ledger as text (what the Gemini prompt receives)

A block matches an earlier book when the two share a tag. Rules (T: keep her tropes, change the machinery):
  FAIL  5 or more of the 10 blocks match ONE earlier book (the new book must differ on most blocks)
  WARN  any block that matches an earlier book (each is named so the premise can be bent), and a block that already
        matches 2+ earlier books (a studio habit forming)
Allowed to match on purpose: second_trope and heroine_type may repeat (her tropes), but they still count toward the total.
Exit 1 on FAIL.
"""
import argparse
import math
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "studio/new-book/plot-ledger.yaml"
LIMIT = 5


def load():
    return yaml.safe_load(LEDGER.read_text(encoding="utf-8"))


def tags(v):
    if v is None:
        return set()
    if isinstance(v, str):
        v = [x.strip() for x in v.split(",")]
    return {str(x).strip().lower() for x in v if str(x).strip()}


def compare(title, blocks, led):
    names = led["blocks"]
    fails, warns = [], []
    missing = [b for b in names if not tags((blocks or {}).get(b))]
    if missing:
        fails.append(f"{title}: plot_blocks missing {', '.join(missing)}")
    vocab = led.get("vocab") or {}
    for b in names:
        given, known = tags((blocks or {}).get(b)), {str(x).lower() for x in vocab.get(b) or []}
        if given and known and not given & known:
            fails.append(f"{title}: {b} has no tag from the ledger vocabulary ({', '.join(sorted(given))}); "
                         f"use one of: {', '.join(sorted(known))} (extra new tags are fine alongside)")
        elif given - known and known:
            warns.append(f"{title}: {b} has tags outside the vocabulary ({', '.join(sorted(given - known))}); they match nothing")
    per_block = {b: [] for b in names}
    print(f"\n{title}")
    for slug, bk in led["books"].items():
        hit = [b for b in names if tags(blocks.get(b)) & tags(bk["blocks"].get(b))]
        for b in hit:
            per_block[b].append(slug)
        shared = ", ".join(f"{b} ({'/'.join(sorted(tags(blocks.get(b)) & tags(bk['blocks'].get(b))))})" for b in hit) or "none"
        print(f"  vs {bk['title']:26s} {len(hit):2d}/{len(names)} match: {shared}")
        if len(hit) >= LIMIT:
            fails.append(f"{title}: {len(hit)} of {len(names)} blocks match {bk['title']} ({', '.join(hit)}); change the machinery, keep the tropes")
    for b, who in per_block.items():
        if len(who) >= 2:
            warns.append(f"{title}: {b} already matches {len(who)} earlier books ({', '.join(who)}): a studio habit")
        elif who:
            warns.append(f"{title}: {b} matches {who[0]}")
    return fails, warns


def text_ledger(led):
    out = ["PAST BOOKS (building blocks; tags in snake_case):"]
    for bk in led["books"].values():
        out.append(f"- {bk['title']} ({' & '.join(bk['leads'])})")
        for b in led["blocks"]:
            out.append(f"    {b}: {', '.join(bk['blocks'].get(b) or [])}")
    out.append("")
    out.append("PROPS AND IMAGES ALREADY USED (never plan these again):")
    for bk in led["books"].values():
        out.append(f"- {bk['title']}: {'; '.join(map(str, bk.get('props') or []))}")
    out.append("")
    out.append("SET PIECES AND ONE-TIME EVENTS ALREADY USED (never restage these, even renamed):")
    for bk in led["books"].values():
        if bk.get("set_pieces"):
            out.append(f"- {bk['title']}: {'; '.join(map(str, bk['set_pieces']))}")
    out.append("")
    out.append("TAG VOCABULARY (use these tags where they fit, add your own when nothing does):")
    for b in led["blocks"]:
        out.append(f"- {b}: {', '.join(led['vocab'].get(b) or [])}")
    return "\n".join(out)


def add_book(slug, extra_props=(), set_pieces=()):
    led = load()
    seed = yaml.safe_load(Path(ROOT, "drafts", f"{slug}-canon-seed.yaml").read_text(encoding="utf-8"))
    pb = seed.get("plot_blocks")
    if not pb:
        sys.exit("canon-seed has no plot_blocks")
    key = slug.replace("-", "_")
    if key in led["books"]:
        sys.exit(f"{key} is already in the ledger")
    prem = (ROOT / "books" / slug / "01-premise.md").read_text(encoding="utf-8").splitlines()[0].lstrip("# ").split(" — ")[0]
    narr = seed.get("narrators") or {}
    entry = {
        "title": prem,
        "leads": [narr.get("odd"), narr.get("even")],
        "status": "drafted",
        "blocks": {b: sorted(tags(pb.get(b))) for b in led["blocks"]},
        "props": sorted({*(seed.get("props") or {}).keys(), *extra_props}),
    }
    if set_pieces:
        entry["set_pieces"] = sorted(set(set_pieces))
    text = LEDGER.read_text(encoding="utf-8").rstrip("\n") + "\n"
    chunk = yaml.safe_dump({key: entry}, sort_keys=False, allow_unicode=True, default_flow_style=None, width=200)
    text += "".join("  " + l + "\n" if l else "\n" for l in chunk.splitlines())
    LEDGER.write_text(text, encoding="utf-8")
    yaml.safe_load(text)
    print(f"added {key} to the ledger (props and set pieces included when run through tools/close_book.py)")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?")
    ap.add_argument("--add", metavar="SLUG")
    ap.add_argument("--blocks", action="store_true")
    a = ap.parse_args()
    led = load()
    if a.blocks:
        print(text_ledger(led))
        return 0
    if a.add:
        return add_book(a.add)
    if not a.file:
        ap.error("file required")
    docs = [d for d in yaml.safe_load_all(Path(a.file).read_text(encoding="utf-8")) if d]
    fails, warns = [], []
    for i, d in enumerate(docs, 1):
        title = d.get("title") or f"pitch {i}"
        f, w = compare(title, d.get("plot_blocks") or {}, led)
        fails += f
        warns += w
    print()
    for w in warns:
        print("WARN:", w)
    for f in fails:
        print("FAIL:", f)
    print("STATUS:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
