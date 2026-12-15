# New-Book Setup Checklist (locked premise → Ch.1 locked)

The starter kit for every new book. Follow the steps in order; each ends at a gate. Lessons behind each step: `studio/reference/lessons-learned.md` §5 (reference only, never in a drafting prompt).

T's short version: `GUIDE.md`. When Gemini writes the premise and outline, start with `gemini-prompt.md` and `python tools/intake_gemini.py <reply> <slug>` (zero tokens); it fills steps 1, 2 (seed) and 4 (original outline), so those steps become checks. It also writes `books/<slug>/06-banter-images.yaml` (banter bank and per-place image palette) and checks that every chapter carries a 3-4 scene `scene_list`.

Kit files in this folder: `GUIDE.md`, `bans.yaml` (studio-wide ban list), `gemini-prompt.md`, `bible-template.yaml`, `voice-card-template.md`, `beats-template.md`, `chapter-log-template.md`, `project-instructions-template.md`, plus the intake's `06-banter-images.yaml`.
Helper agents (book-agnostic, already in `.claude/agents/`): `chapter-drafter` (Opus; drafts, lints, fixes its own flagged lines), `chapter-checker` (Sonnet; continuity check) and `state-keeper` (Haiku; next state file + glossary entries). Books already mid-draft may keep `chapter-checker` writing the state file as before.

## 0. Plot ledger (before the premise is locked)
- `studio/new-book/plot-ledger.yaml` records every finished book's 10 building blocks (industry, setting, heroine type, second trope, what keeps the couple apart, midpoint twist, villain type, grand gesture, ending setting, family shape) and its signature props. `intake_gemini.py --prompt` pastes it into the Gemini prompt, so the 5 pitches keep her tropes but must differ from every past book on at least 6 of the 10 blocks, and no used prop is planned again.
- Free checks: `python tools/ledger_check.py <pitches.yaml>` for the pitches, and the same check runs inside `intake_gemini.py` on the final canon-seed's `plot_blocks:` (FAIL when 5 or more blocks match one earlier book; WARN for each single match).
- **At book close:** `python tools/ledger_check.py --add <slug>` appends the book to the ledger; add its recurring props to `props:` by hand. The next book inherits it.

## 1. Premise and lead profiles
- `books/<slug>/01-premise.md`: the locked premise, tropes, heroine archetype (vary it from the last book; see `studio/reader-profile.md`), plus a `## Leads` section with one profile per narrator: age, job and expertise, upbringing and languages, temperament, what they notice first, wound, source of humor, and the flaw the plot will test.
- **Reading conditions:** confirm with T how the reader reads (Book 1: on a phone, without full focus; she found craft and legal detail hard going). Record it in `studio/reader-profile.md`; it sets the readability rule in the instructions and the LOAD cap in `tools/scan_repeats.py`.
- T picks the heat level for this book (definitions in `studio/reader-profile.md`).
- **Gate:** T approves the premise and both profiles.

## 2. Canon block (own commit)
- In `universe/canon.yaml`, add a block keyed by the slug with `-` → `_` (e.g. `watchmakers-wager` → `watchmakers_wager`): `calendar.week_1_starts`, `narrators: {odd: <A>, even: <B>}`, key dates, contracts, props, `knowledge_ledger` (who knows what, and when).
- Name every minor role now and check `name_registry` for duplicates across all books; add the new names.
- Optional `scene_caps:` to override the defaults in `tools/check_outline.py` (only with T's say-so).
- **Commit canon alone** before any outline that depends on it.

## 3. Character and setting bible (before the outline gate)
- From `bible-template.yaml`, add `characters:` and `places:` under the book's universe in `universe/canon.yaml` (`universes.<universe>`, not the book block), so spinoffs inherit them. Reuse and extend existing entries for characters who return; never redefine them.
- One entry per recurring character: every name the prose uses, age per book, eyes, hair, height, build, marks and scars (with side), voice, hands, signature clothing and props, and a `never` list. One per recurring place: layout, fixed objects, light, smell, sound, `never`.
- Fill gaps from the premise and outline; ask T only where a trait matters to the story (e.g. a scar with a history).
- **Commit the bible alone** (it is canon). It is locked once the outline passes; later changes are canon changes.
- **Gate:** T approves the leads' entries. `python studio/lint_prose.py` will now fail an eye or hair colour that contradicts an entry.

## 4. Outline and audit
- `02-outline-original.md` → T approves → audit → `03-outline.md` (34–36 chapters + epilogue, three Parts, POV alternating) and `05-outline-changelog.md` (every change with its reason).
- Every chapter gets a YAML header: `chapter, pov, weeks, timeline_anchor, conflict_type, relationship_delta, active_decision, new_information_introduced, repeats_prior_argument_from: null, tags`, and for any capped scene type a `scenes:` list:
  ```yaml
  scenes:
    - type: intimate_scene
      pattern: [he_initiates, rain_soaked, kitchen_counter, laughter_breaks_it, no_undressing_him]
  ```
  `pattern` names the choreography and shape in a few snake_case words. Two scenes of one type sharing 3 elements fail the gate, so plan intimate scenes, ambushes and boundary arguments to differ on purpose. Scene types and caps: `SCENE_CAPS` in `tools/check_outline.py`.
- **Motive and setup pass (Sonnet, one call, outline + premise only):** for every major choice a lead makes (stakes money, lies, forgives, leaves), name the earlier chapter that shows the reason on the page. Any choice with no setup gets a seed added to an earlier block. (Book 1: Henri staking his family's majority in Ch.2 had no on-page reason; the reader caught it after the book was finished, and fixing it took three revision rounds.)
- **Gate:** `python tools/check_outline.py books/<slug>/03-outline.md` → PASS, with every WARN either fixed or noted in the changelog, and the motive pass has no open item.

## 4a. World-state, knowledge and pacing gates (added after the Watchmaker's Wager consistency audit; all zero-token)
Why: Gemini's audit of Book 1 found a bench that moved twice, a case built twice, a ring cut once and shown twice, a flight that never happened, secrets used before anyone could know them, instant intimacy, a climax replayed three chapters running, and six threads that vanished. The causes were missing *state*, not missing prose skill.
- **Outline header fields** (Gemini writes them, `check_outline.py` enforces; a gate switches on when any chapter uses its field): `plants`/`pays_off` (no orphan plant or payoff, payoff later than plant), `once` (a one-time event appears in one chapter only), `closeness` 0-5 (+1 per chapter at most, not before its minimum day from Ch.1; defaults in `DEFAULT_MIN_DAY`, override with `pacing: {min_day: {3: 20}}` in the book's canon block, T's call), `firsts` (each first once, in the usual order), `rapport` (a secondary character's jump of 2+ needs a `motive_setup`).
- **Knowledge ledger** entries carry `via` (the scene where each later learner finds out) and `tell` (regex). `python tools/check_knowledge.py <slug> --ledger` at the outline gate; `python tools/check_knowledge.py <slug> N` after each chapter fails a `tell` that appears before anyone knows it.
- **State ledger:** every state file ends with a `## Ledger` yaml block (`studio/new-book/state-template.md`: leads' where/how, objects with count, spent events, threads). After the state file is written, run `python tools/check_state.py books/<slug> N`: nothing drops silently, a one-copy object cannot gain a copy, a spent event is never re-scheduled, a lead who changes place has a `how`. The state's 300-word limit counts the prose only.
- **Seed the ledger at Ch.1** from the outline: every `plants` id becomes a thread with `opened`, the book's one-of-a-kind objects become `objects` with `count: 1`.
- **At each Part end** the audit lists threads open longer than 8 chapters (`check_state.py` WARN) and any plant whose payoff chapter is near.
- The packet already carries the previous state, so the ledger (spent events, objects, threads) reaches the drafter and the checker without a new step.

## 3b. Ban list (studio-wide, from `bans.yaml`)
- Source of truth: `studio/new-book/bans.yaml` (props, cliché gestures, dialogue templates, structural tics, banned names/companies, plot and backstory bans). Found by Gemini's scan of all four books; each book then adds its own.
- Create `books/<slug>/bans.on` (empty file) to switch it on for the book. Then three layers run without further effort:
  1. **Prevent:** `build_packet.py` puts the compact NEVER LIST (each group paired with an "Instead" line) in every drafting packet, next to the place palettes and the narrator's banter, which are the positive alternatives.
  2. **Backstop:** `mk.py` adds `--bans` to the drafter's lint call. `lint_prose.py --bans` fails any hard ban (`hard:`), any soft tic over its cap (`caps:`, normally 1 per chapter and 2 per book) and the two structural checks (`special:`: one-word last line, exact clock time in the opening).
  3. **Intake:** `intake_gemini.py --prompt` fills the Gemini prompt with the banned first names, surnames, companies and the plot/backstory bans (`plot_bans:`); the reply is rejected if it reuses a banned surname, company or prop image.
- Why caps for the soft phrases: "says nothing" or "goes still" is normal English once or twice; the fingerprint is eight a book. Banning them outright makes the drafter invent a new tic.

## 4b. Banter bank and image palette (from Gemini, free)
- `books/<slug>/06-banter-images.yaml`: running jokes, pet phrases and 10-15 sample lines per lead; 5-6 details and an `avoid` note per place. Intake validates the counts and rejects `radiator`/`boiler`.
- Sonnet reads it once, alongside the voice cards: lines that break a voice card's off-limits list or metaphor domain are fixed in the file (not in the voice card). Places added to the bible later need a palette entry too.
- `tools/pipeline/build_packet.py` puts this chapter's narrator's banter and the palettes of its places into the drafting packet automatically.

## 5. Voice cards with samples
- Metaphor domains come from everyday life the reader shares (food, weather, family, music), not from the job. The job shows as results and habits, not as images she must decode. (Book 1 gave Camille a watch-part domain and Henri a balance-sheet domain; the reader review found ~30 shop similes and Henri's "position/walls/pricing" images throughout.)
- One card per narrator in `voice-cards/`, from `voice-card-template.md`, in its three passes: (1) derive the voice from the `## Leads` profile, (2) fill the card, then T approves; (3) only then write the three sample passages, lint them, and run the Haiku blind test.
- **Gate:** samples lint PASS, blind test ≥90% on all six, T approves the cards.

## 6. Scene beats for the whole book
- `beats/part1.md`, `part2.md`, `part3.md` from `beats-template.md`: one Sonnet pass per Part, from the outline (each chapter's `scene_list` is the skeleton: one or more beats per scene, none dropped), canon (with the bible), voice cards and `06-banter-images.yaml`. Every beat block names what the narrator **leads** (on The Watchmaker's Wager, beats arrived only at Ch.16; Ch.6, 8, 9 and 10 needed a voice pass after the Part 1 blind test, and Ch.9 was misattributed because its middle was mostly the other lead talking).
- Each pass ends with a `## Conflicts` list. Resolve each one before drafting (canon first, own commit; outline fixes logged in the changelog).
- Beats are written per Part but **refreshed rolling**: when a chapter locks, the checker's same call updates the next two chapters' beats from the new state file and the `scan_repeats.py` report (new Avoid items, a reveal that moved). When a chapter fails for a structural reason (wrong lead voice, missing setup, flat scene), rewrite its beats block and redraft that stretch instead of patching prose. (Book 1: Ch.9 and Ch.29 each took two prose passes for a problem that was in the beats: the other lead carried the middle.)
- Bigger beats (added after Book 3): every chapter has 6+ numbered beats, each with a `Words:` budget (400-550) summing to 2,900-3,300, because 4-beat blocks gave first drafts of 2,450-2,550 words and rewording the target did not fix it. Outlines from Gemini carry `words:` per scene (700-900) and a 4-6 line exchange; `check_outline.py --beats` enforces both.
- Every beat carries a `Spoken:` line (the spoken exchanges that carry it) so the dialogue balance is set before drafting. The drafter's own call runs `dlg.py` (fails under 50% dialogue or 2,800 words) and `check_continuity.py` (banned words, clock times, distances; per-book facts in `books/<slug>/continuity.yaml`), so no paid check is spent on them.
- **Gate:** `python tools/check_outline.py books/<slug>/03-outline.md --beats` → PASS.

## 7. Glossary
- Pre-register in `studio/glossary.yaml` the craft terms and foreign phrases this world will need (`match`, `label`, `gloss` in plain words for the reader).
- Rules for the prose: the reader page (`tools/build_reader.py`) makes every registered term tap-to-define, so the prose doesn't stop to define or translate. Explain only when it is natural in voice (one lead explaining to the other). Use plain words for a one-off term. Keep foreign phrases rare and recurring. `studio/lint_prose.py` fails a chapter with an unregistered foreign phrase. (History: inline first-use explanations were tried first and read as heavy-handed; tap-to-define replaced them.)

## 8. Chapter log and project instructions
- `04-chapter-log.md` from `chapter-log-template.md`.
- `drafts/project-instructions.md` from `project-instructions-template.md`; ask T to paste it into Project settings > Instructions.

## 9. Ch.1 voice pilot
- Packet: `studio/style-guide-short.md`, `studio/craft-guardrails.md`, glossary, both voice cards (with samples), Ch.1's outline block, Ch.1's beats block, the canon facts it touches, and the bible entries for every character and place in the chapter. No reference files.
- `chapter-drafter` drafts and self-lints (`python studio/lint_prose.py books/<slug>/chapters/ch01.md --book-dir books/<slug>/chapters --narrator <Ch.1 narrator>`) → `chapter-checker` (Sonnet) checks continuity, including every physical description against the bible → apply fixes and re-lint → `state-keeper` (Haiku) writes `state/ch01-state.md` (≤300 words, from `state_prompt.txt`) and registers the chapter's new glossary terms → build the reader page. (Book 2 onward: summarising and glossary entries are cheap work, so Haiku does them; Sonnet only judges. Opus stays on prose.)
- T reads Ch.1 as the voice pilot. Adjust the cards only with T.
- **Lock:** commit the chapter (with its state file and glossary changes), then add its SHA to `locked_chapters` in a second commit (`Log Ch.1 save point <sha>`). No tags.

## Ch.1 and Ch.2 pilot gates (added after Book 3, approved)
- Draft Ch.1 and Ch.2 (one per lead, so both voices are tested), then run `BOOK=<slug> python tools/pipeline/blind_prep.py 1 2` and give /tmp/wk/prompts/blind.txt to ONE Sonnet call (not Haiku, which misread the quieter lead in Books 2 and 3). Pass: both attributed correctly at confidence 4+. Otherwise fix that lead's voice markers (beats Lead line, body image, flat line) and redraft before Ch.3. Repeat on the last two locked chapters after every 4th chapter instead of waiting for the Part end.
- Image gate: `python tools/scan_repeats.py --cross-book --opening 2 --book <slug> --fail`. A repeated object from an earlier book fails; vary it in the next beats (or add it to `studio/cross_book_ok.txt` if it is only setting). Then T's wife reads Ch.1-2 (the reader page) and says what she notices before Ch.3 is drafted; a repeated image caught here costs one chapter, not the book.

## After Ch.1
After the Ch.1 pilot also run `python tools/scan_repeats.py --cross-book` (motif words shared with earlier books' opening chapters; reader feedback on three books flagged radiators). The lint caps `radiator`/`boiler` studio-wide.
Same pipeline per chapter, plus `python tools/scan_repeats.py books/<slug>/chapters` after each lock. **Readability gate per chapter (before lock):** `python tools/readability.py books/<slug>/chapters/chNN.md --page /tmp/wk/skim/chNN.txt` (zero tokens: long sentences, jargon, stacked terms, stray numbers; fix flagged lines), then the `phone-skimmer` agent (Haiku) reads that one page from `tools/pipeline/skim_prompt.txt`; SCORE under 4 or any LOST item means fix and re-run. Stop at each Part end (Ch.12, Ch.24, final chapter + epilogue): structural audit, scene-variety re-check (update `scenes.pattern` lines to what was actually drafted, log it in the changelog, rerun the gate), POV blind test, a readability read in the audit (where would the reader drift? which passages need full focus?), measured thread usage logged, merge to main, and wait for T's go.

## Tic watch, every 4 chapters (with the voice test)
New tics replace the banned ones, so the list is a running ledger, not a one-time scan.
1. After Ch.4, 8, 12, ... run `python tools/tic_watch.py books/<slug>/chapters` (zero tokens). It lists phrases repeated in 3+ chapters of this book, phrases shared with the other books, and the caps already used.
2. The checker (Sonnet) reads that report only, picks the real tics (not ordinary English) and sends T a short list: phrase, where it repeats, proposed `cap` or `hard`.
3. **Only with T's yes**: `python tools/tic_watch.py --add cap|hard <id> '<regex>'`, add one line to `packet_never` in `bans.yaml`, and commit it alone. The next packet and lint pick it up; locked chapters stay as they are. Phrases that recur in the next chapters' beats go in as Avoid items too.
4. At each Part end, report how many tics were added and which gate caught them first (packet, lint, or tic watch). Tics added during a book go into `studio/new-book/bans.yaml` itself, so the next book inherits them.

## Book close: tell Gemini what not to reuse (defined step)
After the last Part audit, run `python tools/close_book.py <slug>` (dry run), read it, then `--apply`. It writes the book's plot blocks, props and one-time set pieces to `studio/new-book/plot-ledger.yaml`, its first names to `name_registry`, its surnames to `bans.yaml`; `intake_gemini.py --prompt` then hands all of it to the next Gemini run (names, props, set pieces, plot blocks, plot bans). Add company/venue names to `bans.yaml` by hand (the script lists candidates), and put the printed tic report to T: only T's yes adds a ban. Commit alone: "Close <slug>: ledger, names, bans".

## Added after Book 2 Part 3 (approved)
- Per book: write `props.txt` (word and per-chapter cap, e.g. `cufflinks 3`) and `formal.txt` (`Name|tag-regex` for the lead who speaks without contractions); the checker runs `check_props.py` each chapter.
- Beats: every beat narrated by the quieter-voiced lead needs one body image from their domain and one flat, formal line, because the blind test misreads that lead's chapters first (Part 3: Ch.34 read as the other lead, Ch.31 and 32 at confidence 2).- Skim gate (approved): one batched phone-skimmer call per Part (`skim_batch.py`), not one per chapter; the zero-token readability.py still runs on every chapter.

## Added after In Good Standing Ch.1-2 reader notes (approved by T, 2026-12-15)
- **Beats carry reasons:** every beat has `Why here:`, `Payoff:` and `Reader gets:` (template and `check_outline.py --beats` gate; the outline's `scene_list` scenes carry `why:` and `reader_gets:`). Ask of every scene: why is this person here, what do they get, what must the reader now know? The reader's complaint on Book 4: "the scenes have actions without explanation".
- **Scene changes are marked:** `---` between scenes, each scene opening with a line that names time and place; `python tools/check_scenes.py <slug>` (zero tokens) fails a chapter with too few breaks and warns on an opening line with no time or place cue.
- **Speaker is clear:** self-talk, thought spoken aloud and phone calls say who speaks to whom (draft prompt rule; checker reader audit).
- **Comprehension check at the pilot and each Part end:** `BOOK=<slug> python tools/pipeline/compre_prep.py 1 2` then ONE phone-skimmer call on `/tmp/wk/prompts/compre.txt` (whole chapters, about 25k tokens). The one-page skim cannot see missing setup. Pass: no UNCLEAR, no confusing scene change or speaker, score 4+.
- `BOOK=<slug>` is now required by every pipeline script (no default); the skim prompt takes its story line from `skim_story` in `tools/pipeline/books.py`.
