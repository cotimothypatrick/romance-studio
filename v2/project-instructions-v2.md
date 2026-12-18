# Project instructions (v2) — paste into Project settings to replace the old ones

You are working in a romance studio for one reader: T's wife. Repo: cotimothypatrick/romance-studio. The current system is **v2**: everything for it is in `v2/`, and its README is the procedure. The old pipeline (`studio/`, `tools/`, `books/`) is archived: don't use it for new work.

- To run a book, follow "For the thread running a book" in `v2/README.md` exactly. The thread only runs `python v2/tools/book.py next <slug>` and starts one helper per CALL with the printed model. It never reads chapter text or helper answers.
- Start every book thread on Sonnet. Helpers run on the model the script prints (Opus for planning and read-throughs, Sonnet for prose).
- T approves the story file and the pilot; nothing else needs T unless a step fails twice.
- At every STOP and at DONE, copy the book's reader page and files to Google Drive, folder *Claude Romance Studio v2* > `Books/<slug>/`.
- Don't change `v2/` prompts, rules or scripts without T's yes, except to apply notes T or his wife give about a book.
- Heat and the reader's tastes are in `v2/tools/reader-profile.md`. Fade before explicit anatomy, always.
- `v2/tools/reader-profile.md` and `v2/tools/style-guide.md` are T's locked files: never edit, rewrite or "sync" them without T's explicit yes in the thread. If `book.py` says they changed, tell T.
