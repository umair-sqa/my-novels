# Chapter 26, writer report (draft v2)
File: the-shadow-that-cultivates 2/_pipeline/drafts/chapter_26_v2.md · SHA-256: 73a41e01df622812b685febeb57d392e327ac86c320cb7460424cb472430188a · Words: 3,440 by style_check (3,436 body, title excluded) · Date: 2026-11-10

Revise mode, editor round 1 of 2. Base: `drafts/chapter_26_v1.md` (df9d01fb…67ae, left unchanged). Inputs: `reviews/ch26_review_v1.md` (4 must-fixes, 5 should-fixes) and `reviews/ch26_beta_v1.md` (FAIL: Chapter ending 8; 2 must-fixes; 4 notes). Rulings applied: `decisions.md` D-22 (U-12 partial). D-23 and D-24 don't touch this chapter's text.

## What happens
Unchanged from v1. The elder walks Shen Li down to the ash at full hunger, matches the rim on the scrapings to the rim on his shadow under the flare, takes his own truths in trade (Mei's lie kept), names it "a severed cultivation", shows the rubbing (the gate mark, crossed through), and sets spoken terms. Shen Li takes the ash and carries the sealed case up the hill.

## Chapter architecture
Unchanged from v1 except the ending line.
| POV / when | Turning point | Pressure | Feat or confrontation (whose decision it changes) | Persisting consequence | Ending line |
|---|---|---|---|---|---|
| Shen Li, close third, past; D+6, first light to mid-morning | "It would go nowhere" on the junior's marks (77); "I'll answer for what's mine" (133) | As v1 | The flare at the markers (83–119); changes the elder's decision to name it, show the rubbing and set terms | As v1 | "Every step he sent up it arrived a little later than he had sent it." (261, after the hand-off at 259) |

## Change list (v1 line numbers)
Editor must-fixes, the editor's exact wording:
1. **47** (also beta MF1): "watched his shadow go down" → "found his shadow stretched down the dark length of it and over the line." Matches ch4:9 and the rules.md hard rule (he never sees it move in shade).
2. **89**: "It stood off from the outer at the head by a full hand, black and thin, still turned at the post, and it pulled." → "It lay where the sun had left it, black and thin, joined to the outer at the heels, still turned at the post, pulling." "Three days of hunger went into that pull." (91) still follows. L-019 updated to the editor's wording.
3. **237**: "…drawn in to a short dark stub at its foot." → "…drawn back across the ash toward the marker line, well clear of his marks."
4. **217**: "His mark, crossed through." → "The gate mark, crossed through."

Beta:
5. **Beta MF1**: settled by item 1.
6. **Beta MF2**: answered by D-22 plus item 4. "They matched, and then the stone had been cut over." (221) kept, and "he knew them better than his own face" (209) kept. No text says whose mark it is or what the cuts are.
7. **Ending (Chapter ending 8)**: added a closing paragraph after "…and the three of them started up the hill.": "Every step he sent up it arrived a little later than he had sent it." It echoes line 19 ("…arrived a little sooner…"): the heavier weight is outward and physical, with no reflection, and the hand-off shape is kept.
8. **249** (note): "It always came back heavier." → "So far it had come back heavier every time." It now claims only his experience (ch17, ch18, ch20, ch23), not a standing rule.
9. **185** (note): "It was the first thing he had ever said aloud about his village." → "It was the first thing he had ever said aloud of what he had seen in his village." That is true on the page: 179 is about what he has lost, ch3:173 is thought only, and ch6:107, ch13:242 and ch14:132 have him never telling. L-017's "the first thing Shen Li says aloud about his village" was changed to "…of what he saw in his village" to match. This is a consequential edit; the brief didn't list it.
10. **149** (note): checked. Mei knows "something wrong with my shadow", "It doesn't always do what I do" and the pull (ch6:51–57, :115–121), and "It has a name" (ch9:167). The voice was never told to anyone on the page (ch2:67 and ch6:59 hold it back). The claim was narrowed anyway: "the thing he had never told anyone" → "the piece he had kept even from Mei." This ties to "piece by piece" (143), and the claim no longer reaches across every character.
11. **43** (note): "Then he found the posts." → "Then he looked along the posts." He scans the row, and 45 singles out one post ("He knew that post.").

Editor should-fixes, the review's wording:
12. **31**: "Everything in him with weight wanted" → "All the weight in him wanted"
13. **83**: → "The elder raised the lantern and threw the shutter wide."
14. **87**: "His stayed caught." → "His didn’t lie back down." (echoes ch7:129; "didn’t" goes from 1 to 2)
15. **93**: → "and the stretch went through his ribs from side to side,"
16. **105**: → "The white drained off the slope."
17. **145**: → "because the elder had seen him buy it once already."
18. **235**: → "Whatever the elder had just agreed to, Shen Li thought he meant to answer for it himself, …"
19. **85**: → "Far along the strip the shadows of the drying stand’s crossbars twitched where they lay."
20. **57**: → "Shen Li knew that paper."
21. **L-014**: "The case has a carrying strap" → "The case has a carrying strap (in addition to its handle, ch13:194)."

Nothing else in the draft was changed (see `diff` v1 → v2: 18 lines changed, 1 paragraph added).

## Defaults used (not yet approved)
As v1. D-22 now covers the rubbing (the token's angles crossed through by straight cuts; related, not identical). Whose mark it is and what the cuts are stay unsaid.

## Deviations from the plan
As v1. None added.

## New lore
No new items. Wording updated in L-014 (handle), L-017 (first thing said aloud) and L-019 (flare staging). All three stay `proposed`.

## Checks
- **style_check: PASS** (exit 0) on SHA-256 73a41e01…188a. Fails: none. Warnings: none.
  - Rates per 1k: did_not 0.58, looked_at 0.00, the_way 0.00, em_dash 0.00.
  - Counts: "didn’t" 2, "very" 0. Longest paragraph: 70 words (89). Similes: 0 by proxy, 1 at most by reading (193).
- **Seven-word overlaps:** 0 against Ch1–23 (`chapters/`), Ch24 v2 and Ch25 v2 (25 files). Self-test: v2 against v1 finds 3,209 shared 7-grams, so the script works.
- **Continuity (changed passages, read):**
  - Shade and dark: no line has him see the shadow move in shade (47 now matches ch4:9).
  - Flare geometry: the outer is flung uphill; the inner is held where the sun laid it, joined at the heels, off the ash; it pulls, but it doesn't travel or cross.
  - Post shade: at first light it reaches across the ash to two strides off his left (49); by mid-morning it has drawn back toward the marker line (237). Ch26 ends before noon, so it never shrinks to a stub, and it is consistent with ch4:7.
  - 11:06 rule and D-22: "The gate mark" has no owner, and the cuts are unexplained.
  - Mei's knowledge: checked against ch6 and ch9.
  - Head counts, hands, timeline and names: unchanged from v1.

## Categories at risk at the gate
- **Chapter ending:** the new last line is an echo. The beta should judge whether it lifts the ending from 8 to 9.
- **Mystery and foreshadowing:** with "The gate mark" now unowned, the rubbing turn rests on 209 and 221 ("he knew them better than his own face"; "They matched, and then the stone had been cut over.").
- **Pacing:** the snap-back runs two chapters in a row (the editor's note for the beta). Unchanged.

Not marked passed. Written this run (inside `_pipeline/` only): `drafts/chapter_26_v2.md`, this report, and the L-014, L-017 and L-019 wording in `lore_log.md`. Next: `novel-chapter-reviewer` (round 2 of 2), then `novel-beta-reader` on SHA-256 73a41e01df622812b685febeb57d392e327ac86c320cb7460424cb472430188a.
