# Gemini brainstorm checks

Four short check prompts for T to run in Gemini while brainstorming, one at the end of each stage. They catch, before any Claude usage, the problems Book 1 only found after drafting: technical prose, an unmotivated hero choice, repetition, and contradictions.

**When to run each one**

| # | Run it when | Where | Why then |
|---|---|---|---|
| 1 | You've picked one premise from the pitches, before developing the leads | Same chat | Choosing a world is the biggest readability decision. Book 1's watchmaking world made "too technical" almost built in. Swapping the premise here costs one message; after the outline it costs everything. |
| 2 | The two leads are fleshed out, before the chapter outline | Same chat | Every chapter inherits the leads. A hero who reads as whiny or a heroine who reads as smug is a dealbreaker, and fixing the leads later means reworking the whole outline. |
| 3 | The chapter-by-chapter outline is drafted, before "output the final version" | **New chat** (paste the reader profile and the outline) | Gemini grades its own work leniently in the chat where it wrote it. A fresh chat reads like a stranger, which is what an outline check needs. This is where Henri's missing motive would have been caught. |
| 4 | Right after Gemini outputs the final format | Same chat as the final output | It catches format slips (missing fields, wrong narrator, dates) before you send it to Claude, so the intake script passes first time. |

Checks 1 and 2 take a minute each. Check 3 is the important one. Check 4 is optional, since the intake script finds the same errors, but it saves a round-trip.

---

## Check 1: premise
```
CHECK 1 (premise). Before we go further, audit the premise we chose against the reader profile above. Be strict, not encouraging. Answer in this exact form:

| Test | PASS / FIX | One-line reason |
1. Readability: can someone follow the plot on a phone without specialist knowledge? Name every plot point that needs technical, legal, medical or financial explanation to make sense.
2. Workplace or high-stakes career setup, with an external threat the leads fight TOGETHER?
3. Heroine is different from the last book's (quiet, observant watchmaker), and competent without being smug?
4. Hero can be decisive, protective and composed for 35 chapters without being cruel or whiny?
5. Does the central conflict avoid needing a miscommunication or a third-act breakup?
6. Is there a natural place for him to publicly back her in front of a room?
7. Any trope or element on her DNF list?

Then: the single biggest risk in this premise, and one change that fixes it. Under 250 words.
```

## Check 2: leads
```
CHECK 2 (leads). Audit the two leads against the reader profile. Strict. Same table form.

1. Hero: decisive, protective, composed, faithful. Quote the trait or plan beat most likely to read as whiny, cold-for-too-long or controlling.
2. Heroine: genuinely competent and grounded. Quote anything that could read as smug or "smarter than everyone".
3. Distinct voices: would two 500-word excerpts with the names removed be easy to tell apart? Name each narrator's sentence rhythm, humor and what they notice first.
4. Each lead's images come from everyday life (food, family, weather, music), not job jargon?
5. Each lead's wound connects to a choice they make in the story?
6. Is the hero's reason to back, protect or invest in her visible to the reader BEFORE he does it? If not, name the earliest scene that could show it.
7. Any first name on the used-names list, or any two cast names that look or sound alike?

Then: one fix per FIX row. Under 300 words.
```

## Check 3: outline (new chat)
Open a new Gemini chat. Paste the reader profile (from the kickoff prompt), then the outline, then this:
```
You are a strict development editor reviewing a romance outline for the reader described above. You did not write it. Find problems; do not praise. Answer only in this form:

A. TABLE: | Test | PASS / FIX | Chapters | One-line reason |
1. Motive and setup: list every major choice a lead makes (stakes money or job, lies, keeps a secret, forgives, leaves). For each, the earlier chapter that SHOWS the reason. Any choice without one is FIX.
2. Slow burn: near-misses (max 2) before a breakthrough at about Ch.16? Is any chapter in Ch.1-15 dead air for the romance?
3. Miscommunication: any conflict one honest adult conversation would solve?
4. Repetition: scene types that recur (intimate scenes, arguments, ambushes, rescues). Do any two share setting, who initiates, or how they end? Any argument repeated?
5. Readability: chapters whose plot needs technical, legal or financial explanation to follow. Name them.
6. Antagonist: at most two smug-ambush sequences, and the leads lose round one at least once?
7. Ending: after the climax, at most one resolution chapter, then the epilogue. Any victory lap?
8. Public defense: at least one scene where he backs her in front of a room?
9. Middle sag: any run of 3+ chapters where nothing changes between the leads?
10. Continuity: dates, ages, who-knows-what. Anything that contradicts itself?

B. TOP 3 FIXES, ranked, each in two sentences: what to change and in which chapter.
Under 500 words.
```
Take the top 3 fixes back to the brainstorming chat ("Apply these fixes: ...").

## Check 4: format
```
CHECK 4 (format). Re-read your final output and verify, without rewriting anything yet:
- Exactly three sections headed "=== FILE: 01-premise.md ===", "=== FILE: canon-seed.yaml ===", "=== FILE: 02-outline-original.md ===".
- Premise has "## Leads" with all eight fields for each lead.
- Every chapter 1-35 and the epilogue has a yaml block with: chapter, pov, weeks, timeline_anchor, conflict_type, relationship_delta, active_decision, motive_setup, new_information_introduced, repeats_prior_argument_from (null), tags.
- Odd chapters are the heroine's POV; even chapters and the epilogue are the hero's.
- Every timeline_anchor falls inside its weeks (week 1 starts on week_1_starts, a Monday), and dates never go backwards.
- Exactly one chapter tagged breakthrough; at most two near_miss before it.
- No used first names.
List every problem as "Ch.N: problem". If there are none, write OK. Then output the corrected final version in full, or nothing if OK.
```
