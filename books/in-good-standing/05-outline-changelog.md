# Outline Audit & Changelog (v1 → v2)

Audit date: 2026-12-14. v1 = `02-outline-original.md` (Gemini, revised after intake FAILs; premise and leads approved by T). v2 = `03-outline.md`.
Gate on v2: `python tools/check_outline.py books/in-good-standing/03-outline.md` → **PASS**. Scene counts: ambush 2 (Ch.10, 11/29/30 per pattern), near-miss 2, public defense 1, boundary argument 1, intimate scenes 4. Every same-type pair differs.

## Changes (each with reason)
- `scenes.pattern` converted from one snake_case string to a word list in every header. Reason: the gate reads patterns as lists; a string was split letter by letter and produced false converging-pattern FAILs.
- Plot blocks in the canon seed replaced by the ledger vocabulary (`in-good-standing-plot-blocks-retag.yaml`), so `ledger_check` passes; closest earlier book is First Mover at 4/10.
- Names registered in `name_registry`; Charlotte/Charles flagged by the gate as near-duplicates (shared "Charl"), kept for now: different books, different roles. T may rename.
- Benedict's voice-marker body images changed from a Thames run and Waterloo Bridge to a rose garden and an atlas page: running and river belong to Reed (First Mover).

## Motive and setup pass (zero-token read of every `active_decision` vs `motive_setup`)
Every major choice points to an earlier chapter. No open items. Watch in beats: Ch.14 (Benedict claims Alice) needs the Ch.8 confession visibly on the page; Ch.27 and Ch.35 both decide the Head of Operations role, so Ch.27 is the decision and Ch.35 the acceptance.

## Villain note
A scheming brother is the villain in 4 of 5 books. Execution here is kept different: Rupert is loud, entitled and process-minded, working through court filings and a forged proxy, never a physical or secretly-brilliant schemer; Thornton is the strategist; Lydia flips. No board coup, no shell company.
