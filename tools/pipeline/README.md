# Drafting pipeline helpers (used by the drafting thread)

Scratch output goes to /tmp/wk (packets, prompts); create it first: `mkdir -p /tmp/wk/packets /tmp/wk/prompts /tmp/wk/scenes /tmp/wk/skim && cp tools/pipeline/*_prompt.txt tools/pipeline/*.py /tmp/wk/`.

Per chapter N:
1. `python tools/pipeline/build_packet.py N` -> /tmp/wk/packets/chNN.md (style summary, guardrails, relevant glossary, voice cards, heat, outline block (incl. scene_list), banter + image palette from books/<slug>/06-banter-images.yaml when it exists, scene beats from books/<slug>/beats/, previous state, book canon, chapter-log caps).
2. `python tools/pipeline/mk.py N` -> /tmp/wk/prompts/{draft,cont,state}NN.txt.
3. Drafter (chapter-drafter agent, Opus; since Part 3 it writes one scene per Write to /tmp/wk/scenes/chNN-sK.md, runs `dlg.py <scene> --min-words 700` after each, assembles the file, then does one smoothing pass for seams; create /tmp/wk/scenes first): "Read /tmp/wk/prompts/draftNN.txt and follow it exactly." It merges glossary additions (merge_gloss.py), counts dialogue (dlg.py) and lints.
4. Checker (chapter-checker agent, Sonnet): "Read /tmp/wk/prompts/contNN.txt ..." checks continuity and writes state/chNN-state.md. Apply its FIXES, update the chapter log lists.
4b. New books: the checker only checks; the `state-keeper` agent (Haiku) runs `/tmp/wk/prompts/stateNN.txt` to write the state file and glossary entries (mk.py already generates it).
4c. Readability gate (approved after Part 2): `python tools/readability.py books/<slug>/chapters/chNN.md --page /tmp/wk/skim/chNN.txt` (zero tokens: long sentences, jargon, stray numbers, stacked terms; exit 1 fails; fix the flagged lines) then the `phone-skimmer` agent (Haiku, ~2k tokens) runs `/tmp/wk/prompts/skimNN.txt` on that one page. SCORE under 4 or any LOST item: fix those lines with the drafter, re-run the script.
5. `python tools/pipeline/lock.py N "<continuity note>" "<notes>"` commits the chapter, then logs its SHA as the save point.
Select the book with `BOOK=<slug>` (default watchmakers-wager; settings in `books.py`). Run every script with the same BOOK, e.g. `BOOK=first-mover python tools/pipeline/build_packet.py 1`.

Ban list (new books): if `books/<slug>/bans.on` exists, `build_packet.py` adds a NEVER LIST section (from `studio/new-book/bans.yaml`) and `mk.py` appends `--bans` to the drafter's lint call. Every 4 chapters run `python tools/tic_watch.py books/<slug>/chapters`.

Gates inside the drafting call (zero tokens): `avoid_check.py N` fails the chapter if it contains any quoted phrase from an `**Avoid phrases:**` line in the beats (Part-wide or the chapter's own); `dlg.py` exits 1 under 50% dialogue or 2,800 words; `check_continuity.py` fails banned words (radiator/boiler), clock times running backwards in a scene, and times/distances that contradict `books/<slug>/continuity.yaml`; it prints a FACTS list the checker reuses. Beats blocks list `Spoken:` exchanges per beat; `check_outline.py --beats` fails a block without them in any beats file that uses them.

Added after Part 3 (approved by T): `check_props.py N|epilogue` (per-chapter prop caps from books/<slug>/props.txt; warns on contractions in the formal lead's speech from books/<slug>/formal.txt; the checker runs it and now has Bash); mk.py handles the epilogue's avoid-check and skim paths; the drafter prompt forbids sed/python edits. Copy check_props.py to /tmp/wk with the other scripts.

Added after Book 3 (approved by T): `precheck.py N|epilogue` runs check_continuity (now also relative-time words checked against the outline anchors, and per-book `counts:` in continuity.yaml, e.g. `- {name: guests, noun: 'guests?', allow: ['nine','9']}`), check_props and dlg once and writes /tmp/wk/prompts/precheckNN.txt, which the checker reads instead of running scripts (run it after the drafter, before the checker; copy it to /tmp/wk). `blind_prep.py 1 2` builds the POV blind test (see below). `scan_repeats.py --cross-book --opening 2 --book <slug> --fail` is the image gate; words judged fine go in studio/cross_book_ok.txt.

Change 1 (approved by T): run the phone-skimmer ONCE per Part on a page from every chapter, not per chapter: after `readability.py ... --page` for each chapter, `python tools/pipeline/skim_batch.py 31 32 ...` then one phone-skimmer call on /tmp/wk/prompts/skimbatch.txt. A chapter that fails readability.py is still fixed first; a page scoring under 4 or with a LOST item is fixed with the drafter before the Part closes. (Part 3 per-chapter skimming cost about 499k tokens; one batch is about 35k.)

Added after In Good Standing Ch.1-2 (approved by T, 2026-12-15): `BOOK=<slug>` is required (no default); `compre_prep.py N N` builds the whole-chapter comprehension prompt for one phone-skimmer call; `python tools/check_scenes.py <slug>` checks `---` scene breaks; the draft and checker prompts carry the reader rules; `skim_story` per book in books.py feeds the skim prompt.
