#!/usr/bin/env python3
"""
Build a phone-friendly reader page for one or more chapters, with tap-to-define words.

The first use of each studio/glossary.yaml term in a chapter becomes a tappable word; tapping it shows
the term's `gloss` in a pop-up card. Zero tokens: pure Python.

Usage:
    python tools/build_reader.py books/<slug>/chapters/ch01.md [ch02.md ...] -o /tmp/reader.html \
        --title "The Watchmaker's Wager"
"""

import argparse
import html
import json
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GLOSSARY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "glossary.yaml")


def load_terms(book=None):
    with open(GLOSSARY, encoding="utf-8") as f:
        g = yaml.safe_load(f) or {}
    terms = {}
    for sec in ("craft_terms", "foreign_phrases"):
        for key, cfg in (g.get(sec) or {}).items():
            if cfg.get('book') and cfg['book'] != book:
                continue
            terms[key] = {
                "re": re.compile(cfg["match"], re.IGNORECASE),
                "label": cfg.get("label") or key.replace("_", " "),
                "gloss": cfg["gloss"],
                "craft": sec == "craft_terms",
            }
    return terms


def mark_terms(text, terms, used):
    """Wrap the FIRST match of each term per chapter (keys in `used` are skipped).
    Longest match wins; no overlaps. Later uses stay plain; the chapter's word list has them all."""
    spans = []
    for key, t in terms.items():
        for m in t["re"].finditer(text):
            spans.append((m.start(), m.end(), key))
    spans.sort(key=lambda s: (s[0], -(s[1] - s[0])))
    out, pos = [], 0
    for start, end, key in spans:
        if start < pos or key in used:
            continue
        out.append(html.escape(text[pos:start], quote=False))
        used.add(key)
        out.append(f'<button class="t" data-k="{key}">{html.escape(text[start:end], quote=False)}</button>')
        pos = end
    out.append(html.escape(text[pos:], quote=False))
    return "".join(out)


def inline(s):
    return re.sub(r"(?<![*\w])\*([^*\n]+?)\*(?![*\w])", r"<em>\1</em>", s)


def chapter_html(md, terms, used):
    blocks, heading = [], ""
    for para in re.split(r"\n\s*\n", md.strip()):
        p = para.strip()
        if p.startswith("# "):
            heading = p[2:].strip()
            continue
        if p.startswith("## "):
            blocks.append(f'<p class="pov">{html.escape(p[3:].strip())}</p>')
        elif p == "---":
            blocks.append('<hr>')
        else:
            blocks.append(f"<p>{inline(mark_terms(' '.join(p.split()), terms, used))}</p>")
    return heading, "\n".join(blocks)


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="claude:search" content="A quiet, phone-friendly reading page for a novel chapter. Underlined words can be tapped to show a short definition in a pop-up card, so watchmaking terms and French phrases are explained without interrupting the story. Like an e-reader with built-in footnotes.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#fdfdfc,#121418);--ink:light-dark(#1c1e23,#e6e4df);--mute:light-dark(#6a6d75,#9a9ca3);--acc:light-dark(#2b5c8f,#8fb6e3);--card:light-dark(#ffffff,#1d2128);--line:light-dark(#e3e3e0,#2c313a)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.7 Literata,Georgia,serif;overflow-x:clip}
main{max-width:38rem;margin:0 auto;padding:48px 20px 160px}
header{border-bottom:1px solid var(--line);margin-bottom:32px;padding-bottom:20px}
.book{font-size:15px;color:var(--mute);margin:0 0 6px}
h1{font-size:40px;line-height:1.05;font-weight:600;margin:0 0 14px}
.hint{font-size:15px;color:var(--mute);margin:0}
.hint .t{pointer-events:none}
.pov{font-style:italic;color:var(--mute);margin-bottom:28px}
p{margin:0 0 1em}
hr{border:0;text-align:center;margin:2em 0}hr::after{content:"·  ·  ·";color:var(--mute)}
.t{font:inherit;color:inherit;background:none;border:0;padding:0;margin:0;cursor:pointer;text-decoration:underline dotted var(--acc);text-decoration-thickness:2px;text-underline-offset:4px;-webkit-tap-highlight-color:transparent}
.t:focus-visible{outline:2px solid var(--acc);outline-offset:2px;border-radius:2px}
.t.on{background:color-mix(in srgb,var(--acc) 16%,transparent);border-radius:3px}
#pop{position:fixed;left:50%;bottom:16px;transform:translate(-50%,0);width:min(34rem,calc(100% - 24px));background:var(--card);border:1px solid var(--line);border-radius:14px;box-shadow:0 10px 30px rgb(0 0 0/.18);padding:16px 48px 18px 18px;font:16px/1.5 Literata,Georgia,serif;display:none}
#pop.open{display:block}
#pop b{display:block;font-size:17px;color:var(--acc);margin-bottom:4px}
#pop button{position:absolute;top:6px;right:6px;width:44px;height:44px;border:0;background:none;color:var(--mute);font-size:24px;cursor:pointer}
details{margin-top:48px;border-top:1px solid var(--line);padding-top:16px;font-size:16px}
summary{cursor:pointer;color:var(--mute);min-height:44px;display:flex;align-items:center}
dl{margin:8px 0 0}dt{font-weight:600;margin-top:10px}dd{margin:0;color:var(--mute)}
@media (prefers-reduced-motion:no-preference){#pop.open{animation:up .16s ease-out}@keyframes up{from{opacity:0;transform:translate(-50%,8px)}}}
</style></head><body>
<main>
<header><p class="book">__BOOK__</p><h1>__HEADING__</h1>
<p class="hint">Tap an <button class="t" tabindex="-1">underlined word</button> to see what it means. Each one is underlined the first time it appears; all of them are listed at the end.</p></header>
<article>__BODY__</article>
<details><summary>Words in this chapter</summary><dl>__LIST__</dl></details>
</main>
<div id="pop" role="dialog" aria-live="polite"><button aria-label="Close">×</button><b></b><span></span></div>
<script>
{
const G=__DATA__;
const pop=document.getElementById('pop'),pb=pop.querySelector('b'),ps=pop.querySelector('span');
let cur=null;
function close(){pop.classList.remove('open');if(cur)cur.classList.remove('on');cur=null}
document.addEventListener('click',e=>{
  const t=e.target.closest('article .t');
  if(t){e.preventDefault();if(cur===t){close();return}
    if(cur)cur.classList.remove('on');cur=t;t.classList.add('on');
    const g=G[t.dataset.k];pb.textContent=g.label;ps.textContent=g.gloss;pop.classList.add('open');return}
  if(e.target.closest('#pop button')||!e.target.closest('#pop'))close();
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
}
</script></body></html>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("chapters", nargs="+")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--title", default="The Watchmaker's Wager")
    ap.add_argument("--book", default="watchmakers-wager", help="book slug; glossary entries tagged for another book are skipped")
    a = ap.parse_args()
    terms, used, bodies, heads = load_terms(a.book), set(), [], []
    for path in a.chapters:
        ch_used = set()
        with open(path, encoding="utf-8") as f:
            h, b = chapter_html(f.read(), terms, ch_used)
        used |= ch_used
        heads.append(h)
        bodies.append(b if len(a.chapters) == 1 else f"<h2>{html.escape(h)}</h2>\n{b}")
    data = {k: {"label": terms[k]["label"], "gloss": terms[k]["gloss"]} for k in used}
    lst = "".join(f"<dt>{html.escape(terms[k]['label'])}</dt><dd>{html.escape(terms[k]['gloss'])}</dd>"
                  for k in sorted(used, key=lambda k: terms[k]["label"].lower()))
    heading = heads[0] if len(heads) == 1 else a.title
    page = (PAGE.replace("__TITLE__", html.escape(f"{a.title}: {heading}" if len(heads) == 1 else a.title))
            .replace("__BOOK__", html.escape(a.title)).replace("__HEADING__", html.escape(heading))
            .replace("__BODY__", "\n".join(bodies)).replace("__LIST__", lst)
            .replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")))
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Wrote {a.out}: {len(used)} glossary terms tappable.")


if __name__ == "__main__":
    sys.exit(main())
