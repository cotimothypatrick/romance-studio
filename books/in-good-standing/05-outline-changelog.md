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

## Reader notes on Ch.1-2 (2026-12-15)
Reader complaint: scenes show actions with no stated reason, and places or institutions are never explained. Every scene in Ch.13-35 and the Epilogue now carries `why:` and `reader_gets:` keys (added only; no other text changed). Scenes where a reason was invented, or a heavy idea needs one plain line on the page:
- Ch.13: freeze versus consignment credit (trustees' ban on cash buying; suppliers paid only when stock sells); why Alice is minute-taker.
- Ch.15: written disclosure and reporting-line transfer (invented rule: signed and dated on file within the day); proxy (a signed letter letting someone vote Lydia's shares).
- Ch.22: discovery subpoena needs a one-line gloss (court order to hand over records).
- Ch.26: Day 90 trust vote and the 14-day challenge window; plain line needed for "lodging" the packet.
- Ch.28-29: injunction and chambers freeze hearing; invented reason Benedict wants Alice off the sheet (press smear).
- Ch.31: notary and clerk's register (invented why the clerk signs: risk of aiding a false filing).
- Ch.33-34: notarised statement; indemnity costs.
- Ch.35 and Epilogue: invented reasons for Charlotte's invitation and Desmond's toast.
