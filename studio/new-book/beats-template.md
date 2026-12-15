# Scene beats — Part <N> (Ch.<a>–<b>)

<!--
Write beats for ALL Parts before drafting Ch.1: one Sonnet pass per Part, inputs = 03-outline.md
(this Part's headers + text), universe/canon.yaml (with the universe's character and
setting bible), both voice cards. Never chapter text.
Each pass ends with a ## Conflicts list; resolve every item (canon change first, own commit)
before the Part's first chapter is drafted. Gate: python tools/check_outline.py books/<slug>/03-outline.md --beats
The drafting packet carries only this chapter's block.
Every beat carries a Spoken: line and every chapter a **Facts:** line (gate: check_outline.py --beats; the Facts rule applies to any beats file that uses it). Zero-token checks the drafter runs: dlg.py (50% dialogue, 2,800 words) and check_continuity.py (banned words, clock times, distances; facts in books/<slug>/continuity.yaml).
-->

## Ch.<n>
<!-- The outline header carries a `scene_list` (3-4 scenes: where, wants, turn, exchange). Write at least one numbered beat per scene, in the same order, and keep each scene's `turn` and key exchange. Add the fine detail (what is said, what is seen) but never drop or merge a scene. Pull sensory details from 06-banter-images.yaml (image_palette for each place, banter for each lead) instead of inventing the same object again; log used details so the next chapters avoid them. Every beat carries Why here / Payoff / Reader gets (gate: check_outline.py --beats, new books and any beats file that uses them; added Dec 2026 after the reader found Ch.1-2 scenes showed actions with no reason). The gate checks the beat count: 6+ beats per chapter, each with a Words: budget, summing 2,900-3,300 (added after Book 3: thin first drafts of 2,450-2,550 words came from 4-beat blocks, and changing the target wording did not help). -->
**<Narrator> POV. <Weekday> <d Mon yyyy> (Wk<w>), <time of day>, <place>. <Gap since previous chapter and why.>**
1. <Place.> <What happens.> Words: <budget, 400-550; all beats sum to 2,900-3,300>. Spoken: <the 6-8 exchanges that carry this beat, as speaker: gist, e.g. "Diana: tests her; Claire: refuses the flattery"; about 50% of the chapter's words must be dialogue, so the beat's lines are the chapter's dialogue budget>. Why here: <the on-page reason this character is in this place, said by someone in the scene as a want or errand; never just 'closing time'>. Payoff: <what the character gets or learns by the end of the beat that the story needs>. Reader gets: <the one plain fact the reader must know after this beat; first mentions carry a role word>. Turn: <what changes in the scene>. Lead: <what the NARRATOR decides, notices or drives here, so the chapter reads in their voice and not the other lead's>. For the lead whose chapters the blind test misreads, add a body image from their domain and one flat formal line of their own in each beat.
2. … Words: … Spoken: …
3. … Words: … Spoken: … Active decision lands here.
4–5. … (at least six beats in all)
6. … Words: … Spoken: … Hook: <last beat>.
**Banter:** <running joke or pet phrase planned here, or "none"; which 1-2 palette details per place>.
**Touch:** <planned beat, or "none">. Avoid: <every earlier blocking from 04-chapter-log.md used_intimacy_beats that this could echo>.
**Heat:** <level, intimate chapters only>. Avoid: <earlier intimate scenes' blocking, settings and lines>.
**Facts:** <hard facts this chapter touches, that the drafter must not contradict: clock times and their order, dates and weekdays, counts (chairs, guests, signatures), amounts, distances, who knows what. One line, semicolon-separated. Checked against continuity.yaml and the previous state when the beats are written. Added after Part 2, where the checker found a clock-time mix-up, a wrong chair count and a wrong bill date only after drafting.>
**Avoid phrases:** <quoted phrases from the latest scan_repeats TRIM list, e.g. "looks at me for a long", "like a man"; tools/pipeline/avoid_check.py fails the chapter if one appears. A Part-wide list may also sit under the file's intro as **Avoid phrases (every chapter):**>
**Canon check:** <who knows what at this point; dates; props; what must NOT happen yet>.
**Bible:** <recurring characters and places on page, by bible key; their entries go in the drafting packet>.

## Conflicts
- <Outline vs canon/timeline/state contradiction found while beating>. Resolution: <fix>.
