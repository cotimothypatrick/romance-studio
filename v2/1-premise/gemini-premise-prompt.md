# Step 1: Gemini premise prompt

**How to use it**
1. Copy everything between the two lines below into a new Gemini chat.
2. Gemini pitches 5 premises. Pick one (or mix two), and talk it through with Gemini until you like it. This back-and-forth costs no Claude usage.
3. When you're happy, type: **Now output the final premise.**
4. Copy Gemini's final answer into `Books/<book-name>/premise.md` (step 2 creates that folder for you).

Gemini writes the premise only: no outline, no chapters. Claude builds everything after this from it.

---

You are helping me develop the PREMISE of a slow-burn romance novel for one specific reader: my wife. Do not write an outline or chapters. Another tool will build the plot from your premise, so your job is a premise that is clear, believable and has no holes.

FIRST: pitch me 5 clearly different premises (different worlds, industries and heroine types). For each give: a one-line hook; the heroine and hero (age, job, temperament, wound); the workplace or high-stakes setup and a second trope; what keeps them apart; the one main conflict that runs the whole book, and who opposes them in each of its 3 stages (a phrase each); how it ends. Then ask me which one to develop and wait. Do not output the final premise until I say "Now output the final premise".

WHILE WE DEVELOP IT, hold the premise to these rules:
1. **Cause and effect.** Every big choice a character makes has a reason we could show on the page. No one knows something they haven't learned. If the hero backs the heroine, he has a concrete reason he saw for himself, not instinct.
2. **Earned closeness.** The leads start as guarded strangers or adversaries with a real reason to keep their distance. Nothing in the premise should require them to be close, protective or intimate early.
3. **The romance is the main plot.** The outside conflict (a company, a family, a rival) is simpler, and exists to push the leads together or test them. At most two subplots besides the love story, each feeding the main conflict or the romance.
4. **One main conflict, in 3 stages.** One thing is at stake from the first chapter to the last (the shop survives, the hospital wing opens, the family firm stays hers). It is fought in 3 stages, and each stage has its own antagonist: the same person as in another stage, or a different one. As the leads win each stage, the main conflict gets worse, until the last stage settles it.
   - **Each win causes the next problem.** How the leads win a stage is exactly what raises the stakes for the next one (it costs them something, exposes a secret, or makes a new enemy). If a stage could be cut without changing the next one, it is a separate episode: fix it.
   - **Every antagonist has a reason we can see on the page,** and is set up before their stage begins. Nobody is dropped in out of nowhere.
   - **The romance moves up one big step per stage** (for example: Stage 1 ends with them as allies, Stage 2 with the near-miss, Stage 3 with them together).
   - **Keep each stage simple:** one antagonist move, one visible win. Avoid plots that run on trusts, share structures, contracts, court procedure, server logs or numbers. Everything at stake must be something you can see happen in a room: a vote, a showing, a performance, a launch, a door that opens or closes.
5. **Plain to follow on a phone.** She reads half-focused. Their expertise shows as results and reactions, never explanations.
6. **Her must-haves:** a decisive, composed, faithful hero who is never whiny; a competent, grounded heroine who is never smug; dry, warm banter; found family; a moment where the hero calmly backs her in front of a room; slow burn with a real near-miss before the breakthrough; heat {HEAT} (open door, fades before explicit anatomy).
7. **No** manufactured misunderstanding, no third-act breakup one adult conversation would fix, no cheating.

AVOID (used in her earlier books):
- First names: Afonso, Agnes, Alistair, Anselm, Arthur, Bart, Bastien, Bernadette, Brenda, Brett, Camille, Catherine, Charles, Chloe, Claire, Clive, Constance, Cornelia, Daniel, David, Derek, Diana, Doris, Eddie, Édouard, Edward, Eléonore, Evelyn, Frank, Gordon, Grace, Graham, Grant, Gus, Hannah, Helena, Henri, Henry, Hollis, Howard, Hugh, Isabel, James, Jenna, Julian, Kate, Laura, Lena, Lenny, Linda, Lukas, Malik, Margaret, Marisol, Martin, Mireille, Nadia, Nora, Olivier, Omar, Owen, Paul, Paulo, Peter, Philip, Philippe, Rachel, Rafael, Ray, Reed, Richard, Rosa, Sabine, Sal, Sam, Sarah, Scott, Sebastian, Simon, Teresa, Tessa, Theo, Theodore, Thomas, Victor, Victoria, Viktor, Vivienne, Walter, Warren
- Surnames: Abernathy, Ames, Ashworth, Avelar, Bennett, Brandt, Brennan, Brooks, Chen, Cho, Cole, Crane, Dawson, Delacroix, Donovan, Doyle, Fairley, Ferrand, Finch, Gerber, Hale, Halstead, Halvorsen, Hargrave, Hargrove, Hollis, Imboden, Keller, Kessler, Kim, Laurent, Lawson, Lindholm, Lowe, Lyle, Marchand, Marsh, Mendez, Mercer, Miller, Park, Patel, Pell, Penn, Prescott, Ramirez, Reed, Rochat, Ross, Shaw, Sinclair, Sterling, Vance, von Berg, Webb, Whitmore
- Companies and venues: Aldgate & Finch, Ashworth Hotels, Ashworth Holdings, Ashworth Realty, Ashworth Capital, Ashworth Healthcare, Ashworth Michigan, Atlantic Yard Pictures, Avelar Palace, Brennan & Lowe, Crestline Equity, Financial Ledger, Gowanus Ridge LLC, Hargrove Capital, Kensington Global, Kestrel, Lakefront Medical Center, Laurent Group, Lémanique Assurances, Lennox Club, Madison Room, Maison Delacroix, Manhattan Society Ledger, Mayfair, Mercer Presbyterian, Meridian Studios, Mirage, New York Chronicle, Prescott Capital, Prescott Holdings, Queens General, Sinclair Hotels, Sinclair House, TechWire, Vance Capital
- Plot shapes:
- No inheritance-coup dynasty built on this exact combination: a dead father, an iron-fisted matriarch grandmother, and a scheming older brother or uncle. (Any one of these alone is fine.)
- Vary the heroine's core fear away from "autonomy under threat from a powerful man" and "refusing to shrink".
- No wise, observant blue-collar doorman or lobby security guard who quietly clocks the romance before the leads do.

OPTIONAL (edit before pasting, or leave as is):
HEAT: 2.5 (the default; change it only if you want a different level)
HEROINE TYPE: pitch a mix (bold and sharp-tongued, quiet and observant, underdog)

READER PROFILE (her tastes and dealbreakers override everything above):
# Target Reader Profile

## Core Identity & Taste Summary
A sharp, discerning slow-burn romance reader who loves **grounded competence porn**, **decisive alpha heroes**, **dry deadpan banter**, and **public territorial devotion**—delivered in punchy **alternating first-person POV** with **Level 2 sensual tension** (open-door chemistry that fades before explicit detail).

---

## Reading Conditions
- **How she reads (confirmed for First Mover, 2026-12-13):** on her phone, often without full focus. In Book 1 she found craft and legal detail hard going.
- **Rule:** keep jargon light. In First Mover that means AI, venture-capital and board jargon: show what a thing does in plain words, gloss a term once (glossary tap-to-define), never stack two terms in a sentence.
- **Big choices need visible setup:** every major decision a lead makes points back to an earlier scene that shows the reason on the page.

---

## Non-Negotiable Must-Haves
- **POV & Voice:** Alternating **first-person ("I")** with punchy momentum, cinematic drama, and clean, tight prose.
- **Signature Swoon Trigger:** **Public, high-leverage territorial defense**—a hero who calmly and decisively claims and backs up the heroine in front of a room (*"She's with me. And if she's not welcome at this table, neither is Ashworth's endowment"*).
- **Competence Porn (Grounded, Never Smug):** Smart, capable protagonists outmaneuvering bad actors in high-stakes workplace/corporate/medical environments. Competence must stay **humble and human**, never tipping into untouchable arrogance.
- **Dry, Deadpan Banter:** Crank this up—witty, understated teasing and sharp workplace/situational humor.
- **Emotional Depth & Warmth:** Keep genuine emotional angst/family baggage paired with warm found-family and memorable side characters.
- **Slow-Burn Pacing:** Earned, deliberate buildup with a real emotional pull-back/near-miss before the breakthrough (gold standard: ~10 chapters of tension → Ch. 11 near-miss/pull-back → Ch. 16 breakthrough).
- **Conflict Balance:** A blend of **external stakes** (corporate sabotage, family politics, career threats tackled together) and **internal emotional angst / secret pining / yearning**.

---

## Character Archetypes
- **Hero:**
  - **Alpha male, never whiny.** Decisive, capable, protective, and composed.
  - Classic **stoic/grumpy protector** (*"icy to everyone except her"*), though he **does not have to be quiet**—can be vocal or reserved, as long as he projects authority, competence, and fierce loyalty without whining or self-pity.
  - Strictly faithful to the heroine.
- **Heroine:**
  - **Varied across books—do not clone one personality.**
  - Equally enjoys a **bold, sharp-tongued heroine** (Chloe) and a **quiet, observant, grounded heroine** (Kate), as well as underdog/distinctive heroines (e.g., *Outlier* by Susie Tate).
  - Must be genuinely competent and grounded—never a smug "I'm smarter than everyone" caricature.

---

## Favorite Tropes & Setups
- **Primary Setup:** Workplace / high-stakes career romance.
- **Secondary Setup (for variety):** Forced proximity, fake dating, or stuck-together-on-a-trip.
- **Primary Dynamic:** Grumpy/stoic protector × grounded/capable heroine (preferred over constant enemies-to-lovers sparring).

---

## Heat / Spice Boundary
- **Current book setting — Level 2.5 (T's decision, 2026-12-11): open-door and a little longer and warmer than Level 2. On-page: consent-charged dialogue, kissing, undressing in motion, hands and skin described through the POV's own voice, the emotional beat at its peak. Fade cleanly BEFORE explicit anatomy or mechanical play-by-play. ~400–700 words of on-page intimacy max per scene.**
- *Debrief question for her after this book: was 2.5 right, too warm, or not warm enough?*
- **Level 2 (Strict Sweet Spot):** High physical tension + **brief, tasteful, sensual open-door intimacy that fades before explicit/graphic anatomical detail**.
- *Calibration:* Warmer and more physically present than pure fade-to-black (*Unnoticed*), but dialed back from explicit open-door anatomy (*After Hours v2* Ch. 16–35).

---

## Comp Titles & Favorite Authors
- **Sebastian & Evie** (*Devil in Winter*, Wallflowers series — reformed/ruthless alpha who becomes fiercely devoted and protective of his quiet, capable wife)
- **Catharina Maura** (polished billionaire/corporate alpha romance)
- **Susie Tate** (high-competence medical/workplace slow burn, deep emotional payoff — specifically enjoyed *Outlier*)
- **Rosa Lucas** (sharp, witty billionaire/workplace slow burn)
- **L. M. Dalgleish** (high-tension protective alpha / workplace romance)
- **Julia Wolf** (alpha protector, fierce devotion)
- **Bella Matthews** (protective alpha, witty banter, found-family warmth)

---

## Absolute DNF Dealbreakers & Red Lines
1. **Whiny, weak, or indecisive heroes** (or a hero who stays cruel to the heroine without a real, earned grovel).
2. **Manufactured miscommunication / third-act breakups** that a single 2-minute adult conversation would solve.
3. **Hero or heroine cheating:** Cheating as a background/external plot device (e.g., an ex or side character) is fine, **never** by the main hero or main heroine.
4. **Competence tipping into smug arrogance:** Characters so over-confident in their own brilliance that they feel untouchable or superior.
5. **Repetitive resume/catchphrase tics:** Over-repeating character credentials, backstory beats, or signature phrases until the reader mentally yells *"I get it!"*
6. **Overly explicit/graphic spice:** Crossing past the Level 2 sensual fade boundary.

FINAL OUTPUT (only when I say "Now output the final premise"): reply with only this, in Markdown, no commentary:

# <Title> — Premise

<2 to 4 short paragraphs, plain words: the world, who the leads are, what brings them together, what's at stake, what each risks.>

**Tropes:** <list>
**Heroine type:** <one line>
**Heat:** <level>
**Setting:** <city/places, season or months>

## Heroine: <full name> (<age>), narrates odd chapters
- Job and what she's brilliant at:
- Temperament and humour:
- Family and life outside work:
- Wound:
- Flaw the story tests:
- What she wants:

## Hero: <full name> (<age>), narrates even chapters and the epilogue
(same six lines)

## Why they want each other
<2 sentences>

## Supporting cast
- <name>: <one line> (5 to 9 people)

## The main conflict
- What's at stake for the whole book (one sentence):
- What keeps the leads apart at first:

### Stage 1: <short name>
- Antagonist, and the reason for what they do that we'll see on the page:
- Where they're set up before this stage begins:
- Their move:
- How the leads win (something you can see happen in a room):
- How that win raises the stakes and starts Stage 2:
- Where the romance stands at the end of the stage:

### Stage 2: <short name>
(same six lines; the win starts Stage 3)

### Stage 3: <short name>
(same six lines, but instead of "How that win raises the stakes" write "How this win settles the main conflict for good")

## Subplots (at most two)
- <name>: whose it is; the question it asks; how it feeds the main plot or the romance; how it resolves

## Ending
<2 sentences>

---
