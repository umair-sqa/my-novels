# Chapter 25, editorial and continuity review (draft v1, round 1 of 2)
File: the-shadow-that-cultivates 2/_pipeline/drafts/chapter_25_v1.md · SHA-256: b2b1e7cd922ee819e97a1cf76b45365b744178333ce199da0596ab5604de85d0 · Words: 3,457 (style_check; 3,452 body) · Reviewed: 2026-11-10

Plan: `plans/arc/bundles/s1-a3_ch24-29.md` §Ch25 "Two Outlines" (with its Facing line), read with `plans/arc/saga_ch24-100_master_v1.md` §2, §3, §6 and §7. Decisions: `decisions.md` D-10 to D-21. Using an approved default isn't flagged here. I re-read `rules.md` after its 15:00 update, which adds the D-20 text (Two Outlines "may climb a wall"; "near its limit it stops answering").

Previous chapter: `_pipeline/drafts/chapter_24_v2.md` (PASS, ef0ee21c…3494). There's no Ch26 yet. I checked the writer report (`reports/ch25_writer_v1.md`) claim by claim rather than taking it as given.

Other sources read:
- Ch5 and Ch6:195
- Ch7:80–135
- Ch8:253–321 and Ch9:39
- Ch15:240–286
- Ch16
- Ch17:60–76 and :244–252
- Ch18, all of it
- Ch21
- Ch23:1–48
- The bible's rules.md (§Seal Lantern, Notes) and open_questions.md:75 (P-18b)

Line numbers for chapters are file lines in `chapters/`.

## Must-fixes
1. **[continuity: timekeeping]** Three lines carry the stroke count:
   - "By the last drum before the gray there were four strokes on the floor, and they made one." (27)
   - "and four strokes of chalk that were one." (31)
   - "whether there were six or nine" (133)

   The junior chalks at every watch drum (21, 25, 99, 133), so four strokes means four drums between dusk and gray, "all night" (27). But the watch drum beats the half hour:
   - approved Ch5: "The drum sounded the half hour." (chapters/ch_0005…:59; "apr ch5:58" in the plans)
   - "A watch drum beat the half hour and stopped" (ch21:12)
   - "He had learned to sleep through the half hour… the boy in the far row who counted the beats aloud" (ch21:22)

   Four drums is about two hours, not a night. `rules.md` §World law (RS #34) lists "the watch drum that keeps night hours" as canon timekeeping.

   **Fix:**
   - Line 27: "By the last drum before the gray the strokes lay so thick on one another that they made one."
   - Line 31: replace "and four strokes of chalk that were one." with "and a heap of chalk strokes that were one."
   - Line 133: replace "whether there were six or nine" with "whether there were twenty or thirty".
   - In `lore_log.md` L-011, change "four in one place on night one" to "a heap in one place on night one".

   Nothing else depends on the number: lines 143, 185, 213 and 257 already say "heap" or "heaped".
2. **[continuity: approved Ch7, Mei's record]** "There was a page in an older book, in the same level hand, about a forced lantern on the west wall and a long shadow running south." (65)

   The page Mei wrote that night is the night-log entry. Approved Ch7 gives it word for word: "a disturbance on second watch, and on inspection, her lantern, the angle of it, throwing a long shadow." (ch7:93). "Forced" and "south" aren't on that page:
   - Both come from her spoken answers to the elder: "The shutter stuck. I forced it."; then his "ran south" and her "Toward the end of the wall" (ch7:103–107).
   - Her own oil log says the opposite of forced: "shutter at a slit as the wall rule says" (ch6:195).
   - The logs aren't her book either. The elder handed them back to the warden (ch7:123).

   D-16 has her confess this record in Ch27, so its wording has to stay exact. Sources: chapters/ch_0007…:93, :103–107, :123; ch_0006…:195; `rules.md` §People ("Her one falsified record is the Ch5 night-log lantern lie").

   **Fix:**
   - Replace that sentence with "There was an older page in the west-wall night logs, in the same level hand, about her lantern and the long shadow its angle threw."
   - Replace "Nobody had asked about that book today." with "Nobody had asked about the night logs today."
3. **[continuity: inside the chapter]** "It had never once occurred to him to let somebody else hold the count." (189)

   It had occurred to him the night before, and he acted on it:
   - "And a line in somebody else’s chalk would still be on the floor in the morning, whatever the night took out of him." (103)
   - "Two marks a pace apart would tell him exactly which way, in a hand that wasn’t his." (123)
   - "He sat on with his heels on their marks and let it do his remembering." (135)

   As written, the day-two beat lands as a discovery he has already made. Source: this draft, lines 103, 123 and 135; the bundle's Scheme ("let the junior chalk, then read it").

   **Fix:** replace line 189 with "All his life he had counted things to keep them from getting away. This count he had given away on purpose, and it was the only one he still had."

## Should-fixes
- **[staging: the room's geometry]** "Hung that low, the lamp laid his shadow the whole length of the floor." (3)
  - The rest of the chapter needs the outer shadow to stop well short of the back wall:
    - the inner head lies "a little apart" from the outer's (11);
    - the lone stroke is a pace past the heap (127);
    - then comes "a long bare stretch of floor" (257), which the inner crosses alone on night three (213).
  - The bundle's Opens says "pinned long across the floor". The night-three set piece reads more clearly if the first line doesn't put the outer shadow at the wall. **Suggest:** "Hung that low, the lamp laid his shadow far out across the floor."
  - "Between his heel marks and the foot of the wall, nothing of anyone’s lay on the floor." (195): his own outer shadow lies there. **Suggest:** "nothing of anyone else’s lay on the floor."
- **[POV: says more than he saw]** "It was a good answer. It was true, and it was no use to anyone but Zhao." (91). Shen Li can't vouch that Zhao sat at the bench "all morning":
  - He spent that whole morning on the slope (ch23:46–118).
  - The Second Yard drilled after the millet (ch23:46, "before the drill").

  `voice.md` §POV: "He knows only what he observes; the narration never claims more." **Suggest:** "It was a good answer. It might even have been true, and it was no use to anyone but Zhao."
- **[voice_notes: exposition run]** Lines 205, 207 and 209 are three reflective paragraphs in a row ("This was past due…", "He wanted the far end…", "If it went up that wall…"). `rules.md` §Read-only rules allows two. **Suggest:** put one physical line between 207 and 209: "In the far corner the junior turned the chalk over in his fingers."
- **[repeated device: Ch16 phrasing]** Three Ch16 lines come back nearly whole in the costs:
  - 133 "He had counted at every drum, with care, … The care had gone out with the count." Compare ch16:158: "He had counted them a breath ago, with care, and the care had been taken out with the count."
  - 239 "came home, down the wall and across the whole floor in one snap, and hit him at the heels". Compare ch16:154: "came home across the wet stone in one snap and struck his heels".
  - 117 "His fingertips had gone cold to the second joint." Compare ch16:198: "cold to the second joint".

  The costs are meant to echo Ch16, but three near-quotes is a lot. **Suggest:**
  - Line 133, with must-fix 1 applied: "He had counted at every drum, and now he couldn’t have said whether there were twenty or thirty. The number had gone out with the shadow and never come home." Line 135, "The chalk hadn’t.", still follows.
  - Line 239: "…down the wall and across the whole floor at once, and hit him at the heels."
- **[clarity: "stroke"]** "and woke at every drum on the first stroke." (99). Everywhere else in the chapter "stroke" means a chalk mark (22 uses), so this reads for a moment as the junior's chalk. **Suggest:** "and woke at every drum on the first beat."
- **[optional: RS #6 reading]** "The spike went in behind his eye." (223)
  - RS #6 [C] ties the spike to leash strain at 10–15 paces.
  - The D-20 cost list in `rules.md` §The shadow (cold fingertips, a lost count, fog) doesn't include a spike.
  - The rib strain at 213 is tied on the page to the pin ("the stretch between the two"), and the bundle asks for ribs. The spike isn't tied to anything.

  **Suggest:** tie it to the failed call: "The call came back at him as a spike behind his eye."

## Beats
| Beat (from the plan) | Hit / Missed / Changed | Where, and a note |
|---|---|---|
| Opens: lamp on the knee-high hook, hood to the wall; outer shadow pinned long across the floor; inner already turning south toward the back wall | Hit | 3–13. Reads straight on from Ch24's last line, with no recap. "The whole length" is a should-fix |
| 1. Night one: one fixed line; the junior chalks where its head points | Hit | 15–31. Heel marks (17), then a stroke at each drum (21–27). The count of four conflicts with the half-hour drum (must-fix 1). The jar is planted at 29 |
| 2. Day: Mei questioned, all of it true, in his hearing; the doubter says he was at the bench; the lean returns | Hit | Mei at 35–67, ending "Nothing in these pages, elder." (61). The doubter at 69–93. The lean at 95. Her Ch5 page is recalled at 65 (must-fix 2) |
| 3. Night two: drip in the jar; a hand's width, recall, then a pace; it comes back hungrier; the fog takes his tick count | Hit, partly changed | 97–135. Added: at the drum he holds it a pace out so the junior chalks it there (121–127). The report gives the reason. There's no rib strain at one pace, which fits RS #6 |
| 4. Yun He kneels at the chalk; asks how; gets nothing; writes; doesn't flare | Hit | 141–155. His hand goes to the shutter and comes away (153–155) |
| (Who wants what) Yun He tells above "when my case is closed", off page | Changed | 157–161. The runner waits on the step, and the elder's five words are heard but the runner's message isn't. Reason given; logged as L-013. It keeps above's pressure on the page without saying what above wants |
| 5. Recounting, the ticks run one line to the back wall under the window; hunger due in full: sweat, the cold hearth | Hit | 163–189. The auntie is added (171–177; she's in the bundle's cast). Must-fix 3 is at 189. For the hunger timing, see Notes for the author |
| 6. Night three: the room's length, ribs straining; a flare at the far point; both held a three-count; calves, nosebleed | Hit, partly changed | 191–249. Added: the inner climbs the wall and stops answering (now covered by the D-20 text in rules.md); the corners are cleared; the junior chalks the far point at arm's length. The elder is drained (247) |
| 7. First light grays the window; on the bench, splint and all, he sights along the ticks through the window; the door is still barred | Hit | 251–261 |
| Scheme succeeds, then is answered | Hit | Success: the line is sighted (257–263). Answer: the elder has it in writing (127, 141, 249); the fog (133); it comes back hungrier (117, 131); the flare's pain (229–247) |
| Shadow: inner outline; Two Outlines (first time); costs a count; countered by the flare holding both; no half-phrase | Hit | Nothing in italics from the shadow. The only italics are Shen Li's thought (151) |
| Ending: a notch in the far ridge, the first place the sun touches; shape: sighting | Changed (wording) | 263: "the first light of the day was touching the stone on either side". Reason given: RS #31 [P] isn't relied on. The ending is outward, with no spoken line and nothing after it. The shape is new after defection (Ch22), fall (Ch23) and placement (Ch24) |
| NOT in prose: why the junior chalks (P-21a); that the lamp proves it idle (RS #10); movement outside lamplight | Clear | 23 and 197 don't guess at P-21a. Line 5 limits the pin to "That much of it". The shadow moves only under the lamp and in the flare |

## New lore
| Item | Where | In bible / decisions / approved lore? | Action |
|---|---|---|---|
| Two Outlines (L-009). Let go along its own line under steady light and asked home. Returns heavier and hungrier; costs cold fingertips and a lost count. Climbs a wall; stops answering near its limit. The flare holds both | 105–135, 211–239 | D-20, approved for the drafts; rules.md §The shadow. The lore entry stays `proposed` | None for the draft |
| The rib "stretch between the two" at the room's length | 213 | Bundle beat 6, "ribs straining" (D-20, "as planned") | None |
| A spike behind the eye at the room's length | 223 | Not in D-20's cost list. RS #6 ties it to 10–15 paces | Optional should-fix |
| Others see the inner outline: the junior close up, everyone in the flare | 21, 127, 233 | P-18b, approved ("approve all", Oct 31; open_questions.md:75) | None |
| The fixed bearing; a notch in the far ridge, never named (L-010) | 101, 185, 257–263 | Proposed; bundle NEW LORE | Flag for the author |
| The chalk record: heel marks, a stroke at each watch drum, the lone stroke, the wall stroke (L-011) | 17–31, 127, 143, 235 | Proposed; bundle NEW LORE | Flag for the author; update "four" per must-fix 1 |
| Guardroom fittings: flagstones, the weeping jar, a stool, a bar worked from outside (L-012). The room's facing | 15, 29, 33, 193 | Fittings proposed. The facing is D-21 | Flag the fittings for the author |
| The runner on the step; "When my case is closed." (L-013) | 157–161 | Proposed. The bundle had this off page | Flag for the author |
| The half bowl, brought by the auntie (L-001, L-002) | 171–177 | Proposed in Ch24 | Covered by the existing flags |
| "One standard" oil measure | 41, 45 | Established: "One standard night measure" (ch6:195) | None |
| "Fever. From the bone." | 173 | The auntie's reading, not a rule | None |

No new proper name, rank or place name.

## style_check rerun
Verdict: PASS (exit 0) · fails: none · rates per 1k: did_not 0.29, looked_at 0.00, the_way 0.00, em_dash 0.00 · warnings reviewed: none raised.

By reading and grep:
- Counts: "didn’t" 1, "very" 0, "arithmetic" 0.
- Process words: none. "Outline" appears only in the title, as the in-world word.
- Similes: 3 (55, 131, 247), under the limit of 4.
- Paragraphs: the longest is 70 words (213), and none is over.
- Seven-word repeats: none found. I grepped about 50 distinctive phrases against Ch1–23 and Ch24 v2; the writer reports 0 by script. Three Ch16 lines come back nearly whole (should-fix).
- Length: 3,452 body words. That's over the 3,000 minimum, and 52 over the top of voice.md's 3,100–3,400 band, which is a target rather than a rule.

## Continuity checklist (12 items)
1. **Kinship:** n/a.
2. **Elapsed time:** "Two days from the ash, near enough" (139) and "past due, out beyond two days" (205) match the bundle. Ch17–18 count the cycle a day later: see Notes for the author.
3. **Seasons:** none named; "the morning was cold" (165).
4. **Head counts:** ok in every scene.
   - Night one: Shen Li and the junior.
   - Day one: the elder; Mei (leaves at 67); the doubter (leaves at 93); the junior, implied.
   - Night two: Shen Li and the junior.
   - D+5: the elder and a runner, who both go through the gate (161); the auntie comes and goes (171–177).
   - Night three: the elder (leaves at 249), the junior and Shen Li.
   - First light: the junior, asleep.
5. **Plan arithmetic:** cord at 18, no knot; splinted; half bowls; token hot; held. The bar is down at the end (253), which fits Ch26 opening with the door unbarred. The stroke count is must-fix 1.
6. **Law and magic:** ok.
   - RS #10: line 5 claims nothing idle.
   - RS #4: he never steers it. He sets the distance only by letting go and asking it home.
   - RS #7: the lamp pins the outer shadow.
   - RS #11 and ch7:127–133: every shadow jerks and settles "a little askew" (Ch7 has "a little crooked"). Only his are held, for a three-count. The pain is in his calves, the elder is drained, and the lantern is within a pace of the far point.
   - RS #12: the corners are cleared (195), and the junior keeps his own shadow back (235).
   - RS #15–16: the lean returns about a day after the ash (95); the token is hot; the warmth is refused and the hollow deepens (201–203).
   - Snap-back: knees, nosebleed, and a piece of the night gone (the bible's rules.md:72, "memory gap").
   - D-17: the fog takes a count.
   - He sees it only under the lamp and in the flare.
7. **Geography:**
   - The facing follows D-21 (13, 33, 261).
   - The auntie comes "up the yard" (171).
   - The runner goes "up the stairs", and the elder goes with him to the gate (161).
   - No "lower steps". The Boundary is south.
8. **Approved canon:** Mei's page is must-fix 2. These all match their sources:
   - The doubter's words, said on the wall at night (ch15:286).
   - "the one who had never laughed" (ch15:64).
   - The lamp carried out still burning (ch21:240).
   - The number he lost in this room (ch18:176–184).
   - The inner outline sinking back at daylight (ch9:39).
   - The tall one leaving by the south corner before the line was done (ch23:46).
   - Lu Pan at Zhao's bench at the millet line (ch23:30).
9. **Out-of-world words:** none.
10. **Repeated devices:**
    - The guardroom is reused because he's held there (bundle).
    - The Ch16 near-quotes are a should-fix.
    - "in his label voice" (19) also appears at Ch24:127. It's fine as a character tag.
11. **Names:** only existing ones. The doubter, the runner and the auntie stay unnamed.
12. **`rules.md`:** the regex rules are clean. By reading:
    - Hands are ok. The right hand eats (177), goes under his nose by the wrist (245) and steadies flat on the wall (255). The splinted left arm is wedged on his knee (203) and held to his ribs (255), and it carries nothing.
    - Yun He is male. Mei is truthful and not a prop. Zhao is off the page, with no redemption.
    - Literacy is ok: he reads none of the pages.
    - 11:06 rule: nothing touches U-13, Z-1 or P-18c, and nobody guesses at P-21a (23, 197). Only D-items are stated: D-10, D-12, D-14, D-17, D-20 and D-21.
    - The exposition run is a should-fix.

## Recurring issues checked (from past reviews)
`config.paths.past_reviews` is empty. These were checked against `ch24_review_v1.md`, `ch24_review_v2.md`, `ch24_beta_v2.md` and `reports/polish_queue.md`:
- Ch18 guardroom fittings, with the window high in the back wall and the bench on the side wall (Ch24 v1, must-fix 1): clear (5, 11, 193).
- Lost memory edges stay lost (Ch24 v1, must-fix 2): clear. The count lost at 133 never comes back; he recounts the chalk instead (179–185).
- An approved chapter's detail paraphrased loosely: found (must-fix 2).
- Guardroom "down the yard" (the ch23:74 slip): clear.
- Guardroom facing (a Ch24 v2 note): settled by D-21, and followed.
- Literacy: clear.
- Exposition runs (a Ch24 v1 should-fix): found (should-fix 3).
- Near-repeats of earlier chapters (should-fixes in Ch24 v1 and v2): found (should-fix 4, Ch16).
- Pronoun ambiguity (a Ch24 v1 should-fix; "His eyes" in beta v2): clear.
- Exits shown on the page (a Ch24 v1 should-fix): clear.
- Lore-log wording that says more than the prose (Ch24 v2, L-002): L-011 needs the must-fix 1 update.
- Banned words, curly quotes, "gray", torches, numbered bells, "inner court", "lower steps", "rota hand": clear.
- Yun He male, the right-hand burn and the left forearm, the cord at 18, RS #10: clear.

## Notes for the author (not for the writer)
- **The hunger cycle runs a day apart.** The bundle (beat 5, State after) has the hunger due in full on D+5 and past due that night, and the draft follows it:
  - 137: "At the dawn drum it came due."
  - 139: "Two days from the ash, near enough"
  - 205: "This was past due, out beyond two days."

  The chapters run the cycle a day later:
  - The calm holds "until the next afternoon" (ch17:68).
  - Then come a first hungry night, "the second hungry day", and "Tomorrow it came due in full" (ch17:247–252).
  - Ch18 repeats it: "the second hungry day… Tomorrow it came due. He had never gone past two days." (ch18:38–42), with the hunger due at the dawn drum (:98).

  Counted that way, with the ash on D+3, D+5 is the second hungry day and D+6 (Ch26, "at its hungriest") is the due day. `continuity.md`'s "due in full the day after" can be read either way, and the Ch24 v2 review read it the bundle's way. I haven't made this a must-fix because the plan directs it. If the chapters' cycle should stand, lines 137, 139, 163 and 205 change, and night three becomes the eve of the due day.
- **The writer report predates D-20 and D-21.** The report is timed 14:49, decisions.md 14:50, and rules.md was updated at 15:00. So the report's request for your confirmation of the facing, and its reading of Two Outlines as unapproved, are out of date. The new D-20 text in rules.md covers the climb and the refusal near the limit.
- **Stale header in `rules.md`:** line 3 still says "Setup 2026-11-09, unconfirmed (`config.confirmed: false`)", but config was confirmed on 2026-11-10.
- **Beat count:** seven beats, where the architecture reference asks for two or three, as in Ch24. Whether to split is your call.
- **Lore to rule on:** L-009 to L-013 are `proposed`. The watch drum's half-hour beat (must-fix 1) matters for any later chapter that counts drums.

## Summary for the writer
3 must-fixes, 6 should-fixes. Ready for beta after the must-fixes. All three are swaps of quoted text:
- Must-fix 1: lines 27, 31 and 133, plus the L-011 wording in `lore_log.md`.
- Must-fix 2: line 65.
- Must-fix 3: line 189.

The draft is clean on every regex rule, the 11:06 rule, hand-tracking, the Ch7 flare canon and the D-21 facing.
