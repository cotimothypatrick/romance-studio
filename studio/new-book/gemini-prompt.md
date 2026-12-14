# Gemini intake: premise + outline in the studio's format

Use this when Gemini writes the premise and outline. Gemini's answer then drops straight into the repo with `tools/intake_gemini.py` and goes through the outline gate with little or no rework.

**How to use it**
1. Get the prompt with her full reader profile (`studio/reader-profile.md`) and the current used-names list filled in. Either run `python tools/intake_gemini.py --prompt` or ask Claude "give me the Gemini prompt". Both are free.
2. Paste the whole prompt into Gemini. It opens by pitching you 5 distinct premises and asking which to develop. Optionally edit the two optional lines (heat, heroine type) first; they default to "pitch a mix". Iterate with Gemini on the chosen premise until you like it. That's where the creative back-and-forth belongs, and it costs no Claude usage.
3. When you're happy, tell Gemini: **"Now output the final version in the exact format."** Save the whole reply as one text file and upload it to the project, or paste it to Claude.
4. Claude runs `python tools/intake_gemini.py <file> <slug>`, which splits the reply into files and checks every field, at zero token cost.

Why this format: every field below is something a gate checks or a drafting packet needs. A free-form outline costs one Sonnet pass plus fixes to convert. This one costs nothing.

---

## The prompt (paste everything between the lines)

----------------------------------------------------------------
START BRAINSTORMING: pitch me 5 distinct premises that fit the reader profile and rules below. Each needs a one-line hook, the heroine and hero (job, temperament, wound), the workplace or high-stakes setup plus a second trope, the external threat they fight together, and why it would read easily on a phone for her. Make the 5 clearly different from each other (different worlds, different heroine types). End each pitch with a "Plot blocks:" line using the tags in the PLOT LEDGER below, and make each of the 5 differ from every past book on at least 6 of the 10 blocks while keeping her favourite tropes. Then ask me which to develop, and wait for my answer. Do not output any file until I say "Now output the final version in the exact format".

You are outlining a slow-burn romance novel for ONE specific reader. Work with me on the story first. When I say "Now output the final version in the exact format", reply with ONLY the four files below, in this order, with no commentary before, between or after them.

OPTIONAL (leave as is to get a mix):
HEAT LEVEL: pitch a mix
HEROINE TYPE THIS TIME: pitch a mix (bold and sharp-tongued, quiet and observant, underdog); do not clone the last book's heroine

READER PROFILE (who this book is for; her tastes and dealbreakers override everything below)
{READER_PROFILE}

PLOT LEDGER (the building blocks and props of her four earlier books)
KEEP her tropes: grumpy protector, workplace or high-stakes career, slow burn, public defence, fake dating or forced proximity. CHANGE the machinery: the industry, what keeps the couple apart, the midpoint twist, the villain type, the grand gesture, where it ends, the family shape. The repeating machinery (a family coup, a secret debt-fixer, the same kind of gesture) is what makes the books read as machine-written.
RULES: (1) every pitch differs from EVERY past book on at least 6 of the 10 blocks (sharing a tag counts as a match); (2) each pitch ends with "Plot blocks:" giving one to three tags per block, from the vocabulary where it fits; (3) a pitch that matches one earlier book on 5 or more blocks is rejected; (4) never plan a prop or image from the used list below. Heroine type and second trope may repeat, but they still count toward the total.
{PLOT_LEDGER}

STUDIO RULES (format and lessons from her last book)
- Alternating first-person present tense: heroine narrates ODD chapters, hero narrates EVEN chapters and the epilogue.
- 35 chapters plus a short epilogue, in three Parts: Ch.1-12, Ch.13-24, Ch.25-35 + epilogue. About 3,000 words per chapter.
- Hero: decisive, protective, composed, faithful, never whiny, never cruel without an earned grovel. Heroine: genuinely competent, grounded, never smug.
- Workplace or high-stakes career setup; forced proximity, fake dating or a trip are fine as a second setup. External stakes they fight together, plus inner pining.
- Slow burn: near-misses in about Ch.9 and Ch.11 (at most two before the breakthrough), breakthrough (first real kiss and commitment) at about Ch.16.
- Signature moment: the hero publicly and calmly backs her in front of a room, at least once.
- NO manufactured miscommunication or third-act breakup that one adult conversation would solve. NO cheating by the leads. NO explicit anatomy: intimate scenes fade before it.
- At most two "smug antagonist ambush" sequences, and in at least one the leads lose the first round.
- She reads on her phone, often without full focus. Keep the plot followable without specialist knowledge. The leads' expertise should show as results and reactions, not explanations, and avoid plot points that need numbers, specs or legal procedure to follow.
- Give every major choice a lead makes (staking money, lying, forgiving, leaving) a reason the reader has SEEN in an earlier chapter, and name that chapter.
- Vary repeated scene types on purpose: two intimate scenes, ambushes or arguments must not share blocking, setting or rhythm.
- SCENES: every chapter is 3-4 scenes (the epilogue 2-4). Each scene gets its own place, what the narrator wants in it, the turn, a word budget (700-900, so a chapter's scenes sum to 2,900-3,300) and a spoken exchange of 4-6 lines. Do not give a chapter one big scene and a summary. Thin scenes are the main cause of short first drafts, so make each one big enough to carry its budget: a want, an obstacle, a reversal and a closing line.
- VOICE MARKERS: for each lead, give 3 body images from their everyday domain (not their job) and 3 flat, formal or deadpan lines that only they would say. The quieter lead's voice was the one readers misjudged in every book, so make the two leads sound clearly different.
- DIALOGUE LIFE: the leads banter. Give them running jokes and pet phrases that return and change as they grow closer. The hero's lines stay dry and composed, not cruel.
- IMAGES: every place that recurs gets its own small palette of 5-6 different concrete details. Never lean on one object for atmosphere (her last three books were flagged for radiators; do not use radiators or boilers at all), and never use the same object in more than two places.
- Do NOT use these first names (already used in her other books, or banned studio-wide): {USED_NAMES}
- Do NOT use these surnames: {BANNED_SURNAMES}
- Do NOT use these company, venue or media names: {BANNED_COMPANIES}
- PLOT, BACKSTORY AND FAMILY BANS (her four books all leaned on these; give this one a different shape):
{PLOT_BANS}
- PROPS: the banter and image palettes never use canes, pearls, cedar, ferns, radiators or pipes that knock, wheezing or coughing, broken espresso machines, gold cufflinks catching light, or an empty fridge of sparkling water and limes. The intake script rejects them.

OUTPUT FORMAT (final version only)

=== FILE: 01-premise.md ===
# <Title> — Premise
<One paragraph, 120-200 words: setup, stakes, what each lead wants and risks.>

**Tropes:** <comma list>
**Heroine archetype:** <one line>
**Heat:** Level <2 or 2.5>

## Leads
### <Heroine full name> (<age>), odd chapters
- **Job and expertise:**
- **Upbringing and languages:**
- **Temperament:**
- **Notices first in a room:**
- **Wound:**
- **Humor:**
- **Flaw the plot tests:**
- **Life outside work (family, food, place, hobby):**
### <Hero full name> (<age>), even chapters + epilogue
(same eight fields)

=== FILE: canon-seed.yaml ===
```yaml
calendar:
  week_1_starts: "YYYY-MM-DD"      # a Monday
  key_dates: {<event>: "YYYY-MM-DD", ...}
narrators: {odd: <Heroine first name>, even: <Hero first name>}
characters:                        # every named person, leads included
  <first_last>: {age: <n>, role: "<one line>"}
places:                            # every place used in 2+ chapters
  <key>: "<one line: what it is, layout, one sensory detail>"
looks:                             # recurring characters only
  <first_last>: {eyes: "", hair: "", height: "", build: "", marks: "", signature: ""}
props:
  <key>: {owner: "", key_fact: ""}
plot_blocks:                       # the 10 building blocks of THIS book, 1-3 snake_case tags each (vocabulary in the PLOT LEDGER); a script compares them to every past book
  industry: [<tag>]
  setting: [<tag>]
  heroine_type: [<tag>]
  second_trope: [<tag>]
  couple_barrier: [<tag>]
  midpoint_twist: [<tag>]
  villain_type: [<tag>]
  grand_gesture: [<tag>]
  ending_setting: [<tag>]
  family_shape: [<tag>]
knowledge_ledger:                  # who learns each secret, and in which chapter
  - {fact: "", <name>_from: "Ch.N", <other>_from: "Ch.M", via: {<other>: "Ch.M: the scene where they find out"}, tell: "<regex of words that only appear once the secret is in play>"}
    # every later learner needs a `via` (how, in which scene): no one knows a thing with no paper trail
```

=== FILE: banter-images.yaml ===
```yaml
banter:
  running_jokes:                   # 2-4; each returns in later chapters and shifts as the leads close in
    - {joke: "<the bit, one line>", first_use: "Ch.N"}
  voice_markers:                   # 3 per lead
    <Heroine first name>: {body_images: ["", "", ""], flat_lines: ["", "", ""]}
    <Hero first name>: {body_images: ["", "", ""], flat_lines: ["", "", ""]}
  pet_phrases:                     # 2-5 per lead: phrases that mark each lead's mouth
    <Heroine first name>: ["", ""]
    <Hero first name>: ["", ""]
  lines:                           # 10-15 per lead: sample quips in their voice, each under 30 words, usable as seeds, not fixed script
    <Heroine first name>: ["", ...]
    <Hero first name>: ["", ...]
image_palette:                     # one entry for EVERY place in canon-seed.yaml
  <place key>:
    details: ["", "", "", "", ""]  # 5-6 concrete sensory details, all different (sound, light, smell, texture, a small object, a human trace)
    avoid: "<the one-object tic for this place to keep out, e.g. 'don't reach for the window every time'>"
```

=== FILE: 02-outline-original.md ===
# <Title> — Outline
Then, for EVERY chapter 1-35 and the epilogue, exactly this block: a fenced yaml header, then 3-5 plain sentences. The scene_list is the skeleton of the chapter; the sentences below it give the arc.

```yaml
chapter: 1                         # integer; the epilogue uses: chapter: epilogue
pov: <Heroine first name>          # odd = heroine, even + epilogue = hero
weeks: [1]                         # story week(s), counted from week_1_starts
timeline_anchor: "YYYY-MM-DD"      # a date inside those weeks
conflict_type: <snake_case, e.g. career_survival, family_corporate, external_security>
relationship_delta: "<how the relationship changes in this chapter, one sentence>"
active_decision: "<the choice the POV character makes on the page>"   # never empty, except the epilogue (null)
motive_setup: "<for a major choice: the earlier chapter that shows the reason, e.g. 'Ch.1: ...'; else null>"
new_information_introduced: true
plants: []                         # snake_case ids of objects, skills, secrets or threats set up in this chapter
pays_off: []                       # ids planted in an EARLIER chapter and paid off here; every plant pays off, every payoff was planted
once: []                           # ids of one-time events that happen in this chapter (a first strike, a confrontation, a reveal); never repeated in another chapter
closeness: 0                       # 0 strangers, 1 wary respect, 2 warmth and banter, 3 charged (near-miss, first real confidence), 4 a couple, 5 committed; rises by 1 at most per chapter
firsts: []                         # first_name, first_touch, first_confidence, shared_space, first_kiss, first_i_love_you, first_night: only in the chapter where it first happens
rapport: {}                        # named secondary characters' warmth 0-5, e.g. {mireille: 1}; a jump of 2+ needs a motive_setup
repeats_prior_argument_from: null  # always null
tags: []                           # from: near_miss, breakthrough, intimate_scene, ambush, loses_round, public_defense, climax, resolution, epilogue
scene_list:                        # EVERY chapter: 3-4 scenes (epilogue 2-4), in story order
  - where: "<place key from canon-seed, plus time of day>"
    wants: "<what the narrator wants in this scene>"
    words: 800                       # this scene's word budget, 700-900; a chapter's scenes sum to 2,900-3,300
    turn: "<what changes by the end of the scene>"
    exchange: ["<Name>: <one key line>", "<Name>: <reply line>"]   # 4-6 lines of spoken dialogue, each 'Name: line'
scenes:                            # only for intimate_scene, ambush, near_miss, boundary_argument, rescue, public_defense
  - type: intimate_scene
    pattern: [who_initiates, setting, one_physical_move, how_it_ends]   # 3-6 snake_case words; must differ from every other scene of that type
```
<3-5 sentences: what happens, the turn, how the chapter ends.>

Rules for the headers: exactly one chapter tagged breakthrough; at most two near_miss before it; chapters in an ambush sequence also carry `ambush_number: 1` or `2`; tag the final confrontation chapters climax and allow at most one resolution chapter after them, then the epilogue; dates never run backwards.
----------------------------------------------------------------
