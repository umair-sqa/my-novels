# Review: Wolf God Ch1 "The Runt" (draft v1)
File: /workspace/worldbuilding/wolfgod/chapters/ch01_the_runt.md
sha256: 082de4e80d720ae2a06c1edbb8269244156e6ba3f3c76157170837e6c03a7fe3. This matches the writer's 082de4e8…7fe3.
Body words (sed 1d | wc -w): 3,454. That clears the 3,000 floor; the writer's figure of 3,448 is slightly off.

## VERDICT: FAIL (8 must-fixes). Scores: Story 8, Copy 6, Engagement 8.5

## Key counts
| Check | Count | Limit | Status |
|---|---|---|---|
| Straight quotes/apostrophes | 31 lines, all straight; 0 curly | curly only | FAIL |
| "grey" | 3 (L293, L353, L449) | 0 | FAIL |
| Em dashes | 0 | ≤5, unspaced | OK |
| Similes | 6 (L5 like wet roots, L31 like fruit, L131 like a cub, L219 like a fallen branch, L307 rough as bark, L395 like slow water) | ≤4 | FAIL |
| "did not"/"didn't" | 39 | ~15 | FAIL |
| "the way" | 6 | ≤8 | OK |
| Sentences starting "Not" | 13 | ~10 | FLAG |
| "Not X. Not Y." fragments | 3 (L137, L421, L467) | 0 | FAIL |
| Paragraphs >70 / >90 words | 0 / 0 | | OK |

## Pass 1: Story (8)
The hook (the swinging world, the carry, the drop) is strong. The pacing runs cleanly from the fall to the crawl, the den, the teat line, the elders, the death and the final lines. The ending hook ("never be the one left behind") delivers the plan's purpose line exactly. The narration contains no level, rank, aura, Sovereign or Moon-Walker. Litter of four, torn ear and "grey runt" all match book1_outline_v3. Lore checks:
- The intruder stays unidentified.
- The tribute stays "goes up the mountain".
- "Which god?" goes unanswered (R-32).
- The new skin has no mechanism (Q1 PROPOSAL).
- Endurance is shown only as will.
All unresolved lore stays ambiguous, and none of it is a must-fix; it remains flagged in the notes as PENDING UMAIR. I found no borrowed names, techniques or dialogue.
The one story-logic slip is the carrying order (MF-1).

## Pass 2: Copy (6). See the must-fixes.
## Pass 3: Engagement (8.5)
- The interiority is vivid and the senses do the work (scent and sound for a cub whose eyes are still sealed).
- There is tension in every scene, and the elders' dialogue carries real subtext.
- A little humor: "He'll be loud", the big one's squeaking yawn.
- The rhythm varies.
- The main tic is the overuse of negation ("did not", "Not …"), which MF-5 and MF-6 address.

## MUST-FIXES
**MF-1 (logic, L31 and L33).** L31 says the sick one was still in the old den when she lifted him, but L33 says she took it before him, so he was the last after all. That contradicts L29.
- L31 current: "The sick one was still back there when she lifted him."
- L31 replacement: "The sick one had been beside him until her last trip before his."
- L33 can stay as written.

**MF-2 (logic, L463).** "Looked" is impossible because his eyes are sealed (L293).
- Current: "He looked at it with his sealed eyes for a long time."
- Replacement: "He faced it with his sealed eyes for a long time."

**MF-3 (grammar, L441).** "Lay" is the wrong verb here; it should be "laid".
- Current: "She lay her head back down on her paws,"
- Replacement: "She laid her head back down on her paws,"

**MF-4 (tense, L25).** These are prior events inside the flashback, so they need "had".
- Current: "She came back. She took another."
- Replacement: "She had come back. She had taken another."

**MF-5 (name consistency, L453).** "The big wolf" collides with "the big one", which is the cub's label.
- Current: "The big wolf came past her, carefully, along the wall."
- Replacement: "The rough-voiced wolf came past her, carefully, along the wall."

**MF-6 ("Not X. Not Y." fragments).**
- L137 current: "Not close. Not yet. But somewhere on the slope,"
- L137 replacement: "It was still far off, but somewhere on the slope,"
- L421 current: "Not cold like the rain. Not cold like the runnel. A different cold, one that did not shake, and did not come from outside."
- L421 replacement: "This was a different cold from the rain or the runnel, one that never shook and never came from outside."
- L467 current: "Not under his mother's leg, where he had slept the night before. Not at the edge, near the cold."
- L467 replacement: "He passed the gap under his mother's leg, where he had slept the night before, and the edge, near the cold."
- These fixes also bring the count of sentences starting "Not" down to 9.

**MF-7 (style sheet).** Use "gray", not "grey", and curly quotes only.
- L293: "turned grey" → "turned gray".
- L353: "Grey. Thin." → "Gray. Thin."
- L449: "Grey light again." → "Gray light again."
- Convert every straight " and ' to curly. That covers all dialogue from L305 to L381 plus the apostrophes at L251, L265 and L329, among others. Running `smartypants` or `sed` and then checking the result visually is fine.

**MF-8 (counts).** There are 6 similes against a limit of 4, and 39 "did not"s against about 15.
- Similes:
  - L307 current: "It was a low voice, rough as bark."
  - L307 replacement: "It was a low, rough voice."
  - L395 current: "his mother's heartbeat moved under all of it like slow water."
  - L395 replacement: "his mother's heartbeat moved slowly under all of it."
- "Did not": MF-6 removes 2 at L421. Make these further cuts (≥22 more) to reach ~15:
  - L9 → "He only knew it was cold, and it never stopped."
  - L13 → "the rain was nothing."
  - L47 → "then something hard that held."
  - L81 → "He had no word for where."
  - L101 → "The third time he couldn't even get his chest up."
  - L117 → "Up had failed."
  - L123 → "and it never slid away under his paws."
  - L139 → "He kept silent. He kept still."
  - L175 → "He had no legs left to reach it."
  - L193 → "Her tongue kept going."
  - L199 → delete the line "He did not understand it." (L201 "He remembered it." still lands).
  - L221 → "No growl. No snap." Or better, to avoid another fragment pair: "She neither growled nor snapped."
  - L227 → "Her muscles stayed tight."
  - L247 → "The big one never even stopped feeding."
  - L281 → "The big one slept on."
  - L287 → "and kept still."
  - L301 → "They stayed at the entrance."
  - L307 → "The word meant nothing to him."
  - L325 → "A mountain meant nothing to him."
  - L355 → "That meant nothing to him."
  - L425 → "It never pushed back."
  - L471 → "and refused to be moved."
  - L479 → "He stayed awake."
  - Keep the short beats "She did not." (L71), "He did not." (L253), "It did not." (L429) and "She did not come." (L437), because they are deliberate.
  - The result is about 15.

## Not must-fixes (optional)
L251: "quicker than him" is acceptable in this voice.
