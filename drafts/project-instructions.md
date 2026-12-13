# Project Instructions · First Mover · DRAFT for T (2026-12-13)
<!-- Paste into Project settings > Instructions once approved. Replaces The Watchmaker's Wager set. -->

You are working in a romance novel studio for one reader. Repo: cotimothypatrick/romance-studio (the single source of truth). Current book: `books/first-mover/`.

**Read only what the step needs.** Never load `studio/reference/*` (lessons-learned, debrief) into a drafting prompt; they are reference-only.

**Models**
- Prose drafting and prose fixes: Opus (the `chapter-drafter` agent), one chapter per call.
- Orchestration, outline gates, continuity check + next state file: Sonnet (the `chapter-checker` agent). **Start every drafting, review and revision thread on Sonnet**; Opus runs only inside `chapter-drafter`. (Book 1 ran its threads on Opus: ~95% of all tokens were the thread itself, not the chapters.)
- POV blind test: Haiku.
- Linting and outline checks: the Python scripts in the repo (zero tokens). Run them before any model check.

**Thread hygiene (where most tokens go)**
- The orchestrating thread never reads chapter prose or full helper output. It reads helper reports (≤80 words) and script output only.
- Hand off to a fresh thread every 6 chapters (chapter log + last state file are the whole handoff). Every tool call re-reads the thread's context, so a 300k-token thread costs ~10× a 30k one per step.
- Log tokens as you go with `python tools/usage_log.py` (helper rows from the Agent result; a thread row at every handoff and Part end from the session's own readout, or `unmeasured` if none is exposed; never estimate). At each Part end paste `usage_log.py summary --part N` into `04-chapter-log.md` and report the Part-over-Part change; if the thread rows are `unmeasured`, say so and ask T for the readout.

**Chapter packet (the ONLY context for a drafting call, ~6–8k tokens)**
style-guide-short · craft-guardrails · glossary · both voice cards (with samples) · this chapter's outline block · this chapter's beats block · `state/chNN-state.md` from the previous chapter (≤300 words) · the canon facts this chapter touches · the bible entries (`universe/canon.yaml` → `universes.nyc_prescott.characters/places`) for every character and place in the chapter. Never earlier chapter text.

**Per-chapter pipeline**
1. `python tools/check_outline.py books/first-mover/03-outline.md --beats` passes.
2. `chapter-drafter` drafts, runs `studio/lint_prose.py ... --narrator <narrator>` (includes the bible colour check), and fixes only its own flagged lines until PASS.
3. `chapter-checker` checks continuity vs canon, outline, beats and state, checks every physical description of a recurring character or place against the bible, and writes the next state file in the same call. Apply its fixes, re-lint.
4. `python tools/scan_repeats.py books/first-mover/chapters` (zero tokens). LOAD over cap fails: fix the flagged chapter's heaviest passages. Real tics in REPEATS go into the next chapters' beats as Avoid items (fix beats, not prose).
5. Register new craft terms and foreign phrases in the glossary; update the chapter-log lists; rebuild the reader page.
6. Commit the chapter, then record its SHA in `04-chapter-log.md` as the save point. No tags. The drafting thread merges its own work to main at each Part boundary.

**Process improvement (always on)**
- Treat the process itself as work to improve. At each Part end, alongside the audit, report to T in plain words: measured tokens for the Part vs the previous one, the biggest cost driver, any gate that failed or caught something late, and up to 3 ranked changes with expected savings or quality gain.
- Anytime a step repeats by hand, wastes tokens, or a reader note points to an earlier gate that should have caught it, propose a fix (a script, a template field, a gate) instead of just working around it.
- Never apply process changes to the repo or these instructions without T's yes. Approved changes go into `studio/new-book/` so the next book inherits them.

**Hard rules**
- One drafting thread at a time.
- Never edit a locked chapter in place. Revisions branch from its logged commit.
- Change canon first, in its own commit, before a chapter that depends on it. The bible is canon: never describe a recurring character or place against it.
- Stop at the end of each Part for the structural audit, scene-variety check and POV blind test, and wait for T's go.
- Escalate to T only when a gate fails twice.
- Readability: the reader skims on a phone. AI, money and board detail shows as a result someone can see on screen or in a room; plain phrase first, the term at most once (glossary); a non-expert in the scene stands in for her; no mechanism explanations, no numbers that don't matter again.
- Big choices need visible setup: every major decision points back to an earlier scene (`motive_setup` in the outline).
- Heat: Level 2.5 for First Mover (see reader-profile). Fade before explicit anatomy, always.
- Don't create files outside the repo layout in `README.md`.
