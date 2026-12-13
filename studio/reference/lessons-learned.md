# Studio Lessons Learned: Pacing & AI Slop Autopsy

**Source Manuscripts Analyzed**
- **`unnoticed.txt`** (*Unnoticed* — 37 chapters, 3 parts, dual close third-person POV: Kate Shaw & Grant Ashworth)
- **`after-hours-v2.txt`** (*After Hours*, Version 2, an *Unnoticed* spinoff — 36 chapters, 3 parts, dual first-person POV: Chloe Bennett & Theo Lawson)

## Executive Diagnostic

Both manuscripts share a recognizable studio house style—competent, hyper-observant professionals in New York corporate/institutional settings—but diverge sharply in execution quality:

- ***Unnoticed*** maintains a stronger, more restrained literary voice through Parts One and Two. Its primary flaws are structural: recycling the same core relationship conflict three times across three parts, stalling Part Three for five chapters on passive `"It's fine"` beats, and allowing supporting characters to converge into one epigrammatic house voice by the finale.
- ***After Hours*** exhibits severe AI-slop saturation, mechanical beat repetition, and major timeline/continuity failures. It defaults to first-person melodrama, repeats the exact same boardroom/hospital "competence ambush" five times, stalls physical escalation five times in a row before Chapter 16, and drops hard continuity errors across seasons, ages, and geography—including direct canon collisions with *Unnoticed*.

---

## 1. Top 15 Overused AI Phrases, Tics & Structural Crutches

### 1. Triadic Negation & "Zero-X" Staccato Formula
- **Dominant in:** *After Hours* (heavy); *Unnoticed* (milder binary variant)
- **Examples:**
  - `"No jokes. No dry CFO timing. No countdown timer..."` (*After Hours*, Ch. 34)
  - `"zero jokes, zero steel shutters, zero walls"` (*After Hours*, Ch. 13)
  - `"zero arrogance, just cold, clinical certainty"` (*After Hours*, Ch. 4)
  - `"Zero flash. Pure, lethal poise."` (*After Hours*, Ch. 28)
  - `"Not erased: wiped."` / `"Not a compliment, and it isn't not one."` (*Unnoticed*)
- **Diagnosis:** The model uses rhythmic three-beat negation (`No X. No Y. No Z.` / `zero X, zero Y, zero Z`) as a shortcut for gravity and emotional sincerity. Repeated across chapters, it reads as synthetic cadence rather than genuine intensity.

### 2. "Behind My Ribs / Under My Ribs / Under My Sternum"
- **Dominant in:** Both manuscripts
- **Examples:**
  - `"Something tight under my sternum loosens"` / `"knot behind my ribs"` / `"warmth behind my ribs"` (*After Hours*)
  - `"lands somewhere under her ribs and stays there"` (*Unnoticed*, Ch. 1, 18)
  - `"the old thing moves, low under his ribs"` (*Unnoticed*, Ch. 26, 28)
- **Diagnosis:** Universal default container for every unnamed emotion (relief, longing, grief, dread). Overuse flattens distinct feelings into one anatomical location.

### 3. "Jaw Tightens [a Millimeter / a Fraction]" & "Muscle Jumps/Ticks Along [His] Jaw"
- **Dominant in:** *After Hours* (Ch. 2, 3, 4, 5, 7, 8, 10, 11, 15, 19, 20, 21, 23, 25, 27)
- **Diagnosis:** The model's sole physical tell for male anger, restraint, or jealousy. Appearing in nearly half the chapters of *After Hours*, it turns Theo and male antagonists into identical animatronics.

### 4. "Corner of [His/Her] Mouth [Curves / Moves / Twitches / Kicks Up]"
- **Dominant in:** Both manuscripts
- **Examples:** *Unnoticed* recycles `"Something moves at the corner of [his/her] mouth"` across four different characters (Grant, Vivienne, Helena, Charles); *After Hours* applies the same micro-smile to Theo and Chloe.
- **Diagnosis:** Replaces individualized facial expressions with a single stock micro-gesture shared by the entire cast.

### 5. "Breath [Catches / Hitches / Leaves Lungs / Didn't Realize I Was Holding]"
- **Dominant in:** *After Hours*
- **Examples:**
  - `"I let out a slow breath I didn't realize I was holding"` (*After Hours*, Ch. 4)
  - `"one long, steady breath I feel like I've been holding"` (*After Hours*, Ch. 14)
  - `"Her breath catches"` / `"breath hitches"` in nearly every romantic scene.
- **Diagnosis:** Classic LLM romance cliché that appears verbatim in *After Hours* and substitutes for grounded sensory detail.

### 6. "Pulse [Jumps / Kicks / Hammers / Races]" + Literal Vitals-Checking
- **Dominant in:** *After Hours* (Ch. 8, 10, 11, 12, 16, 17, 23, 24, 31, 35)
- **Examples:** `"pulse kicks straight up"`, `"pulse jumps cleanly against my ribs"`, `"sixty-four beats a minute"`, `"eighty-four"`, repeated wrist-pulse checks.
- **Diagnosis:** What starts as a character-specific ER habit quickly degrades into a repetitive tic used in every tense or romantic beat.

### 7. Exact Second-Count & Silence-Drop Crutches
- **Dominant in:** Both manuscripts
- **Examples:**
  - *After Hours*: `"three full seconds"`, `"four full seconds"`, `"five full seconds"`, `"Silence drops... like a stone"` (Ch. 11), `"Silence slams down"` (Ch. 29).
  - *Unnoticed*: `"For a long moment"`, `"There's a silence"`, `"four seconds, because he reads fast"`.
- **Diagnosis:** Mechanical pacing markers used to artificially manufacture tension instead of letting dialogue or action carry the pause.

### 8. Character-Sheet Prop Flanderization (Trademark Epithet Echo)
- **Dominant in:** Both manuscripts
- **Examples:**
  - *After Hours*: Dr. Margaret Sterling's `"luminous pearls"` + `"spotless white leather sneakers"` (Ch. 5, 6, 7, 9, 10, 13, 19, 22, 23, 25, 27, 33, 36); Tessa Brooks's `"neon-green running shoes/sneakers"` (Ch. 6, 7, 8, 9, 13, 19, 21, 23, 25, 27, 33, 36); full technical specs of the `"1968 brushed-steel clinical pulsometer watch"` repeated across Ch. 24–36.
  - *Unnoticed*: `"small upright capitals her father used on dry-cleaning tickets"`, `"handle turned to four o'clock"`, `"open a hand's width"`, `"a quarter inch from the pen tray"`, `"reads it twice, then a third time, because she's a perfectionist"`.
- **Diagnosis:** The model re-injects character-sheet descriptors on nearly every entrance to prove it remembers the prompt bible, turning human characters into walking prop lists.

### 9. "Without Raising [My/His/Her] Voice" / "Without Blinking" / "Without Flinching"
- **Dominant in:** *After Hours* (Ch. 3, 5, 6, 7, 10, 15, 19, 21, 23, 24, 29)
- **Diagnosis:** Stock "hyper-competent protagonist" shorthand repeated in almost every confrontation. Signals telling-not-showing authority.

### 10. Intensifier Tics: `razor-*`, `"unmistakable"`, `"lethal"`
- **Dominant in:** *After Hours*
- **Examples:** `"razor-dry"`, `"razor-sharp"`, `"razor-clean"`, `"razor-thin"`, `"razor-smooth"`, `"razor-polite"`, `"lethal stillness"`, `"lethal poise"`, `"unmistakable warmth/pride/certainty"`.
- **Diagnosis:** Overheated modifier inflation that makes ordinary boardroom and hospital dialogue read like thriller blurbs.

### 11. "Temperature/Air Drops [Ten/Twenty] Degrees" & "The Room Goes [Dead] Quiet/Silent"
- **Dominant in:** *After Hours* (Ch. 15, 18, 20, 29)
- **Diagnosis:** Melodramatic boardroom cliché used as a cue card telling the reader a mic-drop just occurred.

### 12. Profession-as-Emotion-Labeling Crutch
- **Dominant in:** *After Hours*
- **Examples:** `"seventy-fourth-floor armor"`, `"CFO polish"`, `"clinical assessment"`, `"ER radar"`, `"clinical certainty"`.
- **Diagnosis:** Constant self-narration through job metaphors instead of letting behavior demonstrate professional conditioning.

### 13. "Throat Works Once" / "Exhales Slowly"
- **Dominant in:** *After Hours* (Ch. 11, 13, 21, 30)
- **Diagnosis:** Default male vulnerability micro-beat whenever a male lead suppresses emotion.

### 14. Dialogue Crutches & Surname Vocatives
- **Dominant in:** *After Hours*
- **Examples:** `"For the record,"`, `"Fair enough,"`, `"Let me guess,"`, `"Understood,"`, `"Lead the way,"`, `"Good."` as a one-word beat-ender, and constant `"Lawson"` / `"Bennett"` surname vocatives.
- **Diagnosis:** Generic banter scaffolding that makes conversations sound like writers'-room placeholders.

### 15. Copy-Paste Intimacy Choreography
- **Dominant in:** *After Hours* (Ch. 4, 8, 11, 13, 16, 17, 24, 31, 35)
- **Repeated Sequence:** Tuck stray strand of hair behind ear → thumb brushes cheekbone/knuckles/wrist → forehead rests against forehead → `"Look at me"` → `"Right here"` → `"I've got you"` → `"three [more] breathless strokes"` → `"straight over the edge"` / `"waves"`.
- **Diagnosis:** Near-identical blocking and verbal cues across nine separate scenes erase emotional progression between early tension and late-book intimacy.

---

## 2. Pacing Slumps & Repetitive Beats

### *After Hours* (`after-hours-v2.txt`)

1. **5x Repeated "Competence Ambush" Formula**
   - **Pattern:** Smug male antagonist underestimates protagonist → attempts dirty procedural or social ambush → protagonist calmly drops raw data/audit `"without raising [their] voice"` → antagonist flushes/pales and retreats → older female mentor smiles with wicked delight.
   - **Instances:**
     1. Dr. Martin Halvorsen (Ch. 3–5)
     2. Julian Vance at the Lennox Club (Ch. 9–10)
     3. Simon Whitmore at Kensington Global in London (Ch. 14–15)
     4. Julian Vance at the Mercer Showcase (Ch. 19–23)
     5. Dr. Richard Park + Simon Whitmore at the Madison Room (Ch. 27–29)
   - **Impact:** By instance #3, the reader knows the exact outcome before the scene begins, draining all suspense from institutional stakes.

2. **Stalled Physical & Romantic Escalation (Ch. 4, 6, 8, 11, 13)**
   - Five consecutive "almost" scenes halt and defer intimacy to the next external milestone before Chapter 16:
     - Ch. 4 (Chicago sofa) → wait until after Halvorsen
     - Ch. 6 (penthouse) → wait 48 hours
     - Ch. 8 (stoop) → interrupted by Sal watching
     - Ch. 11 (penthouse) → Theo freezes mid-zipper
     - Ch. 13 (London sofa) → Theo stops again until after the boardroom
   - **Impact:** Artificial edging that reads as plot-clock padding rather than organic character resistance.

3. **Circular Relationship Arguments (Same Conversation Twice or Three Times)**
   - **Loop A — The $40M Vance Hold (Ch. 21 → Ch. 23 → Ch. 24):** Re-litigates Theo's Tuesday $40M Vance hold in full *twice*. Chapter 21 delivers the complete confrontation and phone call to Graham Hollis; Chapter 23 delivers a corridor apology; Chapter 24 conducts a full dinner autopsy repeating the exact same arguments without introducing new emotional stakes.
   - **Loop B — The London/Sacrifice Standoff (Ch. 25 → Ch. 30 → Ch. 31):** Re-runs the exact same conversation three times: Chapter 25 at the kitchen island (`"I won't put a hand on your scale"`), Chapter 30 over open browser tabs (`"I won't let you shrink"`), and Chapter 31 on the sofa (`"Both Truths"`), repeating identical positions before Theo finally acts in Chapter 32.

4. **Post-Climax Drag (Ch. 33–36)**
   - The core professional and romantic decision resolves in Chapter 32 (Theo declines Kensington and becomes Managing Partner). Chapters 33–35 spend three full chapters on low-stakes denouement errands (Park's signature, Arthur's 12-minute coffee, Gus's copy-room riot, Bronxville cheese, proposal), followed by a lengthy Chapter 36 epilogue (*"Seven Autumns"*) recapping every supporting character's life status.

### *Unnoticed* (`unnoticed.txt`)

1. **Triple-Recycled Core Conflict ("Withholding → Silence → Card/Box")**
   - **Part One (Ch. 6–11):** Grant silently fixes Kate's life → Kate leaves → Grant learns to ask.
   - **Part Two (Ch. 14–19):** Grant hides Charles's file / Aug 12 memo → Kate leaves to stay at Chloe's → Grant sends a box + `"Come in. (Asking.)"`.
   - **Part Three (Ch. 27–32):** Kate hides behind `"I'm fine"` → five-day silent standoff → Grant writes `"Still asking"` cards.
   - **Impact:** Although the thematic symmetry is intentional, repeating the exact same withdrawal-and-index-card repair mechanic three times makes the third act feel structurally tired.

2. **Part Three Emotional Plateau (Ch. 27–31)**
   - Five consecutive chapters where Kate passively says `"It's fine"` across dinners, dress fittings, and lunches while emotional tension flatlines, stalling the narrative until Vivienne's confession in Chapter 32 breaks the deadlock.

3. **Late-Book Subplot Bloat (Ch. 26–34)**
   - The Rafael Avelar / Avelar Palace laundry / Mrs. Lurdes / Afonso & Isabel Avelar / Lisbon elevator storyline pulls narrative focus away from Kate and Grant's wedding and identity arc for nearly nine chapters during the book's final stretch.

---

## 3. Continuity & Voice Drift

### Cross-Manuscript Canon Collisions (*Unnoticed* vs. *After Hours*)

| Domain | *Unnoticed* (`unnoticed.txt`) | *After Hours* (`after-hours-v2.txt`) | Conflict |
| :--- | :--- | :--- | :--- |
| **Timeline, Kids & Engagement** | Ch. 37 (*"Four Summers"*, 4 years after Grant & Kate's May wedding): Nora is 3, Owen is 4 months, and Theo & Chloe are **still unengaged** (`"Nobody asks them anything... Chloe is wearing Theo's navy coat, in July"`). | Theo & Chloe get engaged **10 months** after Grant & Kate's wedding (Ch. 34, March 20). Kate is already pregnant with Nora in winter *before* their engagement (Ch. 18/32). In Ch. 36 (*"Seven Autumns"*), Nora is 6, Owen is 3.5, and Sam is 3. | Direct 3+ year timeline contradiction on engagement date and children's ages. |
| **Copy-Room Pool Rollover** | Ch. 12 pays out the $1,140 first-name pool to Vivienne; Ch. 35 rolls the May wedding pool (`$1,140`) into `SPRING: DOES SHE SAY YES?`. | Ch. 34 refers to it as the `"November rollover ledger"`. | Ledger label and rollover timing mismatch. |
| **Character Name Reuse** | **Sal** is the Tenth Ave deli owner. | **Sal** is Chloe's East 82nd Street doorman. | Recycled name in the same shared NYC universe. |

### Intra-Manuscript Continuity Slips

#### *After Hours* (`after-hours-v2.txt`)
- **Grant's Father's Death Math Error (Ch. 32):** Grant tells Theo, `"You carried this company through the worst year of my life when my father died."` Impossible—Grant's father died when Grant was **14**, and Grant did not meet Theo until college at **18** (established in Ch. 12 and Ch. 16).
- **3-Month Time Jump Breaks Mercer Timeline (Ch. 17 → Ch. 18–19):** Chapter 17 ends right after London with Tessa texting that Evelyn Marsh moved the $12M Phase-One budget briefing up to *tomorrow afternoon*. Chapter 18 opens `"Three months after London"`, yet Chapters 18–19 still show Chloe preparing for that exact same Phase-One briefing as if it never happened.
- **Season Drift (October vs. November):** London takes place in October in Ch. 12 (`"clear October sky"`, `"October air"`), features `"winter lights"` in Ch. 13–16, and is retroactively called `"November"` in Ch. 18, 24, 26, and 33.
- **The Father's Coat Amnesia (Ch. 1 vs. Ch. 13):** In Ch. 1, Chloe already identifies the coat as `"his father's coat"`. In Ch. 13, she narrates a revelation as if she just learned it belonged to Arthur Lawson (`"For months, it was just Theo's coat... Now I know what it actually is"`).
- **Impossible Prop Physics (Ch. 15):** Outside Kensington Global, Theo pulls a heavy men's navy wool overcoat out of Chloe's shoulder canvas tote bag.
- **Ashworth Tower Location Drift:** *Unnoticed* Ch. 17 places Ashworth Tower in Hudson Yards (West 30s). *After Hours* Ch. 12 has Theo walk `"twenty blocks uptown"` from Ashworth Tower to East 82nd St (placing it around 62nd St), and Ch. 20 places it in Midtown / Madison Ave.
- **Chicago Turnover Claim (Ch. 10 vs. Ch. 5):** Chloe tells Philip Mercer that locking in the 1:4 nursing ratio in Chicago caused voluntary turnover to drop to zero—but she resigned the *same morning* she won that ratio (Ch. 5) and left two weeks later.
- **Best-Friend Blindspot (Ch. 18):** Three months after London, Chloe notes `"Kate doesn't even know we went to London together"` despite Kate and Chloe being framed as inseparable best friends.
- **Recycled Minor Name:** Nurse **Marcus** Webb (Ch. 3) and Theo's driver **Marcus** (Ch. 17).

#### *Unnoticed* (`unnoticed.txt`)
- **Shoebox Stamp Color Flip:** *SHAW CLEANERS, 3RD AVE* is stamped in **faded blue** in Ch. 20, and **faded red** in Ch. 36.
- **Premise/Setting Slip (Ch. 1):** Mentions `"the traders haven't come"` on the 74th floor of a hotel company.
- **Missing Blue Pen Slip (Ch. 8):** Kate's card warns `"Use the black one; the blue one skips"`, then Grant notices the blue pen is not even in the folder.

### Voice & POV Drift

- ***After Hours* (Severe POV Collapse & Register Clash):**
  - In Part One, Chloe has a dry, clipped Queens ER voice and Theo has an ironic, guarded CFO voice. By Part Three (Ch. 24–36), both first-person POVs collapse into identical, earnest, melodramatic romance prose full of solemn declarations (`"burned down to ash"`, `"shattered my breath"`). Removing the chapter header makes it impossible to tell who is narrating.
  - Explicit sex scenes (Ch. 16, 17, 18, 19, 24, 28, 29, 31, 35) shift abruptly into generic bodice-ripper diction that clashes sharply with the book's dry workplace-drama register.
- ***Unnoticed* (Late-Book Aphorism Convergence):**
  - Much stronger baseline voice control, but in Part Three (Ch. 32–37) Grant's spare, unsentimental voice softens into neat, Hallmark-adjacent aphorisms (`"It's shorter because someone loved it"`, `"Carefully. And on purpose."`).
  - Across the manuscript, supporting characters (Vivienne, Helena, Grace, Chloe, Theo, Daniel) converge into the same laconic, epigrammatic, index-card-writing house voice.

---

## 4. Rules for Future Books (AI Agent Specification)

These rules are written as enforceable constraints for a writing/coding agent pipeline (generation prompts, structured state files, and automated post-draft linters).

### Rule 1: Automated Prose Lint & Frequency Caps

Run a deterministic regex/token linter after every chapter draft and fail the build if any **Hard Ban** triggers or any **Cap** is exceeded.

```yaml
prose_lint_rules:
  hard_bans:
    - pattern: '(?i)breath (?:i|she|he) didn''?t (?:realize|know) (?:i|she|he) (?:was|''ve been) holding'
    - pattern: '(?i)(?:temperature|air) drops? (?:ten|twenty|\d+) degrees'
    - pattern: '(?i)silence (?:drops|slams down) like a stone'
    - pattern: '(?i)without raising (?:my|his|her) voice'
    - pattern: '(?i)burned down to ash|shattered my breath'
    - pattern: '(?i)straight over the edge'
    - pattern: '(?i)\brazor-(?:sharp|dry|clean|thin|smooth|polite)\b'

  per_book_caps:
    rib_sternum_emotion:
      pattern: '(?i)(?:behind|under) (?:my|his|her) (?:ribs|sternum)'
      max_per_book: 3
      max_per_chapter: 1
    jaw_tell:
      pattern: '(?i)jaw tightens|muscle (?:jumps|ticks) (?:along|in) (?:his|her) jaw'
      max_per_book: 4
      max_per_chapter: 1
    mouth_corner_smile:
      pattern: '(?i)corner of (?:his|her|my) mouth (?:curves|moves|twitches|kicks)'
      max_per_book: 4
      max_per_chapter: 1
    pulse_vitals:
      pattern: '(?i)pulse (?:jumps|kicks|hammers|races)|beats (?:a|per) minute'
      max_per_book: 4
      max_per_chapter: 1
    exact_second_counts:
      pattern: '(?i)\b(?:two|three|four|five|six) full seconds\b'
      max_per_book: 3
      max_per_chapter: 1
    throat_works:
      pattern: '(?i)throat works once'
      max_per_book: 2
      max_per_chapter: 1
    triadic_negation:
      pattern: '(?i)(?:^|[.!?]\s+)(?:No|Zero) [^.!?]{2,35}\.\s+(?:No|Zero) [^.!?]{2,35}\.\s+(?:No|Zero) '
      max_per_book: 2
      max_per_chapter: 1
    dialogue_crutches:
      pattern: '(?i)"(?:For the record|Fair enough|Let me guess|Understood|Lead the way)[,.]'
      max_per_book: 5
      max_per_chapter: 1
```

### Rule 2: Character-Sheet Prop & Epithet Decay
- **Max Mentions:** Any signature accessory, shoe, watch spec, handwriting quirk, or object habit (e.g., pearls, neon sneakers, dry-cleaning capitals, 4 o'clock mug handle) may be described in full **once** (on introduction) and referenced **at most 2 additional times** across the entire manuscript unless it actively changes plot state.
- **Agent Prompt Instruction:** Never inject full character-sheet physical descriptors into scene-level prompts after a character's first appearance; pass only `name`, `role`, `current_emotional_state`, and `active_goal`.

### Rule 3: Structural Beat Deduplication & Scene-Delta Gate
Require a structured YAML header/metadata block for every chapter outline before drafting:

```yaml
chapter: 24
pov: "Chloe"
timeline_anchor: "2026-01-18"
conflict_type: "external_institutional" # vs relationship_trust, family, career
relationship_delta: "Chloe shares Mercer board risk; Theo offers info without acting behind her back."
new_information_introduced: true
repeats_prior_argument_from: null # MUST be null; reject if non-null
```

**Hard Structural Constraints:**
1. **No Circular Arguments:** Two chapters may not litigate the same grievance unless new concrete information or a new action changes at least one character's position.
2. **Antagonist Ambush Cap:** The "smug antagonist ambush → calm data takedown" beat may occur **at most twice** per manuscript. At least one major institutional conflict must force the protagonist to lose round one, compromise, or win through an unexpected tactic rather than a calm data drop.
3. **Romantic Escalation Cap:** Maximum **2 interrupted/deferred "almost" romantic scenes** before first consummation or major emotional breakthrough.
4. **No Passive Plateaus:** A protagonist may not spend more than **2 consecutive chapters** in passive avoidance (e.g., repeating `"I'm fine"`) without taking an active decision that changes the board state.
5. **Subplot Containment:** Secondary subplots introduced in Part Three may consume **no more than 15%** of Act Three word count and must directly force a decision in the main romance arc.
6. **Post-Climax Budget:** After the central romantic + career climax resolves, cap denouement at **1 resolution chapter + 1 short epilogue** (no multi-chapter victory-lap errand tours or full-cast bio recaps).

### Rule 4: Intimacy Choreography & Register Lock
- **No Recycled Blocking:** Maintain a `used_intimacy_beats` log per book. Never repeat the same physical sequence (e.g., hair-tuck → thumb-on-cheekbone → forehead-to-forehead → `"Look at me"` / `"Right here"` / `"I've got you"`).
- **Register Consistency:** Intimate scenes must preserve each POV character's baseline vocabulary, humor, and syntax. Ban sudden shifts into generic romance clichés (`"straight over the edge"`, `"waves"`, `"shattered"`).

### Rule 5: Machine-Readable Canon & Timeline Bible (`canon.yaml`)
Before drafting Chapter 1 (or any spinoff), create and lock a single `canon.yaml` file checked by the agent before every chapter:

```yaml
universe_timeline:
  - event: "Grant's father dies"
    date: "2004"
    grant_age: 14
  - event: "Grant meets Theo at college"
    date: "2008"
    grant_age: 18
  - event: "Grant & Kate wedding"
    date: "2025-05-17"

locations:
  ashworth_tower:
    neighborhood: "Hudson Yards (West 30s)"
    floor_exec: 74
    company_type: "Hospitality / Hotels (NO trading floor)"

props:
  shaw_cleaners_shoebox_stamp_color: "faded blue"
  arthur_lawson_coat:
    known_origin_by_chloe_chapter: 1 # Prevents Ch. 13 "just learned" amnesia
    physical_bulk: "heavy men's wool overcoat — cannot fit in a canvas tote"

name_registry:
  # Globally unique across all books in the same universe
  Sal: "Tenth Ave deli owner (Unnoticed)"
  Marcus_Webb: "ER Nurse (After Hours Ch. 3)"
```

**Enforcement Rules:**
- **Timeline Arithmetic Check:** Whenever a chapter introduces a time jump (`"Three months later"`), the agent must reconcile every unresolved cliffhanger from the previous chapter (e.g., a `"tomorrow afternoon"` briefing cannot still be pending three months later) and verify month/season names match `timeline_anchor`.
- **Name Collision Check:** Before naming any minor character (doorman, driver, nurse, lawyer), query `name_registry`. Reject any duplicate first name within the same series universe.
- **Physical Plausibility Check:** Verify prop size, weight, color, and ownership against `canon.yaml` (e.g., heavy wool overcoat cannot be pulled from a shoulder tote; stamp color cannot flip from blue to red).

### Rule 6: Voice Differentiation & Anti-Convergence Guardrails
- **POV Blind Test (Required for Dual-POV Books):** After drafting Parts Two and Three, strip chapter headers and names from 500-word excerpts of POV A and POV B and run an LLM-judge check: if the judge cannot identify the narrator with >90% confidence from syntax, sentence length, metaphor domain, and conversational rhythm alone, rewrite the chapter.
- **Supporting Cast Voice Separation:** Ban assigning the main protagonists' signature rhetorical tics (e.g., terse aphorisms, index-card notes, `"corner of the mouth"` smiles) to more than **one** supporting character. Give each major side character a distinct cadence (e.g., verbose/tangential, blunt/practical, formal/archaic).
- **Act Three Melodrama Check:** Flag and trim speeches exceeding 6 consecutive lines of uninterrupted monologue in romantic confrontations; keep late-book emotional dialogue as grounded and specific as Act One.

### Rule 7: Automated 5-Stage Audit Pipeline (Agent Workflow)
Every manuscript build should pass these five automated gates before human review:

1. **Pre-Draft Gate:** Validate chapter outline YAML against `canon.yaml` (dates, ages, unresolved cliffhangers, `repeats_prior_argument_from == null`, unique names).
2. **Post-Chapter Regex Lint:** Run `prose_lint_rules` (Rule 1) and prop-count tracker (Rule 2). Auto-revise any violation before moving to the next chapter.
3. **Per-Part Structural Audit (After Ch. 12, Ch. 24, Finale):** Check for repeated conflict loops, consecutive passive chapters, stalled escalation count, and antagonist-ambush count (Rule 3).
4. **POV & Register Audit (Midpoint + Part Three):** Run the POV Blind Test and intimacy-blocking deduplication check (Rules 4 & 6).
5. **Cross-Book Canon Diff (Spinoffs/Series):** Diff the completed draft's `timeline_anchor` events, character ages, child birthdates, and locations against prior books' `canon.yaml` before locking the epilogue.
---

## 5. Retrospective: *The Watchmaker's Wager*, Parts 1–2 (approved by T, 2026-12-12)

Four changes for every future book, taken from drafting Ch.1–24. Each is built into the starter kit (`studio/new-book/checklist.md`). A fifth proposal (T's wife reads after each Part) was considered and rejected by T as not feasible; don't re-propose it.

### Lesson 1: Write scene beats for the whole book before Ch.1
- **What happened:** beats (`beats/partN.md`) were added only at Ch.16. Before that, the drafter worked from the outline paragraph alone and often let the other lead drive the scene. The Part 1 POV blind test put Ch.6, 8, 9 and 10 at 75–85%. After one voice pass, Ch.9 was misattributed (its middle was mostly Henri's dialogue in a Camille chapter) and needed a second pass. Part 2, drafted from beats from Ch.16 on, needed no voice pass.
- **Rule:** one Sonnet beats pass per Part, all three done before Ch.1. Every beat block names what the narrator **leads** (decides, notices, drives), carries a Canon check and the Avoid list for touch, and ends the Part with a resolved `## Conflicts` list (the Part 2 pass caught seven outline/canon/timeline conflicts before drafting).
- **Gate:** `tools/check_outline.py --beats` (zero tokens) fails a chapter with no beats block, no `Lead:` line or no `Canon check:`.

### Lesson 2: Voice cards get sample passages, derived from the character profiles
- **What happened:** the cards listed domain, syntax and humor, but gave the drafter no example of either narrator's rhythm to match, and the Part 1 voice passes had to supply it after the fact.
- **Rule (T's condition):** first derive each lead's voice from their character profile (a table: profile fact → voice consequence; every trait must cite the profile), get T's approval, and only then write three short samples per lead (banter, under pressure, quiet and true), set in off-book situations. Samples must lint clean and pass a Haiku blind test at ≥90%. Samples set rhythm only; chapters never reuse their lines.
- **Scope:** a setup step for new books (`studio/new-book/voice-card-template.md`). This book's cards stay as they are.

### Lesson 3: Track scene types and their choreography, not just counts
- **What happened:** the gate capped ambushes and near-misses but couldn't see shape. The three intimate scenes (Ch.16, 21, 24) converged on one pattern: she undresses him, flat hands, consent asked aloud in the same form, a "minutes" joke. It was only caught at the Part 2 audit, by reading.
- **Rule:** outline headers may list `scenes:` with a `type` and a few-word `pattern` for each capped scene. `tools/check_outline.py` (zero tokens) FAILS over-cap counts per type and any two same-type scenes that share 3+ pattern elements; it WARNS on two shared elements, an element recurring in 3+ scenes, back-to-back chapters of one type, and three of one type within five chapters. At each Part audit, update the patterns to what was actually drafted and rerun, so the next Part is checked against the real book. Run against this book's Ch.16/21/24 as drafted, the check fails Ch.21 vs Ch.16 (four shared elements) and flags the "she undresses him" streak.

### Lesson 4: Ship a reusable new-book starter kit
What worked on this book, packaged in `studio/new-book/` so the next book starts with it instead of rediscovering it:
- **Lean helper agents** (`.claude/agents/`): `chapter-drafter` (Opus) and `chapter-checker` (Sonnet), each with only the tools it needs.
- **Drafter self-linting:** the drafter runs `lint_prose.py` and fixes only its own flagged lines in the same call, instead of a separate fix call.
- **Merged continuity + state step:** the checker does the continuity check and writes the next ≤300-word state file in one call.
- **Save points are commit SHAs** logged in `04-chapter-log.md` (chapter commit, then a "Log Ch.N save point" commit). No tags; T does no manual tagging or merging. The drafting thread merges to main at each Part boundary.
- **Jargon and French:** register every craft term and foreign phrase in `studio/glossary.yaml`; the reader page makes them tap-to-define. The prose explains only when natural in voice, uses plain words for one-off terms, and keeps foreign phrases rare and recurring. Lint fails an unregistered foreign phrase. (Inline first-use explanations were tried first and read as heavy-handed.)
- **The beats step** (Lesson 1), **voice samples** (Lesson 2) and **scene patterns** (Lesson 3).
- **A step-by-step setup checklist** from locked premise to Ch.1 locked, plus templates for the voice card, beats, chapter log and project instructions.

### Lesson 5: Fix every recurring character's and place's physical details before the outline gate (T, 2026-12-12)
- **Risk:** without fixed traits, a long book drifts (eye colour, scar side, a room's layout), and the earlier books show the pattern (section 3: the shoebox stamp flips from blue to red in *Unnoticed*; Ashworth Tower moves uptown in *After Hours*). The Watchmaker's Wager's canon fixes plot facts and props but no physical traits; its prose names an eye colour only once in Ch.1–24, so it got lucky rather than being protected.
- **Rule:** a character and setting bible under `universes.<universe>.characters` / `.places` in `universe/canon.yaml`, so spinoffs inherit it. Written and committed as canon before the outline gate (`studio/new-book/bible-template.yaml`). The drafting packet carries only the entries for who and where is on page; `chapter-checker` checks every physical description against them.
- **Gate:** `studio/lint_prose.py` (zero tokens) fails an eye or hair colour that contradicts a character's entry when the sentence ties it to that character (possessive, sole name in the sentence, or "my" with `--narrator`). It skips ambiguous sentences rather than guess; the checker covers the rest.

## 6. Retrospective: *The Watchmaker's Wager*, whole book (2026-12-13)

### Measured cost
All 11 project sessions (setup, pilot, Parts 1-3, starter kit, reader review, coordinators): **~183.6M tokens processed**, of which 171.8M were cache re-reads, 9.6M cache writes, 2.2M output and under 0.01M fresh input. API-equivalent ~$116. Every session ran on Opus 5.5. Helper estimates logged per chapter (220k → 130k → 85-105k) were real for the helpers but add up to only ~6M (~3%); the rest is the orchestrating threads re-reading their own 150-300k contexts on every tool call. Revisions after the draft (reader review, three passes, Ch.1-2 setup) were ~17% of the book.

### Lesson 6: the thread, not the chapter, is the cost
- **Rule:** orchestrating threads run on Sonnet, never read prose, and hand off every 6 chapters. Log measured session usage at each Part end.

### Lesson 7: catch reader problems before prose
- **Too technical:** caused upstream. Voice cards gave both leads job-based metaphor domains and the draft prompt welcomed craft terms; the reader flagged it at the Ch.1 pilot, but the rule never reached the packet. **Rule:** reading conditions in the reader profile, everyday metaphor domains, a readability line in the instructions, and `tools/scan_repeats.py` LOAD as a gate.
- **Henri's motive lacked setup:** an outline-level gap. **Rule:** one Sonnet motive pass at the outline gate.
- **Repeated phrases:** the Part 2 audit listed them at Ch.24, but only for Part 3; 18 chapters were trimmed later. **Rule:** `tools/scan_repeats.py` after every lock; real tics become Avoid items in the next beats. On this book it lists "through his nose" and "looks at me for a long" by Ch.15.
- **Fix beats, not prose:** Ch.9 and Ch.29 each needed two prose passes for a beats problem (the other lead carried the middle). Rewrite the beats and redraft the stretch.
