# New book: step-by-step guide (Gemini premise → finished book in Her Library)

This is the short version for T. `checklist.md` has the full detail for each step, and the `new-romance-book` skill runs these steps for Claude.
**T** marks the moments that need you. Everything else runs on its own.

Budget (estimate): Book 1 measured ~184M tokens processed, about $116 at API prices. With these steps a book of the same size should land at roughly half that, mostly because the threads run on Sonnet and stay short.

| # | Step | Who / model | You do |
|---|---|---|---|
| 0 | Story in Gemini | Gemini | Iterate the story, then get the final reply in the exact format |
| 1 | Intake | script (free) + Sonnet | Upload the reply |
| 2 | Canon + bible | Sonnet | **T** approves the leads' looks (one card) |
| 3 | Outline audit + motive pass | Sonnet + script | **T** approves the change list (one card) |
| 4 | Voice cards + samples | Sonnet, Opus samples, Haiku test | **T** approves the cards |
| 5 | Beats, glossary, log, instructions | Sonnet (state files and glossary entries later: Haiku) | **T** pastes the instructions into Project settings once |
| 6 | Ch.1 pilot | Opus drafter, Sonnet checker, Haiku state | **T** and the reader read Ch.1 and answer 4 questions |
| 7 | Draft Parts 1–3 | Sonnet thread, Opus drafter, Sonnet checker, Haiku state | **T** says "go" at Ch.12, Ch.24 and the end |
| 8 | Reader review + fixes | Sonnet reviewer helper, Opus fixes | **T** picks the fix plan (one card) |
| 9 | Deliver | script + Sonnet | **T** confirms the Her Library entry |
| 10 | Close | Sonnet | nothing |

---

## 0. Story in Gemini (no Claude usage)
- Get the prompt: run `python tools/intake_gemini.py --prompt`, or ask Claude for "the Gemini prompt". It fills in the names already used in her books.
- Fill in the three `<<...>>` lines and paste it into Gemini. Do all the creative back-and-forth there: premise, leads, twists, chapter order. This is the cheapest place to change your mind.
- Run the checks in `gemini-checks.md` at the end of each stage: premise picked (1), leads done (2), outline drafted (3 development, 4 logic, 5 reader interest, back to back in a new chat), banter, scenes and images (6), final output (7).
- The final reply now carries four files: premise, canon seed, **banter bank and image palettes**, and the outline with a **3-4 scene list for every chapter**. Gemini does that brainstorming for free; it is what keeps chapters from coming out thin.
- When you're happy, say **"Now output the final version in the exact format."** Save the reply as one file (or copy it) and upload it to the project chat with "start a new book: <title>".

## 1. Intake (zero tokens, then one short Sonnet step)
- The prompt now carries the **plot ledger**: every past book's building blocks and props. Gemini's 5 pitches keep her tropes but must differ from the past books on most blocks, and each pitch ends with a `Plot blocks:` line. You can check pitches for free with `python tools/ledger_check.py <file>`.
- `python tools/intake_gemini.py <reply> <slug>` splits the reply into `books/<slug>/01-premise.md`, `02-outline-original.md`, `06-banter-images.yaml` and `drafts/<slug>-canon-seed.yaml`, and checks every field: scene counts per chapter, 10-15 banter lines per lead, 5-6 image details per place, no radiators.
- On FAIL, Claude gives you the FAIL lines to paste back to Gemini ("fix these and output the final version again"). That costs nothing on Claude's side. Small fixes Claude makes itself.

## 2. Canon and bible (Sonnet, own commit)
- The seed's calendar, narrators, characters, props and knowledge ledger become the book block in `universe/canon.yaml`. Its `looks` and `places` become the universe bible (`bible-template.yaml` fields). Names are checked against `name_registry`.
- **T:** one card to approve the leads' looks.

## 3. Outline audit and motive pass (Sonnet + `check_outline.py`)
- Sonnet turns `02-outline-original.md` into `03-outline.md`: fixes timeline and caps, plans scene patterns to differ, and checks every `motive_setup` (each big choice must point to a real earlier chapter, or a seed gets added). Every change goes in `05-outline-changelog.md`.
- Gate: `python tools/check_outline.py books/<slug>/03-outline.md` passes.
- **T:** one card with the change list.

## 4. Voice cards (Sonnet derives, Opus writes samples, Haiku tests)
- Cards from `voice-card-template.md`. The voice comes from the leads' profiles, with metaphors from everyday life rather than the job. **T** approves the cards, then three samples per lead go through lint and a blind test (≥90%).

## 5. Beats, glossary, log, instructions (Sonnet)
- Each chapter's beats keep all of its Gemini scenes and pull banter and images from the bank. Part 1 beats now (Parts 2 and 3 at their Part stops), refreshed two chapters ahead as chapters lock. Glossary seeded. Chapter log from the template.
- **T:** paste `drafts/project-instructions.md` into Project settings once. It tells every thread to run on Sonnet and hand off every 6 chapters.

## 6. Ch.1 pilot
- Drafted, linted, checked, built as a reader page.
- **T + reader:** read it and answer these four questions in one message. That's the cheapest feedback you'll ever give, because every chapter after this inherits the fix.
  1. Where did you drift or need to re-read?
  2. Any word or idea you had to look up?
  3. Do both leads already feel like people you'd follow for 35 chapters?
  4. Too much, too little or just right: banter, description, heat?

## 7. Draft Parts 1–3
- One thread per 6 chapters, on Sonnet. Per chapter (drafter writes one scene per Write, ~800 words, checks `dlg.py --min-words 700` after each, assembles, then one seam-smoothing pass; beats carry 6-8 `Spoken:` exchanges each, because the beats set the chapter length): packet → Opus drafter (self-lints) → Sonnet checker (continuity, next two beats) → Haiku state-keeper (state file, glossary entries) → `scan_repeats.py` → commit + save point. Every 4 chapters `tools/tic_watch.py` reports new recurring tics; Claude proposes them and only your yes adds them to the studio-wide ban list (`bans.yaml`).
- Each Part stop runs the structural audit, a readability read, the blind POV test and a measured usage log, and merges to main.
- **T:** say "go" (or tap) at Ch.12, Ch.24 and the end. If you can, send the reader a Part's reader page at each stop; her notes then fix the next Part's beats instead of finished prose.

## 8. Reader review and fixes
- A Sonnet helper reads the book as the reader, one Part at a time, and returns a fix plan of no more than 1,000 words. The thread doesn't read the whole book itself.
- Structural fixes rewrite the beats and redraft that stretch. Line fixes patch only the flagged lines. Lint and the checker run after each pass.
- **T:** pick the plan on one card.

## Added after Book 3 (T approved all five)
1. Thread tokens: at each handoff and Part end, T pastes the `/usage` readout; Claude logs it with `usage_log.py add ... --who thread`.
2. Bigger beats: Gemini's outline carries a `words:` budget per scene and 4-6 line exchanges; beats have 6+ beats with `Words:` budgets. Gate in `check_outline.py --beats`.
3. Early voice test on Ch.1 and Ch.2, then every 4th chapter (`blind_prep.py`, one Sonnet call).
4. `precheck.py` runs the scripts before the checker, now with relative-time and count checks; the checker only judges.
5. Image gate after Ch.2 (`scan_repeats.py --cross-book --opening 2 --book <slug> --fail`) plus the reader's read of Ch.1-2.

## Added after In Good Standing Ch.1-2 (T approved 2026-12-15)
1. Every beat states why the character is there, what it gives the story and what the reader must know (`Why here`, `Payoff`, `Reader gets`); gate in `check_outline.py --beats`.
2. Scene breaks (`---`) and an opening line with time and place; `tools/check_scenes.py`.
3. Whole-chapter comprehension check after Ch.1-2 and each Part (`compre_prep.py`, one Haiku call).
4. Self-talk and calls name who speaks to whom.

## 9. Deliver
- Full-book `.md` export, reader page with tap-to-define words, and a new shelf entry in Her Library with a spoiler-free blurb.
- **T:** confirm the blurb.

## 10. Close
- `python tools/close_book.py <slug> --apply` (zero tokens): the book's plot blocks, props, one-time set pieces, names and surnames go into the files that build the next Gemini prompt. **T:** say yes or no to the new-tic list it prints (only a yes adds a ban).
- Log measured usage per thread in `04-chapter-log.md` and add the lessons to `studio/reference/lessons-learned.md`. Note what the reader said about heat for the next book.

## Habits that save the most
- **Put the creative iteration in Gemini, and the building, checking and fixing in Claude.**
- **Batch feedback:** one message with every note beats five messages, because each message wakes a thread.
- **Tap cards** instead of typing when a card is offered.
- **Say the kind of problem plus one example** ("too technical, like the calendar explanation in Ch.8"). Claude can then build a check for the whole kind.
- **Start each phase in a fresh thread.** Long threads are where most of Book 1's tokens went.
