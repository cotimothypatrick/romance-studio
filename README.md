# Romance Studio

Private, repeatable pipeline for slow-burn romance novels written for one reader.

```
studio/        reader profile, style guide, craft guardrails, glossary.yaml, lint_prose.py
  reference/   lessons-learned + debrief (reference only, never in chapter prompts)
  new-book/    starter kit (Gemini asks for a scene list per chapter, banter bank and per-place image palette): GUIDE.md (T's step-by-step), gemini-prompt.md (premise/outline intake format), gemini-checks.md (brainstorm checks), plot-ledger.yaml (every finished book's plot blocks and props; fed to the Gemini prompt), bans.yaml (studio-wide ban list: names, props, tics, dialogue templates, plot bans; switched on per book by `books/<slug>/bans.on`), setup checklist + templates (character & setting bible, voice card, beats, chapter log, project instructions)
universe/      canon.yaml  (timelines, contracts, props, who-knows-what, studio-wide name registry; per-universe character & setting bible)
books/<slug>/
  01-premise.md  02-outline-original.md  03-outline.md (audited, YAML beat headers incl. scene_list)
  06-banter-images.yaml  (banter bank + per-place image palette; optional, from the Gemini intake)
  04-chapter-log.md  05-outline-changelog.md
  voice-cards/  state/ (≤300-word state per chapter + a `## Ledger` yaml block, template in studio/new-book/state-template.md)  chapters/ (chNN.md)
  beats/        partN.md: scene beats per chapter (one Sonnet pass per Part, canon/timeline pre-checked); goes in the drafting packet
tools/         check_outline.py (zero-token outline gate), build_reader.py (tap-to-define reader page), scan_repeats.py (zero-token repetition + technical-load scan), readability.py (zero-token phone-skim gate; page for the Haiku phone-skimmer agent), usage_log.py (measured token ledger), intake_gemini.py (zero-token split + check of a Gemini premise/outline), ledger_check.py (zero-token plot-ledger check: does a pitch or book repeat an earlier book's building blocks; `--add` records a finished book), tic_watch.py (zero-token new-tic finder, within and across books, and the `--add` step for T-approved bans), check_state.py (zero-token world-state gate: objects, spent one-time events, threads and lead locations carried between state files), check_knowledge.py (zero-token who-knows-what gate: `via` for every later learner, `tell` regex scan of chapters), close_book.py (book-close step: plot blocks, props, set pieces, names and surnames into the files the next Gemini prompt is built from)
  pipeline/    per-chapter packet builder, prompt templates, glossary merge, dialogue counter, lock/save-point script
drafts/        text awaiting T's approval (e.g. Project Instructions)
.claude/agents/ lean helper definitions: phone-skimmer (Haiku; reads one page as a distracted phone reader), chapter-drafter (Opus; Read/Write/Edit/Bash for lint) and chapter-checker (Sonnet; read/search + writes only the state file) and state-keeper (Haiku; state file + glossary entries, used from Book 2)
```

## Gates
- `python tools/check_outline.py books/<slug>/03-outline.md [--beats]` — POV alternation, timeline vs calendar, null repeats, active decisions, ambush ≤2, near-miss ≤2, post-climax budget, chapter count, name near-duplicates, scene variety (per-type caps, back-to-back repeats, converging `scenes.pattern` choreography); optional header fields `plants`/`pays_off`/`once`/`closeness`/`firsts`/`rapport` turn on the plant-payoff, one-time-event and relationship-pacing gates (checklist 4a); `--beats` also checks every chapter has a beats block with a narrator Lead and a Canon check.
- `python studio/lint_prose.py books/<slug>/chapters/chNN.md --book-dir books/<slug>/chapters` — hard bans + frequency caps + no unregistered foreign phrases (glossary terms are defined on tap in the reader page) + eye/hair colour that contradicts the character bible (`universes.<u>.characters` in canon; add `--narrator <name>` to check "my eyes").
- `python studio/lint_prose.py ... --bans` — adds the studio-wide ban list from `studio/new-book/bans.yaml` (hard bans, per-book caps, one-word chapter endings, clock-time openers); used for books with `bans.on`.
- `python tools/build_reader.py books/<slug>/chapters/chNN.md -o <out>.html` — reader page with tap-to-define glossary words.

Path note: the guardrails text says `canon/canon.yaml` and `scripts/lint_prose.py`; in this repo they live at `universe/canon.yaml` and `studio/lint_prose.py`.

## New book
Start with `studio/new-book/GUIDE.md` (Gemini premise → Her Library). Claude follows `studio/new-book/checklist.md` from the premise to Ch.1.

## Versioning
One commit per locked chapter; its SHA is recorded in `04-chapter-log.md` as the save point (no tags). Revisions branch from that commit. Canon changes get their own commit. The drafting thread merges its own work to main at each Part boundary.
