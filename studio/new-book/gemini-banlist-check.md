# Gemini ban-list check (run once per finished book)

After a book is finished, Gemini reads it next to the current ban list and plot ledger and reports **new** repeats: props, gestures, phrases, dialogue lines, names and plot machinery that now show up in more than one book (or too often in this one). Nothing joins the ban list until T says yes.

Why Gemini: it reads a whole book (or several) in one pass for free, which would cost Claude a lot of tokens. Claude's part is zero-token: a script fills the prompt, checks Gemini's reply against the real text, and appends only what T approves.

## Steps for T

1. **Get the prompt and the book file** (ask Claude "the ban-list check for `<slug>`", or run):
   ```
   python tools/banlist_check.py --prompt <slug> > /tmp/banlist-prompt.md
   python tools/banlist_check.py --export <slug> -o /tmp/<slug>-full.md
   ```
   The prompt arrives filled with the current ban list, caps, names, plot bans and plot ledger. Claude puts both files in the project's `new-book/` and `<slug>/` folders. `--prompt generic` gives the same prompt with `<<BOOK TITLE>>`, `<<book-slug>>` and `<<book_slug>>` left for you to fill (for a book that isn't in the repo).
2. **Open a new Gemini chat** (a fresh chat, so it has no memory of writing the books). Attach:
   - the finished book: `<slug>-full.md` (required);
   - the earlier books' full `.md` files if you have them (recommended: the last two). Without them Gemini still uses the ledger's props and the ban list as its memory of earlier books, but it finds fewer cross-book repeats. Earlier exports live in the project files (for example `watchmakers-wager-notes/the-watchmakers-wager.md`) and in the Google Drive backups.
3. **Paste the prompt** and send. If Gemini stops early, say "continue the YAML from where you stopped".
4. **Bring the reply back:** copy only the YAML block (from `book:` to the end) into a file, or paste it in the project chat with "ban-list results for `<slug>`". Claude runs:
   ```
   python tools/banlist_check.py --check <reply.yaml> <slug>
   ```
   It recounts every proposed pattern in the book's own chapters, marks the ones already covered by `bans.yaml`, drops patterns that don't compile or don't match their own examples, and prints a numbered list.
5. **T picks** what to add (one card: "all", "all but 3 and 7", or a list). Then:
   ```
   python tools/banlist_check.py --apply <reply.yaml> --ids <id,id,...>
   ```
   appends the approved hard bans, caps, names and plot bans to `bans.yaml` (and the book's props to `plot-ledger.yaml`; run `python tools/ledger_check.py --add <slug>` first if the book is not in the ledger yet). Claude also adds one short line per new prop or gesture to `packet_never`, so drafters hear it up front, and commits the additions on their own.

Rules of the split (the same as `bans.yaml`):
- **hard**: a specific image, prop use, gesture or dialogue template with no everyday need. Any hit fails a chapter.
- **caps**: ordinary English that becomes a fingerprint by frequency ("goes still"). Allowed once a chapter, a few times a book.
- **plot_bans**: premise-level machinery (backstory, family shape, villain plan, climax mechanism, grand gesture, set-piece location). Too late to fix in drafting, so it goes into the next Gemini premise prompt.
- **names**: first names, surnames and companies/venues/media used in this book, so the next book can't reuse them.

----------------------------------------------------------------
You are a strict line editor auditing a series of romance novels written for one reader. The novels are drafted with AI help, and the reader has started to notice it: the same props, gestures, phrases, dialogue lines and plot machinery come back from book to book. Your job is to find the NEW repeats in the attached finished book, so they can be banned before the next book is written.

BOOK UNDER AUDIT: {BOOK_TITLE} (slug: {BOOK_SLUG}), attached as `{BOOK_SLUG}-full.md`.
Earlier books attached, if any, are earlier books in the same series. The ledger below lists every earlier book's plot blocks and signature props; treat it as your memory of the books that are not attached.

## What is ALREADY banned (do NOT report these again)

Hard bans (id: regex). A pattern is case-insensitive:
{HARD_BANS}

Caps (id, max per chapter / per book: regex):
{CAPS}

Structural checks already coded: a one-word last line of a chapter; an exact clock time in a chapter's first 60 words.

Banned first names: {FIRST_NAMES}
Banned surnames: {SURNAMES}
Banned companies, venues and media: {COMPANIES}

Plot bans:
{PLOT_BANS}

Plot ledger (earlier books' building blocks and signature props):
{PLOT_LEDGER}

If the book breaks one of these existing bans anyway, list it under `leaks` (it means a check missed it). Do not propose it again as a new ban.

## What to look for

Read the whole book. Then look for:
1. **Props and set dressing** that recur: an object, smell, sound, piece of clothing or furniture used as a character or mood beat (like the banned radiators and canes).
2. **Cliché uses of ordinary objects**: the object is fine, a specific way of using it is the tic (like draping a coat on shoulders, uncapping a pen).
3. **Micro-gestures and body language** used over and over (a hand on a doorframe, a thumb over knuckles, a jaw that tightens).
4. **Stock phrasing and structural tics**: sentence shapes, chapter openers and enders, similes, metaphor families (like the banned ledger/clause metaphors), hyper-precise numbers.
5. **Dialogue templates**: lines or exchanges that recur in near-identical form, especially comebacks and caretaking loops.
6. **Names and entities** introduced in this book: every named character (first name and surname), company, venue, publication.
7. **Plot machinery** this book shares with an earlier book: backstory wounds, family shapes, the villain's plan, the midpoint twist mechanism, the climax mechanism, the grand gesture, the ending location, a supporting-cast role (like the banned wise doorman).

Thresholds. Report a phrase, gesture or prop only when it meets one of these:
- it appears in this book AND in at least one earlier book (attached or in the ledger props), or
- it appears in 4 or more chapters of this book, or 8 or more times in this book.
Report plot machinery only when it matches an earlier book (name the book). Skip ordinary words and setting nouns the story needs (a coffee cup in a café scene is not a tic; "turns the cup a quarter turn" is).

Classify each finding:
- `hard`: a specific image, gesture or line that has no everyday need. Ban outright.
- `caps`: normal English that is only a problem in quantity. Suggest `cap_chapter` (usually 1) and `cap_book` (usually 2).
- `plot_bans`: premise-level machinery. Write it as a one-sentence rule in the style of the plot bans above ("No ...").

Regex rules (a script runs your patterns against the text, so they must work):
- Python `re` syntax, matched case-insensitively. Write it in single quotes; inside it, write an apostrophe as `(?:\x27|’)`.
- Catch the variants (tenses, his/her/my, a few words in between with `(?:\w+\W+){0,3}`), but nothing broader: a pattern that matches ordinary sentences is worse than none.
- Every example you quote must be matched by your own pattern.
- Ids are short snake_case and must not reuse an id listed above.

## Output: EXACTLY this format, nothing before or after

One fenced YAML block. Quotes are copied exactly from the book, each under 20 words, with the chapter number. `count` is your count in this book. `books` lists every book you saw it in, by ledger key (use `{LEDGER_KEY}` for this book). Leave a section as `[]` if it has nothing. Order each list from most to least noticeable. The entries below only show the format: replace them with your own findings.

```yaml
book: {LEDGER_KEY}
hard:
  - id: thumb_over_knuckles
    what: thumb stroked over the knuckles as a comfort beat
    regex: 'thumb\W+(?:\w+\W+){0,4}(?:over|across|along) (?:my|his|her) knuckles'
    examples: ["His thumb moves over my knuckles once. (Ch.12)", "her thumb across his knuckles (Ch.30)"]
    count: 6
    books: [{LEDGER_KEY}, watchmakers_wager]
    instead: give the hand a task the scene needs
caps:
  - id: jaw_tightens
    what: jaw tightening as the default anger tell
    regex: '(?:jaw|jawline)\W+(?:\w+\W+){0,2}(?:tightens|tightened|sets|set|flexes|flexed)'
    examples: ["His jaw tightens. (Ch.4)"]
    count: 11
    books: [{LEDGER_KEY}]
    cap_chapter: 1
    cap_book: 2
    instead: show the anger in what he says
plot_bans:
  - rule: 'No villain exposed by a recording played at a party.'
    books: [{LEDGER_KEY}, after_hours_v2]
    why: both books end their climax the same way
names:
  first_names: []
  surnames: []
  companies: []
ledger:
  props: [up to 10 signature props of this book, short phrases]
  plot_blocks:
    industry: []
    setting: []
    heroine_type: []
    second_trope: []
    couple_barrier: []
    midpoint_twist: []
    villain_type: []
    grand_gesture: []
    ending_setting: []
    family_shape: []
leaks:
  - id: existing_ban_id
    examples: ["exact quote (Ch.N)"]
```

For `ledger.plot_blocks`, use the tags in the ledger's vocabulary where one fits (up to 3 per block); a new snake_case tag is fine when nothing fits. For `names`, list every named person, company, venue and publication in this book that is not already banned, so the next book avoids them.

Be thorough: it is better to propose 30 findings and have 10 rejected than to miss the tic the reader noticed.
