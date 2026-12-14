# Outline Audit & Changelog (v1 → v2)

Audit date: 2026-12-13. v1 = `02-outline-original.md` (Gemini; premise and leads approved by T). v2 = `03-outline.md`.
Gate result on v2: `python tools/check_outline.py books/first-mover/03-outline.md` → **PASS**, no warnings. Scene counts: ambush 2, near-miss 2 (Ch.9, Ch.11), public defense 2 (Ch.6, Ch.15), intimate scenes 4 (Ch.16 breakthrough, 20, 27, 35). Every same-type pair differs in pattern.

## Canon changes made first (own commits)
- Surnames: Derek Hollis → **Derek Hale**, Claire Bennett → **Claire Donovan** (both clashed with After Hours: Graham Hollis, Chloe Bennett). T, 2026-12-13.
- Backstory dates: Kestrel founded March 2024 (sketchbooks dated from January 2024); Derek's push-out attempt, broken engagement and exit with the client list in February 2025; Mirage launched summer 2025.
- Reed was named managing partner in 2016 at 28, when his father James died; Diana chose him over Warren. Reed invests his own money by one rule: back the product, never the pitch.

## Changes (each with reason)

| # | Ch. | Change | Why |
|---|---|---|---|
| 1 | header | Added a readability note: plain phrase first for money, AI and board terms (recusal, bridge funding, diligence packet, shell LLC, routing number, board). | She reads on her phone; Book 1's craft and legal detail was hard going. |
| 2 | 2 | Seeded Reed's rule for his own money ("back the product, never the pitch"). | Motive pass: Reed offering a personal loan to a stranger in Ch.4 had no on-page reason. Big choices need visible setup. |
| 3 | 2 | Seeded that Diana gave Reed the firm over Warren ten years ago, and Warren never forgave it. | Motive pass: Warren's board coup (Ch.22) needed a reason older than the Gala. |
| 4 | 4 | Motive line now points to the Ch.2 seed. | Follows from #2. |
| 5 | 18 | Warren's confrontation moved from Reed's office to Central Park at dawn, on Reed's run. Added `distinct_from`. | v1 had Warren confronting Reed at the office in Ch.8, 18, 22 and 24. Four scenes in the same room would read as a repeat (DNF #5). |
| 6 | 22 | Reed learns about the afternoon smear from reporter Lena Ross calling for comment, not from Warren announcing it. | Logic: a schemer wouldn't tip off his target about his own smear hours before it lands. |
| 7 | 32 | Derek's aisle outburst: Reed blocks his path but **says nothing**, and Claire answers Derek from the mic herself. | Three things: (a) heroine agency at the climax ("built it without shrinking"); (b) it pays off Reed's flaw, absorbing every fight alone, in action rather than words; (c) it keeps public defenses at the cap of 2 (the Ch.6 terrace and Ch.15 gala remain the swoon set pieces). |
| 8 | 32 | "dated 2024 sketchbooks" → "sketchbook pages, hand-dated January 2024". | Matches the new canon backstory dates. |

## Motive pass (Sonnet, outline + premise)
Every major choice now points to an earlier chapter: Reed's loan and stepping off the vote (Ch.4 ← Ch.1–3, Ch.2 seed); Claire's fake-dating pact (Ch.7 ← Ch.5–6); Claire's boundary (Ch.11 ← Ch.1, Ch.8); Diana's invoice hint (Ch.13 ← Ch.5, Ch.12); Claire kissing Reed first (Ch.16 ← Ch.11, 14, 15); Warren's coup (Ch.22 ← Ch.2 seed, Ch.15, Ch.19); Reed choosing her over distance (Ch.25 ← Ch.24); Claire trusting him with the sketchbooks (Ch.26 ← Ch.1 vow, Ch.25); Reed holding back at the climax (Ch.32 ← Ch.29); Diana's deciding vote (Ch.34 ← Ch.13, Ch.28). No open items.

## Notes for the beats pass
- Week 7 holds 13 chapters (Ch.22–34, Tue 27 to Fri 30 Oct). That's intended (the countdown week), but beats should label day and time on each chapter so a phone reader keeps her place.
- Ch.8 and Ch.9 are tagged ambush but no antagonist is in the room in Ch.9. The gate counts them as one sequence, which is fine.

## Drafting notes
- Ch.3 (and Ch.4, Ch.2 mention): the Thu 17 Sep buyers' showcase is set in the Chelsea hall, canon's `showcase_venue`, not "Midtown". The same hall hosts the Oct 29 flagship, so the reader meets it early. Outline and beats text updated to match. (Claude, 2026-12-13)

## Part 2 beats (2026-12-13)
- Ch.24: the closing Chinatown takeout (also in Ch.21) becomes a bakery or corner market stop. Reason: avoid a repeat.
- Ch.22 and Ch.24 both at Prescott Capital: split into morning boardroom + corner office, and evening hallway + Paul's office.
- Ch.16 answers Ch.10's open "who died" thread from ledger facts only.

## Part 3 beats (2026-12-13)
- Ch.25: set at the loft, not the apartment or a coffee table: Ch.24's locked last page sends Reed to the loft.
- Ch.27: intimate scene at the penthouse work desk, not a Midtown study (bible has no study). Pays off the collarbone-scar story (canon commit before the chapter).
- Ch.33: Claire straightening Reed's tie is a deliberate mirror of Ch.30 (Reed straightens her collar).
- Ch.34: the "Prescott Holdings board" meets in the Prescott Capital partners' boardroom (same room as Ch.22).
- Ch.35: the terrace is where the weekend began (Ch.6); the pact was written in the study (Ch.7), mentioned in passing.
- Dated-sketchbook mention cap lifted for Part 3 by plan (Ch.26, 27, 32, 35/epilogue).
- Sealed showcase prompt: written and sealed by Meridian's story department on Thu 29 Oct; nobody, Brennan included, has read it (Ch.29, 31).
- Process (T approved "yes to all" after Part 2): readability gate, Facts line, enforced Avoid phrases, measured ledger; see commits 1a64398, f0dbec3, e682215. Avoid items "looks at me for a long" and "like a man" are on every Part 3 list.

## Ch.34 revision (2026-12-14, approved by T)
- Gemini flagged that Warren's arc ended like Unnoticed's villain: an exposed hidden file and the matriarch's deciding vote. Ch.34 now wins the vote on Meridian's letter alone (Ch.2 rule: the product, never the pitch), keeps the shell trail out of the room (Ch.33's promise), and ends with Reed handing Warren the trail privately and making him resign by Monday (Ch.27 rip-current debt). Diana votes with the room. Canon commit d2f71e1. Revised from Ch.34's logged commit f34b243 (file identical on main).
