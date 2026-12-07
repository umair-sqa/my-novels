# Chapter 11, independent beta read (v2)
File: wolf-sovereign/_pipeline/drafts/chapter_11_v2.md · SHA-256: a8c9d4e3dcafe064ae0ab612e52dd0facaecf50e8732c8b74e06f09b63d8bc60 · Words: 3255 · Read: 2026-11-14
Not cold: task required continuity against Ch8–10 drafts (`chapter_08_v2.md`, `chapter_09_v2.md`, `chapter_10_v2.md`), prior independent review of v1 (`chapter_11_v1_review.md`), bible/canon (`config.json`, `rules.md`, `continuity.md`, `lore_log.md`, story-book paths), and agent/skill guidance. Did **not** open plans, writer reports, or `chapter_11_v2_review.md` (writer self-review / PR #5). Independent cloud review.

## Story so far (what the reader knew)
Ash hides a hum, speed bursts, far hearing, and a second heartbeat under his own. Marked after the elk (“The runt eats last”), he stood under the mountain’s weight at the giving while Hale watched; Burr pinned him, felt him hold, then stayed quiet. Later Ash dug up the hoarded strip, ate it, and took a fever; Hale hid him and said he was not ready. He woke with the same hum and second beat, buried a bird scrap under a spruce root, and limped home into hard light. Burr walks at the young wolf’s shoulder. Early winter: crust softening. Unresolved: Hale and the adults’ silence, the wrong-sweet trail uphill, what happens when the cold breaks.

## Scores
| # | Category | Score | Evidence |
|---|---|---|---|
| 1 | Opening hook | 9 | “Water ran under the crust where Ash’s paws had slept.” Then the soft scab and warm blood (L3–5). Concrete thaw image; no recap. |
| 2 | Atmosphere | 9 | Breath “drifted and broke”; frost “lost its ring”; steps land with “a soft give”; melt threads toward the spruce (L7–8). Meltwater in scraped-rock grooves; wet lichen in the gap (L101–103, L117). True to early-winter thaw. |
| 3 | Prose quality | 9 | `style_check.py` PASS (0 FAIL; warn only: 3255 < target 3300). All three v1 prose must-fixes applied. Rhythm varies; curly quotes; no em dash; no “Not X. Not Y.” hit. |
| 4 | Suspense | 9 | Pocket: who “stands” when they come down (L41–47). Climb alone above the pack’s runs (L91–129). Burr waiting on the outbound prints (L137–163). Stakes nameable: Hale, exposure, the path. |
| 5 | Mystery and foreshadowing | 9 | Wrong-sweet + clean mountain cold over scraped rock and split tree (L99–105). Gap to a sheer pinch (L121–129). Mother’s climb fragment with no name and no answer (L197–203). None closed (R-32). |
| 6 | Character introduction | 9 | Rough voice last up, scarred muzzle hanging (L15–17). Young wolf already sorting backs on the slope (L17). Mother holds then goes down (L59–65). Burr’s denser smell and held silence (L139–167). Hale’s neat feet and flat fear (L11, L67, L179). |
| 7 | Emotional investment | 9 | Mother’s chest-meet and loss of the near place (L63–65, L79). Hale flat before anything comes down (L67–71). Mother’s tongue at the corner of her mouth before she leaves the rim (L213) — restraint, callback to the hard-line bite. |
| 8 | Worldbuilding clarity | 9 | Thaw ends long runs (L31–37). East runs return thin meat; eating order shown, not labelled (L173–177). Hale held nearer the pocket; adults go wider (L179). Practices shown as action (M-2). |
| 9 | Magic or power-system clarity | 9 | Climb costs visible: paw slip, three-leg stand, hunger up the ribs; “Nothing new moved under his heart” (L119–133). V1 meat-mechanism line cut; hum and second beat body-only. |
| 10 | Action readability | 9 | Young wolf one pace, chest meet, mother on her side (L63). Gap: walls press, bend, shelf, pinch, turn-back (L113–129). Burr intercept blocked: who, where, what changed (L137–163). |
| 11 | Pacing | 9 | Three movements: thaw + pocket naming (L1–79); uphill scout + Burr (L83–169); sundown / mother’s saying / wet morning (L173–233). East runs summarized; confrontations staged. |
| 12 | Chapter ending | 9 | Daylight, wet crust, concrete motion: “went after her scent toward the hollow, holding the gap in the stones…” (L221–233). Turns toward Hale and the path without a vow or den-night close. |

## V1 must-fixes check
| # | v1 must-fix | v2 status |
|---|---|---|
| 1 | Cut “Take one of the others.” (v1 L59) | **IN.** Mother says only “She’s small.” (L59). |
| 2 | Cut “some meat answered nothing.” (v1 L25) | **IN.** Meat-answer sentence removed; empty belly + scrap left + hum/beat unchanged (L23–25). |
| 3 | Fold “Chin on her front feet. Eyes open.” (v1 L67) | **IN.** One sentence: “Hale had gone flat in the hollow, chin on her front feet, eyes open.” (L67). |

## Must-fixes
1. “no faster and no slower than the morning he had come back to the rim” (L25): elapsed-time contradiction with Ch10. After the fever Ash wakes to “Midday, or past it” outside the spruce (Ch10 L213), then buries the scrap and “came onto the rim” / “followed them into the hard light” (Ch10 L271–279). The return to the rim was not morning. (source: `chapter_10_v2.md` L213, L271–279; beta skill: elapsed time). **Fix:** Replace “the morning” with a time-neutral baseline, e.g. “the day he had come back to the rim” or “the light he had come back to the rim in.”

## Hard-fail checks
| Check | Result |
|---|---|
| Canon / count / elapsed-time contradictions | **FAIL** — L25 “morning” vs Ch10 midday/hard-light return |
| Banned “Not X. Not Y. / it was Z” and variants | PASS — no `Not X. Not Y.` hit; style_check max 0 clear |
| Invented canon filling PENDING (given/chosen/taken; meat→power; answered mysteries) | PASS for hard-fail bar — no given/chosen/taken for Hale; no meat-causes-change; climb fragment and pocket talk stay unexplained on the page (L-040/L-044 remain `proposed` only; R-42 holds) |
| `style_check.py` | PASS (0 FAIL; warn: 3255 < 3300) |
| Three v1 must-fixes present | PASS — all three in |

## Open lore notes (not must-fixes)
- “When they come down again, someone stands.” / “Her.” (L41–47): shows selection talk without take/choose verbs. Keep unexplained until ruled (M-1, R-32).
- Mother’s climb fragment (L197–201): new seed; prose correctly refuses to merge it with Ash’s gap (L215). Needs author ruling before any later chapter asserts a link.
- Burr’s silence after “Up.” / “They said her.” (L147–167): still open.
- L-039–L-045 remain `proposed` only. None are `approved`.

## Continuity vs Ch8–10 (clean except L25)
- Soft scab after Ch10 frost crack; bird scrap under lifted root; strip gone; second beat unchanged after climb; Hale’s flat fear; wrong-sweet → scraped rock → split tree → gap; eating order; “When the cold breaks” paid as weather + shown pocket talk; mother tongue-callback to hard-line bite. No kinship or head-count breaks.

## Verdict: FAIL
Lowest: all categories 9 · pass_min: 9 · must-fixes: 1 (elapsed-time hard fail)

## Smallest change to reach PASS
- **Must-fix 1 / elapsed time:** At L25, cut “morning” (use “day” / “light” / drop the clock word entirely) so the second-beat baseline does not contradict Ch10’s midday-or-later return to the rim.

This FAIL covers SHA-256 a8c9d4e3dcafe064ae0ab612e52dd0facaecf50e8732c8b74e06f09b63d8bc60 only. Any edit voids a later PASS and requires a new hash. Writer self-review PASS in the ledger does not count as the independent gate.
