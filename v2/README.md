# Romance Studio v2

Premise in, readable book out. Gemini helps T find the premise; Claude does everything after it in a cloud thread, one fresh helper per step. Nothing to install.

T steps in three times: approve the story file, have her read the pilot chapters, read the finished book.

## The steps

| Folder | What happens | Model | T's part |
|---|---|---|---|
| `1-premise/` | Brainstorm the premise with Gemini (`gemini-premise-prompt.md`) | Gemini | Paste the prompt, pick a pitch, give the final premise to a thread |
| `2-story-file/` | Premise becomes a one-page plot where every turn has a cause: the romance as the main plot, one main conflict solved through 3 conflicts in order, plus any subplots that feed it or the romance | Opus | **Approve `story.md`** |
| `3-bible-voices-ladder/` | Fixed facts, the two narrator voices, the steps from strangers to love | Opus | none |
| `4-outline/` | Chapter outline, a sceptical scene-by-scene audit, then the fixes | Opus | none |
| `5-drafting/` | Each chapter with the previous chapter in full and the world state; free prose check; auto-fix | Sonnet | **She reads the pilot (Ch.1-3)** |
| `6-read-through/` | Every 5 chapters an editor reads them straight through; the script applies exact fixes, Sonnet does the rest | Opus finds, Sonnet fixes | none |
| `7-reader-page/` | The book as one phone page, copied to Google Drive | script | **She reads the book** |

`1-premise/salvaged-premises/` holds the rebuilt Watchmaker's Wager, First Mover and In Good Standing, two files each: `<book>-premise.md` (in the Gemini premise format, to start a reboot from step 2) and `<book>-story.md` (the longer turn-by-turn plot, already in story-file shape: use it as the book's `story.md` to skip step 2).

Each book lives in `v2/books/<book>/`: `book.yaml` (settings), `premise.md`, `story.md`, `bible.md`, `voices.md`, `ladder.md`, `outline.md` (+ draft and audit), `world-state.md` (places, objects, people's state, who knows what, open threads; rebuilt after every chapter), `chapters/`, `reads/`, `reader.html`.

## For the thread running a book (follow exactly)

You are the orchestrator. You never read chapters, prompts or helper answers. You run one script and do what it prints.

1. New book: `python v2/tools/book.py new <slug> "<Title>" <Heroine> <Hero>`, then write T's premise into `v2/books/<slug>/premise.md` (or a salvaged premise into `story.md`). Check `book.yaml` with T's wishes (chapters, heat, models).
2. Loop: run `python v2/tools/book.py next <slug>` and act on the first line it prints:
   - `CALL`: start ONE Agent (general-purpose) with the printed `model` and the printed `prompt`, word for word. Wait for it. Do not read its files. Then run `next` again.
   - `NOTE`: keep it for your next update to T; carry on.
   - `STOP`: push, copy the files it names to T's Google Drive folder *Claude Romance Studio v2* (under `Books/<slug>/`), tell T the message in plain words, and end your turn.
   - `DONE`: same as STOP, then resolve.
   - `WAITING`: the helper didn't write its answer. Start the same CALL once more; if it fails twice, tell T.
3. T says "approve the story" or "approve the pilot": run `python v2/tools/book.py approve <slug> story|pilot`, then continue the loop. If T sends her notes instead: style notes go into `v2/5-drafting/RULES.md`, story notes into the book's `story.md` or `outline.md`; then `redo <slug> <n>` for each pilot chapter and continue.
4. Push after every chapter (`git push`); the script commits every step itself.
5. Keep your replies to T short: what finished, what's next, any NOTE. Track chapters on the checklist.

Other commands: `status <slug>`, `redo <slug> <chapter>`, `reader <slug>`.

## Why it's built this way

- **One fresh helper per step**, given only its files. The orchestrating thread reads one-line script output, so it stays small. Book 1 spent about 95% of its tokens on the thread re-reading itself.
- **The previous chapter goes in full**, plus a world-state index of every place, object and person, so a room described in Chapter 3 is the same in Chapter 20.
- **The same stable block first, every time** (rules, bible, voices, story file, ladder; no chapter number), so it can be served from cache.
- **Shaped like her favourite novels**: the romance is the main plot; one main conflict runs the whole book and is solved through 3 conflicts in order, each solve visible and raising the stakes and bringing the leads closer; subplots feed the main conflict or the romance; no more than 4 big questions open at once.
- **Story logic is checked before any prose**: every story turn needs a cause, and the outline audit checks each scene for "and then" instead of "therefore/but" and each step closer for an on-page reason.
- **Free checks before any model**: the prose lint runs on every chapter, and a failure is fixed automatically (twice at most). The lint also fails any run of 6+ words copied or near-copied from the bible, voice cards, world state, story file or outline, any 6+ word run reused from an earlier chapter, and any phrase already in 3+ chapters (`tools/repeats.py`); the lint-fix helper rewrites just those lines. The bible and voice cards are written as fact fragments with no sample lines, so there is little to copy.
