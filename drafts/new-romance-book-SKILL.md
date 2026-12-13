---
name: new-romance-book
description: Set up a new novel in the romance-studio repo, from a locked premise through canon, a character and setting bible, outline, voice cards, scene beats and glossary to a locked Ch.1. Use when T starts a new book.
---

# New romance book: locked premise to Ch.1

Repo: `cotimothypatrick/romance-studio`. The full checklist is `studio/new-book/checklist.md`; this skill is the walk-through. Follow the repo layout in `README.md` and never create files outside it.

## Ground rules
- Never load `studio/reference/*` into a drafting or beats prompt. It is reference-only.
- Models: Opus drafts prose (`chapter-drafter` agent); Sonnet runs outline audits, beats passes and continuity (`chapter-checker` agent); Haiku runs blind tests; the Python gates cost zero tokens and run first. Run every orchestrating thread on Sonnet; Opus works only inside `chapter-drafter`.
- Thread hygiene: the orchestrator never reads chapter prose, only helper reports and script output, and hands off to a fresh thread every 6 chapters. Log measured thread usage at each Part end.
- Canon changes go in their own commit before anything that depends on them. The character and setting bible is canon: no chapter may describe a recurring character or place against it.
- Ask T only at the approval gates below, or when a gate fails twice.
- Only one drafting thread runs at a time. Check before starting Ch.1.

## Steps
1. **Premise and leads.** Confirm `books/<slug>/01-premise.md` is locked and has a `## Leads` section with a profile per narrator (job, upbringing and languages, temperament, what they notice first, wound, humor, flaw). Vary the heroine from the last book (`studio/reader-profile.md`). Confirm how the reader reads (phone, partial focus) and record it in the reader profile. Ask T for the heat level. *Gate: T approves the premise and profiles.*
2. **Canon.** Add the book's block to `universe/canon.yaml`, keyed by the slug with `-` → `_`: `calendar.week_1_starts`, `narrators: {odd, even}`, dates, contracts, props, `knowledge_ledger`. Name every minor role and check `name_registry` across all books. Commit canon alone.
3. **Character and setting bible.** From `studio/new-book/bible-template.yaml`, add `characters:` and `places:` under `universes.<universe>` in `universe/canon.yaml` (not the book block, so spinoffs inherit it). For every recurring character: all names the prose uses, age per book, eyes, hair, height, build, marks and scars with side, voice, hands, signature clothing and props, and a `never` list. For every recurring place: layout, fixed objects, light, smell, sound, `never`. Reuse and extend entries for returning characters; never redefine them. Commit it alone as canon. *Gate: T approves the leads' entries.* From here on, `studio/lint_prose.py` fails an eye or hair colour that contradicts an entry.
4. **Outline.** `02-outline-original.md` → T approves → audit to `03-outline.md` with a YAML header per chapter, including `scenes:` with `type` and `pattern` for every intimate scene, ambush, near-miss, boundary argument, rescue and public defense. Plan same-type scenes to differ. Log every audit change with its reason in `05-outline-changelog.md`. Then one Sonnet motive pass: every major choice a lead makes must point to an earlier chapter that shows its reason; seed any that don't. *Gate: `python tools/check_outline.py books/<slug>/03-outline.md` passes.*
5. **Voice cards.** For each narrator, from `studio/new-book/voice-card-template.md`: first derive the voice from the profile (profile fact → voice consequence), with a metaphor domain from everyday life rather than the job, then fill the card. *Gate: T approves.* Only then write three off-book sample passages each, lint them from a scratch file in `/tmp`, and run the Haiku blind test. *Gate: ≥90% on all six and T approves.*
6. **Beats for the whole book.** One Sonnet pass per Part into `beats/part1.md`–`part3.md` (`studio/new-book/beats-template.md`), from the outline, canon (with the bible) and voice cards. Every block names what the narrator leads, lists the canon check, the Avoid list, and the bible keys of the characters and places on page. Resolve each `## Conflicts` item (canon first). Refresh the next two chapters' beats at each lock; fix structural misses by rewriting beats and redrafting, not by patching prose. *Gate: `check_outline.py ... --beats` passes.*
7. **Glossary.** Pre-register the book's craft terms and foreign phrases in `studio/glossary.yaml` with plain-language glosses. The reader page makes them tap-to-define. Prose explains only when natural in voice.
8. **Log and instructions.** Create `04-chapter-log.md` from the template. Fill `studio/new-book/project-instructions-template.md` into `drafts/project-instructions.md` and ask T to paste it into Project settings.
9. **Ch.1 pilot.** Packet: style-guide-short, craft-guardrails, glossary, both voice cards with samples, Ch.1 outline block, Ch.1 beats block, the canon facts it touches, and the bible entries for every character and place in the chapter. `chapter-drafter` drafts and self-lints (`studio/lint_prose.py <chapter> --book-dir <chapters dir> --narrator <narrator>`). `chapter-checker` checks continuity, checks every physical description against the bible, and writes `state/ch01-state.md`. Apply fixes, re-lint, register terms, and build the reader page (`tools/build_reader.py`). T reads it as the voice pilot.
10. **Lock.** Commit the chapter with its state and glossary changes, then log its SHA in `04-chapter-log.md` as the save point in a second commit. No tags. Merge to main at each Part boundary. T does no manual git work.

## After Ch.1
Same pipeline per chapter, plus `tools/scan_repeats.py` after each lock (LOAD over cap fails; real repeats become Avoid items in the next beats). At each Part end (Ch.12, Ch.24, final chapter + epilogue), run the structural audit, update `scenes.pattern` to what was drafted and rerun the gate, run the POV blind test, add a readability read to the audit, log measured usage, merge to main, and wait for T's go.
