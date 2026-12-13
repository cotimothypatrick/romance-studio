#!/usr/bin/env python3
"""Zero-token readability gate for a phone skimmer.

    python tools/readability.py books/<slug>/chapters/chNN.md [--page /tmp/wk/skim/chNN.txt]

Flags (per chapter, narration and dialogue alike):
  LONG    sentences over --max-words words (default 32); the reader skims, so split them.
  JARGON  business / AI / money words from JARGON below plus every glossary term, counted per
          1,000 words; more than --max-jargon (default 9) fails. Plain phrase first, term at most once.
  STACK   a sentence holding 2+ distinct jargon words (two terms stacked).
  NUMBERS digits beyond --max-numbers per 1,000 words (default 7) that are not clock times or dates.
Exit 1 when LONG > --max-long (default 8), JARGON or NUMBERS over the cap, or any STACK.
--page writes one ~450-word page from the middle of the chapter (whole paragraphs) for the
Haiku "phone skimmer" read (agent phone-skimmer; prompt in tools/pipeline/skim_prompt.txt).
"""
import argparse, os, re, sys
try:
    import yaml
except ImportError:
    yaml = None

JARGON = r"""kestrel|valuation|equity|stake|cap table|term sheet|runway|burn rate|series [a-c]|venture|vc|fiduciary|
conflict of interest|recus\w+|proxy|quorum|dilut\w+|liquidation|vesting|diligence|shell (llc|company)|llc|routing number|
ledger|invoice\w*|retainer|escrow|indemnif\w+|subpoena|injunction|latency|pipeline|render\w*|inference|model weights|
algorithm\w*|neural|prompt engineering|api|saas|arr|mrr|ebitda|capex|leverage[d]?|synerg\w+|pivot\w*|monetiz\w+|
board seat|voting block|coup|tender offer|bridge round|down round|pre-?money|post-?money"""
JARGON_RE = re.compile(r"\b(?:%s)\b" % JARGON.replace("\n", ""), re.I)
SENT = re.compile(r"(?<=[.!?])[\"”’')]*\s+(?=[\"“‘'(]?[A-Z0-9])")
TIME = re.compile(r"\b\d{1,2}(:\d{2})?\s*[ap]\.?m\.?\b|\b\d{1,2}:\d{2}\b", re.I)
DATE = re.compile(r"\b(?:mon|tue|wed|thu|fri|sat|sun|oct|nov|dec|jan|feb|mar|apr|may|jun|jul|aug|sep)\w*\.?\s+\d{1,2}\b|\b\d{1,2}(?:st|nd|rd|th)\b", re.I)
NUM = re.compile(r"\b\d[\d,.]*\b")


def body(t):
    return "\n".join(l for l in t.splitlines() if not l.startswith("#") and l.strip())


def glossary_re(path):
    if not (yaml and os.path.exists(path)):
        return []
    d = yaml.safe_load(open(path, encoding="utf-8")) or {}
    ps = [e["match"] for sec in ("craft_terms",) for e in (d.get(sec) or {}).values() if isinstance(e, dict) and e.get("match")]
    ok = []
    for p in ps:
        try:
            ok.append(re.compile(p))
        except re.error:
            pass
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chapter")
    ap.add_argument("--glossary", default="studio/glossary.yaml")
    ap.add_argument("--max-words", type=int, default=32)
    ap.add_argument("--max-long", type=int, default=8)
    ap.add_argument("--max-jargon", type=float, default=9.0)
    ap.add_argument("--max-numbers", type=float, default=7.0)
    ap.add_argument("--page", default="")
    ap.add_argument("--page-words", type=int, default=450)
    a = ap.parse_args()
    raw = open(a.chapter, encoding="utf-8").read()
    text = body(raw)
    words = len(re.findall(r"[A-Za-z']+", text)) or 1
    k = words / 1000
    gl = glossary_re(a.glossary)
    longs, stacks = [], []
    jargon_hits = []
    for s in SENT.split(text.replace("\n", " ")):
        n = len(re.findall(r"[A-Za-z0-9']+", s))
        if n > a.max_words:
            longs.append((n, s.strip()))
        hits = {m.group(0).lower() for m in JARGON_RE.finditer(s)}
        for g in gl:
            hits |= {m.group(0).lower() for m in g.finditer(s)}
        jargon_hits += [m.group(0).lower() for m in JARGON_RE.finditer(s)]
        if len(hits) >= 2:
            stacks.append((sorted(hits), s.strip()))
    for g in gl:
        jargon_hits += [m.group(0).lower() for m in g.finditer(text)]
    nums = [m.group(0) for m in NUM.finditer(DATE.sub(" ", TIME.sub(" ", text)))]
    jr, nr = len(jargon_hits) / k, len(nums) / k
    fails = []
    if len(longs) > a.max_long: fails.append(f"LONG {len(longs)} > {a.max_long}")
    if jr > a.max_jargon: fails.append(f"JARGON {jr:.1f}/1k > {a.max_jargon}")
    if nr > a.max_numbers: fails.append(f"NUMBERS {nr:.1f}/1k > {a.max_numbers}")
    if stacks: fails.append(f"STACK {len(stacks)} sentence(s) with 2+ jargon words")
    print(f"{os.path.basename(a.chapter)}: {words} words  long {len(longs)}  jargon {jr:.1f}/1k  numbers {nr:.1f}/1k  stacked {len(stacks)}")
    for n, s in sorted(longs, reverse=True)[:5]: print(f"  LONG ({n}w): {s[:140]}...")
    for h, s in stacks[:5]: print(f"  STACK {h}: {s[:140]}...")
    if jr > a.max_jargon:
        from collections import Counter
        print("  JARGON top: " + ", ".join(f"{w}x{c}" for w, c in Counter(jargon_hits).most_common(8)))
    if nr > a.max_numbers: print("  NUMBERS: " + ", ".join(nums[:12]))
    if a.page:
        paras = [p for p in text.split("\n") if p.strip()]
        start = len(paras) // 2 - 3
        out, n = [], 0
        for p in paras[max(start, 0):]:
            out.append(p); n += len(p.split())
            if n >= a.page_words: break
        os.makedirs(os.path.dirname(a.page) or ".", exist_ok=True)
        open(a.page, "w", encoding="utf-8").write("\n\n".join(out) + "\n")
    print("READABILITY " + ("FAIL: " + "; ".join(fails) if fails else "PASS"))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
