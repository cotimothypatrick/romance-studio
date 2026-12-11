# Slow-Burn Romance Studio — Prose Style Guide (Reconciled)

*Cross-validated across 5 blind prose rounds (Banter, Quiet Yearning, Emotional Conflict, Intimacy, and Cross-Validation) and reconciled with studio/reader-profile.md (alternating first-person present tense, warm-underneath dry deadpan banter, Level 2 sensual fade) and studio/craft-guardrails.md.*

## 1. Core Voice Rules

- **POV & Tense:** **Alternating first-person ("I"), present tense** (one POV per chapter). Stay tightly anchored to what the POV narrator notices physically and emotionally in the moment without drifting into omniscient commentary.

- **Dual-POV Separation:** Narrator A and Narrator B must have distinct sentence rhythm, humor style, and metaphor domains so a reader can identify who is narrating without looking at the chapter header (verified via the Midpoint and Part 3 POV Blind Test).

- **Dialogue-to-Narration Ratio:** Aim for **50–65% dialogue** across almost every scene type—including quiet yearning and intimate moments. Avoid long silent stretches of pure description or pure internal monologue; talking is what keeps scenes feeling alive and effortless to read.

- **Sentence Rhythm & Momentum:** Keep paragraphs short (1–3 sentences) and alternate spoken lines with quick, recognizable physical beats. Sentences should move cleanly forward so the prose never feels heavy or dragging.

- **Voice & Register:** Grounded, warm, and conversational. Characters should sound like real people talking—never like sitcom writers trading overly clever zingers and never like poets delivering speeches.

- **Interiority & Atmosphere (Round 5 Calibration):** Light atmospheric details and brief, grounded emotional interiority *work well* when they frame active dialogue (1–2 sentences max at a time). They fail when they replace dialogue or inflate into ornate metaphors.

- **Behavioral Realism & Attentiveness (Round 5 Rule):** Never sacrifice believable, thoughtful character behavior for a cute beat. If a practical problem comes up (e.g., an umbrella in the trunk during a downpour), a romantic lead must react with genuine care and common sense—passivity or obliviousness breaks immersion immediately.

- **Reader Clarity: Tap-to-Define (T's reader, revised 2026-12-11):** The reader is not a watchmaker and doesn't speak French, but she found inline explanations heavy-handed. So the prose stays clean and the **reader page** explains: every craft term and foreign phrase must be registered in `studio/glossary.yaml`, and `tools/build_reader.py` turns each one into a tappable word with a pop-up definition. In the prose itself:
  - Don't stop the scene to define a term or translate a phrase. Explain only when it is natural in the narrator's voice or in banter (Camille explaining something to Henri is fine; Camille explaining it to the reader is not).
  - Prefer plain words ("the screw heads") over a technical term that would appear only once.
  - Keep foreign phrases rare and recurring, so the reader meets a small set again and again rather than new ones every chapter.
  - Keep the technical bar low: aim for **no more than ~12 distinct craft terms per chapter** (French phrases don't count), and introduce new ones gradually (a few per chapter) rather than in clusters. `build_reader.py` prints the count. Reuse terms the reader already knows before reaching for a new one.

## 2. Scene-by-Scene Prose Rules

### Everyday Banter & Friction

- **Tone (Reconciled):** **Warm-underneath dry deadpan banter.** Let humor come from understated, dry observations and real, slightly absurd physical situations with genuine affection and care underneath—never cold, hostile, smug, or clipped sitcom snark.

- **Pacing:** Natural back-and-forth momentum. Let dry teasing bounce naturally between two competent people who actually like each other.

- **Physical Grounding:** Weave small, embodied details directly into dialogue beats (e.g., a muffled voice behind a cushion, braced shoulders, a grin despite the effort).

### Quiet Yearning & Subtext

- **Keep Them Talking:** Never let a yearning scene go completely silent. Even two or three quiet, understated lines of dialogue carry far more pull than three paragraphs of wordless staring.

- **Show Through Micro-Actions + Light Atmosphere:** Pair short spoken lines with concrete physical tells (lingering fingers on a mug handle, leaning close without touching, thumb tracing a rim) and at most a light touch of setting/interiority to hold the quiet tension.

- **Subtext Over Explanation:** Let the gap between what they say ("You should probably get some sleep" / "Must be the rain") and what they do (not moving an inch) carry the romantic weight.

### Emotional Vulnerability & Conflict

- **Emotional Weight:** Blend **direct, candid honesty** with **understated restraint**. Let the guarded character crack open in short, plainspoken admissions rather than sweeping speeches.

- **Cut Before the Monologue:** Stop once the raw truth lands ("Because I'm terrified of messing this up" / "The part where someone actually asks"). Do not pad the confession with a multi-sentence backstory explanation or a neat summary of what it means (never exceed 6 uninterrupted lines of monologue).

- **Grounding Beats:** Anchor vulnerable lines in everyday nervous habits—staring at the floor, rubbing the back of the neck, fidgeting with keys—so the emotion feels earned and real.

### Intimate / High-Tension Scenes (Level 2 — Strict Sweet Spot)

- **Heat Boundary:** **Brief, tasteful, sensual open-door intimacy that fades cleanly before explicit anatomical detail.** Warmer and more physically present than strict closed-door fade-to-black, but never crossing into graphic Level 4+ anatomy or mechanical play-by-play.

- **Pacing:** Slow, breathless, and anticipation-driven—not a sudden, silent lunge.

- **Dialogue During Intimacy:** Keep quiet, grounded, consent-charged dialogue in the buildup ("If you're going to tell me to stop, you should probably do it now." / "I wasn't going to."). The spoken check-in heightens tension far more than wordless grabbing.

- **Register Lock & Fresh Blocking:** Preserve each POV character's baseline vocabulary, humor, and syntax—never shift into generic bodice-ripper clichés ("straight over the edge," "waves," "shattered"). Never recycle physical blocking across scenes (log beats in used_intimacy_beats).

- **Physical Focus:** Prioritize crisp, specific micro-actions (catching a wrist, fingers curling into a shirt, warmth before a kiss) over heavy sensory cataloging or abstract poetic metaphors.

## 3. Banned Clichés, "Ick" Patterns & Realism Traps

- **Silent Walls of Prose:** Multi-paragraph stretches with zero dialogue, especially in yearning or intimate scenes ("feels dragging to read").

- **Flowery / Over-Lyrical Metaphors:** Avoid decorative, poetic phrasing that pulls the reader out of the moment (e.g., *"streetlights bled gold,"* *"carrying the weight of every winter he'd survived alone,"* *"tenderness starts to feel like a trap,"* *"felt less like a spark and more like coming home"*).

- **Sitcom-Snark & Smug Repartee:** Avoid overly rehearsed, hyper-articulate comebacks, cold/clipped hostility, or competence tipping into smug arrogance.

- **Speechifying During Vulnerability:** Avoid long, self-analyzing trauma monologues or narrator wrap-ups (e.g., *"The honesty hung between them, raw and bare"*). Let the short honest line stand on its own.

- **Silent, Urgent Grabbing:** Avoid sudden, wordless physical escalation with no emotional/verbal check-in.

- **Thoughtless Lead Logic:** Never have a romantic lead point out an inconvenience for the other character without offering to help when a genuinely caring person would.

- **Automated Slop Patterns:** Enforce all Hard Bans and Frequency Caps in scripts/lint_prose.py (no "breath I didn't realize I was holding," no "temperature drops ten degrees," no "without raising my voice," no razor-\* modifiers, no repeated resume/credential tics).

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

### Gold Sample 4 — Intimate / High-Tension Scene (Claire's POV — Level 2 Sensual Fade)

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
