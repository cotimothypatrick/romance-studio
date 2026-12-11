#!/usr/bin/env python3
"""
Zero-token deterministic prose linter for the Slow-Burn Romance Studio.
Enforces Rule 1 (Hard Bans + Per-Chapter & Per-Book Frequency Caps) from lessons-learned.md,
plus Reader Clarity (glossary terms explained on first use; no unregistered foreign phrases).

Usage:
    python3 scripts/lint_prose.py books/book-01/chapters/ch05.md
    python3 scripts/lint_prose.py books/book-01/chapters/ch05.md --book-dir books/book-01/chapters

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
        "pattern": r'(?i)"(?:For the record|Fair enough|Let me guess|Understood|Lead the way)[,.]',
        "max_per_chapter": 1,
        "max_per_book": 5,
    },
}


def find_matches_with_lines(text: str, pattern: str) -> List[Tuple[int, str]]:
    matches: List[Tuple[int, str]] = []
    regex = re.compile(pattern)
    for match in regex.finditer(text):
        line_num = text.count("\n", 0, match.start()) + 1
        matches.append((line_num, match.group(0).strip()))
    return matches


def _paragraphs(text: str) -> List[Tuple[int, str]]:
    """Split on blank lines; return (start_line, paragraph) pairs."""
    out: List[Tuple[int, str]] = []
    line = 1
    for block in re.split(r"(\n\s*\n)", text):
        if block.strip() and not re.fullmatch(r"\n\s*\n", block):
            out.append((line + len(block) - len(block.lstrip("\n")) and line, block))
        line += block.count("\n")
    return out


def check_reader_clarity(chapter_path: str, text: str, book_dir: str) -> List[str]:
    """Craft terms and foreign phrases must be explained on first use in the book."""
    if yaml is None or not os.path.isfile(GLOSSARY_PATH):
        return ["[READER CLARITY] glossary.yaml or PyYAML missing; check not run."]
    with open(GLOSSARY_PATH, "r", encoding="utf-8") as gf:
        glossary = yaml.safe_load(gf) or {}
    entries: Dict[str, Dict[str, object]] = {}
    entries.update(glossary.get("craft_terms") or {})
    foreign = glossary.get("foreign_phrases") or {}
    entries.update(foreign)

    # Book order: earlier chapters first. A term first used in an earlier chapter is already explained.
    earlier: List[str] = []
    if book_dir and os.path.isdir(book_dir):
        target_abs = os.path.abspath(chapter_path)
        for path in sorted(glob.glob(os.path.join(book_dir, "ch*.md"))):
            if os.path.abspath(path) == target_abs:
                break
            with open(path, "r", encoding="utf-8") as bf:
                earlier.append(bf.read())
    earlier_text = "\n".join(earlier)

    failures: List[str] = []
    paras = _paragraphs(text)
    for key, cfg in entries.items():
        pattern = re.compile(str(cfg["match"]), re.IGNORECASE)
        if pattern.search(earlier_text):
            continue
        for i, (line_num, para) in enumerate(paras):
            if para.lstrip().startswith("#"):
                continue
            if not pattern.search(para):
                continue
            # Same paragraph or the next 4 (dialogue paragraphs are short; banter can carry it).
            window = "\n".join(p for _, p in paras[i : i + 5])
            cues = [str(c).lower() for c in (cfg.get("cues") or [])]
            if not any(c in window.lower() for c in cues):
                failures.append(
                    f"[READER CLARITY: unexplained first use] '{key}' near line {line_num}: "
                    f"show what it means here (gloss: {cfg.get('gloss')})."
                )
            break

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
        word = m.group(0)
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


def lint_chapter(chapter_path: str, book_dir: str = "") -> int:
    if not os.path.isfile(chapter_path):
        print(f"ERROR: File not found: {chapter_path}", file=sys.stderr)
        return 2

    with open(chapter_path, "r", encoding="utf-8") as f:
        text = f.read()

    failures: List[str] = []

    # 1. Check Hard Bans
    for name, pattern in HARD_BANS:
        hits = find_matches_with_lines(text, pattern)
        for line_num, snippet in hits:
            failures.append(f"[HARD BAN: {name}] Line {line_num}: \"{snippet}\"")

    # 2. Check Per-Chapter Caps
    chapter_counts: Dict[str, int] = {}
    for name, cfg in CAP_RULES.items():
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

    # 3. Check Per-Book Caps (if --book-dir provided)
    if book_dir and os.path.isdir(book_dir):
        chapter_files = sorted(glob.glob(os.path.join(book_dir, "ch*.md")))
        target_abs = os.path.abspath(chapter_path)
        if target_abs not in [os.path.abspath(p) for p in chapter_files]:
            chapter_files.append(chapter_path)

        for name, cfg in CAP_RULES.items():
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
    args = parser.parse_args()
    sys.exit(lint_chapter(args.chapter_file, args.book_dir))


if __name__ == "__main__":
    main()
