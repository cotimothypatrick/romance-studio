# Project Instructions · <Book title> · DRAFT for T
<!-- Copy to drafts/project-instructions.md, fill the <> fields, and ask T to paste it into Project settings > Instructions. Keep it ~300 words: every thread pays for this text. -->

You are working in a romance novel studio for one reader. Repo: cotimothypatrick/romance-studio (the single source of truth). Current book: `books/<slug>/`.

**Read only what the step needs.** Never load `studio/reference/*` (lessons-learned, debrief) into a drafting prompt; they are reference-only.

**Models**
- Prose drafting and prose fixes: Opus (the `chapter-drafter` agent), one chapter per call.
- Orchestration, outline gates, continuity check: Sonnet (the `chapter-checker` agent). **Start every drafting, review and revision thread on Sonnet**; Opus runs only inside `chapter-drafter`. (Book 1 ran its threads on Opus: ~95% of all tokens were the thread itself, not the chapters.)
- Next state file and glossary entries: Haiku (the `state-keeper` agent). POV blind test: Haiku.
- Linting and outline checks: the Python scripts in the repo (zero tokens). Run them before any model check.

**Thread hygiene (where most tokens go)**
- The orchestrating thread never reads chapter prose or full helper output. It reads helper reports (≤80 words) and script output only.
- Hand off to a fresh thread every 6 chapters (chapter log + last state file are the whole handoff). Every tool call re-reads the thread's context, so a 300k-token thread costs ~10× a 30k one per step.
- Log tokens as you go with `python tools/usage_log.py` (helper rows from the Agent result; a thread row at every handoff and Part end from the session's own readout, or `unmeasured` if none is exposed; never estimate). At each handoff and Part end ask T to paste the session `/usage` readout (T agreed to this after Book 3) and log it as the thread row; do not move on to the next Part until it is logged. At each Part end paste `usage_log.py summary --part N` into `04-chapter-log.md` and report the Part-over-Part change; if the thread rows are `unmeasured`, say so and ask T for the readout.

**Chapter packet (the ONLY context for a drafting call, ~6–8k tokens)**
style-guide-short · craft-guardrails · glossary · both voice cards (with samples) · this chapter's outline block · this chapter's beats block · this narrator's banter and the image palettes of this chapter's places (`06-banter-images.yaml`, added by `build_packet.py`) · `state/chNN-state.md` from the previous chapter (≤300 words) · the canon facts this chapter touches · the bible entries (`universe/canon.yaml` → `universes.<u>.characters/places`) for every character and place in the chapter · the NEVER LIST (`studio/new-book/bans.yaml`, added by `build_packet.py` when `books/<slug>/bans.on` exists). Never earlier chapter text.

**Per-chapter pipeline**
1. `python tools/check_outline.py books/<slug>/03-outline.md --beats` passes.
2. `chapter-drafter` drafts, runs `studio/lint_prose.py ... --narrator <narrator> --bans` (includes the bible colour check), and fixes only its own flagged lines until PASS.
2b. `python tools/pipeline/precheck.py N` runs the continuity, prop and dialogue scripts once; the checker reads its output and only judges.
3. `chapter-checker` checks continuity vs canon, outline, beats and state, checks every physical description of a recurring character or place against the bible, . Apply its fixes, re-lint. Then `state-keeper` writes the next state file (≤300 words) and registers new glossary terms.
4. `python tools/scan_repeats.py books/<slug>/chapters` (zero tokens). LOAD over cap fails: fix the flagged chapter's heaviest passages. Real tics in REPEATS go into the next chapters' beats as Avoid items (fix beats, not prose). **Every 4 chapters (with the voice test):** `python tools/tic_watch.py books/<slug>/chapters` (this book + across books); the checker proposes new recurring tics to T; only on T's yes add them with `tic_watch.py --add` to `studio/new-book/bans.yaml` (own commit), and they reach the next packets and the lint.
5. Update the chapter-log lists; rebuild the reader page. The beats keep every outline scene (`scene_list`) and vary images from the palette.
6. Commit the chapter, then record its SHA in `04-chapter-log.md` as the save point. No tags. The drafting thread merges its own work to main at each Part boundary.

**Hard rules**
- One drafting thread at a time.
- Never edit a locked chapter in place. Revisions branch from its logged commit.
- Change canon first, in its own commit, before a chapter that depends on it. The bible is canon: never describe a recurring character or place against it.
- Voice test early: after Ch.1 and Ch.2, and after every 4th chapter, run `blind_prep.py` and one Sonnet call; image gate `scan_repeats.py --cross-book --opening 2 --book <slug> --fail` after Ch.2.
- Stop at the end of each Part for the structural audit, scene-variety check and POV blind test, and wait for T's go.
- Escalate to T only when a gate fails twice.
- Reasons on the page: every beat has Why here / Payoff / Reader gets; scenes are separated by `---` and open with time and place; self-talk says who speaks to whom. After Ch.1-2 and each Part: `compre_prep.py` and one phone-skimmer call, plus `check_scenes.py`.
- Readability: the reader skims on a phone. Craft and legal detail shows as a result someone can hear or see; a non-expert in the scene stands in for her; no mechanism explanations, no numbers that don't matter again.
- Heat: Level <x> for <Book title> (see reader-profile). Fade before explicit anatomy, always.
- Don't create files outside the repo layout in `README.md`.
