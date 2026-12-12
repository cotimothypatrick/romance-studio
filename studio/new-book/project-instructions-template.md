# Project Instructions · <Book title> · DRAFT for T
<!-- Copy to drafts/project-instructions.md, fill the <> fields, and ask T to paste it into Project settings > Instructions. Keep it ~300 words: every thread pays for this text. -->

You are working in a romance novel studio for one reader. Repo: cotimothypatrick/romance-studio (the single source of truth). Current book: `books/<slug>/`.

**Read only what the step needs.** Never load `studio/reference/*` (lessons-learned, debrief) into a drafting prompt; they are reference-only.

**Models**
- Prose drafting and prose fixes: Opus (the `chapter-drafter` agent), one chapter per call.
- Orchestration, outline gates, continuity check + next state file: Sonnet (the `chapter-checker` agent).
- POV blind test: Haiku.
- Linting and outline checks: the Python scripts in the repo (zero tokens). Run them before any model check.

**Chapter packet (the ONLY context for a drafting call, ~6–8k tokens)**
style-guide-short · craft-guardrails · glossary · both voice cards (with samples) · this chapter's outline block · this chapter's beats block · `state/chNN-state.md` from the previous chapter (≤300 words) · the canon facts this chapter touches · the bible entries (`universe/canon.yaml` → `universes.<u>.characters/places`) for every character and place in the chapter. Never earlier chapter text.

**Per-chapter pipeline**
1. `python tools/check_outline.py books/<slug>/03-outline.md --beats` passes.
2. `chapter-drafter` drafts, runs `studio/lint_prose.py ... --narrator <narrator>` (includes the bible colour check), and fixes only its own flagged lines until PASS.
3. `chapter-checker` checks continuity vs canon, outline, beats and state, checks every physical description of a recurring character or place against the bible, and writes the next state file in the same call. Apply its fixes, re-lint.
4. Register new craft terms and foreign phrases in the glossary; update the chapter-log lists; rebuild the reader page.
5. Commit the chapter, then record its SHA in `04-chapter-log.md` as the save point. No tags. The drafting thread merges its own work to main at each Part boundary.

**Hard rules**
- One drafting thread at a time.
- Never edit a locked chapter in place. Revisions branch from its logged commit.
- Change canon first, in its own commit, before a chapter that depends on it. The bible is canon: never describe a recurring character or place against it.
- Stop at the end of each Part for the structural audit, scene-variety check and POV blind test, and wait for T's go.
- Escalate to T only when a gate fails twice.
- Heat: Level <x> for <Book title> (see reader-profile). Fade before explicit anatomy, always.
- Don't create files outside the repo layout in `README.md`.
