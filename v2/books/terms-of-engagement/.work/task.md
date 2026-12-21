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

**Too many open threads (6, limit 4).** Do not open a new one; move toward closing one, as the outline allows.

## Places
- **34th floor, evening:** Floor empty by seven; burnt-coffee smell from the pantry; a vacuum running to the south; Natalie works at a small table by the window in Miles's office (Ch.3)
- **Ellen Kerrigan's office:** Glass bowl of peppermints on the desk that nobody takes from; two chairs facing the desk; Ellen turns a mint a quarter turn when thinking (Ch.3)
- **Hotel ballroom mezzanine:** Marble railing overlooking the ballroom below; potted palm near the railing; long lit-glass bar; smells of carpet cleaner and warm shrimp; ventilation hum; coat check by the stairs, staffed by a young woman with a ponytail (Ch.1)
- **Hotel coat check:** Brass doors out of the lobby near the stairs; the attendant bundles ticket stubs with rubber bands; Garrett waited by the elevators for his coat (Ch.2) (Ch.2)
- **Natalie's street, 78th Street:** One streetlight; two-family houses with swept stoops; her landlord's TV flickers blue behind the ground-floor curtain; her side door is up a narrow driveway; the light in her front window upstairs went on at 11:37 p.m. (Ch.2) (Ch.2)

## Objects
- **Billing changeover folder:** Manila folder with a yellow tab from Ellen's office, delivered Fri Sept 18 to Natalie's desk; old records move Fri Oct 2, system goes live Mon Oct 5; page 23 shows a setting on the hospital group account that re-sends past invoices (Ch.3)
- **Ellen's reply:** Natalie's text to Ellen Kerrigan around 11:35 p.m. Thu Sept 17 got the answer "Eight. My office. Both of you." in under a minute (Ch.2) (Ch.2)
- **Guest list:** Natalie's printed list with a coffee ring on page two over George Bauer's name; she carries it and a pen (Ch.1)
- **Handover binder:** Blank three-ring binder with tab dividers (Calls, Calendar) started Fri Sept 18 evening in Miles's office; separate from her legal pad; sits on her desk (Ch.3)
- **Miles's Audi:** Dark gray A6; he brought it up the garage ramp at 10:41 p.m. and drove FDR south, the tunnel under the harbor, then the Gowanus to Bay Ridge; he has driven Natalie home after every late event for three years and waits at the curb until her front light comes on (Ch.2) (Ch.2)
- **Miles's blue pen:** Leaks; leaves an ink smudge on the left thumb; it is the only pen that writes on the Tolliver paper (Ch.1)
- **Miles's reply to Diane:** Draft cut by Natalie: she struck "Natalie has talked of little else all week" and the word "warm" before "thanks"; the sent version says "thanks" (Ch.3)
- **Natalie's black heels:** Kept in the bottom drawer of her desk; she changed into them in the elevator before the reception and her feet already hurt (Ch.1)
- **Natalie's gray wool coat:** Collected at the coat check by Miles, who holds it open for her as he has for three years (Ch.1)
- **Natalie's legal pad:** Plain yellow pad kept in her bottom desk drawer by the heels; first page notes the date, hospital group account, page 23, the setting, "Told handled, Deshawn, Fri 9/18"; goes with her to the 31st floor (Ch.3)

## People: current state
- **Deshawn Pruitt:** Billing systems manager, extension on the firm phone; told Natalie the re-send setting was "handled" and that a vendor person would turn it off before the move (Ch.3)
- **Diane Bauer:** Said, to Miles while looking at Natalie, "You and your girlfriend, next weekend. I'll put you two in the lake room." Invited them for Friday the 25th through Sunday; George will be at the plant late on Fridays; told them to bring a sweater; joked that George thought they were colleagues (Ch.2) (Ch.2)
- **Garrett Sloane:** Watched Miles's hand at Natalie's back from near the elevators; said nothing, smiled, left through the brass doors (Ch.2) (Ch.2)
- **George Bauer:** Navy blazer; laughed out loud (a truck-starting sound) at Natalie's line; counted that Marlowe's last email took nine days (Ch.1)
- **Miles Ward:** Put his hand at Natalie's back and accepted Diane's invitation; called her "Natalie" in public; admits to himself that part of him did not want to correct Diane; keeps a private list of what he has noticed about Natalie (left earring on the blotter, capped pen) and has told no one (Ch.2) (Ch.2)
- **Mr. Halloran:** Senior partner whose practice owns the regional hospital group account (Ch.3)
- **Natalie Abrams:** Said "Miles" aloud in public for the first time in three years; agreed the cover holds; added the rule to tell Ellen first; still calls him "Mr. Ward" in private (Ch.2) (Ch.2)
- **Natalie and Miles:** Use "Natalie" and "Miles" in private as stiff rehearsal; stay "Mr. Ward" and "Ms. Abrams" in front of anyone at the firm except the people who already know (Ch.3)
- **Roy Hadley:** Vendor selling same-day court transcripts, tan, gin and tonic, boat talk; Miles steered Natalie away from him (Ch.1)

## Who knows what
- **Diane Bauer:** Believes Miles and Natalie are a couple; invited them to the lake house Fri Sept 25 to Sun Sept 27 (Ch.2) (Ch.2)
- **Ellen Kerrigan:** Natalie texted that something came up at the reception and asked for fifteen minutes at 8 a.m. Fri Sept 18 with both of them; Ellen agreed without asking why (Ch.2) (Ch.2); Told by Natalie and Miles on Fri Sept 18 at 8 a.m. the whole story of the cover, including the rules; set limits: nothing false in writing or in the client file; Natalie stays on Bauer only as the Bauers' trusted contact through signing; if it lands, it lands on the firm; Operations starts Oct 19 and is judged on the work alone (Ch.3)
- **Garrett Sloane:** Natalie keeps a call log for Miles and will answer back for him (Ch.1)
- **George and Diane Bauer:** Miles returns George's calls within the hour and Marlowe's last email took nine days, per Natalie's log; Garrett called Miles a cold man with nobody at home (Ch.1)
- **Miles:** Natalie will answer private first names as rehearsal only; she asked for the working session in the 34th-floor conference room Saturday at 10 (Ch.3)
- **Natalie:** Garrett has publicly said Miles has nobody at home; Diane read the moment at the bar (Ch.1); Miles admitted in the car that he did not stop to think before saying yes, and that it was not all strategy (Ch.2) (Ch.2); The hospital group account has a setting that would re-send past bills; told "handled" by Deshawn (Ch.3)

## Open threads
- **Bauer file (C1 set up):** open: Tolliver keeps the plant running and Marlowe pays more up front; George is choosing between the two; Natalie wants the file clean before her last day on Miles's desk (Ch.1)
- **Handover binder:** open: started for her replacement; Natalie told Miles not to read it until it's done (Ch.3)
- **Hospital group billing setting:** open: Natalie flagged it, was told handled, wrote it on her own pad; changeover goes live Mon Oct 5 (Ch.3)
- **Lake weekend:** open: Fri Sept 25 to Sun Sept 27 at the Bauer lake house; Diane said "the lake room" and "you two" (Ch.2) (Ch.2)
- **Saturday working session:** open: Sat Sept 19, 10 a.m., 34th-floor conference room, walnut table, to learn each other before Diane asks (Ch.3)
- **The cover terms:** open: no lies they don't need; nothing false in writing; it ends quietly after the Bauers sign; either can stop it any day for any reason, by a true text if they like; they tell Ellen first at 8 a.m. Fri Sept 18; the "no lies they don't need" term is later tested (Ch.2) (Ch.2)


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

Somebody's mug has left a brown circle on page two of the guest list, right across George Bauer's name.

I turn the page so the stain faces the wall. Then I turn it back, because Mr. Ward likes to see everything I've got, even the damage.

"You're hiding it," he says.

"I'm not hiding it. I'm showing it from a better angle."

He looks at the page and then at me. He doesn't smile. In three years I've seen him smile at a client maybe six times, and every one of those was on purpose.

We're standing at the edge of the mezzanine, where the marble railing looks down on the ballroom. Below us a few hundred people in dark suits are circling the bar like pigeons at a bread truck. The room smells of lemon polish and cocktail sauce.

My feet already hurt. I wore flats all day and put my good black heels on in the elevator, standing on one leg like a flamingo. Nobody saw. That's the only reason I'll forgive them.

"Who do I avoid?" Mr. Ward asks.

"Tonight? Roy Hadley, by the stairs. He sells court transcripts and he'll tell you about his boat."

"I have no feelings about his boat."

"That's what makes you dangerous. He'll find one for you."

"And the rest?"

I run my pen down the list. "Two people from Marlowe, both nice, both wearing the same watch. One of Garrett's associates, who's been told to say hello to you and nothing else. And the man from the bank who calls everyone 'champ.'"

"I'm not a champ."

"I told him that in June. He said he'd work on it."

Mr. Ward almost says something. I watch him decide it isn't worth the air. He adjusts his cuff instead, which is what he does when he's amused and has nowhere to put it.

I set my pen down on the list. Then I say the thing I've been carrying around since yesterday, because the guest list is done and there's nobody else around to hear it.

"It's signed, by the way. Operations Manager, as of yesterday afternoon. I've got thirty days on your desk, and then it's somebody else's problem."

"Congratulations, Ms. Abrams."

That's it. That's the whole speech. He says it the way he'd say it to a client who had just paid on time.

"Thank you, Mr. Ward."

I mean it to sound as flat as his. It comes out a little warmer than I planned, so I look down at the list again.

"Bauer is the biggest thing left on my side of the desk," I say. "I want it clean before I go. Every file in order, every call returned. Whoever sits here after me shouldn't have to guess."

"Understood."

"You say that like you'll make it easy."

"I'll make it as easy as I can."

I know exactly how easy that is. I've planned his days for longer than anyone at this party has known him. But the elevator opens just then, and I'm saved from saying so.

George Bauer steps out first, in the one navy blazer he owns for town. He's a broad man with a white crew cut, and he walks like the floor owes him money. His wife Diane comes out behind him, in a gray cardigan and small white earrings, her glasses swinging from a chain.

George scans the room once and looks unimpressed. Diane doesn't scan the room at all.

She watches the people in it. A man laughs too loudly at the bar, and her eyes go to him. A waiter hesitates with a tray, and her eyes go to the waiter. It's like watching someone read a book very fast, one face at a time.

"They're here," Mr. Ward says quietly.

"I see them."

"George first. I'll start with the plant, not the sale."

"He'll like that. He hates being sold anything."

"I know."

He buttons his jacket and walks over. I stay half a step behind and to the left, where I've stood at every one of these for three years. It's the spot where I can pass him a page without anyone seeing me do it.

---

The bar is a long slab of lit glass, with a bartender who's already had enough of everyone. I get there fifteen minutes later with a club soda and a plan to stand very still.

The plan lasts about a minute.

"Natalie Abrams," says a voice at my elbow. "I heard the news."

Roy Hadley has a tan that doesn't match the season. He's holding a gin and tonic with the lime pushed down to the bottom, like it did something wrong.

"Roy. Hello."

"Operations Manager. That's big. That's a real step up. I told my wife, I said, that girl runs the whole thirty-fourth floor anyway."

"Thank you. I run a desk, Roy."

"Same thing. Same thing. You know, I've got a new service for firms your size. Court transcripts, same day, no extra charge for rush. I'd love to show you how it works."

"Send it to the main office."

"I would, but I want it to be personal. Maybe lunch. Or a weekend. Do you like boats?"

I look at him for a moment. Somewhere in the ballroom, a man starts a toast that nobody wants.

"I get seasick on the Staten Island Ferry," I say.

"Well, that's just a matter of finding the right boat."

"It's a matter of the Staten Island Ferry, Roy. It's a very big boat."

He laughs like I've given him a gift. He steps in half a pace, and the smell of gin and aftershave steps in with him. My back is against the bar now, with nowhere to go but the bartender.

I'm working out how to leave without being rude when a voice says, "Ms. Abrams."

I turn my head. Mr. Ward is two feet away, with a folded sheet in his hand.

"The Tolliver schedule," he says. "I need the page with the plant dates. It isn't in my copy."

That's a lie. I made his copy. It has every page, in order, with tabs.

"I'll find it," I say.

"Now, please."

Roy blinks. "We were just getting to the boat part."

"Congratulations on the transcript business, Mr. Hadley," Mr. Ward says. His tone could chill the gin. "Ms. Abrams will be in touch through the main office."

He's already turning. I put my club soda on the bar and follow, and we cross half the mezzanine before either of us speaks.

"There's no missing page," I say.

"No."

"You carry the whole file in your head, Mr. Ward. You've never lost a page in your life."

"I know where my pages are."

"Then why'd you ask?"

He doesn't answer. He stops by a potted palm so tall it should have its own coat check, and he looks over the railing at nothing. Then he says, "Roy has a boat."

"Everyone knows about the boat."

"You said you'd avoid him."

"I said you should avoid him. I wasn't going to take my own advice. That's the part of the job I get paid for."

For a second, the corner of his mouth moves. Then it's gone.

"I'll bear that in mind," he says.

He walks back toward the Bauers, and I stand beside the palm and count what just happened. It was a file question and a bad excuse. He's done it before, at a dinner two winters ago and at a closing in March. I never mention it. He never mentions it. It's an old habit, like holding a door for someone you've already passed.

I file it as nothing. That's what I do with most things that look like something.

Two steps away, by the end of the bar, Diane Bauer is turning the stem of a wine glass in her fingers. She isn't looking at the room. She's looking at the place where Mr. Ward just was, and then at me.

I give her the polite nod I'd give anyone's grandmother. She nods back, warm and unhurried. Then she looks at the palm tree as if it's the most interesting thing in the building, and I get the feeling I've just been read, front to back.

I go find a glass of water.

---

By the time I get back, Garrett Sloane has arrived.

I know before I see him, because the room has changed shape around one spot. People lean toward it. There's a laugh with a hook in it, the kind that's meant to pull you in and then ask for something.

He's standing with George and Diane and Mr. Ward near the railing. His hair is silver and combed straight back, he looks like he just got home from somewhere warm, and his suit cost more than my first year of rent. He has a pocket square the color of cream, and he's holding it out to the room like a flag.

"George. Diane." He says their names like he's tasted them first. "I'm so glad you came. I told Marlowe's people, I said, if George Bauer isn't at this party, the party doesn't count."

"It counts," George says. "The shrimp's cold."

"The shrimp is always cold. That's how you know it's a hotel." Garrett laughs, and George almost does too.

I stop beside Mr. Ward. He gives me no sign, but his shoulders go down a quarter inch, which means he's glad I'm there.

"Ms. Abrams," Garrett says, and turns his blue eyes on me. "The famous Natalie. I hear they're promoting you. Congratulations. Miles has been keeping you a secret for years."

"Thank you, Mr. Sloane. He's been keeping the whole floor a secret. I just have the best view of it."

"Ha. Good." He turns back to George. "Let me say what I came to say, and then I'll leave you to the cold shrimp."

I've heard Garrett pitch before. It's like watching a man pour honey on a table and then ask you to sign where it's pooled.

"Marlowe will put more money in your hand, George. A lot more, up front, on the day you sign. You could walk out of that room and retire tomorrow. Diane could have the boat she's never asked for."

"I don't want a boat," Diane says mildly.

"Everyone wants a boat." He smiles. "Now, Tolliver is a fine company. Good people. They'll keep your plant running, and they'll promise you the moon about it. But a promise is a promise. Cash is cash."

George grunts. He's watching Garrett's hands, not his face. I like him for that.

"And my boy Miles here is the best closer in this city," Garrett goes on. "I trained him, so I can say it. He'll get you every comma you want."

"Thank you," Mr. Ward says. His voice is perfectly even.

"But I'll be honest with you, George, because I'd want someone to be honest with me." Garrett lowers his voice like he's sharing a secret with the entire mezzanine. "He's a cold man, kid. Always has been. Brilliant, loyal, cold as a bank vault. You ask me what's at home waiting for him at night, and the answer is nobody. Nobody at home. That's fine for a lawyer. I just wonder if it's fine for a man who's about to sit at your dinner table and tell you he cares about your people."

Nobody says anything. The ventilation hums. Somewhere below, a glass breaks, and someone cheers.

I look at Mr. Ward. He hasn't moved. His face is the same as it was a minute ago, and that's how I know it landed. When something hits him, he goes still, and the stillness is louder than anything he could say.

He's about to answer. I can see him building the sentence, the careful one with all the corners squared.

I get there first.

"Mr. Ward calls George back inside an hour," I say. "Every time. I know because I keep the log."

Garrett turns, eyebrows up, amused. "I'm sorry?"

"You said nobody's home. Someone's picking up the phone at eleven at night, Mr. Sloane. I'd call that home." I keep my voice level and my hands loose. "Marlowe's last email to Mr. Bauer took nine days. I keep that log too."

George makes a sound like a truck starting. It takes me a second to realize it's a laugh, short and loud, and he claps one big hand on the railing as if the marble might need to hear it.

"Nine days," he says. "That's true. I counted."

"Well." Garrett recovers with a smile that doesn't reach his eyes. "Loyal staff. I always said that was Miles's gift."

"It's the log, Mr. Sloane," I say. "Anyone can keep it."

Diane's mouth twitches. She looks at her husband, then at me, then very briefly at Mr. Ward.

Mr. Ward is looking at me.

It's only a glance. Office glances take a second. This one takes a second and a half, maybe two, and I can feel every part of it. His gray eyes are steady and unreadable, and there's something under the steadiness that I can't name and don't want to.

I look at the railing. The marble is cool under my palm.

"Ms. Abrams," he says.

"Mr. Ward."

That's all. We both go back to being what we are. But the second and a half stays with me for the rest of the conversation, like a pebble in a shoe I can't take off yet.

George and Garrett trade a few more lines about a dinner next week and a site visit. Garrett is smooth. Mr. Ward is exact. I stand on the left and keep my pen capped and my mouth shut, because I've done my one reckless thing for the year.

---

Around ten, the crowd thins, and the carpet starts to smell like feet and spilled wine.

I collect my coat from the check by the stairs. The attendant is a girl my sister's age with a ponytail, and she hands me the ticket stub and says, "Already got it, ma'am."

"Got what?"

"Your coat. The gentleman has it."

I turn around.

Mr. Ward is standing three feet behind me with my gray wool coat over his arm. It's held open, collar up, sleeve toward me, the same way he's held it every time we've left an event for three years. I've never asked him to. He's never asked if I wanted him to.

I used to think it was just manners. Then I thought it was habit. Lately I don't think anything about it, which is the safest place to put a thing.

"I could've gotten it," I say.

"I know."

"You've got a car to bring around."

"It's in the garage. It will wait."

I put my arm into the sleeve. The coat settles on my shoulders without a wrinkle, and he lets go at exactly the moment I don't need him. He steps back. His hands drop to his sides, and I notice them for no good reason. They're long, steady, and clean, with no ring and a thin blue stain down the side of the left thumb.

"You've got ink on you," I say.

"So I do."

"It's the blue pen. I told you not to take the blue one. It leaks."

"It's the only one that works on those glossy Tolliver pages."

"It writes on everything. It just doesn't stop."

"Then it and I have something in common."

I almost laugh. I hold it back and pull my sleeve straight instead.

Then I feel it, the way you feel someone behind you on a train platform when the doors haven't opened yet.

Diane Bauer is coming across the lobby toward us. She isn't hurrying. Her heels click on the marble, and her hand rests lightly on her purse. She's not looking at my face, and she's not looking at Mr. Ward's.

She's looking at his hands.

I follow her eyes down. The coat is on my shoulders and his hands are empty. They're only hands. But she studies them as if she's seen a word written there that she's been trying to spell for an hour.

"Diane," Mr. Ward says, and his tone has gone formal and careful. "Is George ready to leave? I can have the car brought round."

"Oh, George is fine. He's telling someone about a lathe."

"Then I'm happy to wait."

"Mm."

She stops two feet from us. Behind her, near the elevators, I catch a flash of silver hair and a cream pocket square. Garrett Sloane is waiting for his own coat, and he has not once glanced our way, which is how I know he's listening to every word.

Diane looks at Mr. Ward's hands. Then she looks at me, for a long, quiet moment, in the way you'd look at a house you were thinking of buying.

She takes a small breath, and she opens her mouth.


##### CHAPTER 2
# Chapter 2

The coat check girl snaps a rubber band around a stack of stubs. Near the stairs, it is the loudest sound in the building.

It is ten past ten. Diane Bauer has stopped two feet from us, and she is still studying my hands. Ms. Abrams's coat is on her shoulders. I am holding nothing.

"I'm going to be rude," Diane says. "I'm sixty-eight, and I've decided I get one a night."

"It's been a long evening," I say. "You're entitled."

She doesn't answer me. She smiles at Ms. Abrams instead, the way you'd smile at someone you've already decided to like. When she speaks again, she looks at Ms. Abrams but says it to me.

"Bring your girlfriend up to the lake next weekend. I'm giving you the room with the water view."

There is no question in it. Diane has not asked whether anything is true. She has said what she saw and arranged the furniture.

I take in the next two seconds in the order they arrive.

Ms. Abrams draws a breath. She is going to correct it, politely and completely, and she will be right.

By the elevators, Garrett accepts his coat from the attendant without looking at it. He has not turned his head toward us once. He is listening with his whole back.

Then I see what a correction would cost. If I tell Diane she has misread us, the only warm thing she saw tonight becomes a lawyer holding a coat out of habit. She will be gracious about it. She will also remember that Garrett said nobody was home, and that I proved him right within the hour.

George will hear it by Monday, from Garrett, with a joke attached.

The math takes three seconds. The decision takes less. I am already moving.

I put my hand at the center of her back. The wool is warm from her. Under it she is perfectly straight, and she neither leans away nor leans in.

"We'd like that, Diane," I say. "Natalie keeps my calendar, so she'll know whether the date is clear."

The name is easy to say. That is the part I don't like.

Ms. Abrams lets out a breath through her nose, very quietly. When she speaks, her voice is easy, and a stranger would hear nothing wrong.

"I'd have to check," she says. "But I'm the one who checks, so I can tell you it's free."

Diane laughs, low and pleased. "Is it?"

"It is now," I say.

"Then it's settled." She turns her bright, patient eyes on Ms. Abrams. "Friday the twenty-fifth. George is at the plant until all hours on Fridays, so come when you can and stay through Sunday. The lake gets cold by evening. Bring a sweater."

"I will. Thank you, Diane." Ms. Abrams tips her head back to look up at me. "Isn't that right, Miles?"

In three years she has never said my name to my face. She says it now at exactly the weight the moment needs, and no more.

I feel it land somewhere under my collar. I keep my hand exactly where it is.

"It is," I say.

"Wonderful." Diane pats the back of Ms. Abrams's hand, twice. "I'll go and pull George away from his lathe. He'll tell me he knew all along."

"Did he?" Ms. Abrams asks.

"Heavens, no. He thought you were colleagues, the poor man."

She goes. Her heels click across the marble, unhurried, and she doesn't look back.

Garrett passes us a moment later with his coat over one arm. He stops for exactly one breath. His eyes go to my hand on her back, then up to my face.

He doesn't say a word, and that is worse than anything he could have said. He smiles the way he used to when a junior partner made a mistake in front of him, and he walks out through the brass doors.

I wait until they close. Then I take my hand away.

Ms. Abrams doesn't look at me. She fastens the top button of her coat, which was already fastened.

"Car," she says.

"Car," I agree.

---

The dash clock reads 10:41 when I bring the Audi up the garage ramp. By the time we reach the FDR, the river is running along our left, black and flat, with Queens lit up on the far bank.

She sits with her bag on her knees and her eyes on the road. She gave me her address once, in her first week, and has never had to repeat it. Every late night out in three years has ended with me driving her to her door. We have never discussed this either.

We pass the Williamsburg Bridge before either of us speaks. I do not fill the silence. I don't yet know what I would put in it.

"That was not a smart thing to do," she says.

"Which part?"

"Any of it. The hand. The yes. The 'Natalie keeps my calendar.'"

"That last one got a laugh."

"It got a laugh from a woman who's planning our sleeping arrangements." She turns in her seat to look at me. "Say it was a mistake. I'll feel better."

"I can't say that yet."

"Yet?"

"I'm still working out whether it was." I change lanes to pass a cab. "I did the math after I'd already put my hand on you. That's the order it happened in."

"You had three seconds."

"I used them. The trouble is I used them after I'd moved."

She waits. She has the kind of silence that makes a client confess to things he hasn't been asked about. I've watched it work on men with much more to hide.

"Garrett was eight feet away," I say. "If I'd told Diane she was wrong, she'd have heard that the only warm thing she saw tonight was nothing. Garrett would have heard that he was right about me. By Monday George would have it from him, and it would be funny."

"A man says nobody's home, then says no, we aren't together." She nods slowly. "That sounds like a man proving him right."

"Yes."

"I ran the same math while you had your hand on my back. I got the same answer."

"In three seconds. In heels."

"I can count in heels, Mr. Ward."

I almost smile. I'm grateful the road needs me.

"There's something else," I say. "I'd rather say it than have you find it. It wasn't all strategy. I didn't stop to think. I should have, and I didn't."

She looks at me for a moment longer than the sentence needed. She doesn't ask what I mean by it. I'm relieved, and I'm not proud of that.

"Okay," she says.

"Okay?"

"You said it plainly. I'm taking it as said."

We reach the bottom of the island and go down into the tunnel under the harbor. The lights go by overhead in a long yellow row, and the engine note drops and fills the car.

She keeps quiet until we come out the other side.

"So we're doing this," she says.

"We could stop it tomorrow. One call to Diane, and I'd make it myself."

"And Garrett gets his free win, and George wonders what else your side is fudging." She shakes her head. "No. We're doing it. But I want rules."

"I was going to draft some."

"I know. You were going to call them terms."

"They are terms."

"They're rules, Mr. Ward. Normal people have rules." She holds up a finger. "One. No lies we don't need. If Diane asks something we can answer straight, we answer straight."

"That seems right. We only lie when the truth would hurt us."

"We only lie when we have to. That's a smaller thing." She sets a second finger beside the first. "Two. Nothing false in writing. Not an email, not a text, not a note on a gift basket."

"I was going to insist on that."

"I know. I'm saving you the breath."

"Three," I say. "Once the Bauers have signed, we let it fade without a fuss. No reasons given. Just two busy people who drifted apart."

"They'll believe it. They'll say it was your hours."

"They'll be right."

She lets that go by without a word. It's a courtesy, and I notice it.

"Four," she says. "Either of us can call it off whenever we like, with a reason or without one."

"Any day," I say. "I'd ask for a phone call."

"A text. A true one." Her mouth twitches. "'I'm done.' Nothing false in it."

"That would be accepted."

The highway rises on its stilts above the warehouses, and the city falls away on both sides into low brick and dark lots. Her phone lights her face as she turns it over once and sets it back on her knee.

"One more," she says. "It's mine."

"Go on."

"Ellen hears it first. Tomorrow morning, before anyone else at the firm does. Before Garrett has a chance to tell it at lunch."

"That's fast."

"I start on her floor next month. I'm not going to start with something she found out from a partner." Her voice is level. "And if it's going to land on anybody, I want it landing in the open."

I think about it for as long as a green light lasts.

"Eight o'clock," I say. "We both go."

"We both go."

"Agreed."

She nods once and looks back at the road. It is the sort of agreement I have made a hundred times across a table, and it doesn't feel like any of them.

---

Seventy-eighth Street is quiet. One streetlight, a row of narrow brick houses with swept stoops, and a blue glow from the landlord's television on the downstairs curtain.

I stop at the curb. The dash clock says 11:34.

She doesn't get out. She types something into her phone with both thumbs, and she reads it aloud as she goes, which is a courtesy I don't remark on.

"'Ellen. A matter came up at tonight's reception that you should hear from both of us, before anyone else. Could we have fifteen minutes at eight? Natalie.'" She presses send. "Nothing in that is false."

"It's very restrained."

"It's a message to a Managing Partner at midnight. It has to be."

The phone buzzes in her palm before she has put it down. She reads the screen and her eyebrows go up a quarter inch.

"That was under a minute."

"Ellen doesn't sleep. She waits."

"'Come to my office at eight. Bring him.'" She turns the screen toward me, then back. "She didn't ask what it was."

"She'll ask at eight. She asks once, and then she waits for the whole answer."

"I know." Ms. Abrams pulls her bag onto her shoulder. "I'm not looking forward to the whole answer."

"Neither am I."

"Good. That makes two of us who understand the situation."

She opens the door, and the cold comes in with the smell of someone's late dinner. She stops with one foot on the pavement.

"Mr. Ward."

"Yes."

"Thank you for the ride."

"It's what I do."

"I know. That's why I said it." She gets out. "Good night."

"Good night, Ms. Abrams."

The door shuts with the soft, heavy sound it makes when it's closed properly. She goes up the narrow driveway toward the side of the house, her bag bumping her hip. We have used each other's names correctly all the way from the mezzanine to her curb. It is the only part of tonight that went to plan.

I don't pull away. I never do until I see the light.

It comes on in the front window upstairs at 11:37. A shadow crosses the glass once, and the curtain is pulled. She has never remarked on my waiting. I'd say that is how I know she has seen it.

The engine idles. Down the block, a bus sighs at the corner and pulls off.

I find that I am listing things. I know which earring she takes off first on a long call: the left, the one on the phone side. She lays it on the blotter and turns it until the hoop lies flat. I know she stops writing when a client lies, and lets the pen rest one beat before she picks it up again, as if giving the man time to take it back.

None of this is information I went looking for. It accumulated, the way minutes do. I have not said any of it aloud, and tonight I came very close to needing to.

Diane said girlfriend, and I did the math afterward. The math is most of why I said yes.

It is not all of it. Part of me did not want to correct her.

I look at that fact once, without decoration, the way I'd look at a measurement that won't come out right. It does not change the terms. Nothing in the car has changed.

She said "Miles" once tonight. I don't know where to put that.

I put the car in gear and drive home.


##### CHAPTER 3
# Chapter 3

Ellen Kerrigan keeps a bowl of peppermints by her phone, and in three years I have never seen anyone take one. On Friday morning, Miles and I sit in the two chairs facing it.

He's in charcoal. I'm in the dark sheath I wore yesterday, because I didn't sleep enough to think about a second outfit. Neither of us has said a word since the elevator.

"Fifteen minutes," Ellen says. "Go ahead."

Miles starts. He gives it to her in order, the way he'd lay out a timeline for a client. Garrett's remark, Diane's offer, his hand, his yes.

I add the car ride. I tell her about the rules and the fact that they were mine. Ellen doesn't write anything down. She watches us each in turn, and when we run out, she waits another few seconds in case we haven't.

"That's all of it?" she asks.

"That's all of it," Miles says.

"Nothing you'd like to improve before I hear it again?"

"No," I say. "We agreed on the way over. No spin."

"Good. I'd have noticed." She rolls one of the peppermints against the side of the bowl without picking it up. "I have one question. Whose idea was it?"

"Mine," Miles says. "I said yes, and I didn't correct her."

"The terms were mine," I say. "He said yes, and I wrote the rules in the car. If you're sorting out who to blame, start with me."

"I'm not sorting yet." Ellen's mouth moves very slightly. "I'm finding out who I'll be asking, later, if I have to."

"Then ask both of us," Miles says.

"I intend to." She sits back. "Here's what I'll allow. Nothing false in writing. Not in an email, not in a text, and not in the client file. If it's written down, it's true, or it isn't written down."

"That's already our second rule," I say.

"I know. That's why I'm not changing it." She looks at me. "Natalie, you stay on Bauer as the person the Bauers already trust, and only until the sale is signed. Think of it as handing the client over. You're not on the legal team, and you don't join it again."

"Understood."

"And if this goes wrong, the firm pays for it. You two pay first, and I'll be standing right behind you, not in front. Is that clear?"

"Yes," Miles says.

"Yes," I say.

Ellen nods, and for a moment I think we're done. Then she says my name again, and her voice changes by a hair.

"The Operations job starts on October nineteenth. I'm going to judge it on the work. Not on this, and not on who you sat beside for three years."

"That's what I want," I say. It comes out faster than I mean it to.

"I know it is. That's why I'm telling you now." She picks up her pen, which means the meeting is over. "Take a peppermint on your way out."

I don't take one. Miles doesn't either. We walk down the hall side by side, and he holds the stairwell door for me, the way he's done a thousand times.

"Ms. Abrams," he says, at the elevator.

"Mr. Ward."

That is all either of us says until the doors open on thirty-four.

---

A manila folder is waiting on my desk with a yellow tab on it. It's from Ellen's office, and it came up while we were downstairs.

I sit down in my chair, facing the hall, and open it. It's the changeover plan for the firm's billing system, with a sticky note on top in Ellen's assistant's neat hand. Shadow this. Starts the nineteenth. Questions to Deshawn Pruitt.

I'm glad to have it. After the last hour, I'd have been glad of a phone book.

The first twenty pages are what I expected. Old records move to the new system on Friday the second, and the new system goes live on Monday, October fifth. There are charts for the schedule and a list of who needs training.

On page twenty-three, there's a line that stops me. One account is set to mail out its old invoices a second time when its records are moved. It's the hospital group, the big regional one that belongs to Mr. Halloran's practice. It's the biggest client on the page.

I read the line three times. Then I pick up the phone and dial Deshawn's extension.

"Billing systems, Deshawn."

"Natalie Abrams, upstairs. I'm reading the changeover plan Ellen's office sent me. Page twenty-three, the hospital group account. Does the move re-send their old bills?"

"Oh. That one." He sounds relaxed, a man with a dozen of these a day. "It's being taken care of."

"Handled how?"

"We've got a person on it. It'll be turned off before the move."

"Who's the person?"

"One of the vendor's people. Don't worry about it. It's on the list."

I thank him and hang up. I'm not worried. I'm something quieter than worried, which is that I've heard that phrase before. "Taken care of" is what my landlord says about the front-hall light every September. By October, I'm climbing the stairs in the dark.

I take my own legal pad out of the cabinet under my desk, next to the black heels. It's a plain yellow one, not firm paper. On the first page, I write the date, the account, the page number, and the setting. Then I write what Deshawn said to me and when he said it: Friday, September 18, just before lunch.

I draw a box around it. This pad goes with me to thirty-one. Nobody else will read it, and that's the point.

At twenty to twelve, the glass door behind me opens. Miles doesn't come out so much as stop in it.

"Diane's email came," he says. "She's sent directions and a note about dinner. I've drafted an answer. I'd like you to read it before it goes."

"Because of Ellen."

"Because of Ellen. Everything we send to the Bauers now has two readers." He lays a sheet of paper on my desk, and he doesn't leave. I'm not sure he knows he's standing there.

I read it. It's short, and it's polite. The first lines thank Diane for the directions and confirm that we'll arrive Friday evening. Then there's one sentence I stop on.

"'Natalie has been looking forward to the lake all week,'" I read out loud.

"It's warm."

"It's not true."

"She's been quite busy. It's nearly true."

"Nearly isn't a word that Ellen allows in writing." I pick up my pen and draw one clean line through the sentence. "I've talked about a lot of things all week. The lake was never on the list."

"All right." He doesn't argue. He looks at the line instead of at me.

I keep reading. At the bottom, there's another sentence. "Natalie sends her warm thanks."

"Warm," I say.

"It's an ordinary adjective."

"Not for me." I cross it out. "Diane has never gotten a warm thank-you from me in her life. She'd know right away that something was wrong."

"She'd notice?"

"She'd notice it from the lake, and she'd pass it to George." I hand the page back. "Put 'thanks.' It can be a very plain 'thanks.'"

"Plain," he says. "I'll try to keep it from sounding like a ransom note."

"If it does, that's closer to how I actually write."

"I'll tell her you said so."

"Please don't."

He takes the page. At the glass door, he turns around, and I think he's going to say something else. He doesn't. He goes back in, and the door sighs shut behind him.

I look at the line I drew through his sentence. It's very neat, which means I drew it carefully. I sit with that for a moment, and then I go back to work.

---

By seven, the thirty-fourth floor has emptied out. The pantry has started to smell of burnt coffee, which means the cleaners haven't come yet. A vacuum starts up somewhere to the south, then stops.

I bring a blank three-ring binder and a pack of tab dividers into Miles's office. He asked me to work in here tonight, after the calls from London finished. He's at the desk, and I take the low table beside the bookcase.

The binder is for my replacement. Nobody has hired one yet, and I'm already writing for her. It's something I'd want in her place, three years of the unwritten rules of this desk, so the first week doesn't cost her what mine cost me.

I label the first tab. Calls. Then another. Calendar. I'm halfway through the third when I notice he's stopped typing.

"What's that?" he asks.

"Your handover." I don't look up. "For whoever sits outside that door when I'm gone. It's separate from my own notes. She gets all the useful parts and none of the opinions."

"There are opinions?"

"There will be. Don't read it until it's done."

"I wouldn't dream of it." He pauses. "Ms. Abrams."

"Yes?"

"Natalie."

I stop writing. He said it the way he'd test a clause in a contract, with every syllable held at arm's length. It's careful. It's almost formal.

"That was stiff," I say.

"I know."

"Say it again, but like you've said it before."

"I haven't said it before."

"Then say it like you're going to."

He looks at me across the office. He doesn't smile, but something around his eyes lets go a little.

"Natalie," he says. It's better. It's still a test.

I tap the tab dividers into a neat stack. It's the only thing in reach, and it's something to do with my hands.

"Miles," I say.

It comes out as stiff as his did. I hear it land in the room, and neither of us moves.

"Good," he says. "That's fine."

"It's not fine. It sounds like a hostage reading a statement."

"It sounds like two people reading from the same script. In front of Diane, that's all we need." He tilts his head. "In private, I'd suggest we practice. It shouldn't have to be a performance by Friday."

"Practice." I think about it. It's sensible, and I hate that it's sensible. "All right. First names when it's just us. Only as rehearsal."

"Only as rehearsal."

"And with anyone else at the firm around, I'm still Ms. Abrams and you're still Mr. Ward. Ellen is the only exception."

"Agreed." He turns his chair a few degrees toward me. "Then there's one more thing, and I'd rather ask it now. Diane will ask us questions. About how we met, what we do on weekends, what we like. We won't be able to answer them well from where we are."

"We're a boss and his secretary. We know each other's schedules, and nothing else."

"I think we need to learn each other. Before Friday." He says it flatly, in the voice he uses to propose a deadline. "A working session. A day, if you can spare it."

I should say it's a bad idea. Instead, I'm already looking for a place where it can happen.

His apartment is out. I know that before I finish thinking it. So is mine, and so is a restaurant with a candle on the table.

"Tomorrow," I say. "Saturday. Ten o'clock, in the big conference room down the hall. Bring something to write on."

"The walnut table."

"The walnut table, the empty floor, and a pot of whatever's left in the pantry." I pick up my pen again. "It's work. It should look like work."

"It's a reasonable plan."

"It's a plan I've made twice already, in my head. I'm just saying it out loud."

"Ten, then," he says. A moment passes. "Natalie."

"Miles," I say. It's a little less stiff the second time.

I turn back to the binder and start writing the next tab.
