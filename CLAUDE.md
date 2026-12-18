# Romance Studio

The current system is v2: `v2/README.md` is the procedure.

## Locked files (T's only)

`v2/tools/reader-profile.md` and `v2/tools/style-guide.md` belong to T. Never edit, rewrite, reformat, "sync" or move them, and never have a helper do it, unless T explicitly says to change that file in the thread. This includes typo and path fixes. If they seem to conflict with a script or prompt, tell T; change the script or prompt only with T's yes, never the locked file.

When T does approve a change, make it, then run `python v2/tools/book.py lock` and commit both together. `book.py` stops every command if these files differ from `v2/tools/locked.sha256`.
