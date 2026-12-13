# Voice Card — <Full name> (<odd|even> chapters) · DRAFT

Build this card in three passes, in order. Do not write pass 3 until T has approved passes 1 and 2.
Source: the `## Leads` profiles in `books/<slug>/01-premise.md`. Never invent a trait the profile doesn't support.

## 1. Profile → voice (derive first)
Every voice trait cites the profile fact it comes from. If a row has no profile fact, ask T or cut the trait.

| Profile fact | Voice consequence |
|---|---|
| Life outside the job (family, food, place, hobby): … | Metaphor domain: … (the narrator's own; the other lead never uses it). Everyday images the reader shares, not job jargon. |
| Job / expertise: … | How competence shows: results, sounds, habits; never mechanism explanations |
| Upbringing, class, languages: … | Vocabulary and formality: … |
| Temperament: … | Syntax and rhythm: sentence length, questions vs statements, paragraph shape |
| What they notice first (trained eye): … | What the narration lands on in a new room |
| Wound: … | What they avoid saying; behavior under pressure |
| Source of humor: … | Humor type, with one example line |

Checks before moving on: the two leads' metaphor domains do not overlap; this heroine is not a clone of the last book's heroine (`studio/reader-profile.md` → Heroine); the hero stays inside the reader's non-negotiables (decisive, never whiny, faithful).

## 2. Card (same fields as every book)
**Core:** …
**Metaphor domain (theirs only):** …  **Never uses:** <the other lead's domain, plus anything off-character>
**Syntax:** …
**Humor:** … (one example exchange)
**Under pressure:** …
**Tell (use max 3x in the book):** …
**Wound:** …
**<Other lead>, through their eyes:** how the view changes, and by which chapter
**Off-limits:** lint bans that tempt this narrator, the other lead's vocabulary, any overused endearment

## 3. Sample passages (after T approves 1–2)
Three passages of 120–180 words each, first person present, 50–65% dialogue:
- **a. Everyday banter** with the other lead.
- **b. Under pressure** with an antagonist or a hard fact.
- **c. Quiet and true:** a vulnerable admission (not an intimate scene).

Rules:
- Set every sample in an **off-book situation** that is not a scene in the outline, so no chapter can copy it.
- Each sample stays inside the domain, syntax and humor above; no tell (tells are rationed for the book).
- Lint them: paste all six samples (both leads) into a scratch file outside the repo, e.g. `/tmp/samples.md`, and run `python studio/lint_prose.py /tmp/samples.md`. Fix until PASS.
- **Blind test (Haiku):** give the six samples shuffled, names stripped, plus both cards' sections 2. The judge must match each sample to its narrator at ≥90% confidence. Below that, rewrite the sample; if two samples keep colliding, the domains overlap and pass 1 needs fixing.
- The drafting packet includes this section. It sets rhythm only: **never reuse a sample's sentences, images or jokes in a chapter.**

---
**POV blind-test rule:** a 500-word excerpt with names removed must be attributable to the right narrator at >90% confidence.
