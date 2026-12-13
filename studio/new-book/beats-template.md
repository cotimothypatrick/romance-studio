# Scene beats — Part <N> (Ch.<a>–<b>)

<!--
Write beats for ALL Parts before drafting Ch.1: one Sonnet pass per Part, inputs = 03-outline.md
(this Part's headers + text), universe/canon.yaml (with the universe's character and
setting bible), both voice cards. Never chapter text.
Each pass ends with a ## Conflicts list; resolve every item (canon change first, own commit)
before the Part's first chapter is drafted. Gate: python tools/check_outline.py books/<slug>/03-outline.md --beats
The drafting packet carries only this chapter's block.
Every beat carries a Spoken: line (gate: check_outline.py --beats). Zero-token checks the drafter runs: dlg.py (50% dialogue, 2,800 words) and check_continuity.py (banned words, clock times, distances; facts in books/<slug>/continuity.yaml).
-->

## Ch.<n>
**<Narrator> POV. <Weekday> <d Mon yyyy> (Wk<w>), <time of day>, <place>. <Gap since previous chapter and why.>**
1. <Place.> <What happens.> Spoken: <the 2-4 exchanges that carry this beat, as speaker: gist, e.g. "Diana: tests her; Claire: refuses the flattery"; about 50% of the chapter's words must be dialogue>. Turn: <what changes in the scene>. Lead: <what the NARRATOR decides, notices or drives here, so the chapter reads in their voice and not the other lead's>.
2. … Spoken: …
3. … Spoken: … Active decision lands here.
4. … Spoken: … Hook: <last beat>.
**Touch:** <planned beat, or "none">. Avoid: <every earlier blocking from 04-chapter-log.md used_intimacy_beats that this could echo>.
**Heat:** <level, intimate chapters only>. Avoid: <earlier intimate scenes' blocking, settings and lines>.
**Canon check:** <who knows what at this point; dates; props; what must NOT happen yet>.
**Bible:** <recurring characters and places on page, by bible key; their entries go in the drafting packet>.

## Conflicts
- <Outline vs canon/timeline/state contradiction found while beating>. Resolution: <fix>.
