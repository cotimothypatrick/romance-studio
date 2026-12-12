# Outline Audit & Changelog (v1 → v2)

Audit date: 2026-12-11. v1 = `02-outline-original.md` (T's approved outline). v2 = `03-outline.md`.
Gate result on v2: `python tools/check_outline.py books/watchmakers-wager/03-outline.md` → **PASS** (warning: Philip/Philippe near-duplicate).

## Verdict on the three flags raised before lock

| Flag | Finding | Action |
|---|---|---|
| Ambush cap (max 2) | Counted properly, v1 has **two** ambush sequences: Ch.15 and the Ch.31–33 salon (one sequence). Ch.20 has no smug antagonist and Henri *loses* the round, so it isn't one. Ch.22 is a procedural firing. | **Cap kept at 2, no loosening needed.** Tagged Ch.20/22 as non-ambush, gave Ch.15 a cost, and made the Ch.32 win come from the sound, not a data drop. |
| Ch.21 vs Ch.25 repeat | They share a root flaw (shielding) but are different grievances: Ch.21 = he spoke over her in public; Ch.25 = he withheld facts in private, breaking the explicit Ch.17 honesty pact, with higher stakes. | Wrote that distinction into both beat headers (`distinct_from`) so the gate and the drafter keep them apart. `repeats_prior_argument_from` stays null. |
| Heat 2 vs 2.5 | T chose **Level 2.5** (2026-12-11). | Defined in reader-profile; outline headers set to L2.5; placement unchanged. To be validated in her debrief. |

## Changes (each with reason)

| # | Ch. | Change | Why |
|---|---|---|---|
| 1 | 3 | Contract now explicitly commissions the watch "built to Édouard's 1984 architecture", with a key-person clause naming Camille and a zero-tolerance deviation rider. | Plot hole: without this, the "design switch" in Ch.14/27/32 isn't a real contractual risk, and Henri's "pull her and Viktor cancels by five" threat in Ch.15 has no mechanism. |
| 2 | 4 | Insurer's report includes the asset inventory naming the 1984 notebook and its drawer. | Plot hole: nothing explained how the burglar knew the notebook existed or where it was. Now Olivier's access to the report = the map. |
| 3 | 5 | Camille sets the terms of the move (vault in Édouard's name, his guard, bench spec). | Passive-protagonist risk: in v1 she was simply moved by Henri and Lukas. Heroine must act. |
| 4 | 10 | Moved from Week 15 to Week 16; Gerber's call lands at chapter end and Henri books the first possible Zurich meeting. | Timeline: v1 had Henri sit on a sabotage tip for two weeks (W15→W17), which reads as an indecisive hero (DNF #1). |
| 5 | 11 | Near-miss blocking changed from "thumb brushes her pulse" to his hand closing over hers to stop a tuning fork's ring. | Recycled blocking: v1 copied Gold Sample 4 (wrist + thumb on pulse), and pulse beats are linter-capped. |
| 6 | 15 | Philippe leaves with a quiet threat. | Ambush rule: at least a cost to the win. It also seeds Ch.24, so the board vote isn't out of nowhere. |
| 7 | 17 | Honesty pact made explicit on-page. | Ch.25's breach depends on it. |
| 8 | 20 | Viktor's absence explained (Hong Kong auction); tagged as non-ambush with Henri losing the round. | Continuity + ambush count. |
| 9 | 22 | "Sealed criminal complaint" → "confidential criminal complaint with the Geneva Public Prosecutor". Olivier's exit blow kept as a real cost. | Realism: "sealed complaint" is a US concept; Swiss complaints aren't public by default. |
| 10 | 25 | **Henri tells Camille himself** (two weeks late) instead of her discovering it. The fight happens on-page as an adult conversation; she sets a working boundary and **stays**. Label fixed to "six to five weeks before delivery". | Reader DNF #2 (manufactured miscommunication / third-act breakup). Discovery-by-accident is the contrived version; owning it late is the earned version, and it keeps the hero un-whiny. |
| 11 | 27 | Eléonore keeps the switch from Viktor "on her own authority and at her own risk", with a stated motive (his pride would cancel on a technicality). | Motivation gap: a protective daughter deceiving her father needed a reason and a cost. That cost pays off in Ch.32. |
| 12 | 30 | Henri passes on Eléonore's warning within the minute. | Shows his Ch.25 growth instead of stating it. |
| 13 | 32 | Ferrand's second attack is now **new**: "this isn't the commissioned design, contract void" (fed by Olivier), instead of repeating Ch.31's "you copied us". Eléonore stands up for her Week 32 approval. Evidence goes to Viktor, not read aloud. | v1 had the same accusation twice (Ch.31 and Ch.32), a circular beat. The switch secret now pays off at the climax instead of evaporating. |
| 14 | 34 | The board meeting happens on-page: Philippe withdraws his own motion. Shares release; Rochat's bench fee clears its *other* creditors. | Post-climax budget: v1's Ch.34 was a victory lap (vote "dies before the floor"). It is now the C-plot climax, the payoff of Henri's father wound. Also fixed the double-counting with Ch.28's debt release. |
| 15 | 35 | "Reopened the atelier" → the atelier never closed and gets a new brass plate. | Continuity: the shop stayed open, with a guard, all book. |
| 16 | all | Added a real calendar (Week 1 = Mon 1 Mar 2027 → Vendôme Thu 4 Nov 2027; board Fri 5 Nov; epilogue Nov 2028 prize night) and checked every chapter's anchor against its week. | Season/date drift was a top failure in After Hours. November lands the epilogue on the real Geneva prize season. |
| 17 | canon | Named minor roles: Lukas Brandt, Mireille Favre, Anselm Gerber (Zurich wire), Dr. Ruth Imboden (Basel), Bastien Ferrand (Delacroix), Sabine Kessler (ethics chair); insurer = Lémanique Assurances (fictional). | Unique-name gate needs names before drafting. All checked against both prior books. |

## Verified, no change needed
- **Week arithmetic:** W30 launch = 6 weeks before W36 ✓; Philippe lobbies 5 weeks (W25→W30) ✓; vote hidden ~2 weeks (W30→end W31) ✓; Eléonore grants W33–36 = 4 weeks ✓; sprint W17–32 + casing W33–36 ✓; Olivier's wipe 2 days before breach, and the W8 audit "clean" because of the purge ✓.
- **Near-misses before breakthrough:** Ch.9 and Ch.11 = 2 (at cap). Ch.7 is a tension beat, Ch.14 a deliberate choice. *Drafting must not turn Ch.7 or Ch.14 into an "almost kiss" or the cap breaks.*
- **Passive plateaus:** every chapter now has an `active_decision`; none of the frost chapters (25–27) is avoidance.
- **Intimate scenes:** Ch.16 H, 21 C, 24 H, 29 C. Even split, gaps of 5/3/5 chapters.
- **Post-climax:** climax ends Ch.33 → Ch.34 (C-plot climax) → Ch.35 (one resolution) → short epilogue ✓.
- **Knowledge chain:** who knows what and when is in `universe/canon.yaml` → `knowledge_ledger`.

## Open decisions for T
1. ~~Heat~~ resolved: Level 2.5.
2. ~~Philippe vs. Philip~~ resolved: keep Philippe. her last book had *Philip* Mercer. Rename the father (e.g. *Gérard*) or keep it? It's a soft flag, and either way is fine.)

## Part 3 beats pass (2026-12-12)
- Added `scenes:` patterns to Ch.16, 21, 24 (as drafted, `drafted: true`) and to Ch.25, 29, 31, 33 (planned). Ch.16/21/24 converge (she leads, undresses him, consent asked aloud, flat hands), as the Part 2 audit found; Ch.29 shares no element with them (boathouse dock, he leads slowly, hummed note as consent). `check_outline.py` now downgrades repeats between two already-drafted scenes to WARN and takes `--from=N` for beats coverage.
- Ch.25: Sabine's conditions (promised "by Friday" in Ch.22) arrived Fri 20 Aug off-page; Ch.25 names them. Henri tells Camille on Sun 3 Oct because Article 14 counsel will interview her and Viktor's lawyers arrive Monday.
- Ch.26: Lukas answers Ch.20's "line forty-one / who changed the form": Olivier's risk office changed the progress-report template in July without Henri's sign-off.
- Ch.27: Delacroix readings come from a studio-grade press capture of the launch (she has no Delacroix watch). Ch.27 fingertip hold vs Ch.33 laced fingers on her signal.
- Ch.28 notice moves the Ch.34 board meeting from 9 a.m. to 3 p.m. Fri 5 Nov (outline says "the next afternoon"; both principals are in Paris Thursday night).
- Epilogue: names Édouard and at most one other, per "no full-cast recap".
