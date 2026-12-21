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


## Notes 3

**In her words:**

She reads the conversations and dialogue in the redone pilot (Chapters 1 to 3) as robotic and unnatural.


=== CHECK FLAGS LEFT OVER (the automatic check still flags these lines) ===
(none)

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

**Too many open threads (11, limit 4).** Do not open a new one; move toward closing one, as the outline allows.

## Places
- **34th-floor pantry:** Coffee pot sits since lunch and smells burnt by seven on Fridays; Natalie usually dumps it (Ch.3)
- **Coat check:** At the bottom of the main stairs in the lobby; half-door with a wooden counter and an attendant in a vest (Ch.1)
- **Ellen Kerrigan's office:** Thirty-second floor; very clean desk; one window behind her desk showing gray sky over Third Avenue; two chairs across from the desk; the 8 a.m. meeting was moved there from the small room by Ellen's assistant (Ch.3)
- **Hotel lobby coat check:** Garrett stands twelve feet away putting on his overcoat as Diane invites them; a revolving door leads out to the rain (Ch.2)
- **Industry reception, hotel ballroom mezzanine:** Rail overlooks the ballroom; long white bar at the back; main stairs lead down to the lobby; a second set of stairs sits behind the coat check (Ch.1)
- **Miles's Audi:** Smells of cold leather; route from the hotel garage onto the FDR south, through the Brooklyn Battery tunnel, onto the Gowanus Expressway to Bay Ridge (Ch.2)
- **Miles's corner office:** Small round table by the east window where Natalie sits to work after hours; desk lamp; windows black at night (Ch.3)
- **Natalie's house, 78th Street:** Narrow brick two-family with a front stoop and a side door down a short concrete path; landlord's TV flickers behind the first-floor curtain; her second-floor window lights yellow when she gets in (Ch.2)

## Objects
- **Billing changeover file:** Forty-one pages, subject line "SHADOW THIS," sent from Ellen's office to Natalie at 10:40 Fri Sept 18; line 40 on page 19 is the re-send setting, switched on for the hospital group account (Ch.3)
- **Guest list:** One folded sheet Natalie carries; Miles reads it in seconds (Ch.1); Miles tells her to bring it to Ellen as the record that the cover started in public (Ch.2); Ellen read it twice and handed it back to Natalie to keep; one sheet, Howard Pell on it (Ch.3)
- **Handover binder:** Three-ring binder with tab dividers (Calendar, Clients who call twice, third tab in progress); started Fri Sept 18 evening; for her replacement from Mon Oct 19 (Ch.3)
- **Howard Pell's two cards:** Natalie took both cards from the vendor and put them in her jacket pocket (Ch.1)
- **Miles's reply to Diane:** Draft sent at four on Sept 18 after Natalie struck "Natalie and I have wanted to see the lake together for some time" and changed "Natalie is delighted to come" to "Natalie is looking forward to it"; mentions boots and that Natalie eats fish (Ch.3)
- **Natalie's black heels:** Kept in her bottom desk drawer; she changed into them at 5 p.m. for the reception; they hurt by 9 p.m. (Ch.1)
- **Natalie's gray wool coat:** Checked by Miles with his own on one ticket at 6 p.m.; he holds it open for her at the coat check (Ch.1)
- **Natalie's legal pad:** Kept in her bottom desk drawer on top of the black heels; first page headed "Operations," with the line, account, date and the word "handled" written in blue ink (Ch.3)
- **Natalie's pen:** She turns it over and caps and uncaps it in the car when she is about to say something that isn't a joke (Ch.2)

## People: current state
- **Dean Ashby:** Dunmore Foods; believes Miles owes him a lunch moved twice on the calendar (Ch.1)
- **Diane Bauer:** Says to Natalie, "You and your girlfriend, next weekend. I'll put you two in the lake room."; eats late on Fridays; squeezes Natalie's arm; scolds George for saying "huh" (Ch.2)
- **Ellen Kerrigan:** Silver cuff taps the desk; asks one question and waits; three conditions given; will judge Natalie on the work alone from Oct 19; tea untouched (Ch.3)
- **Garrett Sloane:** Watched the hand at her back, slowed one step, said "Isn't that nice. Good night, kid." and left into the rain (Ch.2)
- **George Bauer:** Sees Miles's hand at Natalie's back and says "Huh. Bring boots. The dock's slick."; will be at the plant until about eight on Fri Sept 25 (Ch.2)
- **Howard Pell:** Round man, small mustache, sells document storage software; cornered Natalie at the bar (Ch.1)
- **Miles:** Says "Natalie" carefully in private; practiced her name "in the shower" (said by accident); knows her coffee: black, not before nine, never from the pantry pot; nearly smiles twice (Ch.3)
- **Miles Ward:** Put his hand at the small of her back and said "We'd like that"; admits in the car it wasn't all strategy; privately admits part of him wanted to let it stand; has driven Natalie home after most late closings for three years and waits until her upstairs light is on (Ch.2)
- **Natalie:** Starts the binder and her Operations legal-pad notes the same day; the pen cap habit when about to say something serious; says Miles's first name stiffly in private (Ch.3)
- **Natalie Abrams:** Said "Miles" in public for the first time; asks to hear his reason plainly in the car; sets the 8 a.m. meeting with Ellen via Ellen's assistant, small room (Ch.2)
- **Tom Reyes:** Billing changeover project lead; told Natalie the re-send setting was "handled" and promised to find out who is on it and email her (Ch.3)

## Who knows what
- **Diane Bauer:** Has seen Miles steer Natalie from the bar and hold her coat open; has drawn her own conclusion (Ch.1); Believes Miles and Natalie are a couple; lake weekend is Fri Sept 25 to Sun Sept 27 (Ch.2)
- **Ellen Kerrigan:** The cover and its five terms, told by Miles and Natalie at 8 a.m. Fri Sept 18; she knows the guest list (Ch.3)
- **George Bauer:** Garrett's pitch: more money up front, all of it the day he signs; Tolliver will put the plant staying open and the people staying on in writing, delivered Monday (Ch.1); Believes the same; invited them to the lake (Ch.2)
- **Miles:** Natalie checked the back stairs behind the coat check and planned to avoid Garrett (Ch.1); Natalie ran the same math and agrees it holds (Ch.2); Natalie checked his calendar at noon and found nothing on it for two Saturdays (Ch.3)
- **Natalie:** Garrett has been waiting near the stairs to make Miles walk past him (Ch.1); Miles admitted he didn't stop to think before saying yes; they agreed the cover holds against Garrett (Ch.2); Ellen's three conditions: nothing false in writing or the client file; Natalie on Bauer only as the Bauers' trusted contact through signing, no drafting or arguing terms; if it lands on the firm it lands on the two of them (Ch.3); The re-send setting for the hospital group account is on, and Tom Reyes told her it was handled (Ch.3)

## Open threads
- **Bauer sale, two buyers:** open: George is choosing between Tolliver (keeps the plant running, promises in writing) and Marlowe (more money up front); Miles to send Tolliver's written terms Monday (Ch.1)
- **Diane's conclusion:** open: Diane is about to speak to Natalie and Miles at the coat check (Ch.1)
- **Garrett's "nobody home" jab:** open: said in front of the Bauers; Garrett within earshot at the coat check (Ch.1)
- **Handover binder:** open: on her desk; third tab in progress; replacement starts Oct 19 (Ch.3)
- **Lake weekend:** open: Fri Sept 25 to Sun Sept 27, the lake room at the Bauers'; the vetting begins (Ch.2)
- **Miles's private noticing:** open: he keeps a list of her habits (earring on the blotter during long calls, pen capped and uncapped once when a client lies) and has never said it aloud (Ch.2)
- **Natalie's thirty days:** open: promotion signed Wed Sept 16; thirty days left on Miles's desk; Bauer is the biggest open file (Ch.1)
- **Operations billing line:** open: Natalie's note on line 40 sits in the legal pad; changeover goes live Mon Oct 5; Tom Reyes never named who is on it (Ch.3)
- **Private first names:** open: rehearsal only, in private; Ms. Abrams and Mr. Ward in front of anyone else (Ch.3)
- **Saturday working session:** open: Sat Sept 19, 10 a.m., 34th-floor conference room, not anywhere personal; Miles to bring a list of what he thinks Diane will ask (Ch.3)
- **The cover terms:** open: (1) no lie beyond what's needed, (2) nothing false in writing, (3) quiet end after signing, (4) either can call it off at any time, no reason, (5) tell Ellen first thing before anyone else; Natalie wrote the terms, the hand at her back was Miles's (Ch.2)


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

The guest list is one sheet of paper, folded in thirds, and the folds have gone soft from my thumb.

I'm standing at the far end of the mezzanine rail with it in my hand. Below me the ballroom is filling up with dark suits and white name tags. My black heels came out of the bottom desk drawer at five o'clock, and they've been complaining ever since.

"You're early," Mr. Ward says.

He's beside me without a sound, the way he always is. Charcoal suit, white shirt, dark tie. He looks at the room instead of at me.

"I'm on time," I say. "You're early. The Bauers won't be here for another twenty minutes."

"Then I'm early." He holds out a hand for the list, and I give it to him, and he reads it in about four seconds. "Who do I avoid?"

"Three people."

"Only three?"

"It's a short list because I like you." I tap the sheet. "Howard Pell sells storage software, and he'll tell you about the cloud until you pretend to see someone. Dean Ashby from Dunmore Foods thinks you owe him a lunch."

"Do I?"

"You do. It's been on your calendar twice, and you moved it twice."

"Who's the third?"

"The third doesn't need a name tag." I nod toward the stairs. "Blue pocket square, behind the pillar, laughing with the hotel's catering manager."

Mr. Ward doesn't turn his head. He doesn't have to. His jaw does what it always does when Garrett Sloane is in a building.

"He knows I'm here," he says.

"He knew before you did. He's been standing in that spot for ten minutes so you'd have to walk past him."

"Then we won't walk past him."

"We'll use the other stairs," I say. "I already checked. They come out by the side door, and only the waiters use them."

He gives me one short nod, which from him is a whole paragraph of thanks. Then he looks back down at the ballroom, and I look at it too, because it's easier than looking at him while I say the next part.

"I signed the papers yesterday," I say. "So I'm counting. That's thirty days. The Bauer file is the biggest thing I've got that isn't finished, and I'd like to hand it over clean."

I've been planning how to say that for a day and a half. It still comes out sounding like a memo.

He's quiet for a second. Downstairs a waiter drops a tray of glasses, and a hundred people turn around and then pretend they didn't.

"Congratulations, Ms. Abrams," he says.

That's all. No second sentence. It's the first time he's said it out loud, and I find I've been waiting for it more than I'd have admitted.

"Thank you, Mr. Ward," I say, and I fold the conversation up and put it away like the list.

---

The Bauers come up the staircase at seven-fifteen, and George is the only man in the room wearing a navy blazer that looks older than the hotel.

He's seventy-one, broad through the shoulders, with a white crew cut and pale blue eyes that look at everything as if it's a part he's been asked to approve. His wife is half a step behind him. Diane Bauer has a neat silver bob and a gray cardigan under her good coat, and her reading glasses swing from a cord at her collar.

"Mr. Bauer," Mr. Ward says. "Mrs. Bauer. Thank you for coming into the city."

"Wasn't going to," George says. "She made me."

"I made him a sandwich for the drive," Diane says. "He ate it before Syracuse."

"It was a good sandwich."

"It was a sandwich, George."

I like her right away, and I'm not sure why until I watch her for a minute. Most people at a reception look at the room: the lights, the crowd, who's talking to whom. Diane looks at the people. She watches one face, then another, with the kind of attention you'd give to a pot you didn't want to boil over.

Her eyes land on Mr. Ward, and they stay there a moment longer than I'd like.

"And you must be Ms. Abrams," she says to me. "George says you're the one who answers the phone."

"I'm the one who answers the phone," I agree. "And the email. And whatever comes through the door."

"She's the reason I'm not on hold," George says. "Three years I've been calling that firm. Never once on hold."

"That's because I'm very rude to the other callers, Mr. Bauer."

George makes a sound that isn't quite a laugh. His wife smiles into her glass.

I make sure they have drinks. I get George a ginger ale and Diane a white wine, and I point out the food table to George, who looks at the tiny crab cakes as if they've insulted his family.

When I turn around, Diane is still watching Mr. Ward. He's not doing anything. He's standing with his hands at his sides, listening to George explain what's wrong with the Syracuse bypass. But she's watching him the way I watch a client who's said something that doesn't add up.

I don't know what she's adding. I decide it isn't my problem.

---

The bar is set up against the back wall of the mezzanine, and the bartender looks like he'd rather be anywhere else. I'm waiting on a sparkling water when a hand lands on the counter beside mine.

"Ms. Abrams," says Howard Pell. "I was hoping I'd catch you."

I don't say anything, because there's nothing polite to say. He's a round man with a small mustache and a name tag on a lanyard, and he's holding a card in each hand like he's about to deal me out.

"I wanted to follow up on the document storage. We talked in the spring."

"We talked for about forty seconds in the spring."

"And you were so interested."

"I was holding a tray of coffee, Mr. Pell. I was interested in the table."

He laughs too long. He talks for a while after that about how the cloud is basically a very large filing cabinet that never gets full, and how our firm is sitting on years of paper that could be searchable by lunchtime. I nod at the right places. I've done this at four hundred events, and I can nod and count the exits at the same time.

He's moved on to a second card when a voice behind me says, "Ms. Abrams."

I turn. Mr. Ward is standing a few feet away with a drink in one hand, with the face of someone who has just remembered an errand.

"I need the page from the Tolliver schedule," he says. "The one with the plant visit dates. Do you have it on you?"

I don't. It's in my bag, which is in the coat check, and I know he knows that.

"It's downstairs," I say.

"Then walk with me while we find it."

"Excuse me, Mr. Pell," I say. "Work."

"Of course," Pell says. "Of course. Take my card."

I take both cards. Mr. Ward walks beside me, not close, toward the quiet end of the mezzanine, and neither of us says anything until the bar is behind us.

"There's no schedule page," I say.

"No."

"You've been watching that bar for five minutes."

"Four," he says. "I was giving you the chance to get out of it yourself."

"I had it handled."

"I know you did." He slides his glass to the edge of its napkin. "He was about to ask for your personal number."

"He was about to ask for a coffee," I say. "Which is worse, but only a little."

He doesn't answer that. He does the thing with the corner of his mouth, the one that isn't a smile, and I put the two cards in my jacket pocket.

It's an old habit, this. Three years of him stepping into a conversation from the side, keeping his voice flat, and walking me out of it like I'd asked him to. I've never said thank you, and he's never expected me to. I file it under nothing, where it has always been.

When I look back at the bar, Diane Bauer is two steps away with her wine glass held at her chest. She's looking at us. She doesn't look away when I catch her at it. She only tilts her head, very slightly, like someone reading the small print.

I file that under nothing too. It doesn't stay filed.

---

George is standing by the window rail with his ginger ale when Garrett Sloane finds him.

I know it's Garrett before I see him, because the air near George changes. Garrett walks into a conversation the way weather walks into a town. He's fifty-eight, tan in September, silver hair swept back, a heavy watch he lets you see, and a pocket square the exact blue of his eyes.

"George Bauer," he says, with both hands out. "At last. I've been calling you for a month and your secretary says you're at the plant, and I say, of course he's at the plant, the man's built like the plant."

"I don't have a secretary," George says. "I have Judy."

"Judy is a treasure. I told her so." Garrett turns to Diane, who's standing at George's shoulder. "Mrs. Bauer, you look like someone who runs everything and lets the husband take the credit."

"I let him take the blame," Diane says. "It's less work."

Garrett laughs, and it's a good laugh, warm and easy, and I hate that it works on people. Then he lets it fade and turns to Mr. Ward, who is standing a foot to my left with a face that could be carved on a coin.

"Kid," Garrett says.

"Garrett," Mr. Ward says.

"Look at him. Five years out on his own, and he still stands like I'm about to hand him a file." Garrett turns back to George. "I trained him, you know. Hired him straight out of school. Best young mind I ever saw. I'd say that to his face, but he'd only write it down."

"Mr. Sloane," I say, "I'm sure Mr. Bauer has a good memory."

"I'm sure he does, dear."

I let the "dear" go by. I'm keeping count.

"Now, George, I won't keep you from the crab cakes," Garrett goes on, and he stays exactly where he is. "I'll just say what I'd say over coffee. My client will pay you more money up front than anyone else will. A good deal more, and it all lands the day you sign. You can fix the roof, you can buy the boat, you can sit on that porch and not answer a single phone."

"I like my phone," George says.

"Nobody likes it, they just need it." Garrett smiles. "Now, Miles will offer you something different. He'll offer you promises. Fine, careful promises, in writing, probably with footnotes, and every one of them a good one. I wrote half the language he's going to use. But I'll say this as a friend. Promises are lovely. You can't pay a mortgage with a promise."

"I don't have a mortgage," George says.

"Then you can't pay a hospital bill with one."

That one lands. I see it land on George, who looks at his ginger ale. Mr. Ward keeps his eyes on the rail.

Then Garrett turns to the Bauers with his hands open, and his voice softens into something that sounds like honesty, and I know what's coming a full second before it does.

"I'll tell you what worries me," he says. "I've known this man a long time. He's brilliant. He's loyal. And he's the coldest man I've ever worked with. A cold man, George. Nobody home. You go up to the lights at the top of his building at midnight, and it's him and the files. That's who you'd be handing sixty years to."

Nobody says anything. Somewhere down in the ballroom a glass chimes, and someone laughs at nothing.

Mr. Ward is standing very still. I've seen that stillness before, in a room full of lawyers who thought they were winning. He doesn't answer. He's decided, I think, that an answer would only prove the point.

So I answer.

"With respect, Mr. Sloane," I say, in the voice I use on hold music, "he returns every call within the hour. That includes yours. I've watched him do it at eleven at night, and he's polite about it."

Garrett turns to me with his eyebrows up.

"Nobody home doesn't call back that fast," I say. "He's just not very good at small talk. You'd know. You taught him."

For a second nothing happens. Then George Bauer makes a sound through his nose, short and loud, like a horse being surprised by a carrot, and he puts his glass down on the rail so he doesn't spill it.

"She's got you, Sloane," he says.

"She has a gift," Garrett says easily. He's still smiling. It's a very good smile. Under it, something narrow watches me for a long moment, the way you'd look at a locked door you'd thought was a wall.

I step back half a pace and square my shoulders. I've said it, and now I'll stand there.

Mr. Ward looks at me.

It lasts about a second longer than it should. It isn't the look he gives me across a conference table when I've fixed something he hasn't noticed yet. It's slower than that. He looks at me as if he's trying to read a line he's seen a thousand times and found a word in it he hadn't seen before.

Then it's gone, and he turns to George. "Mr. Bauer, I'd be glad to walk you through what Tolliver is ready to sign, whenever you like. The plant stays open. The people stay on."

"Is that a promise?" George says.

"It's a document. I'll send it Monday."

"Good," George says. "I like documents. They don't have pocket squares."

Diane laughs. Garrett laughs a beat late, which I enjoy more than I should.

---

By nine o'clock the room has thinned out, and my heels have gone from complaining to open revolt.

The coat check is down in the lobby, tucked behind a low gate, with an attendant who has the sleepy patience of someone paid by the hour. I'm still working out how to get across the lobby without limping when I see Mr. Ward at the counter, and I stop at the bottom step.

He's already got my coat.

It's the gray wool one, folded over his forearm. He checked both our coats at six o'clock on one ticket, and he's been carrying that ticket in his breast pocket all night, and I never once saw him take it out.

"I can get that," I say.

"I know."

He doesn't hand it to me. He shakes it out and holds it open at the shoulders, collar up, sleeves hanging, with his eyes on the wall behind me. It's how he's done it for three years. Every late closing, every winter dinner, every client party that's run past eleven. I don't think either of us has ever mentioned it. It would be like mentioning that he holds the elevator door.

I turn around and put my arms in the sleeves. The wool settles across my shoulders. He lets go the moment it's on, which he always does.

"Thank you, Mr. Ward."

"The car's in the garage," he says. "I'll take you home."

"I can take the train."

"It's past nine. It's raining on Fourth Avenue." He glances at my shoes. "And you can't walk."

"I'm walking fine."

"You're walking as if there's a piano strapped to one foot."

I don't have an answer for that, because it's accurate. I open my mouth to say something dry about the piano, and I stop.

Diane Bauer is crossing the lobby toward us.

She's got her coat on, and her purse tucked under her arm, and George is a long way behind her, loudly saying goodbye to a man by the elevators. She isn't hurrying. She comes straight across the carpet at an unhurried walk, as if she planned the route an hour ago.

She isn't looking at Mr. Ward's face. She's looking at his hands, at the empty sleeve-cuffs where he's just let go of my collar. She looks at them for a long second, and then at me, and then back at his hands.

Behind her, near the foot of the stairs, there's a flash of blue. Garrett Sloane is putting on his overcoat, one arm at a time, without any hurry at all. He's twelve feet away. He's very obviously not listening.

Mr. Ward has gone still again. I feel it more than I see it.

Diane stops in front of us. She takes off her reading glasses and lets them drop on their chain, and she smiles at the two of us the way you'd smile at a house you'd already decided to buy.

"Oh, good," she says. "I'm glad I caught you both."

And she opens her mouth.


##### CHAPTER 2
# Chapter 2

"You and your girlfriend," Diane says. "Next weekend, at the lake. I'll put you two in the lake room."

She says it to Natalie, in the voice of someone offering a second helping of soup. Then she waits, with her glasses swinging on their cord and both hands folded over her purse.

Nobody moves.

I have about four seconds, and I spend them the way I would in a conference room.

The first option is to correct her. I would say that Ms. Abrams works for me and that there has been a misunderstanding. Garrett is twelve feet away with one arm in his overcoat, and he would hear every word. By Saturday he would be telling George that Miles Ward was offered a warm evening and turned it down in a hotel lobby.

That is exactly the picture he painted upstairs. I would be handing him the frame.

The second option is to stay quiet, and quiet is a yes. That has a cost I can't price yet. I am deciding to let people I want to win believe something that isn't true.

I note the cost, and I note that I don't have time to study it.

I rest my hand against Natalie's back, over the gray wool, as lightly as I would set a hand on a table I wasn't sure would hold. She holds perfectly still. Through the coat I feel her stop breathing for one count and then start again.

"We'd like that," I say.

Natalie turns her head toward Diane. "Miles keeps a very full calendar," she says. "I keep it for him. I'll make sure Friday is empty."

*Miles.*

In three years she has not said my name once. She has gone around it with *you* and *he* and *the office*, and she has done it so smoothly that I never noticed the detour until now. Now it's out in the lobby, bright and a little too level, and it reads a hair under where I expected. It's like a gauge that comes up a thousandth short of the setting.

I feel it land somewhere I haven't been paying attention to.

"Friday the twenty-fifth," Diane says, and she looks delighted. "Come when you can get away. We eat late on Fridays, and George won't be back from the plant before eight."

"Back from where?" George has finally arrived, with his coat over one arm and a toothpick he must have taken from the bar. "What'd I miss?"

"I've asked Miles and Natalie to the lake."

George looks at her, then at me, and then at my hand, which I haven't moved. He takes his time about it. I have seen him do the same thing to a lathe part that someone claimed was within tolerance.

"Huh," he says. "Pack boots. Those dock boards get slippery."

That's all. Diane squeezes Natalie's arm above the elbow and walks George toward the revolving door, and I hear her say, quite clearly, "Don't say *huh* to people, George."

Garrett takes his time with the last button of his coat. He passes us on the way out, and he slows by exactly one step.

"Well," he says. "That's lovely. Get home safe, kid."

He looks at my hand when he says it. Then he looks at Natalie, and his smile doesn't change at all, and the door turns him out into the rain.

I take my hand away as soon as the glass stops moving.

"The garage is this way," I say.

"I know where it is," Natalie says. She stays where she is for a moment. She is looking at the spot where Garrett stood.

"Then we'll walk there."

---

The Audi smells faintly of cold leather and rain.

I take the ramp out of the garage and turn east, then south onto the FDR. The river is on my left, black and wide, with the lights on the far shore stretched into long wet lines. The wipers keep a slow count of their own.

Natalie sits with her bag on her lap and her heels flat on the floor mat, and she looks out the windshield. She has not said a word since the hotel.

I don't fill the silence. I have never been good at it, and in three years she has never seemed to want me to be. I know this drive without thinking. After a late closing I take her home most nights, by the same route, and I know which ramp floods when it rains like this.

We pass the Thirty-fourth Street exit. Then Houston. At the Brooklyn Battery tunnel she finally speaks.

"You told two people I'm your girlfriend."

"Diane told us she thought you were. I declined to correct her."

"That's a lawyer's answer."

"It's also what happened."

"It's what happened, and it's still a lawyer's answer." She turns in her seat, just enough that I can see her profile at the edge of my eye. "I'm not angry, Mr. Ward. I want to hear why. Say it plainly, without the lobby voice."

The tunnel swallows the car. Orange light slides over the dashboard in even strips.

"Garrett was close enough to hear everything," I say. "If I'd corrected her, the Bauers would have watched me refuse a woman in front of him. He'd have said it was proof that I'm what he claimed upstairs, and George would have remembered it every time my name came up."

"And Diane?"

"Diane had already decided. She'd have been embarrassed in front of her husband, and she is the one person in that family who looks at people properly. I don't want her thinking I hurt her pride to protect mine."

Natalie nods slowly. She has her pen out of her bag, and she turns it over once in her fingers.

"That's the strategy," she says. "Is there a part that isn't?"

It's a fair question, and I take the whole tunnel to answer it.

"Yes," I say. "I didn't stop to think. The sums came afterward. I had my hand at your back before I'd finished the first one."

She lets that sit. The tunnel ends and the dark opens up, and rain starts to speckle the windshield again.

"I ran the same numbers," she says finally. "While you were holding my elbow."

"I wasn't holding your elbow."

"You were doing something near it." She almost smiles. "Anyway. If you'd said no, Garrett has a story for George by Monday. If you said yes and we keep it going, he has nothing. The only thing he can say is that you were seen with someone, and that's the opposite of what he wants to say."

"It holds."

"It holds," she agrees. "For now. It holds until somebody asks a question we don't have an answer to."

"Then we need answers."

"We need rules first." She looks straight ahead through the glass, which she does when what comes next isn't a joke. "I'm not doing this by improvising, Mr. Ward. You don't either, though you like to pretend you do."

"Fair." I take the ramp onto the Gowanus. The expressway runs low and gray between the warehouses, and on the right the harbor lights go by like a row of unlit candles. "Draft it, then."

"You draft it. You're better at it."

"I'm faster at it. You're better."

She lets that go, which is a courtesy. I think it through the way I'd write any clause, and I say it out loud, a line at a time.

"One. We don't lie beyond what's needed. If Diane asks something we can answer truthfully, we answer truthfully."

"Two," she says. "Nothing false in writing. Not an email, not a card, not a signature. If it has to be written down, it's either true or it isn't written."

"Agreed. Three. It ends quietly after signing. No announcement and no scene. We stop, and the Bauers think what they like."

"Four." She turns the pen again. "Either of us can walk away whenever we want. Nobody has to explain, and nobody argues."

"Any time," I say. "That's the term I'd have asked for."

"I know. That's why I said it first."

I would like to smile at that, and I don't, because I'm driving. The wipers cross the glass twice.

"There's a fifth," Natalie says. "We tell Ellen. Tomorrow morning, before anyone else knows, before Becker, before the partners, before somebody tells her at lunch."

I had been working toward the same line, from the opposite direction. I'd planned to bring it up at the curb, as a courtesy.

"She'll want to know whose idea it was," I say.

"Then she'll find out it was yours."

"It was Diane's."

"It was Diane's invitation," Natalie says. "It was your hand." She says it without any heat, the way she'd read me a flight time. "I wrote the terms, though. So she can have that part too."

"She'll have both."

"Good." Her shoulders come down a quarter inch, which is the only sign she has been holding them up. "Then we're all right."

I do not tell her that I'm not sure we are. It wouldn't help, and it's a thing I would have to take back.

---

Seventy-eighth Street is quiet when I turn onto it. The rain has gone fine and steady, the kind that doesn't fall so much as hang. Third Avenue is one block behind us, and the bus lights slide past at the end of the street like slow fish in an aquarium.

Her building is two stories of dark brick wedged between its neighbors, with steps up to the front and a gate at the side that leads to her own entrance. The landlord's television throws blue light across the curtains downstairs. Upstairs, nothing is lit.

I pull up to the curb and put the car in park. Natalie doesn't reach for the handle.

"Eight o'clock," she says. "I'll book it with Ellen's assistant before I leave tonight. She owes me for the printer."

"What printer?"

"The one on thirty-three. You don't want to know."

"I don't," I agree.

"I'll ask for the small room, not hers. Fewer windows." She stops. "Do you want me to bring anything? A summary, a timeline?"

"Bring the guest list."

"The guest list is a sheet of paper that says Howard Pell is on it."

"It's also the record that you were there," I say. "Ellen will want to know that it started in public."

Natalie looks at me for a moment. It's a short look, but it isn't the one she gives me across a table. She seems to be adding something up and isn't sure of the total.

"Good night, Mr. Ward," she says.

"Good night, Ms. Abrams."

She gets out, and the door shuts with a heavy, expensive sound that I have always liked and never mentioned. Then she goes up the path under the rain with her coat collar turned up. She goes up the side stairs and unlocks the door and disappears, and a few seconds later the window at the top comes on, yellow and small.

I wait until it has been lit for a full minute. I have done this for three years. I have never told her.

Then I sit with the engine running and the wipers off, and the drops build up on the windshield until the light upstairs breaks into a dozen smaller ones.

I make a list. It's an old habit and not an entirely healthy one, because the list is not about the Bauer file.

She takes her left earring off during any call that runs past ten minutes, and she sets it on the blotter, and she forgets it there. I have seen eleven of them lined up on the corner of her desk at the end of a bad week, like small gold commas. When a client lies to her, her hand goes still on the page for the length of one breath, and then the pen moves again. She does not know she does it. I've watched three men go from confident to nervous in the time it took.

I have never said any of this to her. I have not known where it would go.

Tonight she said my name, and I have been behaving normally for the last forty minutes, and I'm not sure how.

I think about what I told her in the car, and what I didn't. I said I hadn't stopped to think. That is true, and it is the part I'd have preferred to leave out. The sums did come afterward. But there is a second thing under it, smaller and harder, and I make myself look at it for the length of one red light.

If Garrett had not been in that lobby, I might still not have corrected Diane.

I would not have wanted to. For about three seconds, with Diane's glasses swinging and Natalie's coat under my palm, part of me had stood there and thought: *let it stand.*

That is not strategy. I have no category for it.

The light upstairs goes out.

I put the car in gear. At eight o'clock tomorrow I'll sit across from Ellen Kerrigan and say out loud what I did tonight, in plain words, with Natalie beside me. It is the first meeting of my career that I would like to be shorter than it will be.

I check the dashboard clock. It is eleven-forty. If I leave now, I can be asleep by midnight, and I know that I won't be.

I pull away from the curb and go back toward the river.


##### CHAPTER 3
# Chapter 3

The guest list lies flat on Ellen Kerrigan's desk, between a fountain pen and a cup of tea she hasn't touched.

She has read it twice. Her silver cuff taps the wood each time she turns the sheet over, as if the back might say more. It doesn't. It's one page, and Howard Pell is on it.

Her assistant moved us out of the small room at 7:50. "Ellen would rather do it in here," she said, like someone reporting the weather. So we sit in two chairs on the far side of a very clean desk, on the thirty-second floor, with a gray sky behind Ellen's head and Miles on my left.

He has just finished telling it. He did it in order and in about four minutes, with no adjectives, the way he tells everything. He didn't skip the hand.

"Thank you," Ellen says. "That was clear." She sets the list down. "I have one question. Whose idea was it?"

"Mine," Miles says. "I could have corrected Mrs. Bauer. I didn't."

"The hand was his," I say. "The terms were mine. I wrote five of them in the car, and he agreed to every one."

Ellen looks at me and waits. It's her whole technique. She asks one thing and then lets the quiet go on until you've handed over the rest, and I know it, and I hand it over anyway.

"We don't lie past what's needed," I say. "Nothing false in writing. It ends quietly after the sale is signed. Either of us can step out, no reasons given. And we tell you first."

"First," Ellen says.

"Before Becker. Before anybody."

"It's eight in the morning, Ms. Kerrigan," Miles says. "You're the only person we've told."

"I noticed." She picks up the tea, looks at it, and puts it down again. "Here's what I think. You were handed something small at a bad moment, and you made a sensible choice. Sensible choices get expensive if they run too long. So I have three conditions."

She holds up a finger.

"One. Nothing false in writing. That means emails, and a thank-you card to Diane Bauer, and every page in the client file. If it's written down, it's true."

A second finger. "Two. Natalie stays on Bauer until the sale is signed, as the family's friendly face and nothing more. That's a handover, not a role. She doesn't draft, she doesn't argue terms, and she doesn't sit in a room where terms get argued."

"I can live with that," I say.

"Three." Ellen lets the finger hang there. "If this goes wrong in front of the firm, the two of you carry it. Not Becker, and not me. I'll say that once."

"Yes, Ms. Kerrigan," Miles says.

"Good." She turns to me, and her face does something small that I'd call warmer if I didn't know her. "Natalie. The Operations job starts on October nineteenth. I will judge it on the work and on nothing else. Whoever you've been seen with doesn't count for you or against you."

"That's all I want."

"Then we agree." She slides the guest list back across the desk to me. "Keep it. It's the only honest-looking thing in this story."

In the hallway, Miles pushes the elevator button and then stands there with his hands at his sides.

"That went better than I planned," he says.

"You planned?"

"I planned for her to throw it at me."

"She doesn't throw things. She files them." The elevator is slow. "She didn't say don't, you know."

"She said it would land on the two of us."

"That's don't, with the paperwork attached."

He looks at me for about one second, and then at the numbers over the door. I'd swear something in his face shifts. I'd also swear I imagined it, because it's eight-twenty, and I haven't had coffee.

---

The folder from Ellen's office lands in my inbox at 10:40. The subject line says SHADOW THIS, in capitals, with no name attached.

It's the plan for the billing changeover. The firm is moving to a new system on Monday, October fifth, and Ellen wants me to read how it's built before I inherit it. Forty-one pages, mostly tables. Somebody tied them together with a lot of arrows.

I read it at my desk outside Miles's glass door, with the phones quiet for once and a cold tea at my elbow. On page nineteen I stop.

Line forty is a setting. It says old bills get re-sent to each account when the data moves over. It's switched on by default, and nobody has switched it off for the hospital group.

That's our biggest client's biggest account. Four months of bills, every one of them already paid.

I find the project lead's name on page two and call him. It takes three tries.

"Tom Reyes."

"Tom, it's Natalie Abrams. I'm moving to Operations next month, and Ellen asked me to read your changeover plan."

"Oh, great. Glad to have you. We're in good shape."

"Page nineteen, line forty. The re-send setting is on for the hospital group. If it stays on, they get four months of old bills in one night."

There's a short pause, with typing in it. "Right. Yeah. That's handled."

"Handled how?"

"It's on the list. Somebody's on it."

"Who?"

"I'll find out and email you," Tom says, in the voice of a man who won't.

"Thanks, Tom."

I hang up and sit for a minute. Two landlords, a contractor, a man at the DMV and a bus dispatcher on Third Avenue have all told me things were handled. None of them were.

So I pull a legal pad from the deep drawer, the one with my spare shoes in it, and turn to a clean first page. I write at the top: *Operations.* Under it I write the line number, the account, the date, and the word Tom used.

*Line 40. Hospital group. Re-send setting is ON. Told "handled," Sept 18. Live Oct 5.*

I look at it. It's not much. It's one line in blue ink, and it's mine.

I tear nothing off and file nothing. The pad goes back in the drawer, under the shoes.

At 2:15 Miles's door opens, and he comes out holding one printed page. He doesn't walk to my desk so much as stop in front of it, as though the carpet had run out.

"Diane's email came this morning," he says. "You saw it."

"I saw it at 9:12. She wants to know if I eat fish, and she says to leave the Thruway at Weedsport because the other exit is a mess."

"That's the one." He sets the page down. "I wrote a reply. Before it goes anywhere, I'd like you to read it."

"Because of Ellen."

"Because Ellen said every word."

I read it. It's short, and it's mostly fine. He thanks her for the directions, tells her I eat fish, and promises boots. Then there's a line in the middle.

*We have been hoping to see your lake together, and soon.*

I put my finger on it.

"We haven't."

"We've both wanted to see it," he says. "Separately."

"Neither of us has ever heard of it until Wednesday. And 'together' makes it a thing we planned. It's the one sentence in here that says more than we've got." I pick up a pen. "It goes."

"It's a pleasantry."

"It's a pleasantry with a past in it." I cross the line out. One stroke. "Next."

He waits while I read the rest. There's a last paragraph, and it has my name in it again.

*She is delighted to come.*

I cross out one word, and I write above it.

*She is looking forward to it.*

"That's the same sentence," Miles says.

"It's the same sentence with less in it."

"Delighted is a perfectly good word."

"I've never been delighted in this building. I've never seen you delighted in it either."

"You said it to a vendor on Tuesday."

"He sent a fruit basket."

"It was a very large basket."

"It had a pineapple," I admit. "I'd have said it to the pineapple. I'm not saying it to Diane Bauer in writing."

He takes the page back and reads my version. He nods once, which for him is a signing ceremony.

"Looking forward to it," he says. "That's true?"

"I'm working on it."

He doesn't answer that, but he doesn't leave either. He stands there another beat, with the page in one hand, and I look down at my screen and find I have the same invoice open that I've had open for ten minutes.

"I'll send it at four," he says, and goes back into his office. The glass door closes behind him with its usual soft click.

---

By seven the floor has emptied the way it does on Fridays. The phones are off, the cleaners haven't started, and the pantry smells of coffee that has been sitting since lunch.

I'm in Miles's corner office, because the good light is in here. The desk lamp is on, and the windows have gone black with the city standing in them. Miles is at his desk. I'm at the round table in the corner near the glass, with a three-ring binder open in front of me and a box of tab dividers I took from supplies.

The binder is for whoever replaces me. They'll start Monday, October nineteenth, and they'll sit at my desk and answer his phone. Nobody will have told them anything.

I've written the first tab already: *Calendar.* The second says *Clients who call twice.* I'm working on the third.

"That isn't the Operations notes," Miles says. He hasn't looked up.

"My Operations notes live on a legal pad, and the pad stays with me." I snap a divider into the rings. "This stays here. It's for the person who comes after."

"You've started early."

"I've got twenty-eight days. It takes twenty-seven to explain you."

"That's a long binder."

"I'm good at tabs."

He signs something and sets his pen down, and I can feel him decide to say a thing. Three years of watching a man not say things makes the decision easy to spot. He turns his chair a few inches, enough to face me.

"Natalie."

He says it carefully. It comes out slowly and flatly, like someone reading out a sentence he's afraid has a typo in it.

I look at him. I can feel my face try to do three things and settle on none.

"Miles," I say. It's stiff, and my voice goes up at the end, and I hate that.

"That was worse than mine."

"Yours was very good. You've been practicing in the car."

"In the shower," he says, and then he stops, because he didn't mean to say that, and I watch it register. I watch him decide it's too late to take it back.

"I'm going to pretend I didn't hear that."

"Please."

I run my thumb along the edge of the binder. It's a bad habit, and it's mine. I do it when I'm about to say something that isn't a joke.

"If we say it in front of Diane for the first time, it'll sound like a line," I say. "It needs to be boring first. Say it enough that it stops sounding like anything."

"A rehearsal."

"A rehearsal. In private. When anyone else is in earshot, I'm Ms. Abrams to the clients and you're Mr. Ward to the floor, the way it's always been. Otherwise Becker asks questions by Tuesday."

"Agreed." He thinks about it for a moment. "Natalie."

"Miles."

"Better."

"Slightly."

"Natalie," he says again, and this time it comes out like my name, and not like a line he's memorized. I put my pen down very gently, so he won't see me do it.

"All right," I say. "That's enough of that for tonight."

He lets it be. That's something I've always known about him, and I've never had to use it before. He knows when to stop pushing on a thing.

Then he leans back and looks at the black window instead of at me, which I think is a kindness.

"Diane is going to ask us things," he says. "She won't ask them like a lawyer. She'll ask them while handing you a plate, and she'll watch what your face does."

"That's how it's done on my side of the bridge, too."

"I know what coffee you take."

"You know how I take it?" I ask. "Or do you only know that I drink it?"

"Black, and nothing before nine. The pantry pot you won't touch."

I keep my face still, which takes some work. "That's the whole list?"

"That's the whole list I'd say out loud."

I let that one go by. It sits in the room with us, and neither of us touches it.

"You don't know anything else about me," I say. "I know a lot more about you than coffee. That's the problem."

"That's the problem," he agrees. "So I'd like to propose something. A working session. A few hours, with questions going both ways, and nothing about the Bauer file. Just what a woman would know about the man she says she's with, and the other way around." He turns his chair back to face me. "Before Diane asks, and not after."

It's a good idea. It's the kind of good idea that I'd have come up with, if I'd been willing to come up with it.

"Saturday," I say.

"Tomorrow?"

"You've got nothing on your calendar. I checked at noon. You've had nothing on it for two Saturdays, because you're afraid of what you might do with one." That comes out sharper than I mean it to. I take a breath and put it back. "I mean, you're free."

"I am."

"Ten o'clock. The big conference room on thirty-four. The floor's empty on Saturdays, and nobody's going to wander through."

"You don't want a restaurant."

"I don't want anywhere with a tablecloth." I close the binder and put both hands flat on it. "And I'm not coming to your apartment, and you're not coming to mine. It's a working session. It happens at a table made of wood, with a pot of bad coffee."

"Bad coffee from the pantry."

"I'll bring my own."

He nods slowly, and the same small shift crosses his face again, so I know I didn't imagine it this morning.

"Ten," he says. "Should I bring anything?"

"Bring a list of what you think she'll ask." I gather my pen and my tab dividers and stand up. "And wear whatever you wear on Saturdays."

He opens his mouth, and then he closes it, and I realize he doesn't know what that means. In three years I haven't seen the man in anything but a suit, and I'm just as sure he has never seen me in anything but a sheath dress and flats, with my hair pinned up.

"I don't know what that is," he says.

"Neither do I," I say. "It's going to be a very educational day."

I leave him there with the lamp on and the city in the glass. Down the hall, the pantry pot is still giving off its burnt smell. For once I don't go in and dump it.
