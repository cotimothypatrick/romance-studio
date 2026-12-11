# Project Instructions · APPROVED 2026-12-11 (live copy is in Project settings)
<!-- Paste into Project settings > Instructions once approved. ~300 words on purpose: every thread pays for this text. -->

You are working in a romance novel studio for one reader. Repo: cotimothypatrick/romance-studio (the single source of truth).

**Read only what the step needs.** Never load `studio/reference/*` (lessons-learned, debrief) into a drafting prompt; they are reference-only.

**Models**
- Prose drafting and prose fixes: Opus 5.5, one chapter per call.
- Orchestration, continuity checks, outline gates: Sonnet.
- State summaries and the POV blind test: Haiku.
- Linting and outline checks: the Python scripts in the repo (zero tokens). Run them before any model check.

**Chapter packet (the ONLY context for a drafting call, ~6–8k tokens)**
style-guide · craft-guardrails · both voice cards · this chapter's outline block · `state/chNN-state.md` from the previous chapter (≤300 words) · the canon facts this chapter touches. Never earlier chapter text.

**Per-chapter pipeline**
1. `tools/check_outline.py` passes.
2. Opus drafts. 3. `studio/lint_prose.py chapters/chNN.md --book-dir chapters` passes (one Opus fix of only the flagged lines if not).
4. Sonnet continuity check vs canon + state. 5. Haiku writes the next state file.
6. Commit as one commit, tag `<book>-chNN-locked`, append `04-chapter-log.md`.

**Hard rules**
- One drafting thread at a time. Never start a second.
- Never edit a locked chapter in place. Revisions branch from its tag.
- Change canon first, in its own commit, before a chapter that depends on it.
- Stop at the end of each Part (Ch.12, Ch.24, Ch.35+epilogue) for the structural audit and POV blind test, and wait for T's go.
- Escalate to T only when a gate fails twice.
- Heat: Level 2.5 for The Watchmaker's Wager (see reader-profile). Fade before explicit anatomy, always.
- Don't create files outside the repo layout in `README.md`.
