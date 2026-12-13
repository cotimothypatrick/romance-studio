# Drafting pipeline helpers (used by the drafting thread)

Scratch output goes to /tmp/wk (packets, prompts); create it first: `mkdir -p /tmp/wk/packets /tmp/wk/prompts && cp tools/pipeline/*_prompt.txt /tmp/wk/`.

Per chapter N:
1. `python tools/pipeline/build_packet.py N` -> /tmp/wk/packets/chNN.md (style summary, guardrails, relevant glossary, voice cards, heat, outline block, scene beats from books/<slug>/beats/, previous state, book canon, chapter-log caps).
2. `python tools/pipeline/mk.py N` -> /tmp/wk/prompts/{draft,cont,state}NN.txt.
3. Drafter (chapter-drafter agent, Opus): "Read /tmp/wk/prompts/draftNN.txt and follow it exactly." It merges glossary additions (merge_gloss.py), counts dialogue (dlg.py) and lints.
4. Checker (chapter-checker agent, Sonnet): "Read /tmp/wk/prompts/contNN.txt ..." checks continuity and writes state/chNN-state.md. Apply its FIXES, update the chapter log lists.
5. `python tools/pipeline/lock.py N "<continuity note>" "<notes>"` commits the chapter, then logs its SHA as the save point.
Select the book with `BOOK=<slug>` (default watchmakers-wager; settings in `books.py`). Run every script with the same BOOK, e.g. `BOOK=first-mover python tools/pipeline/build_packet.py 1`.
