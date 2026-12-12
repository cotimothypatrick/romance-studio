# Studio Craft Guardrails (Active Prompt Injection)

*Lean operational rules distilled from lessons-learned.md (~500 tokens). Load this file in outline audits and chapter drafting; keep the full lessons-learned.md and initial-debrief-notes.md archived as reference-only so chapter prompts stay within the 4k–6k token budget.*

## 1. Prop & Epithet Decay

- Describe any signature accessory, shoe, watch spec, credential, or object habit **in full once** (on introduction) and reference it **at most 2 additional times** across the entire book unless it actively changes plot state.

- Never paste full character-sheet physical descriptions into chapter prompts after a character's first appearance; pass only name, role, current_emotional_state, and active_goal.

## 2. Structural & Pacing Caps (Enforced at Outline + Per-Part Audit)

- **Continuous Intertwined Architecture (34–36 Chapters / ~85k–100k Words):** Never divide the novel into visible "Part One / Part Two / Part Three" sections or episodic reset arcs. Braid the A-plot (romance), B-plot (external/career/institutional stakes), and C-plot (family/found-family emotional wound) continuously from Chapter 1 so subplots weave together organically across 34–36 chapters. Earn the full length through rich braided plotlines—never through filler, circular arguments, or post-climax drag.

- **Zero Circular Arguments:** Every chapter card must have repeats_prior_argument_from: null. Two chapters may not re-litigate the same grievance unless concrete new information or an action changes at least one character's position.

- **Antagonist Ambush Cap:** The "smug antagonist ambush -> calm data takedown" beat may occur **at most twice** per book. At least one major institutional conflict must force the protagonist to lose round one, compromise, or win via an unexpected tactic.

- **Stalled Escalation Cap:** Maximum **2 interrupted or deferred "almost" romantic scenes** before the major emotional/physical breakthrough.

- **No Passive Plateaus:** A protagonist may not spend more than **2 consecutive chapters** in passive avoidance (e.g., repeating "I'm fine") without taking an active decision.

- **Subplot & Post-Climax Budget:** Secondary B/C-plots must weave into the romance throughout the book (never introduced abruptly in the final third to hijack focus); late-book subplots stay <= **15%** of final-stretch word count unless directly driving the main romance climax. After the climax resolves, cap denouement at **1 resolution chapter + 1 short epilogue** (no multi-chapter victory-lap errand tours or full-cast bio recaps).

## 3. Intimacy Choreography & Register Lock

- Log every physical intimacy beat in 04-chapter-log.md under used_intimacy_beats. Never recycle the same blocking sequence (e.g., hair-tuck -> thumb on cheekbone -> forehead-to-forehead -> "Look at me" / "Right here" / "I've got you").

- Keep each POV narrator's baseline vocabulary, humor, and syntax during Level 2 intimate scenes. Ban sudden bodice-ripper clichés ("straight over the edge," "waves," "shattered").

## 4. Canon & Continuity Hygiene (canon/canon.yaml)

- **Timeline Arithmetic:** On any time jump ("Three months later"), reconcile every unresolved cliffhanger from the prior chapter and verify month/season names match timeline_anchor.

- **Unique Names:** Check canon/canon.yaml name_registry before naming any minor character (doorman, driver, nurse, lawyer); zero duplicate first names in the same universe.

- **Character & Setting Bible (canon `bible:`):** Every physical and place detail of a recurring person or place must match the book's bible. The bible guides the model, not the page: never list traits or introduce someone with a physical rundown. Show a detail only when the scene naturally calls for it (light on her hair at the bench, his height in a low doorway), one at a time, in the narrator's own voice.

- **Physical Plausibility:** Verify prop size, weight, color, and character knowledge against canon/canon.yaml (e.g., no heavy wool coats pulled from canvas totes; no "just learned" amnesia on facts already known).

- **Reader Clarity:** Register every craft term and foreign phrase in `studio/glossary.yaml`; the reader page (`tools/build_reader.py`) makes them tap-to-define. Don't define or translate inline unless it is natural in voice. Keep foreign phrases rare and recurring. `lint_prose.py` fails a chapter with an unregistered foreign word or phrase.

## 5. Voice Differentiation & Anti-Melodrama

- **POV Blind Test (Silent QA Checkpoints at Ch. 12 & Ch. 24):** Strip chapter headers and names from 500-word excerpts of POV A and POV B; an LLM judge must identify the narrator with **>90% confidence** from syntax, cadence, and metaphor domain alone, or rewrite.

- **Supporting Cast Separation:** Never give the protagonists' signature rhetorical tics to more than **one** supporting character; assign distinct cadences to major side characters.

- **Monologue Cap:** Flag and trim any uninterrupted emotional confrontation speech exceeding **6 lines**; keep Act 3 dialogue as grounded and specific as Act 1.
