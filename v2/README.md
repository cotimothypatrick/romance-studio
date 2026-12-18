# Romance Studio v2

Premise in, readable book out. Gemini helps T find the premise; Claude does everything after it in a cloud thread, one fresh helper per step. Nothing to install.

T steps in three times: approve the story file, have her read the pilot chapters (1-3), and give her the finished book. Nothing else needs T unless a step fails twice.

Every book is **25 parts: 24 chapters plus the epilogue, in 5 blocks of 5**. The story file fixes the backbone (6 anchors and a romance arc); a one-line-per-chapter map keeps the whole-book shape; each block is planned in detail just before it is written, from what the book has actually become.

## The steps

| Folder | What happens | Model | T's part |
|---|---|---|---|
| `1-premise/` | Brainstorm the premise with Gemini (`gemini-premise-prompt.md`): romance first, a simple outside plot, 3 conflicts (outside or inside a lead), the near-miss, the breakthrough, a romance arc per part | Gemini | Paste the prompt, pick a pitch (or let her pick), give the final premise to a thread |
| `2-story-file/` | Premise becomes a one-page plot where every turn has a cause, with the **anchors** (Conflict 1, 2 and 3 solved, the near-miss, the breakthrough, the ending; each may move 2 chapters either way) and the **romance arc** (where they stand at the end of each part) | Opus | **Approve `story.md`** |
| `3-bible-voices-ladder/` | Fixed facts, the two narrator voices (as fact notes), the steps from strangers to love, each with its earliest chapter | Opus | none |
| `4-outline/` | The book map (one line per chapter) and detailed plans for chapters 1-5; a sceptical audit (fix only if it finds problems); then each later block planned in detail after the read-through before it | Opus | none |
| `5-drafting/` | Each chapter with the previous chapter in full and the world state; free checks; line fixes | Sonnet | **She reads the pilot (Ch.1-3)** |
| `6-read-through/` | After the pilot and at the end of every block an editor reads the chapters straight through; one whole-book read at the end | Opus finds, Sonnet fixes | none |
| reader page | The book as one phone page, copied to Google Drive | script | **She reads the book** |

The order of a book:

1. Story file → T approves → bible, voices, ladder → map + plans for Ch.1-5 → audit (→ fix) → plan check.
2. Draft Ch.1-3 → read-through → **pilot STOP**: she reads; T approves, or sends her notes.
3. Draft Ch.4-5 (re-planned first if her notes change the story) → read-through.
4. For each block (6-10, 11-15, 16-20, 21-24 + epilogue): plan the block → plan check → draft its chapters → read-through.
5. Whole-book read → reader page → **DONE**.

`1-premise/salvaged-premises/` holds the rebuilt Watchmaker's Wager, First Mover and In Good Standing, two files each: `<book>-premise.md` (in the Gemini premise format, to start a reboot from step 2) and `<book>-story.md` (the longer turn-by-turn plot: use it as the book's `story.md` to skip step 2; the script first adds the Anchors and Romance arc sections it needs, then stops for T's approval).

Each book lives in `v2/books/<book>/`: `book.yaml` (settings), `premise.md`, `story.md`, `bible.md`, `voices.md`, `ladder.md`, `map.md`, `outline.md` (detailed plans, a block at a time; + the first drafts and the audit), `world-state.md` (places, objects, people's state, who knows what, open threads; rebuilt after every chapter), `titles.json` (each chapter's title for the reader page), `her-notes.md` (everything she has said; every planner and editor reads it), `chapters/`, `reads/`, `reader.html`.

`book.yaml` setting `ladder_start` (default 2): set it to 1 when the leads already know each other well (boss and secretary for years) so the ladder's rung 1 may happen in Ch. 1.

## For the thread running a book (follow exactly)

You are the orchestrator. You never read chapters, prompts or helper answers. You run one script and do what it prints.

1. New book: `python v2/tools/book.py new <slug> "<Title>" <Heroine> <Hero>`, then write T's premise into `v2/books/<slug>/premise.md` (or a salvaged story into `story.md`). Check `book.yaml` with T's wishes (heat, models).
2. Loop: run `python v2/tools/book.py next <slug>` and act on what it prints:
   - `NOTE: ...` lines: keep them for your next update to T; carry on with the rest of the output.
   - `CALL`: start ONE Agent (general-purpose) with the printed `model` and the printed `prompt`, word for word. Wait for it. Do not read its files. Then run `next` again. (If the helper's answer can't be used, `next` prints a NOTE and the same CALL again by itself.)
   - `STOP`: push, copy the book's reader page and files to T's Google Drive folder *Claude Romance Studio v2* (under `Books/<slug>/`), tell T the message in plain words, and end your turn.
   - `DONE`: same as STOP (include the three optional questions for her), then resolve.
3. T says "approve the story" or "approve the pilot": run `python v2/tools/book.py approve <slug> story|pilot`, then continue the loop.
4. T sends her notes (at the pilot or any time later): save them, in her words, to a file and run `python v2/tools/book.py notes <slug> <file>`, then continue the loop. A helper sorts them: style notes become rules in `v2/5-drafting/RULES.md`, story notes go to `her-notes.md` for the planner, and chapters she pointed at are revised and read again. Notes count as approving the pilot.
5. A STOP that says a step failed twice: tell T. When T says to try again, run `python v2/tools/book.py retry <slug>` and continue.
6. Push after every chapter (`git push`); the script commits every step itself.
7. Keep your replies to T short: what finished, what's next, any NOTE. Track blocks and chapters on the checklist.

Other commands: `status <slug>`, `redo <slug> <chapter>` (drafts a chapter again cleanly: its world-state notes go, and it is read through again), `reader <slug>`.

## T's locked files: the reader profile and the style guide

`v2/tools/reader-profile.md` (her tastes, red lines, heat levels) and `v2/tools/style-guide.md` (prose and voice) are T's own documents. **Only T changes them, and only with T's explicit yes in the thread.** No thread, helper or script edits, rewrites, "syncs" or tidies them, even to fix a typo or a path; her notes go to `5-drafting/RULES.md` and `her-notes.md`, never here. Three guards hold this:

1. `book.py` checks both files against `v2/tools/locked.sha256` before every command and STOPs if either changed. If T did not ask for the change, restore them with `git checkout`; if T did, run `python v2/tools/book.py lock` in the same commit.
2. `.claude/settings.json` denies Claude's Edit and Write tools on both files.
3. `CLAUDE.md` at the repo root repeats this rule for every session.

Planners and read-throughs get the reader profile; read-throughs also get the full style guide. The drafter does not: its sample scenes would pull every book toward the same scenes and lines, and its banned examples would plant the very phrases. `5-drafting/RULES.md` already carries the guide's rules for the drafter, and `tools/new-book/bans.yaml` checks its banned examples after every chapter.

## The reader page

`reader <slug>` (and every STOP and DONE) builds `reader.html`: the book on one phone page. Each chapter shows its number, a short spoiler-free title and the narrator's name under it. The drafter writes the title with the chapter; any chapter without one gets a title from a small Sonnet step before the page is built (titles are kept in the book's `titles.json`). Words from `tools/glossary.yaml` are underlined and tappable; when a book uses none, the page has no tap hint and no word list.

## Why it's built this way

- **One fresh helper per step**, given only its files. The orchestrating thread reads one-line script output, so it stays small. Book 1 spent about 95% of its tokens on the thread re-reading itself.
- **A fixed backbone, a rolling plan.** The anchors, the ladder and 24 chapters + epilogue never move; the details are planned 5 chapters at a time from what has been written, her notes and the editor's notes. Research on long-form writing found that plans revised during writing beat plans fixed up front. A free plan check after every plan keeps each anchor within 2 chapters of the story file, the ladder never early or going down, and every chapter's plan complete.
- **Smart, capable people.** Every planner, the audit and every read-through check that the leads act like smart, caring adults: problems solved through their skill, nobody foolish to make plot, every decision with an earlier cause.
- **The previous chapter goes in full**, plus a world-state index of every place, object and person, so a room described in Chapter 3 is the same in Chapter 20.
- **The same stable block first, every time** (rules, bible, voices, story file, ladder; no chapter number), so it can be served from cache.
- **Shaped like her favourite novels**: the romance is the main plot; one main conflict runs the whole book and is solved through 3 conflicts in order, each solve visible and raising the stakes and bringing the leads closer; subplots feed the main conflict or the romance; no more than 4 big questions open at once.
- **Free checks before any model**: after every chapter, the prose lint (bans, caps, eye and hair colour against this book's bible, first-person narrator), the copy check (any run of 6+ words copied or near-copied from the bible, voice cards, world state, story file or outline, or reused from an earlier chapter) and the repeat check (any phrase already in 3+ chapters; `tools/repeats.py`). A chapter must also land within 70-130% of its length. A line-fix helper may change only the flagged lines (the script refuses anything else), two rounds at most; whatever is left goes to the next read-through.
- **No phrase lists in the drafting prompt.** Naming a phrase tends to plant it, so the ban lists live only in the check (`tools/new-book/bans.yaml`, narrowed to her earlier books, Unnoticed and After Hours).
- **Nothing passes silently**: every helper answer is checked for its shape before it is saved; a step whose answer can't be used runs once more with the problem spelled out, and a second failure stops and tells T.
