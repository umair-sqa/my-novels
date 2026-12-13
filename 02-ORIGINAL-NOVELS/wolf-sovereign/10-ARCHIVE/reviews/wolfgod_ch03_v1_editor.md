# Editor review: Wolf God Ch3 v1 "The Weight" (2026-11-02 20:56 PKT)
sha256: 2c5267f636d1d0aa3cebdcd8935cd871dc76ef68e744d41107e3bad5048eac52. This matches the writer's 2c5267f6…ac52.
Body words (sed 1d | wc -w): 3,450. That clears the 3,000 floor.

## VERDICT: FAIL (3 must-fixes). Scores: Story 8.5, Copy 8, Engagement 9

## Key counts
| Check | Count | Limit | Status |
|---|---|---|---|
| Straight quotes | 0 | 0 | OK |
| "grey" | 0 | 0 | OK |
| Em dashes | 0 | ≤5 | OK |
| Similes | 4 (L125, L213, L239, L409) | ≤4 | OK |
| "did not"/"didn't" | 9 | ~15 | OK |
| "the way" | 11 by grep. 2 are not the construction (L207 "all the way", L305 "On the way back"), so 9 | ≤8 | FAIL |
| Sentences starting "Not" | 0 | ~10 | OK |
| "Not X. Not Y." | 0 | 0 | OK |
| Paragraphs >70 words | 0 | | OK |
| Names | none | none before Ch4 | OK |

## Plan-check fixes: applied
- **M-1:** no shaft and no people-word. The cause stays unseen ("Stone?" "Maybe.", L177–179). Only the place, "the crags", is named.
- **M-2:** the pin is not compared with the mountain's cold. L399's faint cold is separate and dropped ("He let it go").
- **F-4:** the rough voice and the thin voice are "it". The young wolf is "he", as a seen wolf. The young nervous one (Ch1's "young voice") is "it".
- Rank, L7 and the source of the weight are not filled in.

## Continuity: OK
- The torn ear is consistent.
- The den-sniff memory matches Ch1 (L213).
- The musk and "practiced" match Ch2 v2:313.
- The pressure reads as unexplained pairing only (F-5).

## MUST-FIXES
**MF-1 (count: "the way" is 9 against a limit of 8).** Cut at least 2; these three cuts bring it to 6.
- L119 current: "The runt could tell that from the way he moved, loose and long and careless, even hurt."
- L119 replacement: "The runt could tell that from how he moved, loose and long and careless, even hurt."
- L131 current: "and the way the dark shoulder rolled under the torn skin."
- L131 replacement: "and how the dark shoulder rolled under the torn skin."
- L385 current: "The way the pack had stepped back at the water without being asked. The way even the rough voice had stood with its hackles up and then walked away."
- L385 replacement: "How the pack had stepped back at the water without being asked. How even the rough voice had stood with its hackles up and then walked away."

**MF-2 (tense, L149).** This is an earlier expectation, so it needs "had".
- Current: "His voice was lower than the runt expected, and calmer."
- Replacement: "His voice was lower than the runt had expected, and calmer."

**MF-3 (process).** chapters/ch03_notes.md does not exist, so the PENDING UMAIR flags and N-1..N-3 can't be checked. The open lore needs written flags:
- the unseen attacker and the bitter smell (D-8)
- the young wolf's pin (rank, L7, R-27, F-5)
- "the mountain wants more" (D-22 details)
- the faint far cold (L399)
- the pale yellow eyes
The writer must deliver ch03_notes.md with these.
