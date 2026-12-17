#!/usr/bin/env python3
"""
Zero-token deterministic prose linter for the Slow-Burn Romance Studio.
Enforces Rule 1 (Hard Bans + Per-Chapter & Per-Book Frequency Caps) from lessons-learned.md,
plus Reader Clarity (no foreign word or phrase missing from studio/glossary.yaml),
plus Bible Consistency (eye/hair colour that contradicts a character's entry in
universe/canon.yaml -> universes.<u>.characters; skipped when no bible exists).

Usage:
    python3 scripts/lint_prose.py books/book-01/chapters/ch05.md
    python3 scripts/lint_prose.py books/book-01/chapters/ch05.md --book-dir books/book-01/chapters
    python3 studio/lint_prose.py <chapter> --book-dir <chapters dir> --narrator Camille   # also checks "my eyes"

Exit codes:
    0 -> STATUS: PASS
    1 -> STATUS: FAIL (prints exact line numbers, matches, and cap violations)
"""

import argparse
import glob
import os
import re
import sys
from typing import Dict, List, Tuple

try:
    import yaml  # PyYAML; only needed for the reader-clarity check
except ImportError:  # pragma: no cover
    yaml = None

STUDIO_DIR = os.path.dirname(os.path.abspath(__file__))
GLOSSARY_PATH = os.path.join(STUDIO_DIR, "glossary.yaml")
CANON_PATH = os.path.join(os.path.dirname(STUDIO_DIR), "universe", "canon.yaml")

# Words that mark an italic span as French even without accents.
FRENCH_MARKERS = {
    "ma", "mon", "mes", "le", "la", "les", "du", "des", "une", "et", "est", "c'est", "je", "tu",
    "il", "elle", "nous", "vous", "oui", "non", "merci", "bonjour", "bonsoir", "monsieur",
    "madame", "mademoiselle", "chérie", "cheri", "mais", "pas", "très", "bien", "alors", "voilà",
    "puce", "mignonne", "petit", "petite", "quoi", "comme", "avec", "sans", "pour",
}
ACCENT_WORD = re.compile(r"\b[\w'-]*[àâäçéèêëîïôöûùüÿœæÀÂÄÇÉÈÊËÎÏÔÖÛÙÜŸŒÆ][\w'-]*\b")
ITALIC_SPAN = re.compile(r"(?<![*\w])\*([^*\n]+?)\*(?![*\w])")

HARD_BANS: List[Tuple[str, str]] = [
    ("breath_holding", r"(?i)breath (?:i|she|he) didn'?t (?:realize|know) (?:i|she|he) (?:was|'ve been) holding"),
    ("temperature_drop", r"(?i)(?:temperature|air) drops? (?:ten|twenty|\d+) degrees"),
    ("silence_stone", r"(?i)silence (?:drops|slams down) like a stone"),
    ("without_raising_voice", r"(?i)without raising (?:my|his|her) voice"),
    ("melodrama_cliche", r"(?i)burned down to ash|shattered my breath"),
    ("intimacy_cliche", r"(?i)straight over the edge"),
    ("razor_modifier", r"(?i)\brazor-(?:sharp|dry|clean|thin|smooth|polite)\b"),
    ("shiver_spine", r"(?i)shiver down (?:my|her|his) spine"),
    ("electricity_coursed", r"(?i)electricity coursed through"),
]

CAP_RULES: Dict[str, Dict[str, object]] = {
    # Studio-wide motif cap: the reader counted ~5 radiator mentions in the first chapters of all three books.
    "radiator_motif": {
        "pattern": r"(?i)\b(?:radiators?|boiler)\b",
        "max_per_chapter": 1,
        "max_per_book": 3,
    },
    "rib_sternum_emotion": {
        "pattern": r"(?i)(?:behind|under) (?:my|his|her) (?:ribs|sternum)",
        "max_per_chapter": 1,
        "max_per_book": 3,
    },
    "jaw_tell": {
        "pattern": r"(?i)jaw tightens|muscle (?:jumps|ticks) (?:along|in) (?:his|her) jaw",
        "max_per_chapter": 1,
        "max_per_book": 4,
    },
    "mouth_corner_smile": {
        "pattern": r"(?i)corner of (?:his|her|my) mouth (?:curves|moves|twitches|kicks)",
        "max_per_chapter": 1,
        "max_per_book": 4,
    },
    "pulse_vitals": {
        "pattern": r"(?i)pulse (?:jumps|kicks|hammers|races)|beats (?:a|per) minute",
        "max_per_chapter": 1,
        "max_per_book": 4,
    },
    "exact_second_counts": {
        "pattern": r"(?i)\b(?:two|three|four|five|six) full seconds\b",
        "max_per_chapter": 1,
        "max_per_book": 3,
    },
    "throat_works": {
        "pattern": r"(?i)throat works once",
        "max_per_chapter": 1,
        "max_per_book": 2,
    },
    "triadic_negation": {
        "pattern": r"(?i)(?:^|[.!?]\s+)(?:No|Zero) [^.!?]{2,35}\.\s+(?:No|Zero) [^.!?]{2,35}\.\s+(?:No|Zero) ",
        "max_per_chapter": 1,
        "max_per_book": 2,
    },
    "dialogue_crutches": {
        "pattern": r'(?i)"(?:Fair enough|Let me guess|Understood|Lead the way)[,.]',
        "max_per_chapter": 1,
        "max_per_book": 5,
    },
}


BANS_PATH = os.path.join(STUDIO_DIR, "new-book", "bans.yaml")
# Older cap rules that studio/new-book/bans.yaml replaces with stricter versions when --bans is on.
SUPERSEDED = {"radiator_motif", "rib_sternum_emotion", "mouth_corner_smile", "throat_works", "exact_second_counts"}


def load_bans() -> Dict[str, object]:
    if yaml is None or not os.path.isfile(BANS_PATH):
        sys.exit("ERROR: --bans needs PyYAML and studio/new-book/bans.yaml")
    with open(BANS_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def check_special(text: str) -> List[str]:
    """Structural checks that a regex cannot do: a one-word last line, an exact clock time in the opening."""
    out: List[str] = []
    lines = [l.strip() for l in text.splitlines() if l.strip() and not l.strip().startswith("#")]
    lines = [l for l in lines if not re.fullmatch(r"[-*_ ]{3,}", l)]
    if lines:
        last = re.sub(r"[*_\"\u201c\u201d]", "", lines[-1]).strip()
        if re.fullmatch(r"[A-Za-z\u00c0-\u00ff'-]+[.!]?", last):
            out.append(f"[SPECIAL: one_word_ending] Last line is a single word: \"{last}\" (end on an image or a spoken line).")
    opening = " ".join(lines[:4]).split()
    head = " ".join(opening[:60])
    m = re.search(r"\b\d{1,2}:\d{2}\b|\bat (?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d{1,2})(?:\s+o.clock|\s+(?:a|p)\.?m\.?)\b|\b\d{1,2}\s*(?:a|p)\.?m\.?\b", head, re.I)
    if m:
        out.append(f"[SPECIAL: clock_opener] Opening uses an exact clock time: \"{m.group(0)}\" (use weekday + part of day).")
    return out


def find_matches_with_lines(text: str, pattern: str, narration_only: bool = False) -> List[Tuple[int, str]]:
    matches: List[Tuple[int, str]] = []
    regex = re.compile(pattern)
    if narration_only:  # blank out dialogue lines so "Not yet. Ask me later." in speech is not flagged
        text = "\n".join("" if l.lstrip().startswith(("\"", "\u201c")) else l for l in text.split("\n"))
    for match in regex.finditer(text):
        line_num = text.count("\n", 0, match.start()) + 1
        matches.append((line_num, match.group(0).strip()))
    return matches


def check_reader_clarity(chapter_path: str, text: str, book_dir: str) -> List[str]:
    """Every foreign word/phrase must be registered in glossary.yaml (so the reader page can define it)."""
    if yaml is None or not os.path.isfile(GLOSSARY_PATH):
        return ["[READER CLARITY] glossary.yaml or PyYAML missing; check not run."]
    with open(GLOSSARY_PATH, "r", encoding="utf-8") as gf:
        glossary = yaml.safe_load(gf) or {}
    foreign = glossary.get("foreign_phrases") or {}

    # Craft terms no longer need an inline explanation: the reader page defines them on tap
    # (tools/build_reader.py). Only unregistered foreign words/phrases fail the lint.
    failures: List[str] = []

    # Foreign words/phrases not registered in the glossary.
    allow = {w.lower() for w in (glossary.get("allow") or [])}
    if os.path.isfile(CANON_PATH):
        with open(CANON_PATH, "r", encoding="utf-8") as cf:
            canon = yaml.safe_load(cf) or {}
        allow |= {str(n).lower() for n in (canon.get("name_registry") or {})}
    foreign_patterns = [re.compile(str(c["match"]), re.IGNORECASE) for c in foreign.values()]

    def registered(snippet: str) -> bool:
        return any(fp.search(snippet) for fp in foreign_patterns)

    seen = set()
    for m in ACCENT_WORD.finditer(text):
        word = re.sub(r"['’]s$", "", m.group(0))  # possessive of an allowed name is fine
        if len(word) < 2 or word.lower() in allow or registered(word) or word.lower() in seen:
            continue
        seen.add(word.lower())
        line_num = text.count("\n", 0, m.start()) + 1
        failures.append(f"[READER CLARITY: unregistered foreign word] Line {line_num}: \"{word}\" (add to glossary.yaml with an explanation, or allow it).")
    for m in ITALIC_SPAN.finditer(text):
        span = m.group(1)
        words = {w.lower().strip(".,!?;:") for w in span.split()}
        if words & FRENCH_MARKERS and not registered(span):
            line_num = text.count("\n", 0, m.start()) + 1
            failures.append(f"[READER CLARITY: unregistered foreign phrase] Line {line_num}: \"*{span}*\" (add to glossary.yaml and explain it on first use).")
    return failures


# ---- Bible consistency: colour words that contradict canon ---------------------------
TRAIT_NOUNS = {
    "eyes": r"eyes?|irises|gaze",
    "hair": r"hair|curls|braid|ponytail",
}
COLOURS = {
    "eyes": {"blue", "green", "grey", "brown", "hazel", "amber", "black", "dark", "violet", "gold"},
    "hair": {"black", "blond", "brown", "auburn", "red", "ginger", "grey", "silver", "white",
             "chestnut", "copper", "dark", "fair", "sandy", "gold"},
}
COLOUR_SYNONYMS = {"gray": "grey", "blonde": "blond", "golden": "gold", "silvered": "silver",
                   "greying": "grey", "graying": "grey", "red-gold": "red"}
SENTENCE = re.compile(r"[^.!?\n]+[.!?]?")


def _colour_words(text: str, trait: str) -> set:
    out = set()
    for w in re.split(r"[^a-z]+", text.lower()):
        w = COLOUR_SYNONYMS.get(w, w)
        if w in COLOURS[trait]:
            out.add(w)
    return out


def load_bible_characters() -> List[Dict[str, object]]:
    """Every character with names + eyes/hair from universes.<u>.characters in canon.yaml."""
    if yaml is None or not os.path.isfile(CANON_PATH):
        return []
    with open(CANON_PATH, "r", encoding="utf-8") as f:
        canon = yaml.safe_load(f) or {}
    chars = []
    for uni in (canon.get("universes") or {}).values():
        for key, entry in ((uni or {}).get("characters") or {}).items():
            if not isinstance(entry, dict):
                continue
            allowed = {}
            for trait in TRAIT_NOUNS:
                if entry.get(trait):
                    ok = _colour_words(str(entry[trait]), trait)
                    ok |= _colour_words(" ".join((entry.get("also_ok") or {}).get(trait, [])), trait)
                    allowed[trait] = (ok, str(entry[trait]))
            names = [str(n) for n in (entry.get("names") or [key])]
            if allowed:
                chars.append({"key": key, "names": names, "allowed": allowed})
    return chars


def load_book_bible(path: str) -> List[Dict[str, object]]:
    """Characters with eye and hair colour from a v2 book's bible.md, whose entries are fact notes like
    '- **Mara Quill** (34) · role: surgeon · hair: dark brown, cropped · eyes: grey'.
    An entry starts at a line opening with a bold name or a '###' heading; it ends at the next one."""
    if not path or not os.path.isfile(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    head = re.compile(r"^\s*(?:[-*]\s*)?(?:\*\*([^*\n]+)\*\*|#{3,4}\s+([^\n]+))", re.M)
    marks = list(head.finditer(text))
    chars = []
    for i, m in enumerate(marks):
        name = re.sub(r"\(.*?\)|[:*]", "", m.group(1) or m.group(2)).strip()
        if not name or not name[0].isupper() or len(name.split()) > 4:
            continue
        entry = text[m.end(): marks[i + 1].start() if i + 1 < len(marks) else len(text)]
        allowed = {}
        for trait in TRAIT_NOUNS:
            v = re.search(rf"(?i)\b{trait}\s*:\s*([^·\n|;]+)", entry)
            if v:
                ok = _colour_words(v.group(1), trait)
                if ok:
                    allowed[trait] = (ok, v.group(1).strip())
        if allowed:
            parts = [w for w in re.findall(r"[A-Z][\w'’-]+", name)]
            names = [name] + [w for w in parts if len(w) > 2]
            chars.append({"key": name, "names": names, "allowed": allowed})
    return chars


def check_bible(text: str, narrator: str = "", bible: str = "") -> List[str]:
    chars = load_book_bible(bible) if bible else load_bible_characters()
    if not chars:
        return []
    failures = []
    name_re = {c["key"]: re.compile(r"\b(?:" + "|".join(re.escape(n) for n in c["names"]) + r")\b") for c in chars}
    narr = next((c for c in chars if narrator and (narrator == c["key"] or narrator in c["names"] or narrator.split()[0] in c["names"])), None)
    for m in SENTENCE.finditer(text):
        sent = m.group(0)
        named = [c for c in chars if name_re[c["key"]].search(sent)]
        for trait, nouns in TRAIT_NOUNS.items():
            for nm in re.finditer(r"(?i)\b(?:" + nouns + r")\b", sent):
                before = sent[max(0, nm.start() - 40):nm.start()]
                after = sent[nm.end():nm.end() + 30]
                found = _colour_words(" ".join(before.split()[-4:]), trait)
                tail = re.match(r"(?i)\s*(?:,|is|are|was|were|gone|turning|turned|the colou?r of)?\s*([\w -]{0,25})", after)
                if tail:
                    found |= _colour_words(" ".join(tail.group(1).split()[:3]), trait)
                if not found:
                    continue
                owner = None
                poss = re.search(r"(\b[\w ]+?)'s\s+(?:[\w-]+\s+){0,3}$", before)
                if poss:
                    owner = next((c for c in named if name_re[c["key"]].search(poss.group(1))), None)
                elif re.search(r"(?i)\bmy\s+(?:[\w-]+\s+){0,3}$", before):
                    owner = narr
                elif len(named) == 1:
                    owner = named[0]
                if not owner or trait not in owner["allowed"]:
                    continue
                ok, canon_val = owner["allowed"][trait]
                bad = found - ok
                if bad:
                    line_num = text.count("\n", 0, m.start() + nm.start()) + 1
                    failures.append(
                        f"[BIBLE: {owner['key']} {trait}] Line {line_num}: \"{sent.strip()[:90]}\" says {sorted(bad)}; canon says \"{canon_val}\"."
                    )
    return failures


def lint_chapter(chapter_path: str, book_dir: str = "", narrator: str = "", bans: bool = False, bible: str = "") -> int:
    if not os.path.isfile(chapter_path):
        print(f"ERROR: File not found: {chapter_path}", file=sys.stderr)
        return 2

    with open(chapter_path, "r", encoding="utf-8") as f:
        text = f.read()

    failures: List[str] = []
    hard_bans = list(HARD_BANS)
    cap_rules = dict(CAP_RULES)
    narr_only = set()
    if bans:
        b = load_bans()
        for e in b.get("hard") or []:
            hard_bans.append((e["id"], "(?i)" + e["pattern"]))
            if e.get("narration_only"):
                narr_only.add(e["id"])
        for k in SUPERSEDED:
            cap_rules.pop(k, None)
        for e in b.get("caps") or []:
            cap_rules[e["id"]] = {"pattern": "(?i)" + e["pattern"], "max_per_chapter": e["chapter"], "max_per_book": e["book"]}
        failures.extend(check_special(text))

    # 1. Check Hard Bans
    for name, pattern in hard_bans:
        hits = find_matches_with_lines(text, pattern, name in narr_only)
        for line_num, snippet in hits:
            failures.append(f"[HARD BAN: {name}] Line {line_num}: \"{snippet}\"")

    # 2. Check Per-Chapter Caps
    chapter_counts: Dict[str, int] = {}
    for name, cfg in cap_rules.items():
        pattern = str(cfg["pattern"])
        max_ch = int(cfg["max_per_chapter"])
        hits = find_matches_with_lines(text, pattern)
        chapter_counts[name] = len(hits)
        if len(hits) > max_ch:
            details = ", ".join(f"L{ln}: \"{snip}\"" for ln, snip in hits)
            failures.append(
                f"[CHAPTER CAP EXCEEDED: {name}] Found {len(hits)} (max {max_ch}/ch) -> {details}"
            )

    # 2b. Reader clarity: glossary first-use explanations + unregistered foreign phrases
    failures.extend(check_reader_clarity(chapter_path, text, book_dir))

    # 2c. Bible consistency: eye/hair colour vs universes.<u>.characters in canon.yaml
    failures.extend(check_bible(text, narrator, bible))

    # 3. Check Per-Book Caps (if --book-dir provided)
    if book_dir and os.path.isdir(book_dir):
        chapter_files = sorted(glob.glob(os.path.join(book_dir, "ch*.md")))
        target_abs = os.path.abspath(chapter_path)
        if target_abs not in [os.path.abspath(p) for p in chapter_files]:
            chapter_files.append(chapter_path)

        for name, cfg in cap_rules.items():
            if chapter_counts.get(name, 0) == 0:
                continue  # Only fail this chapter if it actually adds to the count
            pattern = str(cfg["pattern"])
            max_book = int(cfg["max_per_book"])
            total = 0
            for path in chapter_files:
                with open(path, "r", encoding="utf-8") as bf:
                    total += len(re.findall(pattern, bf.read()))
            if total > max_book:
                failures.append(
                    f"[BOOK CAP EXCEEDED: {name}] Cumulative book total is {total} (max {max_book}/book); replace instance in {os.path.basename(chapter_path)}."
                )

    if failures:
        print("STATUS: FAIL")
        for item in failures:
            print(f"- {item}")
        return 1

    print("STATUS: PASS")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Zero-token regex prose linter for Slow-Burn Romance Studio.")
    parser.add_argument("chapter_file", help="Path to the chapter markdown file to lint.")
    parser.add_argument(
        "--book-dir",
        default="",
        help="Optional path to the book's chapters/ directory to enforce cumulative per-book caps.",
    )
    parser.add_argument(
        "--narrator",
        default="",
        help="This chapter's narrator (a bible name), so 'my eyes' is checked against their entry.",
    )
    parser.add_argument(
        "--bans",
        action="store_true",
        help="Also enforce studio/new-book/bans.yaml (hard bans, caps, one-word endings, clock-time openers). On for books with books/<slug>/bans.on.",
    )
    parser.add_argument(
        "--bible",
        default="",
        help="A v2 book's bible.md: eye and hair colours are checked against its character entries.",
    )
    args = parser.parse_args()
    sys.exit(lint_chapter(args.chapter_file, args.book_dir, args.narrator, args.bans, args.bible))


if __name__ == "__main__":
    main()
