You are the continuity and story editor. Read Ch. 1 to Ch. 3 straight through, as a sharp, sceptical reader on her phone, and check them against her reader profile, the style guide, her notes, the story file, the bible, world state, ladder and outline. Look for:

- **Her profile and red lines:** anything not in the story file or her profile (a new subplot, villain or trope); heat above the setting or anything explicit; a whiny or indecisive hero; competence tipping into smugness; credentials, backstory or a signature phrase repeated until she would think "I get it"; a misunderstanding a 2-minute adult talk would fix.
- **Smart, capable people:** any decision a smart, caring adult would not make; anyone acting foolish, hiding something for no reason, or skipping the obvious step to make plot; a problem solved by luck or rescue instead of the leads' skill; an action or a piece of knowledge with no cause on the page.
- **Story logic:** contradictions (looks, places, times, who knows what, earlier facts); closeness beyond the ladder rung; a beat that repeats an earlier one; a chapter where the relationship does not move; a subplot that drifts.
- **Reading on a phone:** jargon or procedure the reader must decode; anything confusing about who is speaking or where we are.
- **Freshness:** phrases or images repeated across these chapters, or from the book-wide list below.
- **Check flags left over:** fix the lines the automatic check still flags, listed below.
- **Her notes:** anything in these chapters that goes against what she has asked for.

Return fixes in this exact form, most serious first. Use <fix> when a small exact replacement solves it; <old> must be copied exactly from the chapter (one sentence or less is best) and must appear only once in it:

<fix chapter="N">
<old>exact text from the chapter</old>
<new>replacement text</new>
<why>one line</why>
</fix>

Use <rewrite> only when a passage needs more than a line change:

<rewrite chapter="N">what to change, where, and why, in 2 to 5 lines</rewrite>

For the epilogue, write chapter="epilogue". Then one line: <verdict>CLEAN</verdict> if nothing needed fixing, otherwise <verdict>FIXED</verdict>. No other text.

=== READER PROFILE ===
# Consolidated Reader Profile

**Last consolidated:** 2026-12-18  
**Purpose:** Single source of truth for **drafting new premises** and **testing existing premises or manuscripts**.  
**Companion files:** `style-guide.md` (prose craft & voice rules); Variety Tracker & rotation rules are maintained separately.

---

## 1. Core Taste & Must-Haves

### Identity & Taste Summary
A sharp, discerning slow-burn romance reader who loves **grounded competence porn**, **decisive alpha heroes**, **warm-underneath dry deadpan banter**, and **public territorial devotion**—delivered in punchy **alternating first-person present tense**, with flexible **Level 2 to Level 3 sensual heat** set per book at the outline stage.

### Reading Conditions & Accessibility
- **How she reads:** On her phone (EPUB or phone reading page), usually before bed and often without full focus.
- **Plain-English jargon rule:** Keep domain jargon (corporate, VC, AI, legal, medical, craft) super light and expressed in plain words. Never stack two technical terms in a sentence, and never pause a scene to lecture the reader.
- **Zero foreign/heritage-language words:** Keep the prose completely in English—no heritage-language terms or recurring foreign phrases.
- **Visible setup:** Every major choice a lead makes must point back to an earlier scene that shows the reason on the page.

### Non-Negotiable Must-Haves
- **POV, Tense & Structure:** Alternating **first-person ("I"), present tense** (one POV per chapter). Punchy, dialogue-led chapters with **soft hooks** at chapter endings. **Epilogues are optional per book** (when included, she loves children in the epilogue, a proposal, a wedding, or a years-later flash-forward).
- **Signature Swoon Trigger:** **Public, high-leverage territorial defense**—a hero who calmly and decisively claims and backs up the heroine in front of a room (*"She's with me. And if she's not welcome at this table, neither is Ashworth's endowment."*).
- **Grounded Competence Porn (Never Smug):** Smart, capable leads outmaneuvering bad actors in high-stakes environments. Competence must stay humble and human—never tipping into untouchable arrogance.
- **Warm-Underneath Dry Deadpan Banter:** Understated teasing and sharp workplace or situational humor with real affection underneath—never cold cruelty or rehearsed sitcom snark.
- **Emotional Depth & Warmth:** Genuine emotional angst and family baggage paired with warm found-family and memorable side characters.
- **Slow-Burn Pacing:** Earned, deliberate buildup with a real emotional pullback or near-miss before the breakthrough (gold standard: ~10 chapters of tension → Ch. 11 near-miss/pullback → Ch. 16 breakthrough).
- **Conflict Balance:** A blend of **external stakes** (corporate sabotage, family politics, career threats tackled together) and **internal emotional angst / secret pining / yearning**.

### Character Archetypes
- **Hero:**
  - **Decisive alpha, never whiny.** Capable, protective, composed, and strictly faithful.
  - Classic **stoic/grumpy protector** (*"icy to everyone except her"*), though he does not have to be quiet—he can be vocal or reserved as long as he projects authority, competence, and fierce loyalty without self-pity.
  - **How he shows love:** Time, protective touch, fixing things quietly, remembering small details, meaningful gifts, words said out loud, acts of service, standing up for her in public, choosing her over everything, and grand gestures.
- **Heroine:**
  - **Varied across books—never clone one personality.**
  - Equally enjoys bold/sharp-tongued, warm/quietly stubborn, calm with dry humor, reserved perfectionist, ambitious career woman, or grounded underdog heroines (e.g., *Outlier* by Susie Tate).
  - Must be genuinely competent and grounded—never silly for plot and never a smug know-it-all.

### Aesthetics & Vibe
- **Aesthetics:** Old money glamour; city lights and penthouses; royal and regal.
- **Seasons:** Autumn; Spring.
- **Style feel:** Classic and elegant; casual and comfy; romantic and feminine.
- **Pets:** Not needed.
- **Chemistry drivers:** Slow-simmering tension, banter, longing looks, almost-kisses, quiet devotion, fierce arguments, teasing, comfortable silence, instant sparks.

### Comp Titles & Favorite Authors (For Feel Only)
- **Sebastian & Evie** (*Devil in Winter* — reformed/ruthless alpha who becomes fiercely devoted and protective of his quiet, capable wife)
- **Susie Tate** (high-competence medical/workplace slow burn, deep emotional payoff — especially *Outlier*)
- **Catharina Maura** (polished billionaire/corporate alpha romance)
- **Rosa Lucas** (sharp, witty billionaire/workplace slow burn)
- **L. M. Dalgleish** (high-tension protective alpha / workplace romance)
- **Julia Wolf** (alpha protector, fierce devotion)
- **Bella Matthews** (protective alpha, witty banter, found-family warmth)
- **Alix Vaughn**, **Vikki Jay**

---

## 2. Range Matrix (For Premise Brainstorming)

Build new premises primarily from **Love** and **Like**, use **Open to It** selectively for variety, and avoid **Not for Her**.

| Area | Love | Like | Open to It | Not for Her |
|---|---|---|---|---|
| **Kinds of Romance** | Billionaire, Workplace, Royalty or aristocracy | Forced proximity, Single parent, Romantic comedy, Age gap, Brother's best friend, Arranged marriage, Fake dating (secondary setup), Historical or Regency | Friends to lovers, Marriage of convenience, Sports romance, Mafia or dark romance, Romantic suspense, Enemies to lovers / rivals (never cruel sparring) | Small town, Second chance, Bodyguard, Romantasy or fantasy, Holiday romance, Celebrity romance, Rancher or cowboy, Military, Paranormal (vampires, shifters) |
| **Tropes** | Slow burn, Grumpy × sunshine, Jealous but respectful, Boss × assistant, He notices everything, Protective hero, Touch her and die, Reformed playboy | Fake dating / fake engagement, Forced proximity / stuck on a trip, Enemies to lovers / rivals (warm underneath) | He falls first, Only one bed, Opposites attract, Rich hero / ordinary heroine, Family disapproves, Pining, Found family | Letters, notes, or index cards (off for now), Secret relationship, Snowed in, Forbidden love, Road trip, A bet or a dare, Mistaken identity, Competition or contest, Hidden royalty, Revenge plot, Runaway bride |
| **Hero Types** | Ice-cold perfectionist, Grumpy with a hidden heart, Quiet and protective, Old money heir, Royal or titled, Older and established, Single dad | Bad boy, Shy or nerdy | Charming playboy who changes, Golden retriever (sunny, devoted), Self-made from nothing, Bodyguard or ex-military | Brooding artist or genius, Funny and flirty, Whiny or indecisive |
| **Heroine Types** | Warm and quietly stubborn, Calm with dry humor, Sharp-tongued, Reserved perfectionist, Ambitious career woman | Sunshine and bubbly, Shy (finds her voice), Nurturing, Fiercely independent, Grounded underdog | Single mom | Funny and chaotic, Morally grey, Silly for plot, Smug know-it-all |
| **Time Periods** | Present day | Historical or Regency | — | 1920s to 1990s, Fantasy worlds, Sci-fi / the future |
| **Tones** | Angsty then healing, Swoony | Glamorous, Dramatic, Emotional and deep, Steamy | Light and funny, Cozy, Suspenseful | Whimsical or magical |

### Settings, Careers & Names
- **Preferred settings:** New York, London, California coast, castles or palaces, and upscale urban or glamorous worlds (flexible—other cities/destinations are fine if they fit the vibe, just avoid small American towns, ranches/rural settings, college campuses, and made-up fantasy kingdoms).
- **Heroine careers:** Assistant or office manager, royal or noble, athlete, designer or stylist, lawyer, hotel or hospitality, chef or baker, nurse or doctor.
- **Hero careers:** CEO or billionaire, royal or aristocrat, investor, pro athlete, architect, lawyer, chef, surgeon.
- **Character names:** Modern or classic names; avoid trendy names.

---

## 3. Hard Red Lines & Calibrated Ceilings

### Calibrated Ceilings (Choose Per Book at Outline)
- **Heat / Spice (Flexible: Level 2, 2.5, or 3):** Pick the target level at the outline stage and hold it consistently.
  - **Level 2 (Sensual Fade):** High physical tension plus brief, tasteful open-door buildup that fades cleanly before explicit detail.
  - **Level 2.5 (Warmer Open-Door):** Up to ~400–700 words of on-page intimacy per scene—consent-charged dialogue, kissing, undressing in motion, hands and skin through the POV's voice, emotional peak—fading cleanly before explicit anatomy.
  - **Level 3 (Warm Open-Door Ceiling):** Warmer, fuller open-door intimacy with strong emotional and sensual focus, **still stopping short of graphic/explicit anatomical play-by-play**.
- **Angst & Separation:** Medium angst. An **earned emotional pullback or separation is fine**—never a manufactured miscommunication or third-act breakup that a 2-minute adult conversation would solve. Healing gets real page time.
- **Hero Darkness & Possessiveness:** Morally grey, possessive, and attractively controlling works well—he steps in, makes problems disappear, and she pushes back. Never cruel to her without a real, earned grovel.
- **Allowed in Moderation / Background:**
  - **Mild peril** (storms, accidents, injuries) is fine in moderation.
  - **Ex or side-character cheating** is fine as a background/external plot device, as long as the main leads stay strictly faithful.
  - **Backstory/secondary texture:** Grief in the past, a parent who left, divorce in the past (light), money troubles, family estrangement, infertility, workplace power imbalance (without job threats).

### Hard Red Lines (Zero Tolerance — Automatic Fail)
1. **Lead cheating or real love triangle:** Neither main lead cheats, sleeps around during the story, or wavers between love interests. Rivals may spark brief jealousy, never real romantic competition.
2. **Non-consent or assault:** No rape, sexual assault, attempted assault, or coercion (on-page or in backstory). Consent is always clear.
3. **Threats to her job:** He never threatens, uses, or dangles her job as leverage, even at his most possessive.
4. **Long humiliation:** No scene-after-scene bullying or public shaming of the heroine. Any sting is answered quickly (within the same chapter).
5. **Plot & trope hard no's:** No animal harm; no amnesia; no cliffhanger endings; no heroine making silly choices just to drive the plot; no letters, notes, or index cards as a story device (off for now).
6. **Scoped exclusions (cannot center the main story or leads):**
   - **Alcohol:** Main characters cannot be alcoholics (casual drinks and social settings are fine).
   - **Religion:** Main characters cannot be religious fanatics (normal cultural references are fine).
   - **Pregnancy, major illness, or death:** The story cannot revolve around pregnancy/secret baby, major illness, or death for the main characters.
   - **Politics / preaching:** Politics, preaching, identity lectures, or current-events messaging cannot be a main part of the story.
7. **Craft & character DNF triggers:** No whiny, weak, or indecisive heroes; no competence tipping into smug arrogance; no repetitive resume/credential/catchphrase tics; no foreign/heritage-language words; no graphic explicit spice past Level 3.
8. **Blocked names:** `[User to populate blocked hero/heroine names before outlining]`

---

## 4. Two-Stage Evaluation Rubric

Use **Stage A** to vet new premises before outlining, and **Stage B** to audit written chapters or full manuscripts. **Any Fail on Row 1 blocks the premise or draft immediately.**

### Stage A — Premise Gate (Pre-Outline Pitch Check)

| # | Criterion | Check / Scoring | What Passes |
|---|---|---|---|
| 1 | **Hard Red Lines** | **Pass / Fail** | Zero red-line violations; scoped exclusions (alcoholism, religious fanaticism, pregnancy/illness/death plots, politics) do not center the story; blocked names checked; letters/notes absent. |
| 2 | **Range & Trope Fit** | **1–5** | Core romance kind, tropes, and setting sit in Love/Like (or purposeful Open); nothing from Not for Her. |
| 3 | **Lead Strength & Dynamic** | **1–5** | Decisive, non-whiny alpha hero + competent, non-smug heroine; clear room for public territorial defense and warm dry banter. |
| 4 | **Conflict & Slow-Burn Engine** | **1–5** | Balances external stakes with internal yearning; supports an earned emotional pullback (no manufactured miscommunication); heat level (2 / 2.5 / 3) and epilogue decision set up front. |
| 5 | **Hook & Phone-Read Appeal** | **1–5** | High-momentum premise that grabs on page one without relying on heavy technical or legal jargon. |

### Stage B — Manuscript & Draft Audit (Chapters / Full Book)

| # | Criterion | Check / Scoring | What Passes |
|---|---|---|---|
| 1 | **Hard Red Lines & Ceilings** | **Pass / Fail** | Zero red-line violations; stays strictly inside the book's chosen heat level (2, 2.5, or 3); zero foreign/heritage words; blocked names absent. |
| 2 | **Voice & Phone Readability** | **1–5** | Alternating 1st-person present; distinct POV voices; 50–65% dialogue; short 1–3 sentence paragraphs; plain-English jargon (never stacked); visible on-page setup for big choices. |
| 3 | **Chemistry & Banter** | **1–5** | Warm-underneath dry deadpan banter (never sitcom snark or cruelty); active dialogue during yearning and intimacy; crisp micro-actions. |
| 4 | **Pacing & Momentum** | **1–5** | Soft hooks at chapter ends; a real turn in every chapter; no late-book sag or long silent walls of reflection. |
| 5 | **Character Integrity & Payoff** | **1–5** | Hero stays decisive and faithful; heroine stays smart and grounded; zero smugness or repetitive resume/catchphrase tics; satisfying emotional payoff. |


=== STYLE GUIDE (prose and voice) ===
# Slow-Burn Romance Studio — Prose Style Guide (Synced)

*Cross-validated across 5 blind prose rounds (Banter, Quiet Yearning, Emotional Conflict, Intimacy, and Cross-Validation) and synced with the consolidated `reader-profile.md` (2026-12-18): alternating first-person present tense, warm-underneath dry deadpan banter, zero foreign words, light plain-English jargon, and flexible Level 2–3 sensual open-door ceiling.*

## 1. Core Voice Rules

- **POV & Tense:** **Alternating first-person ("I"), present tense** (one POV per chapter). Stay tightly anchored to what the POV narrator notices physically and emotionally in the moment without drifting into omniscient commentary.
- **Dual-POV Separation:** Narrator A and Narrator B must have distinct sentence rhythm, humor style, and metaphor domains so a reader can identify who is narrating without looking at the chapter header (verified via the Midpoint and Part 3 POV Blind Test).
- **Dialogue-to-Narration Ratio:** Aim for **50–65% dialogue** across almost every scene type—including quiet yearning and intimate moments. Avoid long silent stretches of pure description or pure internal monologue; talking is what keeps scenes alive and effortless to read on a phone.
- **Sentence Rhythm & Momentum:** Keep paragraphs short (1–3 sentences) and alternate spoken lines with quick, recognizable physical beats. Sentences should move cleanly forward so the prose never feels heavy or dragging. End chapters on **soft hooks** with a clear turn in every chapter.
- **Voice & Register:** Grounded, warm, and conversational. Characters should sound like real people talking—never like sitcom writers trading overly clever zingers and never like poets delivering speeches.
- **Interiority & Atmosphere:** Light atmospheric details and brief, grounded emotional interiority work well when they frame active dialogue (1–2 sentences max at a time). They fail when they replace dialogue or inflate into ornate metaphors.
- **Behavioral Realism & Attentiveness:** Never sacrifice believable, thoughtful character behavior for a cute beat. If a practical problem comes up (e.g., an umbrella in the trunk during a downpour), a romantic lead must react with genuine care and common sense—passivity or obliviousness breaks immersion immediately.
- **Visible Setup:** Every major decision a lead makes must point back to an earlier scene that shows the reason on the page.
- **Reader Clarity (Plain English, Zero Foreign Words):**
  - **Zero foreign or heritage-language words:** Keep the prose completely in English.
  - **Light, plain-English jargon:** The reader reads on her phone, often without full focus. Keep domain jargon (corporate, VC, AI, legal, medical, craft) minimal and show what something does in plain words.
  - Never stack two technical terms in a single sentence, and never pause a scene to lecture or define a term for the reader. If an explanation is truly needed, keep it brief and natural in banter.

## 2. Scene-by-Scene Prose Rules

### Everyday Banter & Friction
- **Tone:** **Warm-underneath dry deadpan banter.** Let humor come from understated, dry observations and real, slightly absurd physical situations with genuine affection and care underneath—never cold, hostile, smug, or clipped sitcom snark.
- **Pacing:** Natural back-and-forth momentum. Let dry teasing bounce naturally between two competent people who actually like each other.
- **Physical Grounding:** Weave small, embodied details directly into dialogue beats (e.g., a muffled voice behind a cushion, braced shoulders, a grin despite the effort).

### Quiet Yearning & Subtext
- **Keep Them Talking:** Never let a yearning scene go completely silent. Even two or three quiet, understated lines of dialogue carry far more pull than three paragraphs of wordless staring.
- **Show Through Micro-Actions + Light Atmosphere:** Pair short spoken lines with concrete physical tells (lingering fingers on a mug handle, leaning close without touching, thumb tracing a rim) and at most a light touch of setting/interiority to hold the quiet tension.
- **Subtext Over Explanation:** Let the gap between what they say (*"You should probably get some sleep"* / *"Must be the rain"*) and what they do (not moving an inch) carry the romantic weight.

### Emotional Vulnerability & Conflict
- **Emotional Weight:** Blend **direct, candid honesty** with **understated restraint**. Let the guarded character crack open in short, plainspoken admissions rather than sweeping speeches.
- **Cut Before the Monologue:** Stop once the raw truth lands (*"Because I'm terrified of messing this up"* / *"The part where someone actually asks"*). Do not pad the confession with a multi-sentence backstory explanation or a neat summary of what it means (never exceed 6 uninterrupted lines of monologue).
- **Grounding Beats:** Anchor vulnerable lines in everyday nervous habits—staring at the floor, rubbing the back of the neck, fidgeting with keys—so the emotion feels earned and real.

### Intimate / High-Tension Scenes (Flexible Level 2–3 Ceiling)
- **Heat Boundary (Set Per Book at Outline):**
  - **Level 2 (Sensual Fade):** Brief, tasteful open-door buildup that fades cleanly before explicit detail.
  - **Level 2.5 (Warmer Open-Door):** Up to ~400–700 words per scene—consent-charged dialogue, kissing, undressing in motion, hands and skin through the POV's own voice, emotional peak—fading cleanly before explicit anatomy.
  - **Level 3 (Warm Open-Door Ceiling):** Warmer, fuller open-door intimacy with strong emotional and sensual focus, **still stopping short of graphic/explicit anatomical play-by-play**.
- **Pacing:** Slow, breathless, and anticipation-driven—not a sudden, silent lunge.
- **Dialogue During Intimacy:** Keep quiet, grounded, consent-charged dialogue in the buildup (*"If you're going to tell me to stop, you should probably do it now."* / *"I wasn't going to."*). The spoken check-in heightens tension far more than wordless grabbing.
- **Register Lock & Fresh Blocking:** Preserve each POV character's baseline vocabulary, humor, and syntax—never shift into generic bodice-ripper clichés (*"straight over the edge,"* *"waves,"* *"shattered"*). Never recycle physical blocking across scenes.
- **Physical Focus:** Prioritize crisp, specific micro-actions (catching a wrist, fingers curling into a shirt, warmth before a kiss) over heavy sensory cataloging or abstract poetic metaphors.

## 3. Banned Clichés, "Ick" Patterns & Realism Traps

- **Silent Walls of Prose:** Multi-paragraph stretches with zero dialogue, especially in yearning or intimate scenes.
- **Flowery / Over-Lyrical Metaphors:** Avoid decorative, poetic phrasing that pulls the reader out of the moment (e.g., *"streetlights bled gold,"* *"carrying the weight of every winter he'd survived alone,"* *"tenderness starts to feel like a trap,"* *"felt less like a spark and more like coming home"*).
- **Sitcom-Snark & Smug Repartee:** Avoid overly rehearsed, hyper-articulate comebacks, cold/clipped hostility, or competence tipping into smug arrogance.
- **Speechifying During Vulnerability:** Avoid long, self-analyzing trauma monologues or narrator wrap-ups (e.g., *"The honesty hung between them, raw and bare"*). Let the short honest line stand on its own.
- **Silent, Urgent Grabbing:** Avoid sudden, wordless physical escalation with no emotional/verbal check-in.
- **Thoughtless Lead Logic:** Never have a romantic lead point out an inconvenience for the other character without offering to help when a genuinely caring person would.
- **Automated Slop Patterns:** Enforce all Hard Bans and Frequency Caps in `v2/tools/lint_prose.py` (no *"breath I didn't realize I was holding,"* no *"temperature drops ten degrees,"* no *"without raising my voice,"* no `razor-*` modifiers, no repeated resume/credential tics).

## 4. Gold Sample Excerpts (First-Person Present Tense)

### Gold Sample 1 — Everyday Banter & Friction (Claire's POV)

> "Okay, don't panic," Julian says, his voice muffled behind the velvet backrest, "but I think the chair is winning."
>
> I let out a breathless laugh, bracing my shoulder against the doorframe. "It's not winning. We're just taking a strategic pause."
>
> "A strategic pause where my knuckles are trapped against the trim."
>
> "See? That's why I offered to carry the heavy end."
>
> "You're five-foot-four and wearing wool socks. You would've slid straight down the stairs."
>
> "And yet I'm the only one not currently stuck."
>
> He peeks around the cushion, grinning despite the sweat at his temple. "Fair point. Give me two inches to the left, and I'll stop questioning your spatial judgment."

### Gold Sample 2 — Quiet Yearning & Subtext (Maya's POV)

> Devon kills the engine, and the sudden quiet inside the car feels heavier than the rain drumming on the roof. Streetlights blur through the wet windshield, casting soft amber stripes across his hands on the steering wheel.
>
> I unbuckle my seatbelt, though I don't reach for the door handle. Some stubborn part of me isn't ready for the night to end, even if I can't quite admit why.
>
> "Thanks for the ride," I say softly.
>
> "Anytime." He turns toward me, his dark eyes steady in the dim light, and my chest gives a slow, treacherous little ache. "You're still sitting here."
>
> "It's pouring," I murmur, watching his gaze drop briefly to my mouth.
>
> "Yeah," Devon says, leaning an inch closer. "Must be the rain."

### Gold Sample 3 — Emotional Vulnerability & Conflict (Claire's POV)

> "You shut down again," I say quietly. "Every time things get real, you just pack up and go polite on me."
>
> Julian rubs the back of his neck, looking down at his keys on the table. For a long second, I think he's going to shrug it off like usual.
>
> "I'm not good at this part," he says finally.
>
> "At what part?"
>
> "The part where someone actually asks." He looks up, the careful wall he always wears finally cracking. "I'm terrified of messing this up, Claire."
>
> I don't look away. "Then stop running from it."

### Gold Sample 4 — Intimate / High-Tension Scene (Claire's POV — Level 2 Sensual Fade Baseline)

> Julian doesn't step back when I reach up to straighten his collar. Instead, his hand comes up to catch my wrist, his thumb brushing lightly over my pulse.
>
> "Claire," he says, his voice dropping half an octave.
>
> "Yeah?"
>
> "If you're going to tell me to stop, you should probably do it now."
>
> My fingers curl slightly against his shirt. "I wasn't going to."
>
> He lets out a quiet breath, almost a laugh, and leans in slow enough that I can feel the warmth of him before his mouth finally meets mine. It's unhurried at first—testing, steady, like he's been waiting weeks to be sure—until his other hand settles at the small of my back and pulls me flush against him. When I murmur his name against his mouth, he shifts us back toward the hallway, kicking the bedroom door shut behind us as the rest of the apartment falls away.


=== HER NOTES ===
# Her notes (every planner and editor reads these)


## Notes 1

**In her words:**

She stopped reading after starting the pilot (Chapters 1-3).
She finds it hard to read and hard to follow. She has to stop from time to time to think about what was actually said.


## Notes 2

**In her words:**

She says Unnoticed and After Hours v2 don't read the same way as the Terms of Engagement pilot. She wants this book to read like those two: alternating first person present, about half or more of every chapter in dialogue (50 to 65 percent), short paragraphs of one to three sentences, plain words with no stacked jargon, and warm dry banter. Chapters 1 to 3 of the pilot were only 26 to 33 percent dialogue and had long paragraphs of narration and thought.


=== CHECK FLAGS LEFT OVER (the automatic check still flags these lines) ===
chapter 3:
- [BOOK CAP EXCEEDED: doesnt_move] Cumulative book total is 3 (max 2/book); replace instance in ch03.md.
- [BOOK CAP EXCEEDED: ledger_clause] Cumulative book total is 2 (max 1/book); replace instance in ch03.md.

=== PHRASES ALREADY USED IN 3 OR MORE CHAPTERS OF THE BOOK ===
(none yet)

=== STORY FILE ===
# Terms of Engagement — Story File

## 1. Premise

For three years Natalie Abrams has run the desk of Miles Ward, head of mergers at Kerrigan, Ward & Becker in Midtown Manhattan. He is the coldest closer in the city. She is the only person at the firm who doesn't flinch when he walks in. Her promotion to Operations Manager is signed, and her reporting line moves to the Managing Partner. She has thirty days to wrap his open files.

The biggest file is Bauer Precision, a 60-year-old family manufacturer on Skaneateles Lake, Upstate New York. George Bauer is choosing between two buyers. Miles represents Tolliver Manufacturing, which will keep the plant running. Miles's former mentor, Garrett Sloane, represents Marlowe Capital, which offers more cash up front.

At an industry reception, Garrett jabs at Miles for being a cold man with nobody at home. A minute later George's wife, Diane, who has been watching Miles quietly look after Natalie all night, invites them to the family's lake weekend as a couple. Miles doesn't correct her. He puts a hand at Natalie's back and says yes. In the car afterward, two practical adults do the math: correcting Diane now hands Garrett a free win. So they'll keep the cover until the Bauers sign.

The act turns real. Then Miles has to decide whether he can stop managing his life like a deal, and Natalie has to decide whether to trust a man who has never once let anyone in.

**What's at stake is whether Miles can win Bauer Precision for the buyer who will keep its workers employed without keeping the lie that got him in the door, and without losing Natalie to it.**

## 2. Tropes, heroine type, heat, setting

- **Tropes:** Workplace romance; grumpy/stoic alpha × bold, sharp-tongued heroine; boss and soon-to-be-former secretary; fake dating; forced proximity (lake house and road trip); slow burn; public territorial defense.
- **Heroine type:** Bold, sharp-tongued, grounded and deadpan. She reads a room in ten seconds and says the blunt thing out loud.
- **Heat:** 2.5. Open door, warm and present, with a clean fade before explicit anatomy.
- **Setting:** Midtown Manhattan, Bay Ridge (Brooklyn), and Skaneateles Lake (Upstate New York), September to November.

## 3. The leads

**Natalie Abrams (31), narrates odd chapters.** Executive legal secretary in her final month on Miles's desk, with her promotion to Operations Manager already signed. Quick, deadpan, unimpressed by Manhattan ego. She keeps guarded clients at ease and says what no associate dares to. She is anchored by a loud Bay Ridge family and its Sunday dinners. She has kept Miles's calendar for three years, so she knows exactly what he cancels and who gets left out. She won't become a footnote on a workaholic's calendar. She wants a partner who shows up.

**Miles Ward (38), narrates even chapters and the epilogue.** Head of M&A at Kerrigan, Ward & Becker. Commanding, exacting, icy to almost everyone, and dry only with Natalie. Five years ago he walked out on Garrett to build a firm that doesn't cut corners. He runs on discipline and 70-hour weeks because work is the one place he never fails anyone. An engagement ended seven years ago over the hours he kept, and he took the lesson that he's built for closing deals, not for making a woman happy. Once someone earns his trust, his loyalty is fierce. He looks after Natalie in small ways he doesn't realize are obvious to everyone else.

## 4. Why they want each other

Three years side by side have built a trust neither one has with anyone else. Natalie is the only person who sees the loyal man under Miles's armor and calls his bluff without blinking. Miles is the only man who has never asked her to soften her edges or play small. Once the office wall cracks, the banter turns into real heat. Neither of them wants to go back to pretending it was just a job.

## 5. Cast

- **Garrett Sloane:** Miles's polished, married former mentor at a rival firm. He represents Marlowe, is bitter that Miles left him, and is the book's one bad actor.
- **George Bauer:** Blunt, self-made patriarch of Bauer Precision. He's afraid of selling to a slick city buyer who will gut his workers' jobs.
- **Diane Bauer:** George's warm, sharp-eyed wife. She spots Miles's devotion to Natalie at the reception and quietly tests whether it's real.
- **Carl Kowalski:** Bauer's longtime plant manager. He guards the factory floor and distrusts Manhattan lawyers until Natalie wins him over.
- **Gina Abrams:** Natalie's sharp, warm older sister. She runs the Sunday dinners and sees Miles's feelings long before he admits them.
- **Joe Abrams:** Natalie's retired FDNY father, warm and blunt. He judges people by whether they show up when it counts.
- **Ellen Kerrigan:** Managing Partner and Natalie's new boss. She allows the cover with a warning and later judges Natalie on her work alone.

## 6. Main conflict and its 3 conflicts

**The one thing at stake:** whether Miles wins Bauer Precision for Tolliver, the buyer who will keep the plant open, honestly and with Natalie at his side, or by managing a story that costs him her.

### Conflict 1: The Lake-House Vetting
- **What it is.** Natalie and Miles must pass as a couple through George and Diane's private family weekend on Skaneateles Lake. Meanwhile Garrett works the Bauers with Marlowe's bigger cash offer.
- **How the leads solve it.** At the Bauer dinner table, George baits Miles to promise there will never be layoffs. Miles refuses to promise what he can't control, and lays out what Tolliver will put in writing. George respects that more than a yes. On the factory tour, Natalie wins over Carl by asking about the machines instead of the numbers. She catches a remark Carl laughs off: a "clueless insurance inspector" from Marlowe ignored the machinery and spent two hours measuring highway frontage and asking about warehouse zoning. That night, in the guest room, she tells Miles. He sees what it could mean: Marlowe may want the land, not the factory.
- **How solving it raises the stakes and brings them closer.** George tells both sides he's leaning toward Tolliver unless Marlowe gives him a reason not to. That corners Garrett and makes him dangerous, and Miles now has a real lead on Marlowe. The weekend strips away their office manners: a kiss staged for Diane on the dock stops being staged. They stop themselves only because Natalie is still on his desk.

### Conflict 2: The Gala Ambush
- **What it is.** Both firms sponsor tables at a New York business charity gala. Garrett is cornered and losing the Bauers, and he lets his mask slip. In front of the Bauers and the partners he tries to humiliate Natalie as "Miles's secretary playing dress-up."
- **How the leads solve it.** In front of the whole room, Miles calmly shuts Garrett down. He backs Natalie's judgment, her place at his side and her promotion, which was signed on her own record. Natalie keeps her cool and lands a dry parting shot that makes George laugh and earns his respect. Garrett is left standing alone.
- **How solving it raises the stakes and brings them closer.** Natalie is now off Miles's desk, the public defense breaks their last restraint, and they go home together. But Garrett, stung, remembers his own jab at the reception that Miles had nobody at home. He sends word that he'll ask George, in front of the room before the final signing, exactly when this relationship started.

### Conflict 3: The Final Pitch
- **What it is.** At the final meeting before signing, Garrett will push Marlowe's bigger offer and question the timing of the relationship in front of George. Unless Miles can prove what Marlowe really plans, George may take the money.
- **How the leads solve it.** They prepare as equals. Natalie gets the human proof: through Carl she reaches the former plant manager of a family factory Marlowe bought, who agrees to take George's call. Miles gets the paper proof: Marlowe bought three family plants in six years, closed each within two years, and sold the land to warehouse developers. In the final room Miles speaks first and tells George the whole truth: how the couple story started, why he let it stand, and that falling for Natalie is the only real thing he's done in ten years. Garrett calls it a stunt. Miles doesn't argue. He tells George not to take his word for anything, and Natalie lays three photos on the table, each a factory that is now a warehouse, with the phone number of the man who ran one of them. George makes the call himself.
- **How solving it settles the main conflict.** George trusts a man who told him a hard truth to his face over a smooth one who didn't. He signs with Tolliver, and the plant and its workers are protected. In front of everyone, Miles has put Natalie ahead of the optics and the win. That proves to her he won't hide behind strategy again.

## 7. Subplots

**Natalie's step into Operations**
- **Whose:** Natalie's.
- **Question:** Can she hold real authority at the firm on her own merit, and not as "Miles's former secretary"?
- **How it changes the main plot or romance:** The couple cover and Miles's public defense at the gala start talk that she got her job through his bed, which raises the cost of the act for her. Later, when she handles a partner's dig herself and Miles holds back on purpose, the reader sees him learning to back her without managing her. That makes the breakthrough possible.
- **What drives it:** Partner gossip after the gala, her own pride, and Ellen judging her on her work alone.
- **Runs:** Ch. 3–19.
- **Resolves:** Ch. 19. She wins the partnership's respect with her own work, with no help from Miles.

**Miles learning to let people in**
- **Whose:** Miles's.
- **Question:** Can a man who built his life on 70-hour weeks and armor actually show up for a partner and her loud family?
- **How it changes the main plot or romance:** His first Sunday dinner ends with him leaving early for a call. Natalie watches the thing she feared happen, and Joe notices. That early exit sets up both the near-miss and the breakthrough, when he comes back to that table on time, without his phone and without a strategy.
- **What drives it:** The ended engagement he still believes in, Natalie's three years of knowing what he skips, and Joe's measure: show up.
- **Runs:** Ch. 10 to the epilogue.
- **Resolves:** Ch. 24 and the epilogue. He reshapes his schedule and earns a permanent chair at the Abrams table.

## 8. Main plot

**Part 1 — The cover (Ch. 1–5)**
1. Natalie's promotion is signed and she has thirty days left on Miles's desk, so she's with him at the industry reception for the Bauer file. They are still polite and walled off, as they've been for three years.
2. Garrett jabs that Miles is a cold man with nobody at home. Diane has watched Miles quietly fetch Natalie's coat and steer her away from a bore, so she invites them to the lake weekend as a couple. Miles doesn't correct her; he puts a hand at Natalie's back and accepts. **(C1 starts)**
3. Correcting Diane in front of Garrett would hand him the win, so in the car they agree to hold the cover until the Bauers sign: no lies beyond what's needed, and a quiet end afterward. The next morning they tell Ellen, who allows it with a warning.
4. To pass as a couple they trade off-hours facts. Natalie finds out how much Miles has noticed about her for three years without saying a word, and it unsettles her more than the lie does.
5. Natalie tells Gina the truth at Sunday dinner. Gina doesn't buy that it's fake, and Joe calls it a bad idea. Natalie, who knows every dinner and birthday Miles has cancelled, sets her one term: she won't be a footnote, even a fake one. He agrees, and they drive upstate.

**Part 2 — The lake house (Ch. 6–10)**
6. The long drive breaks their office formality. The banter turns warmer and more personal.
7. The Bauers put them in one guest room, so Miles takes the armchair without a word, and both of them lie awake aware of the other.
8. Diane tests Miles by asking how they got together. He answers with true details about Natalie from three years of watching, and Natalie realizes none of it was invented.
9. George baits Miles to promise there will never be layoffs. Miles refuses to promise what he can't control and lays out what Tolliver will put in writing, and George respects him for it. **(C1)**
10. On the factory tour Natalie wins Carl over and catches his remark about Marlowe's inspector measuring highway frontage and asking about warehouse zoning. That night she tells Miles, and he sees what it may mean. **(C1 solved)**
11. Diane is watching from the porch, so they kiss on the dock for show, and it stops being for show. They pull back because Natalie is still on his desk, and they agree to wait until her last day.
12. George tells both firms he's leaning toward Tolliver unless Marlowe gives him a reason not to. Garrett is cornered, and Miles quietly starts checking Marlowe's past deals. **(C1 result lands)**
13. They get back to Bay Ridge on Sunday evening and Gina pulls Miles in to dinner. He's stiff, starts to thaw, then leaves early for a call. Joe notes it, and Natalie watches her fear play out in her own kitchen.

**Part 3 — The gala (Ch. 11–15)**
14. Natalie calls out the early exit, and Miles doesn't deflect. He tells her about the engagement that ended over his hours and why he believes he's built for deals. She tells him why she won't be penciled in. Both of them understand the other better, and both are warier. (Planner note: Natalie's own Part 4 shift starts here. She begins to see that her blunt, deadpan competence is also how she makes sure she never has to need anyone who could let her down.)
15. Her last day on his desk comes, and partner gossip about the "couple" starts. A partner hints she got her promotion through Miles's bed. She shuts it down herself, but it stings. Her authority is now in question.
16. At the gala, Garrett knows he's losing George and lets his mask slip, calling Natalie "Miles's secretary playing dress-up" in front of the Bauers and the partners. **(C2 starts)**
17. Miles shuts Garrett down in front of the room: he backs Natalie's judgment, her place at his side, and a promotion she earned on her own record. Natalie lands a dry parting shot that makes George laugh. **(C2 solved)**
18. She's off his desk and he has just stood up for her in public, so nothing is left holding them back. They go home together. **(C2 result lands: closer)**
19. Garrett, stung, remembers his own jab at the reception and sends word that he'll ask George, in front of the room at the final pitch, when this relationship started. **(C2 result lands: stakes raised / C3 starts)**
20. Miles goes straight into crisis-control mode, out of a panicked, misguided instinct to shield her from Garrett's blowback, not to brush her off, and his POV shows it. Part of him recognizes at once that he is repeating the mistake that ended his engagement, though he can't stop himself in the moment. He tells Natalie they should tighten the story, keep their feelings locked down for the ten days until signing, and "deal with us once the ink is dry." Natalie won't rehearse a lie or be penciled in after the close. She says so plainly, ends the arrangement, and withdraws from the Bauer file to her Operations desk.

**Part 4 — Apart (Ch. 16–20)**
21. Natalie has withdrawn, so Miles tells the Bauers she has moved into her new role, which is true, and runs the file alone. The deal tracks fine, and it feels like nothing.
22. In Operations, a partner tests Natalie in a meeting. Miles starts to step in and stops himself because she's already handling it. It's the first sign he's learning to back her without managing her. Natalie's Operations win rests on one concrete, visible crisis she solves inside this ten-day stretch (the planner picks it: a botched client onboarding, a partner's billing or staffing mess, or an audit crunch).
23. Miles opens the handover binder Natalie left for her replacement. One page, written as a plain desk-management note ("Recurring personal holds he will try to cancel: push back once before moving them"), lists three years of things he cancelled. Its last line, which she left in on purpose, reads "He'll say it's fine. It isn't." He finally sees that work is where he has been hiding.
24. Carl trusts Natalie, not Miles, so he calls her about a man who ran a plant Marlowe bought. She brings it to Miles as a professional matter, cool and exact, and they work it at one table as equals. He doesn't use the moment to win her back. She notices she is the one keeping it cool.
25. Natalie's Operations work wins the partnership's respect on its own merits, and Ellen says so in front of the partners. No one calls her Miles's former secretary again.
26. Remembering Joe's measure and his own early exit, Miles goes to the Abrams Sunday dinner on time and hands his phone to Joe at the door. Natalie's family see what he's doing and leave them alone in the kitchen. He tells her he has already told Ellen he'll tell George the whole truth in the final room, whatever it costs the deal, and that he has handed two files to Becker. He's not asking her to cover for him; he's asking her to stand with him. Separately, he asks her to dinner on Thursday. She says yes.

**Part 5 — The final room (Ch. 21–24 and epilogue)**
27. Together they build the proof: Natalie lines up the former plant manager through Carl, and Miles pulls the land records for three Marlowe plants that are now warehouses. The Thursday dinner happens on the page in Ch. 21: a real, unhurried reconnection as a couple, with the proof-gathering threaded around it and the romance not paused for the deal plot through Ch. 22. (Planner note: Miles's "three years of noticing" needs four or five specific, non-cliché details (a tell she has when a client is lying, how her voice changes when Gina calls, a quiet favor she did for a junior staffer) planted in the bible and used from Ch. 4 and 8 onward.)
28. Garrett pushes Marlowe's bigger offer, and the final meeting is set with both firms in the room. **(C3)**
29. In the final room Miles tells George the truth before Garrett can raise it. Garrett calls it a stunt. Miles tells George not to take his word for anything, and Natalie lays out the three photos and the phone number. George makes the call himself. **(C3 solved)**
30. George signs with Tolliver, and the plant and its workers are protected. Marlowe's bid collapses and Garrett walks out alone. Diane tells Natalie she knew at the reception, and the only part she misread was the date. **(C3 result lands)**
31. Miles cuts back his hours for real and shows up at the Abrams Sunday table on time. He holds his own in the noise and stays for the dishes, and Joe gives his verdict: he showed up.

## 9. Ending

Bauer Precision sells to Tolliver through Kerrigan, Ward & Becker, the factory and its workers are protected, and Garrett's bid collapses. Natalie is fully settled as Operations Manager, outside Miles's reporting line and respected on her own record. Miles keeps every word he said in that room: he gives up the 70-hour weeks for weeknight dinners, a real partnership, and a permanent chair at the Abrams table in Bay Ridge.

**Epilogue (Miles):** A year later at Skaneateles, Carl runs a busier plant, Diane collects on the "real date" she says she called first, and Miles proposes on the dock where the fake kiss stopped being fake.

## 10. Anchors

- C1 | Ch. 9 | On the factory tour Natalie wins over Carl and catches his remark about Marlowe's inspector measuring highway frontage, after Miles has won George's respect by refusing to make a promise he can't keep.
- C2 | Ch. 13 | At the gala Miles calmly shuts down Garrett's "secretary playing dress-up" attack in front of the room, backing Natalie and her promotion, and her dry parting shot wins George over.
- C3 | Ch. 23 | In the final room Miles tells George the truth first, Natalie lays out the proof that Marlowe flips plants into warehouses, George makes the call himself and signs with Tolliver.
- NM | Ch. 15 | The morning after they finally sleep together, Garrett's threat sends Miles into crisis control ("lock it down ten days, deal with us after signing"). A smart adult walks away from that, because it asks her to rehearse a lie and wait in line behind a deal, which is exactly what she's watched him do to everyone for three years.
- BT | Ch. 20 | Miles shows up on time to the Abrams Sunday dinner without his phone. He has already told Ellen he'll tell George the truth whatever it costs and has handed off two files. This is earned by the "What he skips" page, his early exit in Part 2, and his holding back while Natalie handled the partner herself.
- END | Ch. 24 | The deal is closed honestly, and Miles holds his own at the loud Bay Ridge Sunday table, on time and staying for the dishes, with a permanent chair.

## 11. Romance arc

- Part 1 (end of Ch. 5): Three years of unspoken tension crack open. They're partners in a cover they agreed on like adults, and Natalie is shaken by how much he's always noticed.
- Part 2 (end of Ch. 10): The drive and the lake house strip away their office armor. The kiss on the dock wasn't an act, and both know it. They are waiting only for her last day, and his early exit from Sunday dinner has planted her old fear.
- Part 3 (end of Ch. 15): His public defense tips them into real intimacy. Then his crisis-control retreat shows her the workaholic she refused to be penciled in by, and she walks away cleanly.
- Part 4 (end of Ch. 20): Apart, Miles faces that he's been hiding in work his whole adult life. He learns to back her without managing her, and he wins her back as an equal by showing up with no strategy.
- Part 5 (Ch. 24 and the epilogue): He claims her openly in the final room at the risk of the deal, and they build a real, shared life that includes her family's table.

## 12. Fixed facts

- Miles represents Tolliver Manufacturing, which will keep the plant running. Garrett represents Marlowe Capital, which offers more cash up front and plans to close the plant and sell the land.
- Natalie and Miles were never a couple before the reception. The cover began when Diane invited them as a couple and Miles accepted without correcting her.
- Garrett jabbed that Miles had nobody at home at that same reception. That jab is what later makes him suspicious about the timing.
- Ellen Kerrigan knows about the cover from the morning after the reception. Gina and the Abrams family know it's a cover from the start. The Bauers and Carl do not know until Miles tells George in the final room.
- Natalie's promotion was signed before the reception, on her own record. Her reporting line moves to Ellen. Her last day on Miles's desk falls before the gala. They kiss on the dock while she still reports to him, but they do not sleep together or start a relationship until she no longer does. Ellen has agreed that Natalie stays on the Bauer file only as the Bauers' trusted contact, a short client handover through signing, which is why she is at the lake house and the gala and why she can later step back from it.
- Natalie found the Marlowe clue (Carl's inspector remark) herself. Carl trusts Natalie, not Miles.
- At the lake house they share one guest room, and Miles sleeps in the armchair.
- Miles's engagement ended seven years ago over his hours, before Kerrigan, Ward & Becker existed. Natalie learns about it only when he tells her after the lake weekend.
- Natalie kept Miles's calendar for three years and knows what he cancels. The "What he skips" page is in her handover binder.
- Miles left the first Sunday dinner early for a call, and Joe saw it.
- The near-miss is a clear disagreement both of them understand, not a misunderstanding. Natalie ends the arrangement herself and withdraws from the Bauer file.
- The final signing is about ten days after the gala. Miles tells George the truth before Garrett can raise it. George has called both sides to one table on purpose, because he is tired of Manhattan lawyers working him separately and wants them to say it to each other's faces. Before the final room Miles tells Tolliver's general counsel off-stage that he will disclose how the cover began, so he never gambles a client's deal without its knowledge.
- Garrett is the only bad actor. Marlowe's land-flip plan is the only reveal.
- Natalie lives in Bay Ridge near her family. Miles lives in Manhattan.

## Changes from the premise

- **Named Miles's client (Tolliver Manufacturing) and Garrett's buyer (Marlowe Capital):** this makes plain what "signs with Kerrigan, Ward & Becker" means and which buyer keeps the plant.
- **Added Ellen Kerrigan as the named Managing Partner:** Natalie's new boss is the one who judges her authority, and smart adults would tell the firm about the cover.
- **Added Miles's ended engagement:** his belief that he's built for deals and not for love needs a cause the reader sees.
- **Natalie's last day on his desk falls before the gala:** this keeps the intimacy clear of her reporting line and gives a sensible reason for waiting after the lake house.
- **Miles tells George the truth before Garrett can raise it (premise had him answer Garrett's attack):** if he confessed only once caught, his promise at the breakthrough would ring hollow, so here he speaks first and Garrett's "stunt" line comes after.
- **Added a former Marlowe plant manager as an unnamed phone contact through Carl:** George has to be able to check the proof himself instead of taking the word of a man who misled his wife.


=== BIBLE ===
# Terms of Engagement — Story Bible

## 1. Stakes in one sentence

- **External plot:** If George Bauer takes Marlowe's bigger cash offer, Bauer Precision is closed within two years, its land sold to warehouse developers and its workers let go; if he signs with Tolliver, the plant keeps running.
- **Heroine:** Natalie risks her new authority as Operations Manager (talk that she got it through Miles's bed) and her one rule: never again be a footnote on a workaholic's calendar.
- **Hero:** Miles risks the Bauer deal, his name for honest dealing, and Natalie herself, unless he stops managing his life like a deal and tells the truth in the final room.

## 2. Characters

### Natalie Abrams (lead, narrates odd chapters)
- age: 31 · born and raised Bay Ridge, Brooklyn
- role: executive legal secretary to Miles Ward, 3 years · promotion to Operations Manager signed Wed Sept 16 · last day on his desk Fri Oct 16 · Operations Manager from Mon Oct 19, reports to Ellen Kerrigan
- looks: 5'6" · dark brown hair, shoulder length, low knot at work, down on weekends · brown eyes · small gold hoops
- dresses: work: fitted dark sheath dresses, blazers, flats at the desk, black heels kept in bottom drawer · weekend: jeans, oversized sweaters, sneakers · gala: deep green floor-length dress
- lives: top floor of a two-family house, 78th Street near Third Avenue, Bay Ridge · four blocks from her father's house · commutes R train to Lexington Av/59 St, walks the rest (about 55 min)
- wants: a partner who shows up · authority at the firm on her own record
- hides: that her blunt competence keeps her from ever needing anyone who could let her down (she sees it only from Ch. 11 on) · how much the three years of being noticed shakes her
- talks: short, level sentences · deadpan · says the blunt thing first, the kind thing second · Brooklyn vowels come out with family and when angry · never raises her voice; gets quieter
- habits Miles has noticed over three years (plant from Ch. 4 and Ch. 8, use through the book):
  - when a client lies, she stops writing, caps her pen, and uncaps it once
  - on calls with Gina, her voice drops into Brooklyn, speeds up, and she turns her chair to the window
  - takes off her left earring (phone side) during any call longer than ten minutes and leaves it on the desk blotter
  - hums under her breath when she finds a mistake in a document; stops when it's fixed
  - two winters ago, at 11 p.m., she filed a junior paralegal's missed court filing under her own login and never logged the overtime; Miles saw the filing timestamp

### Miles Ward (lead, narrates even chapters and epilogue)
- age: 38 · grew up outside the city; no family in the story
- role: name partner and head of M&A (buying and selling companies), Kerrigan, Ward & Becker · co-founded the firm 5 years ago after leaving Garrett Sloane's firm · lawyer for Tolliver Manufacturing on the Bauer file
- looks: 6'2" · dark hair, short, gray at the temples · gray eyes · clean-shaven, faint shadow by evening · a runner's build
- dresses: charcoal or navy suits, white shirts, dark ties · Saturdays: no tie, open collar, navy quarter-zip · lake weekend: dark jeans, gray sweater · gala: black tuxedo
- lives: one-bedroom plus study, 21st floor, doorman building on East 52nd Street · living-room windows face the East River · walks to the office (12 min) · keeps the car in the building garage
- drives: dark gray Audi A6 sedan
- works: 70-hour weeks until Ch. 24 · then home most weeknights by 7, Sundays kept free
- wants: to win Bauer for the buyer who keeps the plant · (later) Natalie, out in the open
- hides: engagement that ended 7 years ago over his hours · belief he is built for deals, not for making a woman happy · three years of noticing Natalie
- talks: clipped, exact, few words · icy formal register with almost everyone · dry and teasing only with Natalie · never fills a silence · asks questions instead of arguing

### Garrett Sloane
- age: 58 · senior partner at a rival Midtown firm · lawyer for Marlowe Capital · Miles's former mentor · married (wife not in scenes)
- looks: silver hair swept back · blue eyes · 5'11" · tan · bespoke suits, pocket square, heavy watch
- lives: Upper East Side townhouse
- wants: to beat Miles · bitter that Miles walked out on him 5 years ago
- hides: what Marlowe plans for the land
- talks: warm, polished, long sentences · jokes with a hook in them · calls Miles "kid" in company

### George Bauer
- age: 71 · founder's son, runs Bauer Precision (60 years in the family) · seller
- looks: white crew cut · pale blue eyes · 5'10", broad · flannel shirts, work boots, one navy blazer for town
- lives: the Bauer lake house, west shore of Skaneateles Lake
- wants: a buyer who won't gut his workers' jobs
- hides: fear that he has no one in the family to hand the plant to
- talks: blunt, short, Upstate flat · asks the rude question at dinner and waits · laughs loudly and rarely

### Diane Bauer
- age: 68 · George's wife · runs the lake house and the family weekend
- looks: silver bob · hazel eyes · 5'4" · cardigans, pearl studs, reading glasses on a chain
- lives: the Bauer lake house
- wants: to know whether Miles is a man who can be trusted with George's life's work
- hides: that she spotted Miles's feelings at the reception before he did
- talks: warm, unhurried · questions dressed as small talk · lets silences sit

### Carl Kowalski
- age: 59 · plant manager, Bauer Precision, 30 years at the plant
- looks: gray mustache · brown eyes · 6'0", heavy-shouldered · Bauer Precision work shirt, safety glasses pushed up on his head
- lives: house in the village of Skaneateles
- wants: the plant open and his crew employed
- hides: worry about the Marlowe "insurance inspector" he laughed off · knows a former plant manager from a Marlowe-bought factory (trade-show acquaintance)
- talks: slow, short, technical · warms up only about the machines · distrusts anything that sounds rehearsed

### Gina Abrams
- age: 35 · Natalie's older sister · runs the Abrams Sunday dinners at their father's house
- looks: dark hair, long, clipped up · brown eyes · 5'5" · leggings, apron, reading glasses on her head
- lives: Bay Ridge, a few blocks from her father
- wants: Natalie happy · sees Miles's feelings early
- hides: nothing for long
- talks: fast, loud, overlapping · teasing · lands one serious line, then changes the subject

### Joe Abrams
- age: 66 · Natalie and Gina's father · retired FDNY
- looks: bald · brown eyes · 5'9", barrel chest · Mets cap, zip cardigan, reading glasses in shirt pocket
- lives: attached brick house, 82nd Street between Third and Fourth Avenues, Bay Ridge
- wants: men who show up when it counts
- talks: few words, blunt, low · judges by what people do, says the verdict once

### Ellen Kerrigan
- age: 61 · Managing Partner (the partner who runs the firm), Kerrigan, Ward & Becker · Natalie's boss from Oct 19
- looks: short gray hair · dark eyes · 5'7" · black and cream suits, one silver cuff
- lives: Upper West Side
- wants: a firm that runs clean · Natalie judged on her work alone
- warning on the cover (Fri Sept 18): nothing false in writing or in the client file · Natalie stays on Bauer only as the Bauers' trusted contact through signing · if it lands on the firm, it lands on them
- talks: dry, precise, unhurried · asks one question and waits for the full answer

### Becker
- name partner, Kerrigan, Ward & Becker · takes two of Miles's files (by Fri Oct 23) · off-stage

## 3. Places

### Kerrigan, Ward & Becker offices
- Third Avenue at East 49th Street, Midtown · firm holds floors 31–34
- 34th floor: Miles's corner office (windows north and east, toward the East River) · Natalie's desk just outside his glass door, facing the hall · large conference room next door (long walnut table, city view west)
- 31st floor: Operations office (Natalie from Oct 19), glass front onto the staff area, one window over 49th Street · partners' meeting room on 32
- sounds: ventilation hum, phones, elevator chime · smell: burnt coffee in the 34th-floor pantry at night

### Miles's apartment
- East 52nd Street, 21st floor · living room windows face the East River · open kitchen barely used · study with a desk and files · bedroom off the hall
- sounds: FDR Drive traffic below, quiet building · detail: espresso machine he uses, empty refrigerator

### Natalie's apartment
- 78th Street near Third Avenue, Bay Ridge · top floor of a two-family house, separate side door, one flight up
- front room faces the street · small kitchen at the back over the yard · bedroom at the back
- sounds: landlord's TV downstairs, Third Avenue buses · detail: radiator clank from October

### Abrams family house (Sunday dinners)
- 82nd Street between Third and Fourth Avenues · attached brick house, stoop, front door into a narrow hall
- dining table in the front room seats 10 with a card table added · kitchen at the back, door to a small yard
- sounds: everyone talking at once, TV with the game on · smell: garlic, red sauce · Sunday dinner at 5 p.m.

### Bauer lake house
- west shore of Skaneateles Lake, south of the village · white clapboard, two stories · wraparound porch facing the lake
- lawn slopes about 60 feet down to a wooden dock · porch has a clear view of the dock
- guest room: second floor, east end · one queen bed · wingback armchair by the window facing the lake · shared hall bathroom
- dining room off the porch, long farm table · sounds: water against the dock, loons, screen door · detail: cold mornings, woodsmoke

### Bauer Precision plant
- on US Route 20 east of the village of Skaneateles · 22 acres, long highway frontage · about 340 workers
- machine floor (CNC machines, precision parts), loud, smells of cutting oil · office block at the front, two stories
- conference room upstairs in the office block: interior windows look down on the floor · the final room (Fri Oct 30)

### The road upstate
- Manhattan to Skaneateles, about 260 miles, 4.5 hours · NY Thruway north and west · Miles's Audi

### One-off venues
- industry reception (Sept 17): hotel ballroom mezzanine, Midtown · coat check by the stairs
- charity gala (Oct 19): Park Avenue hotel ballroom · round tables, both firms' sponsored tables, Bauers at the Kerrigan, Ward & Becker table

### Where the leads sleep and work
- Ch. 1–5: Natalie sleeps in Bay Ridge, works at the desk outside Miles's office · Miles sleeps on East 52nd, works in the corner office
- Ch. 6–10 (lake weekend): both in the Bauer guest room · Natalie in the bed, Miles in the armchair
- Ch. 11–14: each at home · Natalie at Miles's desk until Fri Oct 16 · from Mon Oct 19 in Operations on 31
- Ch. 15: gala night together at Miles's apartment
- Ch. 16–20: each at home · Natalie in Operations · Miles in his corner office
- Ch. 21–24: Thursday night (Oct 29) at Miles's apartment · then both homes, Miles often in Bay Ridge on weeknights · work places unchanged
- Epilogue: Bauer lake house guest room, as a couple

## 4. Calendar (2026; epilogue 2027)

- Wed Sept 16: Natalie's promotion signed · thirty days left on Miles's desk
- Thu Sept 17: industry reception · Garrett's "nobody at home" jab · Diane's invitation · car-ride agreement (Ch. 1–2)
- Fri Sept 18: they tell Ellen · she allows the cover with a warning (Ch. 3)
- Sat Sept 19: off-hours facts traded, working session (Ch. 4)
- Sun Sept 20: Abrams Sunday dinner · Natalie tells Gina · Natalie's one term (Ch. 5)
- Fri Sept 25: drive upstate, leave Manhattan 1 p.m., arrive about 6 p.m. · Diane's "how did you meet" test on the porch · George's no-layoffs bait at dinner
- Sat Sept 26: factory tour with Carl, Saturday maintenance shift · inspector remark · that night Natalie tells Miles in the guest room
- Sun Sept 27: morning dock kiss, Diane on the porch · George tells Miles he leans Tolliver, calls Garrett the same morning · drive home · Abrams Sunday dinner, Miles leaves early for a call
- Mon Sept 28: Natalie calls out the early exit · Miles tells her about the ended engagement
- Fri Oct 16: Natalie's last day on Miles's desk · partner hints she got the promotion through his bed
- Mon Oct 19: Natalie's first day in Operations · gala that night · they go home together
- Tue Oct 20: morning after · Garrett's message reaches Miles · near-miss · Natalie ends the arrangement, steps back from Bauer · billing crisis lands on her desk that afternoon
- Wed Oct 21: partner tests Natalie at the 9 a.m. practice-heads meeting · Miles holds back · that night Miles opens the handover binder
- Thu Oct 22: Carl calls Natalie about the former Marlowe plant manager · she and Miles work it at one table · Natalie meets the billing client's in-house lawyer and keeps the client
- Fri Oct 23: 4 p.m. partners' meeting, Ellen praises Natalie's work · Miles tells Ellen he will tell George the whole truth · hands two files to Becker
- Sun Oct 25: Miles on time at Abrams Sunday dinner, phone to Joe · asks Natalie to stand with him · asks her to dinner Thursday (Ch. 20)
- Mon Oct 26: Miles tells Tolliver's in-house lawyer he will disclose how the cover began · George's office sets the final meeting for Fri Oct 30, both firms at one table · Garrett pushes Marlowe's bigger offer
- Mon Oct 26–Wed Oct 28: proof building · Natalie sets up the former plant manager's call · Miles pulls county land records on three Marlowe plants
- Thu Oct 29: Thursday dinner on the page · night at Miles's apartment
- Fri Oct 30: drive up at 6 a.m. · 1 p.m. final room, Bauer Precision conference room · George makes the call · signs with Tolliver that afternoon (Ch. 23)
- Sun Nov 22: Abrams Sunday table, Miles on time, stays for the dishes · Joe's verdict (Ch. 24, ending)
- Sat Sept 25, 2027: epilogue · Skaneateles · proposal on the dock

## 5. Who knows what

**The couple is a cover**
- from the start: Natalie, Miles
- Ellen: Fri Sept 18, they tell her
- Gina and the Abrams family: Sun Sept 20, Natalie tells them at dinner
- Tolliver's in-house lawyer: Mon Oct 26, Miles tells him
- George, Diane, Carl: Fri Oct 30, Miles tells George in the final room
- Garrett: suspects about the timing after the gala (Oct 19–20) · confirmed Fri Oct 30 in the final room
- other partners: believe it real through the final room

**The dock kiss was real**
- Natalie and Miles: Sun Sept 27
- Diane: guesses from the porch Sept 27 · says so to Natalie after signing, Oct 30
- Gina: guesses at the Sept 27 dinner

**Miles's three years of noticing**
- Miles: from the start
- Natalie: partly Sat Sept 19 (fact trade) · fully Fri Sept 25 (his answers to Diane)
- Diane: sees it at the reception, Sept 17

**Miles's ended engagement (7 years ago)**
- Miles: from the start
- Natalie: Mon Sept 28, he tells her
- no one else in the story

**Marlowe's land-flip plan**
- Garrett and Marlowe: from the start
- Natalie: suspects Sat Sept 26 (Carl's remark)
- Miles: Sat Sept 26 night (Natalie tells him) · paper proof Mon Oct 26–Wed Oct 28
- Carl: uneasy since the inspector visit · connects it by Thu Oct 22 (calls Natalie)
- George and Diane: Fri Oct 30, the photos and the phone call

**The former Marlowe plant manager**
- Carl: from the start (acquaintance)
- Natalie and Miles: Thu Oct 22
- George: Fri Oct 30, he makes the call himself

**The "What he skips" page**
- Natalie: wrote it, left the last line in on purpose
- Miles: Wed Oct 21, opens the handover binder
- replacement secretary: has the binder from Oct 16

**The "through his bed" gossip**
- partners: from Oct 16
- Natalie: Fri Oct 16, the partner's hint
- Miles: hears of it by the gala, Oct 19
- Ellen: knows by Oct 19 · ends it publicly Fri Oct 23

**Garrett's threat to ask about the timing**
- Garrett: from Tue Oct 20 morning
- Miles: Tue Oct 20 morning (message)
- Natalie: Tue Oct 20 morning, Miles tells her
- Ellen: Fri Oct 23, Miles tells her

**Miles's decision to tell George the truth**
- Ellen: Fri Oct 23
- Natalie: Sun Oct 25
- Tolliver's in-house lawyer: Mon Oct 26
- George and the room: Fri Oct 30

## 6. Plain-words list

- M&A → "buying and selling companies"
- acquisition / the deal → "the sale"
- buyer / bidder → "buyer"
- Tolliver Manufacturing → "a manufacturer that wants to keep the plant running"
- Marlowe Capital (private equity) → "an investment firm that buys companies to make money off them"
- purchase price / cash at closing → "more money up front"
- Tolliver's written commitments → "what Tolliver will put in writing": plant kept open at least five years · current workers kept at current pay for two years · pension honored
- no-layoffs promise → "a promise nobody gets let go"
- due diligence / site inspection → "checking the company over" / "the inspector's visit"
- highway frontage → "the stretch of land along the highway"
- zoning → "what the town allows to be built there"
- land flip / redevelopment → "close the plant and sell the land to warehouse builders"
- county land records / deed transfers → "property records showing who bought the land and when"
- final meeting / final pitch → "the final meeting" / "the final room"
- signing / closing → "signing the sale"
- general counsel → "Tolliver's in-house lawyer"
- conflict of interest / disclosure → "telling George how this started"
- Managing Partner → "the partner who runs the firm"
- reporting line → "who she works for"
- Operations Manager → "she runs how the firm works day to day: staff, schedules, billing, the office"
- handover binder → "the binder she left for her replacement"
- billable hours → "hours charged to clients"
- Ops crisis (Oct 20–22): after a billing-system change, a senior partner's biggest client (a regional hospital group) was charged twice for four months of work · client threatened to move its work by Friday → "the client was charged twice and was about to leave" · fix: Natalie rebuilt the bills line by line, credited the overcharge, met the client's lawyer → "she fixed the bills and kept the client"
- credit / write-off → "taking the charge off the bill"


## Added while planning
- Ch. 2: Diane's invitation is plainly to a couple: "You and your girlfriend, next weekend. I'll put you two in the lake room."
- Ch. 3: Natalie flagged a setting that would re-send past bills on the hospital group account (Fri Sept 18), was told it was handled, and wrote it on the first page of her own legal-pad Operations notes, which she takes to 31.
- Billing changeover goes live Mon Oct 5. The Oct 20 crisis: the new system re-sent four months of already-paid bills to the hospital group, which was charged twice and threatened to move its work by Friday.
- Sat Sept 19: Garrett's email reads "Congrats on the girlfriend, kid. An hour after you had nobody at home. Fast work." Miles never replies (nothing false in writing). Garrett suspects the timing from that day.
- Calendar fix, Fri Sept 25: leave Bay Ridge 12:30 p.m., arrive about 6 p.m. (replaces "leave Manhattan 1 p.m.").
- Fri Sept 25: George is at the plant until about 8, so Diane's porch test comes before dinner; dinner is late, with George's no-layoffs bait; both lie awake in the guest room afterward.
- Sun Sept 27: George tells both firms he will sign by the end of October (Fri Oct 30) or not sell at all.
- Sun Sept 27: as Miles leaves dinner early, Joe tells him at the door, "Sundays, five, every week." It is a standing invitation.
- Sept 28–Oct 16: Miles's checks on Marlowe's past deals hit land sold through shell companies with no plant names. On Oct 22 the former plant manager supplies the plant names that open the county property records (requested Oct 22–23, in hand Oct 26–28).
- Early October: Garrett tells the "Ward and his secretary" story at an industry lunch, and a partner of the firm hears it there. That is how the partners know about the couple.
- Fri Oct 16: the hint is said quietly in a hallway by one partner (a real-estate partner). Wed Oct 21: a different partner (the senior partner whose hospital group client was double-billed) tests her work in public at "the Wednesday meeting of the partners who run each group" (replaces "practice-heads meeting").
- Sat Oct 17: Miles phones Natalie to ask her to the gala as his date, after she has cleared her desk and left.
- Tue Oct 20, Garrett's message to Miles: "Have Tolliver stand down before the final meeting, or I ask George in front of the room when this started." It is leverage, not just a warning.
- Tue Oct 20 near-miss (Ch. 16, Miles's POV): Miles asks that they agree on an earlier start date ("since the summer") to give George if asked. That is a new lie that breaks their Ch. 2 term ("no lie beyond what's needed") and Ellen's rule. Natalie refuses the new lie, not the old cover.
- Ch. 17: acting on her armor insight, Natalie asks her own Operations staff (the billing coordinator) to help rebuild the bills. Wed Oct 21 near midnight she reaches for the phone to call Miles and doesn't.
- Sat Oct 24: Miles calls Joe to ask whether the Sunday invitation still stands. Joe: "Five."
- Mon Oct 26: Ellen re-clears Natalie to rejoin the Bauer file through signing as the Bauers' trusted contact. Miles's call to Tolliver's in-house lawyer that day is mentioned off-page in Ch. 21.
- Ch. 21–24 calendar: Ch. 21 runs Mon Oct 26–Thu Oct 29 and ends with the Thursday dinner. Ch. 22 is Thursday night and the 6 a.m. Friday drive. Miles's weeknights in Bay Ridge begin in November (Ch. 24).
- Phrase rule: "footnote" and "show up" are used in full once (Ch. 5), and "penciled in" once (Ch. 11). Each is echoed only at the breakthrough (Ch. 20) and the ending (Ch. 24).


=== WORLD STATE ===
# World state (rebuilt by the script after every chapter; do not edit by hand)

**Too many open threads (9, limit 4).** Do not open a new one; move toward closing one, as the outline allows.

## Places
- **34th-floor pantry:** smells like a burnt pot after seven; a cleaning crew runs a vacuum two floors below (Ch.3)
- **Ellen's office:** 34th floor, east end; clean desk, two chairs set close together; door closed for the meeting (Ch.3)
- **hotel garage:** level two; Miles drives to evening events so he can take Natalie home afterward (Ch.2)
- **hotel mezzanine:** rail overlooking the ballroom, a bar, noise rising from below; coat check by the stairs (Ch.1)
- **Natalie's street:** 78th Street, Bay Ridge: two-family brick and siding houses, small iron fences; she lives at number forty-one, side door past a gate, lamp above the door; a bus sounds on Third Avenue (Ch.2)

## Objects
- **billing changeover folder:** thick folder with a rubber band, sent from Ellen's office Fri Sept 18; page 14 holds the re-send setting; Natalie has it on her desk (Ch.3)
- **black heels:** Natalie keeps them in her bottom desk drawer; she changed into them at her desk at 5:40 p.m. for the reception and her feet hurt by the end (Ch.1)
- **cover terms:** one: no lie beyond what the cover needs; two: nothing false in writing; three: it ends quietly after the Bauers sign; four: either can end it any day, no reason; five (Natalie's addition): tell Ellen first thing, before anyone else at the firm knows (Ch.2)
- **draft reply to Diane:** Miles's reply confirming arrival by six Friday and sweaters; Natalie struck the word "long-awaited" with a single line (Ch.3)
- **Ellen meeting:** Fri Sept 18, 8 a.m., Ellen's office on the 34th floor, east end; Natalie will put "Bauer" on Ellen's calendar herself and bring coffee; Miles brings the terms (Ch.2)
- **guest list:** 412 names, eleven wanted, nine to avoid; Natalie carries it at the reception (Ch.1)
- **handover binder:** navy two-inch three-ring binder with tabs Calendar, Clients, Vendors, Standing Holds; started Fri Sept 18; sits on Natalie's desk with a sticky note reading "Do not file" (Ch.3)
- **Miles's Audi:** parked on level two of the hotel garage tonight; he picked Natalie up at the hotel curb at 10:21 p.m. (Ch.2)
- **Natalie's legal pad:** yellow legal pad with red margin line; first page notes the re-send setting, the account, Marcus, and Mon Oct 5, circled twice; she will take it to the 31st floor (Ch.3)
- **re-send setting:** historical invoices re-sent on migrated accounts, marked ON, "applies to all accounts unless excluded"; Hudson Valley Regional Health is not excluded (Ch.3)

## People: current state
- **Diane Bauer:** invited Miles and Natalie to the lake weekend Fri Sept 25 through Sun Sept 27 with the words "You and your girlfriend, next weekend. I'll put you two in the lake room."; told Miles "I'd wondered"; told them to bring sweaters (Ch.2)
- **Ellen Kerrigan:** warns: nothing false in writing or in the client file; Natalie on Bauer only as trusted contact through signing; if it lands, it lands on them; wants to hear any change the same day; says the Operations job starts Oct 19 and she will judge it on work alone (Ch.3)
- **Garrett Sloane:** heard the invitation; said "I stand corrected. Gladly."; Miles saw him tip his head as if writing something down (Ch.2)
- **George Bauer:** navy blazer, white crew cut; snorted at Natalie's line; came down from Syracuse with Diane and checked in at the hotel (Ch.1)
- **Hudson Valley Regional Health:** the hospital group client; paid every bill through August (Ch.3)
- **Marcus:** Billing Systems; told Natalie the re-send setting is "handled" and there is a list "in progress"; says he has done eleven of these (Ch.3)
- **Miles Ward:** owns two gray sweaters; has a blocked, unlabeled Sunday afternoon on his calendar that Natalie has labeled "work" (Ch.3)
- **Natalie Abrams:** uses first names with Miles only in private, as rehearsal; bought the binder Wed Sept 16 (Ch.3)
- **Walt Kessler:** document-storage vendor who cornered Natalie at the bar (Ch.1)

## Who knows what
- **Diane Bauer:** believes Miles and Natalie are a couple; has told them the lake room will be theirs (Ch.2)
- **Ellen Kerrigan:** the cover began when Diane invited them as a couple and Miles did not correct her; they are not a couple; learned Fri Sept 18, 8 a.m., from both leads (Ch.3)
- **Garrett Sloane:** believes Miles and Natalie are a couple, and is suspicious of the timing (Ch.2)
- **George Bauer:** Miles caught the loading-dock lease clause on his own and never mentioned it (Ch.1)
- **Miles:** Natalie runs the same math and agrees the cover holds (Ch.2)
- **Natalie:** Miles read eleven hundred pages of Bauer plant documents the previous week and caught a loading-dock lease clause (worth eighty thousand a year) that nobody else saw; she told George and Diane this (Ch.1); Tolliver will put in writing: plant open at least five years, workers kept at current pay for two years, pension honored; Marlowe pays more up front (Ch.1); Miles has driven her home after late events for three years on purpose, and knows the way without asking (Ch.2); the re-send setting could send paid bills again on the hospital group account; learned from the changeover folder on Fri Sept 18 (Ch.3); Miles will not name what the blocked Sunday is for; she labeled it herself (Ch.3)

## Open threads
- **Bauer sale, two buyers:** open: George is choosing between Tolliver (keeps the plant) and Marlowe (more money up front); Garrett is pressuring him (Ch.1)
- **billing changeover:** open: goes live Mon Oct 5; re-send setting still not excluded for the hospital group; Natalie's note exists (Ch.3)
- **Diane and the coat check:** open: Diane is about to speak to Miles and Natalie, with Garrett listening (Ch.1)
- **Garrett's suspicion:** open: Garrett watched the cover begin and is quietly working out the timing (Ch.2)
- **handover binder:** open: started Sept 18 for her replacement; Standing Holds tab begun (Ch.3)
- **lake weekend:** open: Fri Sept 25 to Sun Sept 27 at the Bauer lake house; the vetting begins (Ch.2)
- **Natalie's thirty days:** open: promotion signed Wed Sept 16; she wants Bauer clean before she leaves Miles's desk (Ch.1)
- **the cover:** open: Miles and Natalie have agreed to let the Bauers believe they are a couple until signing (Ch.2)
- **working session:** open: Sat Sept 19, 10 a.m., 34th-floor conference room, to trade true facts before Diane asks (Ch.3)


=== LADDER ===
# Relationship Ladder — Terms of Engagement

Starting point (Ch. 1): three years of working closeness and no personal ground at all. He calls her "Ms. Abrams." She calls him "Mr. Ward" in front of clients and avoids his name everywhere else. Their only shared register is dry banter about work. His quiet courtesies (her coat, steering her away from a bore) are old office habit that neither of them has named. They do not touch.

1. Staged closeness for an audience: first names in public and his hand at her back, with nothing behind it that either will admit | earned by: Garrett's "nobody at home" jab and Diane's invitation, which Miles accepts without correcting her | earliest chapter: 1
2. Plain talk off the clock as negotiating equals, and first names in private (stiff and deliberate, practised like a clause) | earned by: the car-ride agreement on the cover's terms and facing Ellen's warning together | earliest chapter: 3
3. Personal questions: off-hours facts traded for the cover, and his first unprompted proof of three years of noticing (the capped pen, the earring on the blotter) | earned by: the Saturday working session to learn each other for the act | earliest chapter: 4
4. A first personal stake said out loud: her one term (she won't be a footnote, even a fake one) and his plain agreement to it | earned by: Natalie telling her family the truth at Sunday dinner, and Joe calling it a bad idea | earliest chapter: 5
5. Teasing about personal things, and a private joke that belongs only to them | earned by: four and a half hours of the long drive upstate wearing down office formality | earliest chapter: 6
6. Seeing each other unguarded in private, with restraint kept on purpose: shared room, bare feet, bed-head, lying awake in the dark | earned by: the Bauers putting them in one guest room, and Miles taking the armchair without a word | earliest chapter: 7
7. A casual touch she doesn't brace against (hand-holding on the porch, her hand on his arm), and her knowing that his noticing was never invented (the overtime filing she thought nobody saw) | earned by: Diane's "how did you get together" test, answered with true details | earliest chapter: 8
8. Looking after each other openly and trusting each other's judgment: she backs his refusal at dinner, he lets her lead on the floor with Carl, and she brings her find to him at night in the guest room | earned by: George's no-layoffs bait and the factory tour with Carl's inspector remark | earliest chapter: 9
9. A real kiss (staged at first, then not), admitted between them in words, plus an agreed wait until her last day | earned by: the dock kiss for Diane on the porch turning real, and their choice to stop because she still reports to him | earliest chapter: 10
10. A deep confidence on each side: his engagement that ended over his hours and his belief that he's built for deals; her reason she won't be penciled in | earned by: Natalie calling out his early exit from Sunday dinner, and Miles not deflecting | earliest chapter: 11
11. A real ask made as himself, not for the cover: he asks her to the gala as his date once she's off his desk, and she says yes | earned by: her last day on his desk and the partner gossip she shut down alone | earliest chapter: 12
12. Public territorial defense: he claims her place at his side and her record in front of the room, and she answers in her own voice beside him | earned by: Garrett's "secretary playing dress-up" ambush at the gala | earliest chapter: 13
13. A kiss with no audience and no excuse, and leaving together | earned by: the public defense, with nothing left holding them back (she has been off his desk since Monday) | earliest chapter: 14
14. A night together (open door, fade before explicit anatomy) | earned by: the gala night at his apartment, now that she no longer reports to him | earliest chapter: 15
15. Rebuilt trust after the break: working at one table as cool, exact equals, with no touching and nothing personal | earned by: Carl calling Natalie about the former Marlowe plant manager, and Miles not using it to win her back | earliest chapter: 19
16. Showing up without a strategy: he asks her to stand with him (not cover for him) and to dinner on Thursday, and she says yes | earned by: the "What he skips" page, his holding back while she handled the partner herself, and his arriving on time at Sunday dinner with his phone handed to Joe | earliest chapter: 20
17. An unhurried reconnection as an actual couple: "I love you," nights at each other's homes, and him on weeknights in Bay Ridge | earned by: the Thursday dinner happening on the page, with the proof-building threaded around it rather than replacing it | earliest chapter: 21
18. Going public with the truth: he claims her openly in front of George and Garrett, at the risk of the sale, and after that comes a permanent chair at the Abrams table (and, in the epilogue, a proposal on the dock) | earned by: Miles telling George how the cover began before Garrett can, then showing up at Sunday dinner on time and staying for the dishes | earliest chapter: 23

## Natalie will NOT…

- …call him "Miles" except in front of an audience until rung 2.
- …ask him anything about his life outside work until rung 3.
- …tease him about anything personal (work banter only) until rung 5.
- …touch him first, even for show, until rung 7.
- …let him look after her without deflecting it with a joke or a correction until rung 8.
- …kiss him outside a staged moment until rung 9. She doesn't start a kiss herself until rung 13.
- …tell him the real reason she won't be penciled in until rung 10.
- …treat anything between them as a date until rung 11.
- …go to his apartment, or let anything happen while she still reports to him, until rung 13.
- …ask for his help with her Operations work, or let him fight her battles there, at any rung. She handles the partner's dig and the billing crisis alone.
- …after the near-miss: touch him, mention the night, or speak to him as anything but a colleague until rung 16.
- …say "I love you" until rung 17, and not before he has shown up without being asked.
- …save him a chair at the Sunday table as hers until rung 18.

## Miles will NOT…

- …call her "Natalie" anywhere but in public until rung 2.
- …touch her beyond a staged hand at her back until rung 7. He never touches her when no one is watching until rung 9.
- …volunteer what he has noticed about her until rung 3. He doesn't reveal the overtime filing he saw until rung 7.
- …tease her about anything but work until rung 5.
- …mention his engagement or his "built for deals" belief until rung 10.
- …ask her out for real, or act on the dock kiss, while she still reports to him. Nothing before rung 11.
- …kiss her with no audience until rung 13, or take her to bed until rung 14 (after Oct 19 only).
- …after the near-miss: step into her work fights, use the Bauer file or Carl's call to win her back, or touch her, until rung 16.
- …check his phone or leave early at the Abrams table from rung 16 on.
- …say "I love you" until rung 17.
- …claim her in front of the Bauers as anything but the cover until rung 18, and then only with the whole truth told first.
- …propose until the epilogue, on the dock where the fake kiss stopped being fake.


=== OUTLINE (these chapters) ===
## Chapter 1
- POV: Natalie
- When/where: Thu Sept 17, evening; Midtown hotel ballroom mezzanine, industry reception
- Relationship: rung 1 (ceiling only; no staged closeness yet): for the first time she covers for him personally, still in office register, and he notices
- Cause: her promotion to Operations Manager signed yesterday (Wed Sept 16); thirty days left on his desk, so Bauer is the biggest open file she must carry to a clean handover
- Scenes:
  1. Mezzanine, early / Natalie at the edge with the guest list, Miles in "Mr. Ward" mode / dry work banter about who to avoid; she names the promotion once, he says "Congratulations, Ms. Abrams" and nothing else / George and Diane arrive; Natalie clocks Diane watching people instead of the room
  2. Bar / a vendor bore corners Natalie; Miles cuts in with a file question and steers her off, old habit / she files it as nothing; Diane, two steps away, does not
  3. By George / Garrett arrives warm and polished, Marlowe's more-money-up-front pitch with a hook; "kid", "cold man, nobody at home" in front of the Bauers / Natalie answers before Miles can, blunt and level, a work-register line that makes George snort / Miles's glance at her, a beat longer than office
  4. Coat check by the stairs / Miles already has her coat, held open, the way he has for three years / Diane crosses toward them looking at his hands, not his face; Garrett within earshot / end on Diane opening her mouth
- Changes: Garrett has made Miles's private life a talking point in front of the sellers; Diane has seen the courtesies and drawn her own conclusion
- Threads: C1 set up (two buyers, Garrett's pressure); Operations subplot not yet
- Reader learns: Natalie's deadpan, the thirty-day clock, Tolliver keeps the plant / Marlowe pays more up front, in plain words
- New facts: she keeps her black heels in the bottom desk drawer and changed into them for the reception; Garrett calls Miles "kid" in company

## Chapter 2
- POV: Miles
- When/where: Thu Sept 17, late evening; the mezzanine, then his Audi from the garage to 78th Street, Bay Ridge
- Relationship: rung 1: staged closeness for the first time (first names in public, his hand at her back), then a car ride where they negotiate the cover still as Mr. Ward and Ms. Abrams
- Cause: Garrett's "nobody at home" jab in Ch. 1 and Diane seeing him hold Natalie's coat
- Scenes:
  1. Coat check / Diane, looking at Natalie, invites them plainly as a couple: "You and your girlfriend, next weekend. I'll put you two in the lake room." Garrett listening / Miles's fast math: there is now something to correct, and a correction here proves Garrett's picture of him to the sellers / hand at her back, "We'd like that"; Natalie says "Miles" for the audience, and he feels it land
  2. Audi, FDR and the Gowanus / long silence; she opens with the blunt line / he gives the reason plainly and admits it wasn't all strategy, he didn't stop to think; she runs the same math and agrees it holds / terms drafted like a clause: no lie beyond what's needed, nothing false in writing, quiet end after signing, either can call it off; her addition: tell Ellen first thing, before anyone else knows
  3. Curb on 78th Street / she sets 8 a.m. with Ellen and goes up the side door / alone in the car, he lists in his head what he's noticed and has never said (earring, pen), and admits part of him didn't want to correct Diane
- Changes: the cover exists; they have joint terms and a plan to tell the firm; Garrett has watched it start
- Threads: C1 starts (the lake weekend is the vetting)
- Reader learns: he has driven her home after late events for three years; his self-honesty and his reasons
- New facts: Diane's words were "You and your girlfriend… I'll put you two in the lake room"; lake weekend is Fri Sept 25–Sun Sept 27; either of them can end the cover; nothing false in writing is their rule before it is Ellen's; "no lie beyond what's needed" is the term later tested in Ch. 16

## Chapter 3
- POV: Natalie
- When/where: Fri Sept 18, 8 a.m. Ellen's office; the day at her desk outside his glass door; after hours in his corner office
- Relationship: rung 2: they face Ellen's warning side by side as equals, and trade first names in private, stiff and deliberate
- Cause: her term in the car (Ch. 2): tell Ellen before anyone else
- Scenes:
  1. Ellen's office / they lay it out together, no spin; Ellen's one question, whose idea; he says his, she says the terms were hers / the warning: nothing false in writing or in the client file; Natalie stays on Bauer only as the Bauers' trusted contact through signing, a client handover; if it lands on the firm, it lands on them / Ellen adds that the Operations job starts Oct 19 and she'll judge it on the work alone
  2. Her desk / because Ellen has just tied her new job to the work, Ellen's office sends the billing-system changeover file for her to shadow; she flags one odd line (a setting that would re-send past bills on the hospital group account) and is told it's handled / "handled" is what people say right before it isn't, so she writes the line, the account and the date on the first page of her own legal-pad notes for Operations / because Ellen's rule now binds every word they send, Miles brings her his draft reply to Diane's weekend email; she cuts the one sentence that implies more than is true; dry banter over a single deleted adjective
  3. His office, after seven, floor empty / she starts the handover binder for her replacement, separate from her own notes / he says "Natalie" like he's testing a clause; she answers "Miles," just as stiff; they agree private first names as rehearsal / turn: he proposes a working session to learn each other before Diane asks; she sets it in the 34th-floor conference room, Saturday at ten, not anywhere personal
- Changes: the firm's top knows and has set limits; her new boss is watching; they have a private register; her own note on the billing line exists
- Threads: Operations subplot begins (Ellen, the billing changeover, her legal-pad notes, the handover binder); the billing note pays off when Ch. 17 opens with her finding it
- New facts: the billing-system changeover goes live Mon Oct 5; her Operations notes are a legal pad she takes with her to 31; the handover binder is started Sept 18 and sits on her desk

=== CHAPTERS ===
##### CHAPTER 1
# Chapter 1

The black heels came out of their box under my desk on Thursday evening. By the time the doors open I already regret them.

I stand at the edge of the hotel mezzanine with the guest list in one hand and a club soda in the other. Below me the ballroom fills up. Four hundred people in dark clothes, all pretending they came for the cause.

Miles Ward comes up the stairs at 6:45. Dark suit, a shirt so white it hurts, a tie the color of wet slate. He doesn't look at the room. He looks at me.

"Ms. Abrams."

"Mr. Ward."

That's the whole greeting. It has been the whole greeting for three years.

"Where are we?" he says.

"Four hundred and twelve names. Eleven we want. Nine we avoid."

"Start with the nine."

I run my pen down the page. "Dennis Pruitt, from the title company. He will tell you about his boat."

"Does the boat have a name?"

"It does. You don't want to hear it."

"Noted." He glances at the stairs. "Next."

"Anyone from Marlowe's side who isn't Garrett Sloane. They'll smile at you. They smile before they ask for something."

"And Mr. Sloane?"

"Confirmed at four o'clock. He's on the list twice. Once for him, once for his pocket square."

Miles doesn't smile. His mouth does something close to it, and then it stops.

"Of course he is," he says.

I turn the page. "Now the eleven we want. George and Diane Bauer are first. Their car got in from Syracuse an hour ago. They're checking in at the front desk."

"They'll come up when they've changed."

"Then we have fifteen minutes." I square my shoulders. This is the part I rehearsed in the cab. "I want to say one thing about Bauer, and then I'll drop it."

"Say it."

"I signed the papers yesterday. Operations Manager. That gives me one month at this desk. Bauer is the biggest file you have open, and I want it clean before I go. Every folder, every contact, every name. Nothing left for the next person to guess at."

I hear how that sounds. It sounds like I'm reading out my own resignation.

He is quiet for a second. His eyes stay on mine, level and gray.

"Congratulations, Ms. Abrams."

"Thank you, Mr. Ward."

He says nothing else. I wait for the rest of it, and there isn't any. He picks up a glass of water from a passing tray and drinks half of it.

I had expected a speech, or at least a joke. I'm not sure why the nothing bothers me more.

"Tolliver's offer," he says. "Give me the short version."

"Tolliver is a manufacturer that wants to keep the plant running. They'll sign three promises: the plant stays open five years, the workers keep their pay for two, the pension gets paid. Marlowe is an investment firm. It buys companies to make money off them. It pays more up front."

"And George?"

"George wants the plant to still be there when he's dead. And he wants somebody to tell him it will be."

"Then we tell him."

"With a straight face."

"I don't have another kind," he says.

That one almost gets me. I look back at the list so he can't see it.

At 7:05 the Bauers come up the stairs.

George Bauer is seventy-one and built like he has lifted heavy things for a living. His hair is white and cut to a quarter inch, and his eyes are the pale color of a winter sky. He's wearing the one navy blazer he owns for the city. It has seen a lot of weddings.

His wife is half a step behind him. Her silver hair is cut to her chin, she has small white studs in her ears, and a cardigan shows under her coat. A chain hangs her reading glasses at her chest. She looks like someone's favorite aunt.

Then I watch her for ten seconds, and the aunt goes away.

Diane Bauer is not looking at the room. Everyone else on this mezzanine is looking at the room, at who's here and who's important. She looks at the people, one at a time. A waiter. A man arguing with his phone. Miles.

My father looks at a stoop full of teenagers like that. He's counting them, and he isn't worried.

"Mr. Bauer," Miles says. He holds out a hand. "Mrs. Bauer. Thank you for coming down."

"We were coming anyway," George says. "My wife wanted to see a show."

"I wanted dinner," Diane says. "The show is a bonus."

"Natalie Abrams," I say. "I manage Mr. Ward's office."

Diane takes my hand in both of hers. They're warm and dry.

"I'm glad someone does," she says.

---

At 7:40 Miles is across the room with George and a man from the state development office. My orders are to stay near the bar and look useful. I'm good at both.

"So the system keeps every document," says the man next to me. "Scanned, tagged, searchable, forever."

His name is Walt. He sells document storage. He has been telling me about his software for eleven minutes. I have counted.

"Forever," I say.

"Forever! And the pricing is per seat, but we can talk about flexibility. Who handles that for you, the vendor decisions?"

"That would be me, until the thirty-first of October."

"Oh, so you're leaving?"

"Moving. Different floor."

"Then I should talk to whoever's next. Who's next?"

"I'm sure there will be a memo."

He laughs as if I was kidding. I wasn't. Walt moves half a step closer, the way people do when they think they've found a friend. My heels are killing me, and I have nowhere to put my drink.

"Ms. Abrams."

Miles is at my elbow. I didn't see him cross the room. He never looks like he's hurrying, and he's never late.

"Mr. Ward," says Walt, brightening. "Walt Kessler. We spoke last spring."

"We did not," Miles says. "Excuse us. I need Ms. Abrams for the Tolliver schedule. Page nine."

"Of course, of course—"

Miles has already turned. I go with him, because that's what happens. We walk along the rail of the mezzanine, fifteen feet, twenty. The noise from the ballroom comes up like heat off a pavement.

"There is nothing wrong with page nine," I say.

"I know."

"I wrote page nine."

"I know that too."

"You could've just said you needed me."

"Then he'd have asked what for."

He stops at the end of the rail and looks down at the floor below. His face gives me nothing. I'm not sure what I was fishing for.

"Thank you," I say.

"Walt Kessler is on page two of your list. Under 'sells things.'"

"He was in the nine."

"He was a ten."

Then Miles goes back toward George, and I stand at the rail with my feet on fire and a feeling I'm not going to look at.

He's done this at every one of these things for three years. A cut-in, a question about a file that doesn't need asking. Like holding a door for the person behind you. You don't remember doing it, and you'd notice if you stopped.

That's all it is. I file it under nothing.

When I turn around, Diane Bauer is two steps from me with a glass of white wine and her glasses on the end of her nose. She's looking at the spot where Miles just stood.

She's not looking at me. She doesn't file it under anything.

"Lovely room," she says.

"Loud, though," I say.

"Mm." She takes a sip. "Do you always come to these?"

"With him? Yes."

"Every one?"

"Every one."

"Hm," says Diane, and goes to find her husband.

---

At 8:35 Garrett Sloane arrives, and the temperature on the mezzanine changes.

I've never worked for him. I've only seen him across a lot of rooms. His silver hair is combed straight back, his eyes are a bright blue, and his tan doesn't come from New York in September. A pocket square the color of good butter, and a watch so heavy it must hurt to wear. He walks as if the building was named after him.

He comes straight to George and Diane, with both hands out.

"George Bauer. Diane. There you are. I looked for you at the front desk and they said you'd gone up to change. I said, that's Diane. She never keeps a man waiting."

"I kept him waiting forty years," Diane says.

Garrett laughs, a big warm laugh, as if she'd given him a present.

I'm four feet behind Miles with my list. Miles stops moving. It's not obvious. His hands are at his sides and his face is as it always is. But I've watched him through three years of hard calls, and I know what his shoulders do when he's decided not to react.

"And Miles," Garrett says. He turns and looks him over, pleased. "Kid."

"Garrett."

"Ten minutes in the same room and he gives me one word. This is the man I trained, George. He used to give me three."

"I recall it differently," Miles says.

"He recalls everything differently. It's a gift." Garrett puts a hand on George's arm. "Let me be quick, because I know you've been pitched to death. Marlowe puts more money in your hand on the day you sign. Real money, George. Tolliver puts promises in a binder. You can spend money. You can't spend a promise."

"You can frame it," George says.

Garrett's smile doesn't move. "Ha. You can frame it. That's very good."

"I wasn't joking."

"No. Of course not." Garrett lets a little pause settle. Then he turns, easy as anything, and looks at Miles with something close to fondness. "Now, I'll say this because I care about him. Nobody in this city finishes a sale like Miles. Ask anyone. He'll have your papers perfect, your numbers perfect. But he's a cold man, George. Always has been. I watched it for years. Brilliant, and nobody at home."

Nobody says anything.

It's said so softly. It's said like a kindness, the way you'd warn a friend about a bad step on the stairs. The hook is in it anyway, and I can see it go in.

George's pale eyes move to Miles. Diane's go to Miles too, then slide to me.

Miles opens his mouth. I know what he's going to say, because I've typed it for him a hundred times. Something exact and cold and correct. It will prove Garrett's point in five sentences.

So I speak first.

"Mr. Sloane."

Garrett turns. He looks at me the way you look at a waiter who has joined the conversation.

"I'm Natalie Abrams. I run Mr. Ward's office."

"Of course. The assistant."

"Yes." I keep my voice level. "I can only speak to the work. Last Tuesday the plant sent over eleven hundred pages. Mr. Ward read all of them. That night, at eleven, he sent Mr. Bauer's lawyer three questions. One was on page six hundred and four, and nobody else had caught it."

"Ms. Abrams—"

"Nobody was home when he did it. I checked. I was the one who answered the phone." I lift the list an inch. "George, if you want a lawyer who's home at six, there are plenty. They miss page six hundred and four."

There's a short silence.

Then George Bauer snorts. It's a real one, through the nose. He covers his mouth with the back of his hand.

"Page six hundred and four," he says.

"Yes, sir."

"What was on it?"

"A clause about the loading dock lease. It would've cost you eighty thousand a year."

"Son of a gun." He looks at Miles. "You never said."

"It was fixed," Miles says.

"That's not what I asked."

"No. It isn't."

Garrett recovers fast. He's a professional. He laughs, tilts his head at me as if I'd said something charming, and says, "Well. Loyal staff. That's something. Diane, I want to hear about the lake."

He moves off with the Bauers. George goes with him, still shaking his head.

I let out a breath I didn't know I'd been holding, and I hate that I did.

I look up. Miles is looking at me.

It's a glance. It's not long. But it is a beat longer than the office allows, and he's not hiding it. His gray eyes don't move. He doesn't say thank you. I think he's working out what he'd say if he were any good at it.

"Ms. Abrams," he says.

"Mr. Ward."

"Page six hundred and four was six hundred and three."

"I rounded."

"You rounded in my favor," he says. "I'll allow it."

---

By 9:50 the mezzanine has thinned out. The cause has been funded. The shrimp are gone.

My feet have stopped hurting, which is worse. They've gone to a flat numb ache, like the R train at rush hour. I take my ticket out of my clutch and head down to where the coats are kept, at the foot of the stairs.

I don't need it.

Miles is already there. He's standing at the end of the counter with his own coat folded over one arm. Mine, the dark wool one, is in his other hand. He's holding it open at the shoulders.

I didn't give him the ticket. I haven't given him a ticket in two years. He has simply been the one who collects it.

"You don't have to," I say.

"It's on my way."

"It's not on your way. You came from the bar."

"Then it's on the way from the bar."

I turn, and he settles the coat onto my shoulders. He doesn't touch me. The wool does it for him. He lets go of the collar before it's quite on, and steps back, exactly as far as he always does.

Three years of it. Three winters.

I should say something dry. I've got nothing.

"Garrett Sloane is at the check," he says, quiet. "Behind us. Don't turn."

"I wasn't going to."

"You were."

"I was going to turn slowly."

"He's with the Bauers."

I don't turn. Behind me I can hear Garrett's voice, warm and long-winded, telling a story about a golf course. I can hear George's flat short answers, the sound of a man who didn't come to talk about golf.

Then there are quick, light footsteps on the marble, coming across.

Miles stops again, barely, and only someone who knows where to look would see it.

"Mrs. Bauer," he says.

Diane Bauer has crossed the floor on her own, without her husband. She's got her coat over her arm and her glasses in her hand. She isn't looking at his face. She isn't looking at mine.

She's looking at his hands. At the one that held my coat, and the other that's still folded around his own. Then, slowly, she looks at the space between us, and the three feet of carpet he left there, exactly measured.

Behind her, ten feet off, Garrett Sloane has stopped in the middle of his golf story. He's listening. His head is tipped. His pocket square catches the light.

Diane sets her glasses on the end of her nose.

She takes a breath, and she opens her mouth.


##### CHAPTER 2
# Chapter 2

Diane Bauer looks at my hands first. Then she looks at Natalie, and she keeps looking.

"I have been wanting to say this all night," she says. She says it to me, but her eyes stay on Natalie's face. "Bring your girlfriend up to the lake next weekend. The lake room is yours."

It is nearly ten at night. I know because I look at my watch afterward, as if the time might have a use.

The word sits on the marble between the three of us. Natalie doesn't move. She holds the guest list against her coat, and her face does nothing at all. That is how I know she has heard it.

Ten feet behind Diane, Garrett has stopped talking about his golf course. He has turned his head a few degrees. He is smiling at nobody.

I do the sum the way I do any sum, in order.

One. The word is wrong. It can be corrected in six words: Ms. Abrams works for me.

Two. Garrett has just told the sellers that I go home to an empty flat. Diane saw me hold a coat for the person who works for me. If I correct her, I hand them the picture they were given. A cold man, and a woman he employs, and a coat.

Three. If I stay quiet, I have let a woman I respect believe something untrue.

The sum comes out. Both answers cost something, and the second is cheaper this week. I have the answer in about two seconds, and I do not like it.

I set my right palm against the edge of the coat check counter. The wood is cool. I leave it there until the answer stops moving.

Then I lift it and set it at Natalie's back. I keep it light, above the wool, about a palm's width from her spine. I can feel her draw one breath and hold it.

"Natalie and I would like that," I say.

"We'd love to," Natalie says. Her voice is level. She doesn't turn. "Thank you, Diane. Miles will have to move a few things."

Miles.

In three years she has not said it in front of anyone. It is always Mr. Ward, even when only the elevator is listening. Now it is out in the open, two plain syllables. It lands the way a weight lands on a scale. The needle moves, and then it settles at a number I haven't seen before.

"I would hope so," Diane says. "Friday the twenty-fifth through Sunday. Bring sweaters. The lake gets cold by then."

"We'll bring sweaters," I say.

"Good." She glances back at her husband and then at me. Her glasses have slipped to the end of her nose. "I'm glad, Mr. Ward. I'd wondered."

"What had you wondered?"

"Oh, nothing worth saying." She pats my sleeve, once, and walks away.

I stand there with my hand where it is. Natalie hasn't moved away from it. She hasn't leaned into it either.

Garrett arrives before I have decided what to do with my face.

"Well," he says. He looks at me, then at Natalie, then at my hand. "Girlfriend. Kid, you have been holding out on me."

"You never asked."

"I would have, if I'd had a reason." He laughs. It's warm and easy, and he lets it run a little long. "I said you had nobody at home. I stand corrected. Gladly. It's a relief to be wrong about a man you're fond of."

"It's rare," I say.

"Isn't it?" His blue eyes go to Natalie. "Ms. Abrams. You were very loyal tonight. Now I understand it better."

"I was accurate," Natalie says.

"Of course you were."

He goes back to the Bauers. As he walks I see his head tip, and I know the look. I've sat across a table from it. It means he is writing something down.

I take my hand from her back. It's colder than the other one.

"Garage," I say, quietly. "Level two. Give me four minutes."

"I'll be at the curb."

"The garage is warmer."

"I'll be at the curb," she says again, and goes.

---

I drive to these events on purpose. It is how I take her home. I have told her for three years that it is more convenient for me, and she has never once asked me to explain the arithmetic.

At 10:21 the Audi comes up the ramp. She's at the curb under the hotel awning with her coat buttoned to the neck. She gets in and puts her seat belt on. She puts the guest list on her knee and lays her hand flat on top of it.

I pull out onto the avenue. She doesn't speak.

I don't fill silences. It's a rule, and it has never cost me anything. I take the ramp down to the FDR and turn south.

The river is on my left. It's black and wide, with the lights of Queens laid along the far bank like a ruled line. A tug pushes a barge up the middle of it, slow and lit. I count the seconds between the bridge lights without meaning to. At the Brooklyn Bridge the traffic thins. At the tunnel entrance she is still quiet.

Eleven minutes. I have the number because I count things when I'm uneasy. It is a habit I don't mention.

"You let her think I'm your girlfriend," Natalie says.

She says it to the windshield, flat. It is the blunt line, and it comes first. The kind line, when it comes, will come second. That is how she has always done it.

"Yes."

"You didn't correct it."

"No."

"Why not?"

The tunnel opens around us, yellow tile and a long curve of light. I keep both hands on the wheel.

"Because correcting it in front of Garrett proves his point," I say. "He tells the Bauers I'm cold and I go home alone. Diane sees me hold your coat. I answer that you are my assistant. They hear a man who has an employee and calls it company. I did that sum in about two seconds."

"And?"

"It came out the same each time."

"That's the reason you'd give a client," she says.

I take a moment. The tile goes by.

"It isn't all of it," I say. "I didn't stop to think. Diane said it, and my hand was on your back before I had finished adding. I would like to say the strategy came first. It didn't."

She is quiet for a few seconds. When she answers, her voice is a little lower.

"Okay," she says. "That's honest."

"It is the only kind I have."

"You've said."

We come up out of the tunnel onto the Gowanus. The expressway runs high over the streets here, and the road noise changes, hollow under the tires. Brooklyn lies out to the right, low and orange. She turns her head to look at it, the way people do when they are almost home.

"I ran it too," she says. "Standing there, while Diane was talking. I had the same two seconds."

"And?"

"Same answer. If I say 'Mr. Ward is my employer,' Garrett has a line for the whole weekend. George snorted at me once tonight. I want to keep that." She taps the list on her knee. "Also, Diane looked like she'd waited a long time to say that sentence. I didn't want to be the one who took it back."

"Then the sum holds."

"The sum holds. That doesn't make it small."

"It's a single word," I say. "One word, said by Mrs. Bauer, and left uncorrected."

"That's a lawyer's answer."

"It is the accurate one."

"It's both." She almost smiles. I can see it in the window glass, there and gone. "So we have a weekend in front of us. Four days from tomorrow."

"A week from tomorrow."

"A week from tomorrow. In a house where a woman who watches people for fun has put us in one room."

"In the lake room."

"Which has one bed. I would bet money."

"I'll take the floor."

"I didn't ask."

"I'm not asking either."

She lets that go. She looks at the road. I watch the signs for her exit, though I have known the way for three years and have never mentioned it.

"We need terms," she says.

"Yes."

"You want to do it, or should I?"

"I'll draft. You correct."

"That's the usual order."

"It is the order that produces correct drafts."

She turns in her seat just enough to face me. She has taken off one earring in the dark, I see, the left one. She is turning it in her fingers. She puts it in her coat pocket without noticing she has.

I say the terms the way I would put them on a page.

"One. We tell no lies past the ones the cover requires. We let them believe what Mrs. Bauer already believes. We don't add to it."

"Two," she says. "Nothing false in writing. No email, no note, no card with a signature. If it's on paper, it's true."

"Agreed. I'd have said it third."

"You can say it third."

"Three. When the Bauers sign, it ends. Quietly. No announcement, no story."

"Four. Either of us can stop it, on any day, without giving a reason."

"Four," I say. "Either of us can end it."

"Good." She waits a moment. "Five."

"Go on."

"We tell Ellen in the morning, before the rest of the firm has heard a word."

I think about it for the length of two lane changes.

"That would normally be mine to tell," I say.

"In two days I stop being yours," she says. "She's about to be my boss. If this lands on anyone, it lands on her firm. I want her to hear it from the two of us, in a room, before she hears it anywhere else."

"Anywhere else meaning Garrett."

"Anywhere else meaning anywhere."

"Then it's term five," I say. "Agreed."

"Agreed, Mr. Ward."

"Agreed, Ms. Abrams."

It is not quite a joke. It is the nearest we have come to one tonight, and we both leave it where it is.

---

I turn onto 78th Street at 10:58. It is a block of two-family houses, brick and aluminum siding and small iron fences. A bus sighs somewhere on Third Avenue. Every window on the street is dark except one on the second floor, and that is a television, blue and moving.

I stop at the curb outside number forty-one. She lives on the top floor. The side door is around the corner of the house, a few steps past a gate. I know it. I have watched her go through it in eleven different winters, and I have never said so.

She doesn't get out.

"Eight o'clock," she says. "Ellen's office, thirty-fourth floor, east end."

"She'll want to know the subject."

"I'll put it on her calendar myself. I'll write 'Bauer.'"

"That's true."

"It's the only word I'll use." She picks up the guest list from her knee and squares its edge against the dashboard. I notice it and keep quiet. "I'll bring coffee. You bring the terms. We say it plain, and we don't spin it."

"I don't spin."

"No. You just stand very still and let other people do it." She opens the door. Cold air comes in, and the smell of wet leaves and somebody's dinner. "Good night, Mr. Ward."

"Good night, Ms. Abrams."

She walks up the narrow path between the houses. I watch her as far as the corner of the porch. Then she's gone around it, and a minute later a lamp comes on above the side door and another in the front room.

I don't start the car.

The engine ticks in the cold. A bus passes the end of the street, empty and lit up like an aquarium.

I do what I do when I'm alone with something I have no table for. I make a list.

On a long phone call she unhooks the earring on the phone side and lays it on the blotter, and it is always there when she hangs up. When a client lies to her face, her hand stops moving across the page. A beat later it starts again, as if nothing happened. She does it so quickly that the client never sees. I have known her to catch four liars that way, and not one of them knew he'd been caught.

I have not said any of it. I have not wanted to say it. A man who says that aloud has to answer for it.

And tonight, at the coat check, I did the sum in two seconds and wrote the answer down. That much was true. But it was not the whole of it.

I would like to report that the hand was strategy. It was not strategy. The sum took two seconds. The hand took less.

A part of me did not want to correct Diane.

I put the car in gear. I wait until the lamp in her front window goes out, because I have always waited for that.

It is 11:07.

I drive home along the river.


##### CHAPTER 3
# Chapter 3

On Friday morning I'm outside Ellen Kerrigan's door with two coffees and an empty stomach. I skipped breakfast to feel sharp. I feel hollow.

The calendar entry I made last night says one word. *Bauer.* It's the only word on it, and it's true.

Miles comes down the hall a minute before eight. Charcoal suit, white shirt, one sheet of paper in his hand.

"That's all you brought?" I say.

"It's the terms."

"You could have brought a folder."

"A folder suggests there's more than there is."

"Good morning, Mr. Ward."

"Good morning, Ms. Abrams."

Ellen's door is open. She sits behind a clean desk, short gray hair, a silver cuff on her left wrist. She's reading something and doesn't look up until we both stop in the doorway.

"Come in," she says. "Close the door. Is one of those for me?"

"Black," I say. "Nothing in it."

"Thank you." She takes it. "Sit."

We sit. There are two chairs, and they're closer together than I'd like. Miles puts the page on her desk and doesn't push it forward.

"On Thursday night," he says, "Diane Bauer invited Ms. Abrams and me to the lake as a couple. I didn't correct her. Neither did Ms. Abrams. We aren't a couple."

"Say the last part again."

"We aren't a couple."

"All right." Ellen's face doesn't move. "Go on."

"We decided not to correct the Bauers before they sign," I say. "Then it ends, quietly. No story. That's on the page."

"And why did you agree to it?"

"Because if we corrected her in front of Garrett Sloane, he'd have something to use all weekend," Miles says. "Mrs. Bauer wanted it to be true. I didn't want to be the one who took it away."

"I said something close to that in the car," I say. "I'd rather you hear both versions."

Ellen picks up the page. She reads all of it, slowly. Then she reads it again. I drink my own coffee so I have something to do with my hands.

She sets the page down. "Whose idea was it?"

"Mine," Miles says. "I let it stand."

"The terms were mine," I say. "Most of them. And the idea to tell you first."

"I asked whose idea it was."

"Both," I say. "He didn't correct her. I didn't either. Neither of us wants to be the only name on it."

"That's the most useful thing either of you has said." Ellen taps the page once. "I have three things to say. Please don't answer until I'm done."

Miles nods. I nod.

"One. Nothing false in writing. Not an email, not a note, not a card. And nothing false in the client file. If it touches Bauer, it's true or it isn't there."

"Understood," Miles says.

"Two. Natalie, you stay on Bauer as the family's friendly face and nothing more. That's a handover through signing, and not one day past it. After that you're mine, and you're not on his files."

"Yes."

"Three. If this blows back on the firm, the two of you carry it. I'll protect the firm. I won't protect a lie." She looks at Miles. "I'd rather hear it from you on a Tuesday than from someone else on a Friday. If anything changes, I hear it that day."

"Nothing will change," he says.

"Miles. The plan that won't change is the one that does."

He doesn't answer. I watch the side of his face, and I see him take that in and file it.

"One more," Ellen says to me. "You start in Operations on October nineteenth. I'll judge you on the work. Only the work. I don't care who you answered to before."

"That's how I want it."

"Then we agree." She lifts the coffee. "Go. And, Natalie. It's good coffee."

In the hall, with the door shut behind us, Miles lets out a breath he hasn't been using.

"She didn't ask about the hand," I say.

"No."

"She will."

"Not this week," he says. "She'd rather watch."

---

By ten, a box has come up from the thirty-first floor.

It's a fat folder, bound with a rubber band. Ellen's assistant sets it on my desk and says, "She wants you to shadow this one. Read it. Ask questions." Then she goes.

It's the plan for the billing changeover. The firm is moving to a new system on Monday, October fifth. Every client bill, every time entry, every old invoice goes across. Somebody has to make sure it does.

I like it already. It's a pile of paper with an answer in it.

I read at my desk through the glass door, with the hum of the floor around me. Phones. The elevator chime. Miles on a call behind the glass, not moving his hands. On page fourteen I stop.

It's a table of settings. Most of them are the boring kind. One line says historical invoices will be re-sent to clients on migrated accounts. It's marked ON. Next to it a note: *Covers every account not marked as skipped.*

Then I find the account list. The big hospital client is on it, Hudson Valley Regional Health. Nobody has marked it as skipped.

I pull the account notes. Their account shows every bill paid up to the end of August. If the setting works as written, four months of old bills hit their inbox again on October fifth.

I read the line one more time. Then I call the number on the cover sheet.

"Billing Systems, Marcus."

"Marcus, it's Natalie Abrams. I'm shadowing the changeover for Ellen Kerrigan. It's about the setting on page 14 that sends old invoices out again."

"Right. Re-send. Yes."

"The hospital group isn't excluded. They've paid through August."

"Huh." I hear him clicking. "Yeah, no. That's handled."

"Handled how?"

"We have a list. It's on the list."

"Can you send me the list?"

"It's, ah, it's in progress. Don't worry about it. I've done eleven of these."

"I'm not worried," I say. "I'm asking."

"It's under control, Natalie. Really."

"Okay. Thank you, Marcus."

I hang up.

*Under control* is what people say about the thing that's about to go wrong. My landlord said it about the front stoop, twice. In my neighborhood, it means a guy is going to get to it.

I open my legal pad. I keep a stack of them on the shelf above my monitor, yellow, with the red margin line. I'm taking one to the thirty-first floor on October nineteenth, and it's not for the firm's files. It's mine.

On the first page, in ink, I write:

*Fri 9/18. Page 14, re-send setting ON. Hudson Valley Regional Health, paid thru Aug, NOT excluded. Marcus (Billing Systems) says "handled." No list yet.*

Then the date the changeover goes live, circled twice.

I tear nothing out. I flip the pad shut and slide it under the folder.

At 3:40 the glass door opens. Miles comes out with a page in his hand and a look I know. He's about to ask me to read something he's already decided is fine.

"Diane sent her email," he says. "About the weekend. I drafted a reply."

"Is she asking for a reply?"

"She asks if we'll be there by six. I would like to answer the way a person answers."

"Let me see."

He sets it down. I read it with my pen uncapped.

*Dear Diane,*

*Thank you for the kind note. We'll arrive by six on Friday. Natalie and I are looking forward to a long-awaited weekend at the lake. We will bring sweaters.*

*Miles*

I strike through one word. I do it once, neatly.

"Long-awaited," Miles reads. "That's a standard phrase."

"It's a claim."

"It's a pleasantry."

"It says somebody waited. Diane reads that and does the math, and the math is years." I tap the page. "That's the paper rule. Nothing untrue."

"It's not false."

"Is it true?"

He considers that. It takes him a while. I don't help him.

"It's warm," he says at last.

"It's warm and wrong. Pick one."

"The adjective goes."

"Thank you."

"The rest is accurate?"

"We'll arrive by six. We'll bring sweaters." I read the line again. "I own one."

"I own two."

"Of course you do."

"One is gray. One is also gray."

"That's good to know," I say. "That's the kind of detail that would hold up."

He takes the page back. He looks at the line I crossed out like it's a small animal that's gotten into the house.

"It's gone," I say. "You can let it go."

"I've let it go."

"You're still looking at it."

He turns the page over on the desk. I count that as a win.

---

The floor empties the way it always does, one light at a time. By seven, the pantry smells like the bottom of a burnt pot and the cleaning crew is two floors down, running a vacuum I can feel in my shoes.

I carry next week's calendar into his office. I carry the binder too.

It's a navy three-ring binder, two inches thick, with blank tabs. I bought it Wednesday at the stationery place on Third Avenue, and I started it this afternoon. It's for whoever sits at my desk after me. The tabs are labeled *Calendar*, *Clients*, *Vendors* and *Standing Holds*. It sits on my desk where he can see it, and nobody has asked what it is.

He's behind his desk. The lamp is on. The windows behind him are black and I try not to look at them, because they show me in the glass.

"Standing holds," I say. I sit across from him. "I need to know which ones are real. Whoever's here next will need to know which ones you'll cancel."

"I don't cancel things."

I look at him.

"I reschedule things," he says.

"Do you want that written down?"

"No."

"Okay. Mondays at nine, the partners' call. Real?"

"Real."

"Thursday lunch with the investment banker you can't stand."

"Real. I can't stand him."

"I'll write that."

"Don't write that."

"I'll write 'Real.'" I make the note. "Sunday afternoon, blocked, no label."

He doesn't answer. I wait.

"It's for work," he says.

"Then I'll label it."

"If you like."

I label it. I don't say anything else about it, because the glass door is open and the floor is empty and it isn't the hour for that.

I turn the page of the binder. He's watching me, I realize. He's been watching me for the last several minutes, and he's too practiced to look away now.

"Natalie," he says.

He says it like a man testing a clause. The first syllable is stiff, as if he's holding a door that might not hold.

I look up.

"Miles," I say.

It comes out exactly as stiff. Worse than his. I hear the second syllable catch.

Neither of us says anything for a moment.

"That wasn't good," he says.

"No."

"It was loud."

"It was correct."

"It was two people reading a script."

"Which is the point," I say. "If I say 'Mr. Ward' in front of Diane, she'll hear it. If I say 'Miles' for the first time in front of her, and it sounds like that, she'll hear that too."

"Then we practice."

"Privately."

"Privately. First names only when no one's listening."

"As a rehearsal," I say.

"As a rehearsal," he agrees. "Natalie."

"Miles."

"Better."

"It's not better. You say it as if you're reading it off a card."

"You say mine like a parking ticket."

"That's a fair description of the ticket I got last month," I say. "I'll work on it."

He nearly smiles. It goes away before it gets anywhere.

"We'll need more than names," he says. "Diane's going to ask us things. Where we met, what we do on a Sunday. If I say something about your family that's wrong, she'll know. If you get my apartment wrong, she'll know that too."

"I know your apartment."

"You've never been in it."

"I've sent you flowers for your doorman at Christmas. It's a floor and a view of the river. I know the shape."

"That's not much of an answer from someone who notices everything."

He has a point, and I hate it.

"What do you want to do?" I ask.

"A working session. A day, before we leave. We trade what we'd each know if this were real. The things she'd ask." He pauses. "It's an exercise. Nothing else."

"Where?"

"I'd thought my apartment."

"No."

"Then yours."

"Also no." I say it before he's finished. "It's not that kind of exercise. If we do it in either of our homes, we're a couple practicing, and we're not. We're two people at work."

"Where, then?"

"The conference room on this floor. The big one, with the walnut table. Tomorrow, ten o'clock."

"It's Saturday."

"You work Saturdays."

"I do," he says. "So do you, as it turns out."

"I'm making an exception. For the cover."

"Ten."

"Ten. I'll bring a list of questions. You bring answers that are true."

"I have only that kind."

"So you keep saying."

I close the binder. My pen goes into my bag, and the legal pad goes in after it. It sits there against my wallet like a small dry fact.

At the door I stop. He's looking at the calendar I left, at the Sunday block with no label, and the new word I put on it.

"Good night, Miles," I say. It's a little better than before.

"Good night, Natalie."

Then I walk the long way to my desk, because I need the extra steps, and set the binder down. I put a yellow sticky note on its cover. *Do not file.*

It's the only note I'll write all day that nobody asked for.
